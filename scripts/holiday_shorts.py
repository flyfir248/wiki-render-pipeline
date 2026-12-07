"""Make and schedule the 15 Dec 2026 - 4 Jan 2027 On This Day Shorts, each public at 18:30 UTC (midnight IST).

Same flow as the 7-13 Dec week (week_shorts.py): the clips are rendered in the cloud (Three.js, Weird But True style,
SKILL.md v1.2) and copied to assets/blender/<name>/ with the script next to them (<date>-<name>.json). The scripts stay
out of content/studio/short/, so the Actions `fill` job (14:00 / 22:00 UTC slots) never picks them up.

The laptop runs one heavy job at a time. This script takes the shared render lock (09_CACHE/render.lock, override with
WBT_RENDER_LOCK) before it makes any video, and stops if another job (for example a Krita paint run) holds it.

Run on the laptop, where the YouTube sign-in lives:
    python scripts/holiday_shorts.py --list       # which Shorts are on disk, made, or uploaded; touches nothing
    python scripts/holiday_shorts.py --dry-run    # make the videos, upload nothing (check jobs/ first)
    python scripts/holiday_shorts.py --max 6      # make (or reuse) and upload the next six as scheduled private videos
    python scripts/holiday_shorts.py --only pisa-lean gemini-jingle-bells
    python scripts/holiday_shorts.py --wait       # wait for the lock instead of stopping

Each video is uploaded private with publishAt set, so nothing goes public before its date. A Short already uploaded
(its job shows a youtube_id) is skipped, and a set that is not on disk yet is skipped, so the command is safe to run
again as more sets arrive.
"""

from __future__ import annotations

import argparse
import os
import sys
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

HOLIDAYS = [  # (publish date, shot-set name); 18:30 UTC each day
    ("2026-12-15", "pisa-lean"),
    ("2026-12-16", "gemini-jingle-bells"),
    ("2026-12-17", "wright-first-flight"),
    ("2026-12-18", "piltdown-hoax"),
    ("2026-12-19", "jules-rimet-stolen"),
    ("2026-12-20", "ebr-four-bulbs"),
    ("2026-12-21", "first-crossword"),
    ("2026-12-22", "coelacanth-found"),
    ("2026-12-23", "voyager-nonstop"),
    ("2026-12-24", "earthrise"),
    ("2026-12-25", "christmas-truce"),
    ("2026-12-26", "curie-radium"),
    ("2026-12-27", "beagle-sets-sail"),
    ("2026-12-28", "lumiere-first-screening"),
    ("2026-12-29", "nikkei-peak"),
    ("2026-12-30", "storm-zeta"),
    ("2026-12-31", "times-square-ball"),
    ("2027-01-01", "ceres-found"),
    ("2027-01-02", "stardust-wild2"),
    ("2027-01-03", "bitcoin-genesis"),
    ("2027-01-04", "spirit-lands"),
]
HOUR, MINUTE = 18, 30
LOCK = Path(os.environ.get("WBT_RENDER_LOCK", ROOT.parent / "render.lock"))


@contextmanager
def render_lock(wait: bool):
    """Hold the laptop's one-job-at-a-time lock while videos are made; stop (or wait) if another job has it."""
    while True:
        try:
            fd = os.open(LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except FileExistsError:
            holder = LOCK.read_text(errors="replace").strip() if LOCK.exists() else "?"
            if not wait:
                sys.exit(f"render lock held ({LOCK}): {holder}. Run again when that job ends, or pass --wait.")
            print(f"waiting for the render lock: {holder}")
            time.sleep(60)
    with os.fdopen(fd, "w") as f:
        f.write(f"holiday_shorts pid {os.getpid()} {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    try:
        yield
    finally:
        LOCK.unlink(missing_ok=True)


def script_path(day: str, name: str) -> Path:
    return ROOT / "assets" / "blender" / name / f"{day}-{name}.json"


def existing_job(cfg, topic: str):
    """The newest finished job already made for this topic, if any (so a re-run doesn't render twice)."""
    from fyt.store import list_jobs

    for job in sorted(list_jobs(cfg), key=lambda j: j.id, reverse=True):
        if job.meta.get("topic") == topic and job.file("video.mp4").exists():
            return job
    return None


def main() -> None:
    # Windows writes text files in its old code page unless Python runs in UTF-8 mode, and the pipeline's notes (image
    # credits, captions) hold characters that code page can't store ('charmap' codec errors). Re-run in UTF-8 mode.
    if os.name == "nt" and not sys.flags.utf8_mode:
        import subprocess

        env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
        sys.exit(subprocess.run([sys.executable, "-X", "utf8", *sys.argv], env=env).returncode)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="make the videos but upload nothing")
    ap.add_argument("--list", action="store_true", help="show each Short's state and exit; makes and uploads nothing")
    ap.add_argument("--only", nargs="*", help="shot-set names to do (default: all)")
    ap.add_argument("--max", type=int, default=0, help="stop after this many uploads (0 = no limit)")
    ap.add_argument("--wait", action="store_true", help="wait for the render lock instead of stopping")
    args = ap.parse_args()

    from fyt import pipeline, studio
    from fyt.config import load_config
    from fyt.store import Topics

    cfg = load_config(None)
    short = cfg.model_copy(update={"format": "short", "visuals": cfg.visuals.model_copy(update={"plan": False})})
    picked = [(d, n) for d, n in HOLIDAYS if not args.only or n in args.only]

    if args.list:
        for day, name in picked:
            path = script_path(day, name)
            job = existing_job(cfg, studio.PREFIX + path.stem) if path.exists() else None
            state = ("uploaded https://youtu.be/" + job.meta["youtube_id"]) if job and job.meta.get("youtube_id") else (
                "made" if job else ("on disk" if path.exists() else "not on disk yet"))
            print(f"{day}  {name:26s} {state}")
        return

    topics = Topics(cfg)
    now = datetime.now(timezone.utc)
    uploads = 0
    with render_lock(args.wait):
        for day, name in picked:
            if args.max and uploads >= args.max:
                print(f"stopped after {uploads} uploads (--max)")
                break
            when = datetime.fromisoformat(day).replace(hour=HOUR, minute=MINUTE, tzinfo=timezone.utc)
            path = script_path(day, name)
            if not path.exists():
                print(f"{name}: not on disk yet ({path.parent}), skipped")
                continue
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
            if when <= now:
                print(f"{name}: {when:%d %b %H:%M} UTC has passed, not made")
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
            vid = pipeline.upload_job(short, job, force=True, publish_at=when)
            uploads += 1
            print(f"{name}: uploaded https://youtu.be/{vid}, public {when:%a %d %b %H:%M} UTC")


if __name__ == "__main__":
    main()
