"""Shorts uploaded to YouTube outside this pipeline, such as the Krita-painted Shorts that go up from the laptop.

They are listed in external_shorts.json so they cross-post to Instagram, Facebook and Threads like the pipeline's
own Shorts: each is queued with its YouTube publish time, and once it is public the video is fetched from the URL
in the list and posted with a caption made from its title, description and question."""
from __future__ import annotations

import json
from pathlib import Path

import requests
from pydantic import BaseModel

from fyt.models import Script

MANIFEST = Path(__file__).resolve().parent.parent / "external_shorts.json"
PREFIX = "ext:"


class ExternalShort(BaseModel):
    youtube_id: str
    publish_at: str          # when it goes public on YouTube, UTC ISO, e.g. 2026-12-15T14:00:00+00:00
    title: str
    video: str               # an https URL of the exact file that went to YouTube
    description: str = ""
    question: str = ""
    tags: list[str] = []

    @property
    def job(self) -> str:
        return PREFIX + self.youtube_id

    def script(self) -> Script:
        return Script(title=self.title, description=self.description, tags=self.tags, thumbnail_text="", thumbnail_kicker="",
                      thumbnail_query="", scenes=[], sources=[], comment_question=self.question)


def load(path: Path | None = None) -> list[ExternalShort]:
    path = path or MANIFEST
    if not path.exists():
        return []
    return [ExternalShort.model_validate(x) for x in json.loads(path.read_text(encoding="utf-8"))]


def by_job(job_id: str, path: Path | None = None) -> ExternalShort | None:
    if not job_id.startswith(PREFIX):
        return None
    return next((s for s in load(path) if s.job == job_id), None)


def folder(short: ExternalShort, into: Path, session=None) -> Path | None:
    """A job-like folder with video.mp4 and script.json, so the cross-poster treats it like its own Shorts."""
    session = session or requests
    dest = into / "external" / short.youtube_id
    video = dest / "video.mp4"
    if not video.exists():
        dest.mkdir(parents=True, exist_ok=True)
        try:
            with session.get(short.video, stream=True, timeout=300) as r:
                r.raise_for_status()
                with open(video.with_suffix(".part"), "wb") as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
            video.with_suffix(".part").rename(video)
        except (requests.RequestException, OSError) as e:
            print(f"::warning::could not fetch the video for https://youtu.be/{short.youtube_id}: {e}")
            return None
    (dest / "script.json").write_text(short.script().model_dump_json())
    return dest
