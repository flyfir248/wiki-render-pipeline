import pytest
from datetime import datetime, timedelta, timezone

from fyt import instagram
from fyt.config import Config
from fyt.models import Script
from fyt.store import Job, Uploads


def _script(**kw) -> Script:
    base = dict(
        title="The town that banned dying",
        description=(
            "In Longyearbyen, Norway, the dead don't decompose, so the town stopped burying anyone.\n\n"
            "Part 1: https://youtu.be/abc\n\n"
            'Based on the Wikipedia article "Longyearbyen" (https://en.wikipedia.org/wiki/Longyearbyen), licensed CC BY-SA 4.0.'
        ),
        tags=["Weird History", "Norway", "#Shorts", "permafrost", "Svalbard", "Arctic", "2015"],
        thumbnail_text="NO DYING",
        thumbnail_kicker="Norway",
        thumbnail_query="svalbard",
        scenes=[],
        sources=[],
        comment_question="Would you move there?",
    )
    return Script(**{**base, **kw})


def _cfg(tmp_path, **ig) -> Config:
    return Config(jobs_dir=str(tmp_path), instagram={"enabled": True, "youtube_handle": "@FacelessYT", "hashtags": ["truestory"], **ig})


def test_caption_has_hook_story_cta_credit_and_five_hashtags(tmp_path):
    text = instagram.caption(_cfg(tmp_path), _script())
    assert text.startswith("The town that banned dying\n\nIn Longyearbyen")
    assert "Link in bio (@FacelessYT)" in text
    assert "💬 Would you move there?" in text
    assert 'Source: Wikipedia, "Longyearbyen" (CC BY-SA 4.0)' in text
    assert "http" not in text  # links can't be tapped in captions
    assert text.splitlines()[-1] == "#truestory #weirdhistory #norway #permafrost #svalbard"


def test_caption_fits_instagrams_limit(tmp_path):
    text = instagram.caption(_cfg(tmp_path), _script(description="word " * 2000))
    assert len(text) <= instagram.MAX_CAPTION
    assert text.endswith("#svalbard")


class _Resp:
    def __init__(self, data, status=200):
        self.data, self.status_code, self.text = data, status, str(data)

    def json(self):
        return self.data


class _Session:
    def __init__(self, statuses):
        self.calls, self.statuses = [], list(statuses)

    def post(self, url, data=None, headers=None, timeout=None):
        self.calls.append(("post", url, data if isinstance(data, dict) else None, headers))
        if url.endswith("/media"):
            return _Resp({"id": "C1"})
        if "rupload" in url:
            return _Resp({"success": True})
        return _Resp({"id": "M1"})

    def get(self, url, params=None, headers=None, timeout=None):
        self.calls.append(("get", url, params, headers))
        if params and params.get("fields") == "permalink":
            return _Resp({"permalink": "https://www.instagram.com/reel/x/"})
        return _Resp({"status_code": self.statuses.pop(0)})


def test_publish_uploads_the_file_waits_and_publishes(tmp_path, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "17841")
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x" * 10)
    s = _Session(["IN_PROGRESS", "FINISHED"])
    assert instagram.publish(_cfg(tmp_path), video, "hi", session=s, sleep=lambda _: None) == "M1"
    create, upload = s.calls[0], s.calls[1]
    assert create[2]["media_type"] == "REELS" and create[2]["upload_type"] == "resumable" and create[2]["caption"] == "hi"
    assert upload[1].endswith("/C1") and upload[3]["file_size"] == "10" and upload[3]["Authorization"] == "OAuth tok"
    assert s.calls[-2][1].endswith("/17841/media_publish")


def test_publish_stops_when_instagram_rejects_the_video(tmp_path, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "17841")
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    s = _Session(["ERROR"])
    try:
        instagram.publish(_cfg(tmp_path), video, "hi", session=s, sleep=lambda _: None)
    except RuntimeError as e:
        assert "could not process" in str(e)
    else:
        raise AssertionError("published a rejected video")
    assert not any(c[1].endswith("media_publish") for c in s.calls)


