"""Shorts cross-posted as Instagram Reels, to bring Instagram viewers to the YouTube channel.

Every Short gets instagram.txt next to its video: a caption written for Instagram (the hook, a line
of the story, a call to action pointing to the channel, the source credit and at most five
hashtags). Links in captions can't be tapped on Instagram, so the call to action points to the
link in the profile's bio, which is set by hand in the app.

Posting goes through the Instagram Graph API with Facebook Login, the only route that takes a
video file straight from disk (a resumable upload to rupload.facebook.com); the Instagram Login
route needs the video at a public URL first. A Short is queued when it is uploaded to YouTube and
posted by `fyt reels` once it is public there, so the Reel never comes out before the Short.
Setup: see "Instagram Reels" in the README.
"""

from __future__ import annotations

import re
import subprocess
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from fyt.config import Config, secret
from fyt.models import Script
from fyt.store import Job, Uploads

GRAPH = "https://graph.facebook.com"
RUPLOAD = "https://rupload.facebook.com/ig-api-upload"
LITTERBOX = "https://litterbox.catbox.moe/resources/internals/api.php"
UGUU = "https://uguu.se/upload"
USER_AGENT = "wiki-render-pipeline/0.1 (https://github.com/flyfir248/wiki-render-pipeline)"
MAX_CAPTION = 2200
BODY_CHARS = 300
CHECK_EVERY = 15  # seconds between checks while Instagram processes the video
MAX_CHECKS = 80  # 20 minutes: a long Short's Reel can take Instagram more than 10
SKIP_TAGS = {"shorts", "youtubeshorts", "short", "youtube", "reels"}
ATTRIBUTION = re.compile(r'Based on the Wikipedia article "(.+?)" \((.+?)\), licensed (CC BY-SA [\d.]+)\.')
WORKFLOW = "daily-short.yml"


def hashtag(tag: str) -> str:
    """'Weird history' -> 'weirdhistory'; '' when nothing usable is left."""
    return re.sub(r"[^\w]", "", tag.lower().lstrip("#"), flags=re.UNICODE).strip("_")[:30]


def hashtags(cfg: Config, script: Script) -> list[str]:
    out: list[str] = []
    for tag in [*cfg.instagram.hashtags, *script.tags]:
        h = hashtag(tag)
        if h and not h.isdigit() and h not in SKIP_TAGS and h not in out:
            out.append(h)
    return out[: cfg.instagram.max_hashtags]


def _body(description: str) -> str:
    """The first paragraph of the YouTube description that reads as story: no links, credits or chapters."""
    for para in re.split(r"\n\s*\n", description):
        para = " ".join(para.split())
        if not para or "http" in para or ATTRIBUTION.search(para) or para.endswith(":") or re.match(r"\d+:\d\d", para):
            continue
        if len(para) <= BODY_CHARS:
            return para
        cut = para[:BODY_CHARS]
        end = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
        return cut[: end + 1] if end > 80 else cut.rsplit(" ", 1)[0] + "..."
    return ""


def caption(cfg: Config, script: Script, cta: str | None = None) -> str:
    """`cta` replaces instagram.cta, e.g. with a link where links can be tapped."""
    ig = cfg.instagram
    parts = [script.title.strip()]
    body = _body(script.description)
    if body and body != parts[0]:
        parts.append(body)
    cta = (ig.cta if cta is None else cta).strip()
    if cta:
        handle = ig.youtube_handle.strip()
        parts.append(f"▶️ {cta}" + (f" ({handle})" if handle and handle not in cta else ""))
    if script.comment_question.strip():
        parts.append(f"💬 {script.comment_question.strip()}")
    credit = ATTRIBUTION.search(script.description)
    if credit:
        parts.append(f'Source: Wikipedia, "{credit.group(1)}" ({credit.group(3)})')
    tags = " ".join(f"#{h}" for h in hashtags(cfg, script))
    text = "\n\n".join(parts)
    room = MAX_CAPTION - (len(tags) + 2 if tags else 0)
    return (text[:room].rstrip() + ("\n\n" + tags if tags else "")).strip()


def write_caption(cfg: Config, job: Job, script: Script) -> Path:
    path = job.file("instagram.txt")
    path.write_text(caption(cfg, script) + "\n")
    return path


def credentials() -> tuple[str, str] | None:
    token, user = secret("INSTAGRAM_TOKEN"), secret("INSTAGRAM_USER_ID")
    return (token, user) if token and user else None


def _json(r: requests.Response) -> dict:
    try:
        data = r.json()
    except ValueError:
        data = {}
    if r.status_code >= 400 or "error" in data:
        err = data.get("error", {})
        msg = err.get("error_user_msg") or err.get("message") or r.text[:300]
        raise RuntimeError(f"Instagram API {r.status_code}: {msg}")
    return data


