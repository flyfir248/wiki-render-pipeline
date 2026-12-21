"""Tests for the animation-craft delivery checker (.claude/skills/wbt-animation-craft/scripts/wbt_deliver_qc.py)."""

import importlib.util
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest
from PIL import Image, ImageDraw

SCRIPT = Path(__file__).resolve().parents[1] / ".claude/skills/wbt-animation-craft/scripts/wbt_deliver_qc.py"
spec = importlib.util.spec_from_file_location("wbt_deliver_qc", SCRIPT)
qc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qc)


def moving(n=60, h=90, w=160, speed=2):
    """A bright gradient with a dark box sliding across: every frame differs a little from the last."""
    base = np.tile(np.linspace(90, 200, w, dtype=np.float32), (h, 1))
    out = []
    for i in range(n):
        f = base.copy()
        x = (i * speed) % (w - 20)
        f[30:60, x:x + 20] = 30
        out.append(f.astype(np.uint8))
    return np.stack(out)


def kinds(faults):
    return [k for k, _, _ in faults]


def test_clean_motion_passes():
    assert qc.motion_faults(moving(), 30) == []


def test_one_frame_pop_is_found():
    fr = moving()
    fr[20] = 255 - fr[20]
    faults = qc.motion_faults(fr, 30)
    assert ("pop", 21) in [(k, n) for k, n, _ in faults]


def test_frozen_span_and_end_hold():
    fr = moving(90)
    fr[10:25] = fr[10]  # 15 identical frames mid-shot
    fr[-50:] = fr[-50]  # 1.67 s held at the end
    k = kinds(qc.motion_faults(fr, 30))
    assert "frozen" in k and "end-hold" in k


def test_slow_push_is_not_frozen():
    """A slow push-in moves far less than the threshold per frame but clearly over the shot: not a frozen span."""
    h, w = 90, 160
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    out = []
    for i in range(90):
        z = 1 + 0.0015 * i  # about 13% over 3 s, inside style section 7's push limit
        u, v = (xx - w / 2) / z, (yy - h / 2) / z
        out.append((128 + 60 * np.sin(u / 6) * np.cos(v / 5)).astype(np.uint8))
    fr = np.stack(out)
    assert np.abs(np.diff(fr.astype(np.int16), axis=0)).mean(axis=(1, 2)).max() < 0.6  # every step is tiny
    assert np.abs(fr[-1].astype(np.int16) - fr[0]).mean() > 10  # but the shot clearly moves
    assert qc.motion_faults(fr, 30) == []  # neither "frozen" nor a whole-shot "end-hold"


def test_short_end_hold_is_allowed():
    fr = moving(90)
    fr[-30:] = fr[-30]  # 1.0 s
    assert "end-hold" not in kinds(qc.motion_faults(fr, 30))


def test_black_frame_and_loop_seam():
    fr = moving(60, speed=1)
    fr[10] = 0
    k = kinds(qc.motion_faults(fr, 30, loop=True))
    assert "black" in k and "loop-seam" in k


def test_seamless_loop_passes():
    # the box travels exactly one lap, so the frame after the last is frame 0
    h, w, n = 90, 160, 70
    base = np.tile(np.linspace(90, 200, w, dtype=np.float32), (h, 1))
    fr = []
    for i in range(n):
        f = base.copy()
        x = int(round(i * (w / n))) % w
        f[30:60, x:x + 10] = 30
        fr.append(f.astype(np.uint8))
    assert "loop-seam" not in kinds(qc.motion_faults(np.stack(fr), 30, loop=True))


def thumb(tmp_path, size=(1280, 720), bg=(120, 190, 235), subject_at=(0.5, 0.5), text_in_badge=False):
    im = Image.new("RGB", size, bg)
    d = ImageDraw.Draw(im)
    w, h = size
    cx, cy = subject_at[0] * w, subject_at[1] * h
    d.ellipse([cx - 0.15 * w, cy - 0.25 * h, cx + 0.15 * w, cy + 0.25 * h], fill=(240, 60, 20))
    if text_in_badge:
        for k in range(12):
            x = int(w * 0.82) + k * 18
            d.rectangle([x, int(h * 0.88), x + 8, int(h * 0.97)], fill=(0, 0, 0))
    p = tmp_path / "t.png"
    im.save(p)
    return p


def test_good_thumbnail_passes(tmp_path):
    fails, _ = qc.thumb_check(thumb(tmp_path))
    assert fails == []


def test_dark_small_thumbnail_fails(tmp_path):
    fails, _ = qc.thumb_check(thumb(tmp_path, size=(640, 360), bg=(20, 20, 30)))
    assert any("below" in f for f in fails) and any("luma" in f for f in fails)


def test_text_in_badge_corner_fails(tmp_path):
    fails, _ = qc.thumb_check(thumb(tmp_path, text_in_badge=True))
    assert any("badge" in f for f in fails)


def test_short_cover_subject_outside_centre_fails(tmp_path):
    fails, _ = qc.thumb_check(thumb(tmp_path, size=(1080, 1920), subject_at=(0.5, 0.1)), kind="short")
    assert any("outside" in f for f in fails)


def test_sheet_has_three_sizes(tmp_path):
    out = tmp_path / "sheet.png"
    qc.thumb_sheet(thumb(tmp_path), out)
    assert Image.open(out).width == 1280 + 360 + 168 + 80


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="needs ffmpeg")
def test_upload_check_flags_size_duration_and_loudness(tmp_path):
    clip = tmp_path / "c.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=720x1280:rate=30:duration=2",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=2", "-shortest", "-pix_fmt", "yuv420p", str(clip)], check=True)
    fails, notes = qc.upload_check(str(clip), "short", ["youtube", "instagram"])
    assert any("720x1280" in f for f in fails)
    assert any("instagram" in f for f in fails)  # 2 s is under Reels' 3 s minimum
    assert any("LUFS" in f for f in fails)
    assert not any("youtube" in f for f in fails)
    fr, fps = qc.gray_frames(str(clip))
    assert len(fr) == 60 and abs(fps - 30) < 0.01