def _queued(tmp_path, due: datetime) -> Config:
    cfg = _cfg(tmp_path, publish=True)
    job = Job.create(cfg, "wiki:Longyearbyen")
    job.file("video.mp4").write_bytes(b"x")
    job.file("script.json").write_text(_script().model_dump_json())
    Uploads(cfg).queue_reel("yt1", job.id, due.isoformat(timespec="seconds"))
    return cfg


def test_reels_wait_until_the_short_is_public(tmp_path, monkeypatch):
    now = datetime(2026, 10, 17, 14, 0, tzinfo=timezone.utc)
    cfg = _queued(tmp_path, now + timedelta(hours=1))
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "1")
    posted = []
    monkeypatch.setattr(instagram, "publish", lambda cfg, video, text: posted.append(text) or "M1")
    assert instagram.post_due(cfg, now) == 0
    assert instagram.post_due(cfg, now + timedelta(hours=2)) == 1
    assert posted[0].startswith("The town that banned dying")
    assert instagram.post_due(cfg, now + timedelta(hours=8)) == 0  # posted once


def test_nothing_is_posted_until_publish_is_on(tmp_path, monkeypatch):
    now = datetime(2026, 10, 17, 14, 0, tzinfo=timezone.utc)
    cfg = _queued(tmp_path, now - timedelta(hours=1))
    cfg.instagram.publish = False
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "1")
    monkeypatch.setattr(instagram, "check", lambda cfg: "ok")
    monkeypatch.setattr(instagram, "publish", lambda *a: (_ for _ in ()).throw(AssertionError("posted")))
    assert instagram.post_due(cfg, now) == 0


def test_old_shorts_are_not_posted_as_a_backlog(tmp_path, monkeypatch):
    now = datetime(2026, 10, 17, 14, 0, tzinfo=timezone.utc)
    cfg = _queued(tmp_path, now - timedelta(days=5))
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "1")
    monkeypatch.setattr(instagram, "publish", lambda *a: (_ for _ in ()).throw(AssertionError("posted")))
    assert instagram.post_due(cfg, now) == 0


def test_with_posting_off_the_secrets_are_only_checked(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "1")
    monkeypatch.setattr(instagram, "check", lambda cfg: "Instagram secrets work: can post to @weirdbuttrue")
    monkeypatch.setattr(instagram, "publish", lambda *a: (_ for _ in ()).throw(AssertionError("posted")))
    assert instagram.post_due(_cfg(tmp_path), datetime(2026, 10, 17, tzinfo=timezone.utc)) == 0
    assert "@weirdbuttrue" in capsys.readouterr().out


def test_check_reports_the_account_and_quota(tmp_path, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "1")

    class S:
        def get(self, url, params=None, headers=None, timeout=None):
            if url.endswith("content_publishing_limit"):
                return _Resp({"data": [{"quota_usage": 2, "config": {"quota_total": 100}}]})
            return _Resp({"username": "weirdbuttrue"})

    assert instagram.check(_cfg(tmp_path), session=S()).endswith("@weirdbuttrue (2 of 100 posts used in the last 24 hours)")


def test_shorts_uploaded_before_posting_was_on_are_picked_up(tmp_path, monkeypatch):
    now = datetime(2026, 10, 17, 14, 0, tzinfo=timezone.utc)
    cfg = _cfg(tmp_path, publish=True)
    job = Job.create(cfg, "wiki:Longyearbyen")
    job.file("video.mp4").write_bytes(b"x")
    job.file("script.json").write_text(_script().model_dump_json())
    uploads = Uploads(cfg)
    uploads.record("short", job.id, "yt1", (now - timedelta(hours=1)).isoformat())
    uploads.record("long", job.id, "yt2", (now - timedelta(hours=1)).isoformat())
    uploads.record("short", job.id, "yt3", (now - timedelta(days=5)).isoformat())
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "1")
    posted = []
    monkeypatch.setattr(instagram, "publish", lambda cfg, video, text: posted.append(text) or "M1")
    assert instagram.post_due(cfg, now) == 1