def loudness(video: Path) -> float | None:
    """The video's mean volume in dB, or None when it has no sound track."""
    import imageio_ffmpeg

    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-i", str(video), "-map", "0:a:0?", "-af", "volumedetect", "-f", "null", "-"]
    try:
        err = subprocess.run(cmd, capture_output=True, text=True, timeout=300).stderr
    except (OSError, subprocess.SubprocessError):
        return None
    found = re.search(r"mean_volume: (-?[\d.]+|-inf) dB", err)
    return (float("-inf") if found.group(1) == "-inf" else float(found.group(1))) if found else None


def _seconds(video: Path) -> float | None:
    """The video's length, read from ffmpeg's header dump."""
    import imageio_ffmpeg

    r = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-i", str(video)], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):(\d+(?:\.\d+)?)", r.stderr)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3]) if m else None


def for_instagram(video: Path, out: Path, max_bytes: int | None = None) -> Path:
    """A copy in the exact format Instagram's Reels spec asks for: H.264 yuv420p (limited range),
    AAC 48 kHz, 30 fps, the moov atom first and no extra metadata boxes. Falls back to the original.
    `max_bytes`: when the copy comes out bigger, it is made again at a bitrate that fits (the Supabase
    free plan takes files up to 50 MB)."""
    import imageio_ffmpeg

    def encode(rate: list[str]) -> None:
        cmd = [
            imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-y", "-i", str(video),
            "-map", "0:v:0", "-map", "0:a:0?", "-map_metadata", "-1",
            "-c:v", "libx264", "-preset", "veryfast", *rate, "-profile:v", "high", "-level", "4.1",
            "-pix_fmt", "yuv420p", "-color_range", "tv", "-r", "30",
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(out),
        ]
        subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=900)

    try:
        encode(["-crf", "20", "-maxrate", "20M", "-bufsize", "40M"])
        seconds = _seconds(video) if max_bytes and out.stat().st_size > max_bytes else None
        if seconds:
            kbps = max(int(max_bytes * 8 * 0.9 / seconds / 1000) - 128, 500)  # 10% room for the container
            print(f"{video.parent.name}: copy is {out.stat().st_size / 1e6:.0f} MB, made again at {kbps} kb/s to fit {max_bytes / 1e6:.0f} MB")
            encode(["-b:v", f"{kbps}k", "-maxrate", f"{kbps}k", "-bufsize", f"{2 * kbps}k"])
        before, after = loudness(video), loudness(out)
        print(f"{video.parent.name}: sound {_db(before)} in the video, {_db(after)} in the copy sent")
        if before is not None and after is None:
            print("::warning::the copy lost its sound; sending the original video")
            return video
        return out
    except (OSError, subprocess.SubprocessError) as e:
        print(f"::warning::could not re-encode {video.name} for Instagram, sending it as is: {getattr(e, 'stderr', e)}")
        return video


def _litterbox_once(video: Path, session) -> str:
    with video.open("rb") as f:
        r = session.post(
            LITTERBOX,
            data={"reqtype": "fileupload", "time": "1h"},
            files={"fileToUpload": ("reel.mp4", f, "video/mp4")},
            headers={"User-Agent": USER_AGENT},  # it answers 412 to python-requests' default agent
            timeout=600,
        )
    url = r.text.strip()
    if r.status_code >= 400 or not url.startswith("https://"):
        raise RuntimeError(f"temporary host refused the video ({r.status_code}): {url[:200]}")
    return url


def _uguu_once(video: Path, session) -> str:
    with video.open("rb") as f:
        r = session.post(UGUU, files={"files[]": ("reel.mp4", f, "video/mp4")}, headers={"User-Agent": USER_AGENT}, timeout=600)
    try:
        url = r.json()["files"][0]["url"]  # a direct link to the file, served as video/mp4, kept 3 hours
    except (ValueError, KeyError, IndexError, TypeError):
        raise RuntimeError(f"second temporary host refused the video ({r.status_code}): {r.text[:200]}")
    if not url.startswith("https://"):
        raise RuntimeError(f"second temporary host gave no link: {url[:200]}")
    return url


def litterbox(video: Path, session=requests, sleep=time.sleep) -> str:
    """A public link to the video, deleted within the hour, for Instagram or Threads to fetch: litterbox.catbox.moe,
    asked three times since it often answers 500 for a while, then uguu.se. (tmpfiles.org's links answer
    Meta with a web page, not the video.)"""
    error = None
    for wait in (0, 20, 60):
        sleep(wait)
        try:
            return _litterbox_once(video, session)
        except (RuntimeError, requests.RequestException) as e:
            error = e
    try:
        return _uguu_once(video, session)
    except (RuntimeError, requests.RequestException) as e:
        raise RuntimeError(f"{error}; {e}") from e


