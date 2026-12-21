import json
from datetime import datetime, timezone

from fyt import crosspost, external, instagram
from fyt.store import Uploads
from tests.test_crosspost import _cfg


def _short(**kw):
    base = dict(youtube_id="kr1", publish_at="2026-12-15T14:00:00+00:00", title="The Town That Lives Underground",
                description="Coober Pedy, where people live in dugout homes.", question="Would you live underground?",
                tags=["coober pedy"], video="https://example.com/2026-12-15.mp4")
    base.update(kw)
    return external.ExternalShort(**base)


class _Get:
    def __init__(self, body=b"mp4bytes", fail=False):
        self.body, self.fail, self.urls = body, fail, []

    def get(self, url, stream=False, timeout=None):
        self.urls.append(url)
        outer = self

        class R:
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def raise_for_status(self):
                if outer.fail:
                    raise external.requests.HTTPError("404")
            def iter_content(self, n): yield outer.body
        return R()


def test_the_repo_manifest_loads_and_every_entry_is_a_full_https_video():
    shorts = external.load()
    assert shorts, "external_shorts.json should list the Krita Shorts"
    assert len({s.youtube_id for s in shorts}) == len(shorts)
    for s in shorts:
        assert s.video.startswith("https://") and s.video.endswith(".mp4")
        assert datetime.fromisoformat(s.publish_at).tzinfo is not None


def test_external_shorts_are_queued_with_their_publish_time_and_only_if_recent(tmp_path):
    up = Uploads(_cfg(tmp_path))
    up.queue_external([_short(), _short(youtube_id="old", publish_at="2026-11-01T14:00:00+00:00")], "2026-12-01T00:00:00+00:00")
    assert up.db.execute("select youtube_id, job, run, due from reels").fetchall() == [("kr1", "ext:kr1", None, "2026-12-15T14:00:00+00:00")]
    assert up.due_reels("2026-12-15T13:00:00+00:00", "2026-12-01T00:00:00+00:00") == []   # not public yet
    assert up.due_reels("2026-12-15T15:40:00+00:00", "2026-12-01T00:00:00+00:00") == [("kr1", "ext:kr1", None)]


def test_the_folder_has_the_fetched_video_and_a_caption_from_the_manifest(tmp_path):
    cfg = _cfg(tmp_path); s = _short(); g = _Get()
    folder = external.folder(s, tmp_path, session=g)
    assert (folder / "video.mp4").read_bytes() == b"mp4bytes" and g.urls == [s.video]
    cap = instagram.caption_for(cfg, folder)
    assert cap.startswith("The Town That Lives Underground") and "💬 Would you live underground?" in cap
    assert "https://youtu.be/kr1" in crosspost.threads_text(cfg, folder, "kr1")
    external.folder(s, tmp_path, session=g)
    assert len(g.urls) == 1   # fetched once


def test_a_video_that_cant_be_fetched_gives_no_folder(tmp_path, capsys):
    assert external.folder(_short(), tmp_path, session=_Get(fail=True)) is None
    assert "could not fetch" in capsys.readouterr().out


def test_post_all_cross_posts_an_external_short_once_it_is_public(tmp_path, monkeypatch):
    cfg = _cfg(tmp_path)
    manifest = tmp_path / "external_shorts.json"
    manifest.write_text(json.dumps([_short().model_dump()]))
    monkeypatch.setattr(external, "MANIFEST", manifest)
    monkeypatch.setattr(external, "requests", type("R", (), {"get": _Get().get, "RequestException": Exception}))
    monkeypatch.setattr(crosspost, "_ready", lambda cfg, p: p == "instagram")
    posted = []
    monkeypatch.setattr(crosspost, "post_short", lambda cfg, folder, yid, targets, earlier=None: posted.append((yid, targets, (folder / "video.mp4").exists())) or {p: "m1" for p in targets})
    now = datetime(2026, 12, 15, 15, 40, tzinfo=timezone.utc)
    assert crosspost.post_all(cfg, now=now, tmp=tmp_path / "t") == {"instagram": 1}
    assert posted == [("kr1", ["instagram"], True)]
    assert crosspost.post_all(cfg, now=now, tmp=tmp_path / "t") == {"instagram": 0}   # once only