def test_a_rejected_upload_reports_the_containers_status(tmp_path, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "1")
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")

    class S(_Session):
        def post(self, url, data=None, headers=None, timeout=None):
            if "rupload" in url:
                return _Resp({"debug_info": {"type": "ProcessingFailedError"}}, status=400)
            return super().post(url, data, headers, timeout)

        def get(self, url, params=None, headers=None, timeout=None):
            return _Resp({"status": "Error: video codec not supported"})

    try:
        instagram.publish(_cfg(tmp_path), video, "hi", session=S([]), sleep=lambda _: None)
    except RuntimeError as e:
        assert "codec not supported" in str(e)
    else:
        raise AssertionError("no error")


def test_with_a_temporary_host_instagram_fetches_the_video_from_its_link(tmp_path, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "17841")
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")

    class S(_Session):
        def post(self, url, data=None, headers=None, timeout=None, files=None):
            if url == instagram.LITTERBOX:
                assert "python-requests" not in headers["User-Agent"]
                assert files["fileToUpload"][2] == "video/mp4" and data["time"] == "1h"
                r = _Resp({})
                r.text = "https://litter.catbox.moe/abc.mp4"
                return r
            return super().post(url, data, headers, timeout)

    s = S(["FINISHED"])
    assert instagram.publish(_cfg(tmp_path, host="litterbox"), video, "hi", session=s, sleep=lambda _: None) == "M1"
    create = s.calls[0]
    assert create[2]["video_url"] == "https://litter.catbox.moe/abc.mp4" and "upload_type" not in create[2]
    assert not any("rupload" in c[1] for c in s.calls)


def test_a_failing_litterbox_is_asked_again_then_uguu_is_used(tmp_path):
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    asked, waits = [], []

    class S:
        def post(self, url, data=None, files=None, headers=None, timeout=None):
            asked.append(url)
            r = _Resp({"success": True, "files": [{"url": "https://h.uguu.se/abc.mp4"}]})
            r.status_code, r.text = (500, "<html>500</html>") if url == instagram.LITTERBOX else (200, "{}")
            return r

    assert instagram.litterbox(video, S(), sleep=waits.append) == "https://h.uguu.se/abc.mp4"
    assert asked == [instagram.LITTERBOX] * 3 + [instagram.UGUU] and waits == [0, 20, 60]


def test_without_a_link_or_when_instagram_cant_fetch_it_the_file_is_uploaded(tmp_path, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "17841")
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x" * 10)
    s = _Session(["FINISHED"])
    assert instagram.publish(_cfg(tmp_path, host="litterbox"), video, "hi", session=s, sleep=lambda _: None, link=None, ready=True) == "M1"
    assert s.calls[0][2]["upload_type"] == "resumable" and "rupload" in s.calls[1][1]

    s = _Session(["ERROR", "FINISHED"])  # Instagram couldn't fetch the link
    assert instagram.publish(_cfg(tmp_path), video, "hi", session=s, sleep=lambda _: None, link="https://h/x.mp4", ready=True) == "M1"
    creates = [c[2] for c in s.calls if c[1].endswith("/media")]
    assert creates[0]["video_url"] == "https://h/x.mp4" and creates[1]["upload_type"] == "resumable"


def test_a_host_that_is_down_gives_no_link_instead_of_an_error(tmp_path):
    class S:
        def post(self, *a, **kw):
            raise __import__("requests").ConnectionError("uguu.se: name not resolved")

    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    assert instagram.hosted(_cfg(tmp_path, host="litterbox"), video, S(), sleep=lambda _: None) is None
    assert instagram.hosted(_cfg(tmp_path), video, S()) is None  # no host set