HOSTS = {"litterbox": litterbox}


def _db(level: float | None) -> str:
    return "none" if level is None else f"{level:.0f} dB"


AUTO = object()  # publish(link=AUTO): put the video on the temporary host itself, if instagram.host names one


# Supabase Storage: a public bucket in the channel's own Supabase project (SUPABASE_URL and
# SUPABASE_SERVICE_KEY secrets). Unlike the free hosts it serves a plain video/mp4 link, which Threads
# needs; each video is deleted once the Short is posted.
SUPABASE_BUCKET = "reels"
SUPABASE_MAX = 47_000_000  # the free plan's limit is 50 MB a file


def _supabase() -> tuple[str, dict] | None:
    url, key = secret("SUPABASE_URL"), secret("SUPABASE_SERVICE_KEY")
    if not (url and key):
        return None
    headers = {"apikey": key}
    if key.startswith("eyJ"):  # a legacy service_role JWT; the newer sb_secret_ keys go in apikey alone
        headers["Authorization"] = f"Bearer {key}"
    return url.rstrip("/"), headers


def supabase(video: Path, session=requests) -> str:
    """Upload the video to the Supabase bucket; returns its public link."""
    base, headers = _supabase()
    name = f"{video.parent.name}-{int(time.time())}.mp4"
    with video.open("rb") as f:
        r = session.post(
            f"{base}/storage/v1/object/{SUPABASE_BUCKET}/{name}",
            headers={**headers, "Content-Type": "video/mp4", "x-upsert": "true", "cache-control": "300"},
            data=f,
            timeout=600,
        )
    if r.status_code >= 400:
        raise RuntimeError(f"Supabase refused the video ({r.status_code}): {r.text[:200]}")
    return f"{base}/storage/v1/object/public/{SUPABASE_BUCKET}/{name}"


def unhost(link: str | None, session=requests) -> None:
    """Delete a video put in the Supabase bucket, once every platform has fetched it."""
    sb = _supabase()
    if not (sb and link and link.startswith(f"{sb[0]}/storage/v1/object/public/{SUPABASE_BUCKET}/")):
        return
    name = link.rsplit("/", 1)[1]
    try:
        session.delete(f"{sb[0]}/storage/v1/object/{SUPABASE_BUCKET}", json={"prefixes": [name]}, headers=sb[1], timeout=60)
    except requests.RequestException as e:
        print(f"::warning::could not delete {name} from Supabase: {e}")


def hosted(cfg: Config, upload: Path, session=requests, sleep=time.sleep, always: bool = False) -> str | None:
    """A public link to the video: from the Supabase bucket when its secrets are set, else from the
    temporary host (instagram.host, or litterbox when `always`). None, with a warning, when that fails,
    so the caller can upload the file itself instead."""
    if _supabase():
        try:
            return supabase(upload, session)
        except (RuntimeError, requests.RequestException) as e:
            print(f"::warning::{str(e)[:300]}; trying the temporary host")
    host = HOSTS.get(cfg.instagram.host) or (litterbox if always else None)
    if host is None:
        return None
    try:
        return host(upload, session, sleep=sleep) if host is litterbox else host(upload, session)
    except (RuntimeError, requests.RequestException) as e:
        print(f"::warning::the temporary host is down, so no link to the video: {str(e)[:300]}")
        return None


def media_url(cfg: Config, media_id: str, session=requests) -> str | None:
    """The public link to a posted Reel's video on Instagram's own servers (for Threads to fetch)."""
    creds = credentials()
    if not creds:
        return None
    try:
        r = session.get(f"{GRAPH}/{cfg.instagram.api_version}/{media_id}", params={"fields": "media_url"}, headers={"Authorization": f"OAuth {creds[0]}"}, timeout=30)
        url = _json(r).get("media_url")
    except (RuntimeError, requests.RequestException):
        return None
    return url if url and url.startswith("https://") else None


