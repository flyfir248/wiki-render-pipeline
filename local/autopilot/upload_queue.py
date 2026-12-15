"""Upload the finished videos waiting in the upload folder as scheduled YouTube videos.

The local twin of the GitHub Actions upload step: each video goes up ahead of time as a private video with
publishAt set, so YouTube makes it public on its own at the right time, even with the laptop off.

A video in the folder is a pair of files with the same name, e.g. 2026-12-15.mp4 + 2026-12-15.txt
(an optional 2026-12-15.jpg or .png is set as the thumbnail). The .txt looks like this:

    Title: The Town That Lives Underground #shorts
    Publish: 2026-12-15T14:00:00Z

    Description:
    Coober Pedy, South Australia, where ...

    Tags: coober pedy,underground town,australia

usage: python upload_queue.py --folder <upload folder> --token <token.json> [--channel "Weird But True"]
                              [--max 3] [--dry-run]
Exit codes: 0 fine, 3 needs attention (a video missed its time, the queue runs dry within 2 days, wrong channel,
or an upload failed). Every upload is recorded in uploaded.tsv in the folder, so nothing goes up twice.
"""
import argparse
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ATTENTION = 3


def parse_sheet(text: str) -> dict:
    meta = {"title": "", "publish": "", "description": "", "tags": []}
    m = re.search(r"^Title:\s*(.+)$", text, re.M)
    meta["title"] = m.group(1).strip() if m else ""
    m = re.search(r"^Publish:\s*(\S+)", text, re.M)
    meta["publish"] = m.group(1).strip() if m else ""
    m = re.search(r"^Description:\s*\n(.*?)(?=^Tags:|\Z)", text, re.M | re.S)
    meta["description"] = m.group(1).strip() if m else ""
    m = re.search(r"^Tags:\s*(.+)$", text, re.M)
    meta["tags"] = [t.strip() for t in m.group(1).split(",") if t.strip()] if m else []
    return meta


def publish_at(meta: dict, stem: str, default_hour: int) -> datetime | None:
    raw = meta["publish"] or stem
    try:
        if "T" in raw:
            at = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        else:
            at = datetime.fromisoformat(raw[:10]).replace(hour=default_hour)
    except ValueError:
        return None
    return at if at.tzinfo else at.replace(tzinfo=timezone.utc)


def youtube(token: Path):
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build

    creds = Credentials.from_authorized_user_file(str(token))
    if not creds.valid and creds.refresh_token:
        creds.refresh(Request())
        token.write_text(creds.to_json())
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def recent_titles(yt) -> set[str]:
    """Titles of the channel's latest 50 uploads (1 quota unit each call), to never upload a video twice."""
    ch = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]
    pl = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    items = yt.playlistItems().list(part="snippet", playlistId=pl, maxResults=50).execute().get("items", [])
    return {i["snippet"]["title"].strip().lower() for i in items}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder", required=True, type=Path)
    ap.add_argument("--token", required=True, type=Path)
    ap.add_argument("--channel", default="", help="the channel's title; nothing is uploaded to any other channel")
    ap.add_argument("--max", type=int, default=3, help="uploads per run (each costs 1,600 of 10,000 daily units)")
    ap.add_argument("--hour", type=int, default=14, help="UTC publish hour for a .txt with no Publish line")
    ap.add_argument("--category", default="27")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    folder: Path = a.folder
    folder.mkdir(parents=True, exist_ok=True)
    done_file = folder / "uploaded.tsv"
    done = {}
    if done_file.exists():
        for line in done_file.read_text(encoding="utf-8").splitlines():
            parts = line.split("\t")
            if len(parts) >= 2:
                done[parts[0]] = parts[1]

    now = datetime.now(timezone.utc)
    attention = False
    waiting = []
    for mp4 in sorted(folder.glob("*.mp4")):
        if mp4.stem in done:
            continue
        sheet = mp4.with_suffix(".txt")
        if not sheet.exists():
            print(f"{mp4.name}: no {sheet.name} next to it, skipped")
            continue
        meta = parse_sheet(sheet.read_text(encoding="utf-8-sig"))
        at = publish_at(meta, mp4.stem, a.hour)
        if not meta["title"] or at is None:
            print(f"{mp4.name}: {sheet.name} needs a Title line and a Publish time, skipped")
            attention = True
            continue
        if at < now + timedelta(minutes=30):
            print(f"{mp4.name}: its publish time {at:%d %b %H:%M} UTC has passed and it was never uploaded")
            attention = True
            continue
        waiting.append((at, mp4, meta))
    waiting.sort(key=lambda w: w[0])

    # the queue should always hold the next two days
    scheduled = [publish_at({"publish": ""}, k, a.hour) for k in done] + [w[0] for w in waiting]
    latest = max([s for s in scheduled if s], default=None)
    if latest is None or latest < now + timedelta(days=2):
        print(f"the upload queue runs dry {'now' if latest is None else latest.strftime('%d %b %H:%M UTC')}: add videos")
        attention = True

    if not waiting:
        print("nothing waiting to upload")
        return ATTENTION if attention else 0
    if a.dry_run:
        for at, mp4, meta in waiting:
            print(f"would upload {mp4.name} '{meta['title']}' for {at:%d %b %H:%M} UTC")
        return ATTENTION if attention else 0

    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload

    yt = youtube(a.token)
    me = yt.channels().list(part="snippet", mine=True).execute()["items"][0]["snippet"]["title"]
    if a.channel and me.strip().lower() != a.channel.strip().lower():
        print(f"signed in to the channel '{me}', not '{a.channel}': nothing uploaded")
        return ATTENTION
    already = recent_titles(yt)

    for at, mp4, meta in waiting[: a.max]:
        if meta["title"].strip().lower() in already:
            print(f"{mp4.name}: '{meta['title']}' is already on the channel, recorded without uploading again")
            with done_file.open("a", encoding="utf-8") as f:
                f.write(f"{mp4.stem}\talready-up\t{meta['title']}\n")
            continue
        body = {
            "snippet": {"title": meta["title"][:100], "description": meta["description"][:5000],
                        "tags": meta["tags"], "categoryId": a.category},
            "status": {"privacyStatus": "private", "publishAt": at.strftime("%Y-%m-%dT%H:%M:%SZ"),
                       "selfDeclaredMadeForKids": False},
        }
        try:
            req = yt.videos().insert(part="snippet,status", body=body,
                                     media_body=MediaFileUpload(str(mp4), chunksize=8 * 1024 * 1024, resumable=True))
            resp = None
            while resp is None:
                _, resp = req.next_chunk()
        except HttpError as e:
            if "quota" in str(e).lower():
                print("today's YouTube upload quota is used up; the next run continues")
                break
            print(f"{mp4.name}: upload failed: {e}")
            attention = True
            continue
        vid = resp["id"]
        with done_file.open("a", encoding="utf-8") as f:
            f.write(f"{mp4.stem}\t{vid}\t{meta['title']}\n")
        print(f"uploaded {mp4.name} as https://youtu.be/{vid}, public {at:%d %b %H:%M} UTC")
        for ext in (".jpg", ".png"):
            thumb = mp4.with_suffix(ext)
            if thumb.exists():
                try:
                    yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumb))).execute()
                except HttpError as e:
                    print(f"  thumbnail not set ({e.status_code if hasattr(e, 'status_code') else e})")
                break
    return ATTENTION if attention else 0


if __name__ == "__main__":
    sys.exit(main())