def test_an_upload_error_after_instagram_got_the_whole_file_still_posts(tmp_path, monkeypatch):
    monkeypatch.setenv("INSTAGRAM_TOKEN", "tok")
    monkeypatch.setenv("INSTAGRAM_USER_ID", "1")
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")

    class S(_Session):
        def post(self, url, data=None, headers=None, timeout=None):
            if "rupload" in url:
                return _Resp({"debug_info": {"retriable": False, "type": "ProcessingFailedError"}}, status=400)
            return super().post(url, data, headers, timeout)

        def get(self, url, params=None, headers=None, timeout=None):
            if params and params.get("fields") == "status,status_code,video_status":
                return _Resp({"status_code": "IN_PROGRESS", "video_status": {"uploading_phase": {"status": "complete"}, "processing_phase": {"status": "in_progress"}}})
            return super().get(url, params, headers, timeout)

    s = S(["IN_PROGRESS", "FINISHED"])
    assert instagram.publish(_cfg(tmp_path), video, "hi", session=s, sleep=lambda _: None, link=None, ready=True) == "M1"
    assert s.calls[-2][1].endswith("/1/media_publish")


def test_with_supabase_set_the_video_goes_to_its_bucket_and_is_deleted_after(tmp_path, monkeypatch):
    monkeypatch.setenv("SUPABASE_URL", "https://abc.supabase.co/")
    monkeypatch.setenv("SUPABASE_SERVICE_KEY", "sb_secret_x")
    video = tmp_path / "job1" / "reel.mp4"
    video.parent.mkdir()
    video.write_bytes(b"x")
    calls = []

    class S:
        def post(self, url, headers=None, data=None, timeout=None, **kw):
            calls.append(("post", url, headers))
            return _Resp({"Key": "reels/x"})

        def delete(self, url, json=None, headers=None, timeout=None):
            calls.append(("delete", url, json))
            return _Resp({})

    link = instagram.hosted(_cfg(tmp_path, host="litterbox"), video, S())
    assert link.startswith("https://abc.supabase.co/storage/v1/object/public/reels/job1-") and link.endswith(".mp4")
    upload = calls[0]
    assert upload[1].startswith("https://abc.supabase.co/storage/v1/object/reels/job1-")
    assert upload[2]["apikey"] == "sb_secret_x" and upload[2]["Content-Type"] == "video/mp4" and "Authorization" not in upload[2]
    instagram.unhost(link, S())
    assert calls[1] == ("delete", "https://abc.supabase.co/storage/v1/object/reels", {"prefixes": [link.rsplit("/", 1)[1]]})
    instagram.unhost("https://litter.catbox.moe/abc.mp4", S())  # only its own bucket's files
    assert len(calls) == 2


def test_a_failing_supabase_falls_back_to_the_temporary_host(tmp_path, monkeypatch):
    monkeypatch.setenv("SUPABASE_URL", "https://abc.supabase.co")
    monkeypatch.setenv("SUPABASE_SERVICE_KEY", "eyJjwt")
    monkeypatch.setitem(instagram.HOSTS, "litterbox", lambda video, session, sleep=None: "https://litter.catbox.moe/abc.mp4")
    monkeypatch.setattr(instagram, "litterbox", instagram.HOSTS["litterbox"])
    video = tmp_path / "reel.mp4"
    video.write_bytes(b"x")

    class S:
        def post(self, url, headers=None, data=None, timeout=None, **kw):
            assert headers["Authorization"] == "Bearer eyJjwt"
            return _Resp({"message": "Bucket not found"}, status=404)

    assert instagram.hosted(_cfg(tmp_path, host="litterbox"), video, S(), sleep=lambda _: None) == "https://litter.catbox.moe/abc.mp4"


def test_a_copy_too_big_for_the_bucket_is_made_again_smaller(tmp_path):
    import subprocess

    import imageio_ffmpeg

    video = tmp_path / "job" / "video.mp4"
    video.parent.mkdir()
    subprocess.run(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-f", "lavfi", "-i", "testsrc2=size=540x960:rate=30:duration=4",
         "-f", "lavfi", "-i", "sine=frequency=440:duration=4", "-c:v", "libx264", "-crf", "5", "-shortest", str(video)],
        check=True,
    )
    big = instagram.for_instagram(video, tmp_path / "a.mp4")
    limit = big.stat().st_size // 3
    small = instagram.for_instagram(video, tmp_path / "b.mp4", max_bytes=limit)
    assert small.stat().st_size <= limit
    assert instagram._seconds(video) == pytest.approx(4, abs=0.2)