def publish(cfg: Config, video: Path, text: str, session=requests, sleep=time.sleep, link=AUTO, ready: bool = False) -> str:
    """Post a video as a Reel. Returns the Reel's media id.

    `link`: a public link to the video already made (or None for none); by default the temporary host is
    asked here. Without a link, or when Instagram can't fetch it, the file itself is uploaded (resumable).
    `ready`: the video is already the copy re-encoded for Instagram."""
    creds = credentials()
    if not creds:
        raise RuntimeError("set INSTAGRAM_TOKEN and INSTAGRAM_USER_ID (see `python -m fyt ig-token`)")
    token, user = creds
    v = cfg.instagram.api_version
    auth = {"Authorization": f"OAuth {token}"}
    fields = {
        "media_type": "REELS",
        "caption": text,
        "share_to_feed": "true" if cfg.instagram.share_to_feed else "false",
        "thumb_offset": str(int(cfg.instagram.cover_seconds * 1000)),
    }

    def resumable(upload: Path) -> str:
        created = _json(session.post(f"{GRAPH}/{v}/{user}/media", data={**fields, "upload_type": "resumable"}, headers=auth, timeout=60))
        container = created["id"]
        with upload.open("rb") as f:
            r = session.post(
                created.get("uri") or f"{RUPLOAD}/{v}/{container}",
                headers={**auth, "offset": "0", "file_size": str(upload.stat().st_size)},
                data=f,
                timeout=900,
            )
        try:
            _json(r)
        except RuntimeError as e:
            try:  # the container's own status usually names what Instagram didn't like
                got = session.get(f"{GRAPH}/{v}/{container}", params={"fields": "status,status_code,video_status"}, headers=auth, timeout=30)
                state = got.text
                uploaded = (((got.json() or {}).get("video_status") or {}).get("uploading_phase") or {}).get("status") == "complete"
            except Exception:
                state, uploaded = "(no status)", False
            if not uploaded:
                raise RuntimeError(f"{e}; container {container}: {state[:500]}") from None
            # Instagram sometimes answers the upload with ProcessingFailedError although it got the whole
            # file and is processing it: wait for the container as usual.
            print(f"::warning::Instagram answered the upload with an error but has the whole video; waiting for it ({str(e)[:160]})")
        return container

    def processed(container: str) -> None:
        for _ in range(MAX_CHECKS):
            state = _json(session.get(f"{GRAPH}/{v}/{container}", params={"fields": "status_code,status"}, headers=auth, timeout=60))
            code = state.get("status_code")
            if code == "FINISHED":
                return
            if code in {"ERROR", "EXPIRED"}:
                raise RuntimeError(f"Instagram could not process the video: {state.get('status') or code}")
            sleep(CHECK_EVERY)
        raise RuntimeError(f"Instagram was still processing the video after {MAX_CHECKS * CHECK_EVERY // 60} minutes")

    with tempfile.TemporaryDirectory() as tmp:
        upload = video if ready else for_instagram(video, Path(tmp) / "reel.mp4")
        if link is AUTO:
            link = hosted(cfg, upload, session, sleep)
        container = None
        if link:  # Instagram fetches the video from the public link
            try:
                container = _json(session.post(f"{GRAPH}/{v}/{user}/media", data={**fields, "video_url": link}, headers=auth, timeout=60))["id"]
                processed(container)
            except RuntimeError as e:
                if "still processing" in str(e):
                    raise
                print(f"::warning::Instagram couldn't take the video from its link ({str(e)[:200]}); uploading the file")
                container = None
        if container is None:
            container = resumable(upload)
            processed(container)
    media = _json(session.post(f"{GRAPH}/{v}/{user}/media_publish", data={"creation_id": container}, headers=auth, timeout=60))["id"]
    try:
        link = _json(session.get(f"{GRAPH}/{v}/{media}", params={"fields": "permalink"}, headers=auth, timeout=30)).get("permalink")
    except Exception:
        link = None
    print(f"posted to Instagram: {link or media}")
    return media


def check(cfg: Config, session=requests) -> str:
    """Whether the secrets can post to the account, without posting anything."""
    token, user = credentials()
    v = cfg.instagram.api_version
    auth = {"Authorization": f"OAuth {token}"}
    try:
        name = _json(session.get(f"{GRAPH}/{v}/{user}", params={"fields": "username"}, headers=auth, timeout=30)).get("username")
        limit = _json(session.get(f"{GRAPH}/{v}/{user}/content_publishing_limit", params={"fields": "quota_usage,config"}, headers=auth, timeout=30))
    except RuntimeError as e:
        return f"::warning::the Instagram secrets don't work yet: {e}"
    used = (limit.get("data") or [{}])[0]
    total = (used.get("config") or {}).get("quota_total", "?")
    return f"Instagram secrets work: can post to @{name} ({used.get('quota_usage', 0)} of {total} posts used in the last 24 hours)"


