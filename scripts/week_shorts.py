"""Make and schedule the 7-13 Dec 2026 trending Shorts in one go, each public at 18:30 UTC.

The clips were rendered in the cloud (Three.js, Weird But True style) and live in assets/blender/<name>/ with the
script next to them (<date>-<name>.json). The scripts are kept out of content/studio/short/ on purpose, so the
Actions `fill` job (14:00 / 22:00 UTC slots) never picks them up; 18:30 UTC keeps a gap from both slots.

Run on the laptop, where the YouTube sign-in lives:
    python scripts/week_shorts.py --dry-run    # make all seven videos, upload nothing (check jobs/ first)
    python scripts/week_shorts.py              # make (or reuse) and upload all seven as scheduled private videos
    python scripts/week_shorts.py --only unix-1901

Each video is uploaded private with publishAt set, so nothing goes public before its date. A Short already
uploaded (its job shows a youtube_id) is skipped, so the command is safe to run again after a failure.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fyt import pipeline, studio  # noqa: E402
from fyt.config import load_config  # noqa: E402
from fyt.store import Topics, list_jobs  # noqa: E402

WEEK = [  # (publish date, shot-set name); 18:30 UTC each day
    ("2026-12-07", "akatsuki-venus"),
    ("2026-12-08", "metallica-antarctica"),
    ("2026-12-09", "kecksburg-fireball"),
    ("2026-12-10", "vin-fiz-flight"),
    ("2026-12-11", "apollo-17-last-moonwalk"),
    ("2026-12-12", "marconi-kite"),
    ("2026-12-13", "unix-1901"),
]
HOUR, MINUTE = 18, 30


def existing_job(cfg, topic: str):
    """The newest finished job already made for this topic, if any (so a re-run doesn't render twice)."""
    for job in sorted(list_jobs(cfg), key=lambda j: j.id, reverse=True):
        if job.meta.get("topic") == topic and job.file("video.mp4").exists():
            return job
    return None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="make the videos but upload nothing")
    ap.add_argument("--only", nargs="*", help="shot-set names to do (default: all seven)")
    args = ap.parse_args()

    cfg = load_config(None)
    short = cfg.model_copy(update={"format": "short", "visuals": cfg.visuals.model_copy(update={"plan": False})})
    topics = Topics(cfg)
    now = datetime.now(timezone.utc)
    for day, name in WEEK:
        if args.only and name not in args.only:
            continue
        when = datetime.fromisoformat(day).replace(hour=HOUR, minute=MINUTE, tzinfo=timezone.utc)
        path = ROOT / "assets" / "blender" / name / f"{day}-{name}.json"
        script = studio.load(path)
        missing = studio.missing_shots(script)
        if missing:
            print(f"{name}: shots missing {missing}, skipped")
            continue
        topic = studio.PREFIX + path.stem
        job = existing_job(cfg, topic)
        if job and job.meta.get("youtube_id"):
            print(f"{name}: already uploaded https://youtu.be/{job.meta['youtube_id']} for {job.meta.get('publish_at')}")
            continue
        if job is None:
            topics.add([topic])
            topic_id, _ = topics.find(topic)
            topics.set(topic_id, "in_progress")
            try:
                job = pipeline.make_video(short, topic, script=script, polish=False)
            except Exception as e:
                topics.set(topic_id, "failed")
                print(f"{name}: make failed: {e}")
                continue
            topics.set(topic_id, "done", job.id)
        print(f"{name}: video {job.file('video.mp4')}")
        if args.dry_run:
            continue
        if when <= now:
            print(f"{name}: {when:%d %b %H:%M} UTC has passed, not uploaded")
            continue
        vid = pipeline.upload_job(short, job, force=True, publish_at=when)
        print(f"{name}: uploaded https://youtu.be/{vid}, public {when:%a %d %b %H:%M} UTC")


if __name__ == "__main__":
    main()