def _from_artifact(run: str, job_id: str, into: Path) -> Path | None:
    """The job's folder from the Actions run that made it (artifacts are kept for a week)."""
    dest = into / run
    if not dest.exists():
        try:
            subprocess.run(
                ["gh", "run", "download", run.split("-")[0], "--name", f"videos-{run}", "--dir", str(dest)],
                capture_output=True, text=True, check=True,
            )
        except (OSError, subprocess.CalledProcessError) as e:
            print(f"::warning::could not fetch run {run}'s videos: {getattr(e, 'stderr', e)}")
            dest.mkdir(parents=True, exist_ok=True)  # don't try again this run
    return dest / job_id if (dest / job_id / "video.mp4").exists() else None


def find_files(cfg: Config, job_id: str, run: str | None, tmp: Path) -> Path | None:
    from fyt import external
    short = external.by_job(job_id)
    if short:
        return external.folder(short, tmp)
    for folder in (cfg.jobs_path / job_id, cfg.jobs_path / "pending" / job_id):
        if (folder / "video.mp4").exists():
            return folder
    return _from_artifact(run, job_id, tmp) if run else None


def caption_for(cfg: Config, folder: Path) -> str:
    if (folder / "instagram.txt").exists():
        return (folder / "instagram.txt").read_text().strip()
    return caption(cfg, Script.model_validate_json((folder / "script.json").read_text()))


def post_due(cfg: Config, now: datetime | None = None, tmp: Path | None = None) -> int:
    """Post the Shorts that have gone public on YouTube as Reels. Returns how many were posted."""
    ig = cfg.instagram
    if not credentials():
        print("no INSTAGRAM_TOKEN / INSTAGRAM_USER_ID; Reels not posted")
        return 0
    if not (ig.enabled and ig.publish):
        print("Instagram posting is off (instagram.enabled and instagram.publish in channel.yaml)")
        print(check(cfg))  # so the secrets can be tested before posting is turned on
        return 0
    now = now or datetime.now(timezone.utc)
    uploads = Uploads(cfg)
    since = (now - timedelta(hours=ig.max_age_hours)).isoformat(timespec="seconds")
    uploads.queue_recent_shorts(since)
    from fyt import external
    uploads.queue_external(external.load(), since)
    due = uploads.due_reels(now.isoformat(timespec="seconds"), since)
    posted = 0
    with tempfile.TemporaryDirectory() as own:  # `tmp`: where run artifacts fetched for other platforms are kept
        for youtube_id, job_id, run in due[: ig.max_per_run]:
            folder = find_files(cfg, job_id, run, tmp or Path(own)) if job_id else None
            if folder is None:
                print(f"::warning::no video file for https://youtu.be/{youtube_id}; not posted to Instagram")
                uploads.reel_done(youtube_id, None)
                continue
            try:
                media = publish(cfg, folder / "video.mp4", caption_for(cfg, folder))
            except Exception as e:
                print(f"::warning::https://youtu.be/{youtube_id} not posted to Instagram: {e}")
                uploads.reel_done(youtube_id, None)
                continue
            uploads.reel_done(youtube_id, media)
            posted += 1
    return posted


def setup_token(app_id: str, app_secret: str, user_token: str, session=requests, version: str = "v25.0") -> dict:
    """Turn a short-lived user token from the Graph API Explorer into the two secrets the workflow needs.
    The Page token made from a long-lived user token doesn't expire."""
    long_lived = _json(
        session.get(
            f"{GRAPH}/{version}/oauth/access_token",
            params={"grant_type": "fb_exchange_token", "client_id": app_id, "client_secret": app_secret, "fb_exchange_token": user_token},
            timeout=30,
        )
    )["access_token"]
    pages = _json(
        session.get(
            f"{GRAPH}/{version}/me/accounts",
            params={"fields": "name,access_token,instagram_business_account{id,username}", "access_token": long_lived},
            timeout=30,
        )
    ).get("data", [])
    linked = [p for p in pages if p.get("instagram_business_account")]
    if not linked:
        raise RuntimeError(
            "none of your Facebook Pages has an Instagram professional account linked "
            "(Instagram app: Settings > Account type and tools, then link it to a Page)"
        )
    page = linked[0]
    account = page["instagram_business_account"]
    for token, lasting in ((page["access_token"], True), (long_lived, False)):
        try:  # needs instagram_content_publish: proves the token can post
            _json(session.get(f"{GRAPH}/{version}/{account['id']}/content_publishing_limit", params={"access_token": token}, timeout=30))
        except RuntimeError as e:
            last = e
            continue
        return {"page": page["name"], "username": account.get("username"), "user_id": account["id"], "token": token, "expires": not lasting}
    raise RuntimeError(f"the token can't publish to @{account.get('username')}: {last}")
