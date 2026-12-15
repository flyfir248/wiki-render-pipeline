"""Build a Pixel Chronicle video from a story module: voice, drawings, captions, music, sound and the encode.

    python -m fyt.pixel.build kecksburg --out out/pixel            # full Short
    python -m fyt.pixel.build kecksburg --out out/pixel --silent   # estimated timings, no voice (quick look)
    python -m fyt.pixel.build kecksburg --out out/pixel --stills   # one still per scene only

A story module (fyt/pixel/stories/<name>.py) defines TITLE, MOOD, HOOK, KICKER, METADATA and SCENES, a list of
`Scene(narration, shot_class)`. A shot class is built once per scene with (rnd, W, H) and draws drawing `f` of `n`
with `draw(f, n)`; it may list sound cues with `cues(n)` -> [(drawing, sfx name, gain dB)].
Render one job at a time on the laptop (style skill section 13).
"""

from __future__ import annotations

import argparse
import importlib
import json
import math
import random
import shutil
import subprocess
import wave
from dataclasses import dataclass, field
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image

from fyt.pixel import core
from fyt.pixel.core import C, DRAW_FPS, FPS, SCALES, SIZES

RATE = 44100
GAP = 0.3            # seconds of picture after each line before the next scene
DISSOLVE = 6         # drawings
CAPTION_Y = {"short": 198, "long": 140, "short_fine": 296, "long_fine": 210}
HOOK_Y = {"short": 44, "long": 22, "short_fine": 66, "long_fine": 32}


@dataclass
class Scene:
    narration: str
    shot: type
    hold: float = 0.0          # extra seconds of picture after the line
    captions: bool = True
    words: list = field(default_factory=list)
    duration: float = 0.0
    wav: Path | None = None


def ffmpeg(*args: str) -> None:
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-y", *args], check=True)


# ------------------------------------------------------------------ voice
def voice(story, work: Path, silent: bool) -> None:
    from fyt.config import load_config
    from fyt.tts import estimate_words, synthesize

    cfg = load_config()
    cfg.format = "short" if story.FORMAT.startswith("short") else "long"
    for i, sc in enumerate(story.SCENES):
        if silent:
            words, dur = estimate_words(sc.narration, words_per_second=2.8)
            sc.words, sc.duration, sc.wav = words, dur, None
        else:
            clip = synthesize(cfg, sc.narration, work / f"line_{i:02d}.wav", provider=cfg.voice.provider)
            sc.words, sc.duration, sc.wav = clip.words, clip.duration, clip.wav


# ------------------------------------------------------------------ captions
def caption_chunks(words, max_words: int = 4, max_chars: int = 22) -> list[tuple[float, str]]:
    chunks, cur = [], []
    for w in words:
        cand = " ".join(x.word for x in cur + [w])
        if cur and (len(cur) >= max_words or len(cand) > max_chars or cur[-1].word.endswith((".", ",", ":", "?", "!"))):
            chunks.append((cur[0].start, " ".join(x.word for x in cur)))
            cur = []
        cur.append(w)
    if cur:
        chunks.append((cur[0].start, " ".join(x.word for x in cur)))
    return chunks


def clean(text: str) -> str:
    return text.upper().replace("’", "'").replace("—", "-").replace("–", "-").strip()


def draw_caption(img: Image.Image, text: str, fmt: str) -> None:
    text = clean(text).rstrip(",")
    kind = core.caption_kind(text)
    fine = fmt.endswith("_fine")
    limit = (15 if kind == "hook" else 22) if fine else (20 if kind == "hook" else 26)
    lines = core.wrap_caption(text.split(), limit)[:2]
    core.text_lines(img, lines, CAPTION_Y[fmt], kind=kind, box=True, line_h=10 if kind == "hook" else 9)


# ------------------------------------------------------------------ audio
def _read_wav(path: Path) -> np.ndarray:
    with wave.open(str(path)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32767
        if w.getnchannels() == 2:
            a = a.reshape(-1, 2).mean(axis=1)
        if w.getframerate() != RATE:
            x = np.linspace(0, len(a) - 1, int(len(a) * RATE / w.getframerate()))
            a = np.interp(x, np.arange(len(a)), a).astype(np.float32)
    return a


def mix(story, starts: list[float], total: float, cues: list[tuple[float, str, float]], work: Path) -> Path:
    from fyt import music, sfx

    n = int(total * RATE) + RATE
    out = np.zeros((n, 2), np.float32)
    for sc, t in zip(story.SCENES, starts):
        if sc.wav:
            v = _read_wav(sc.wav)
            i = int(t * RATE)
            out[i:i + len(v)] += v[:, None]
    mpath = music.write(work / "music.wav", total + 1, energetic=story.FORMAT.startswith("short"), seed=7, mood=story.MOOD)
    with wave.open(str(mpath)) as w:
        m = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32).reshape(-1, 2) / 32767
    m = m[:n]
    fade = int(1.0 * RATE)
    m[-fade:] *= np.linspace(1, 0, fade)[:, None]
    out[:len(m)] += m * 10 ** (-20 / 20)          # music well under the voice
    rng = np.random.default_rng(3)
    last: dict[str, float] = {}
    for t, name, gain in cues:
        if name in last and t - last[name] < 20 and name not in ("pop", "tick"):
            continue                                  # M-21: no SFX reused within 20 s
        last[name] = t
        s = np.clip(getattr(sfx, name)(rng), -1, 1).astype(np.float32) * 10 ** ((gain - 12) / 20)
        i = int(t * RATE)
        out[i:i + len(s)] += s[: max(0, n - i)][:, None]
    out = np.clip(out, -1, 1)
    raw = work / "mix_raw.wav"
    with wave.open(str(raw), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((out * 32767).astype("<i2").tobytes())
    return raw


# ------------------------------------------------------------------ build
def build(name: str, out_dir: Path, silent: bool = False, stills: bool = False, keep_frames: bool = False) -> Path:
    story = importlib.import_module(f"fyt.pixel.stories.{name}")
    fmt = story.FORMAT
    W, H = SIZES[fmt]
    out_dir.mkdir(parents=True, exist_ok=True)
    work = out_dir / f"{name}_work"
    frames_dir = work / "frames"
    if frames_dir.exists():
        shutil.rmtree(frames_dir)
    frames_dir.mkdir(parents=True)
    voice(story, work, silent or stills)

    rnd = random.Random(story.SEED)
    starts, t, idx = [], 0.0, 0
    cues: list[tuple[float, str, float]] = []
    prev_last: Image.Image | None = None
    first_frame: Image.Image | None = None
    srt = []
    for si, sc in enumerate(story.SCENES):
        starts.append(t)
        dur = sc.duration + GAP + sc.hold
        n = max(DISSOLVE + 6, math.ceil(dur * DRAW_FPS))
        shot = sc.shot(rnd, W, H)
        if hasattr(shot, "cues"):
            cues += [(t + f / DRAW_FPS, nm, g) for f, nm, g in shot.cues(n)]
        chunks = caption_chunks(sc.words) if sc.captions else []
        for k, (ct, text) in enumerate(chunks):
            end = chunks[k + 1][0] if k + 1 < len(chunks) else sc.duration
            srt.append((t + ct, t + end, clean(text)))
        draw_range = [0, n // 2] if stills else range(n)
        for f in draw_range:
            img = shot.draw(f, n)
            tt = f / DRAW_FPS
            if si == 0 and story.HOOK:
                core.text_lines(img, [(s, C[c]) for s, c in story.HOOK], HOOK_Y[fmt], kind="hook")
                if story.KICKER:
                    k = core.text_size(img) // 8
                    core.text_lines(img, [(story.KICKER, C["cream"])], HOOK_Y[fmt] + (12 * len(story.HOOK) + 4) * k, kind="hook")
            live = [c for c in chunks if c[0] <= tt + 0.05]
            if live and tt <= sc.duration + 0.2:
                draw_caption(img, live[-1][1], fmt)
            rgb = img.convert("RGB")
            if prev_last is not None and f < DISSOLVE and not stills:
                rgb = core.dither_dissolve(prev_last, rgb, f, DISSOLVE)
            if first_frame is None:
                first_frame = rgb
            name_png = frames_dir / (f"s{si:02d}_{f:04d}.png" if stills else f"f{idx:05d}.png")
            rgb.save(name_png)
            idx += 1
            last_img = rgb
        prev_last = last_img
        t += n / DRAW_FPS
    total = t

    thumb = out_dir / f"{name}_frame1.png"
    SCALE = SCALES[fmt]
    first_frame.resize((W * SCALE, H * SCALE), Image.NEAREST).save(thumb)
    if stills:
        tiles = sorted(frames_dir.glob("s*.png"))
        sheet = Image.new("RGB", ((W * 2 + 8) * len(tiles) // 1, H * 2), C["offwhite"])
        for k, p in enumerate(tiles):
            sheet.paste(Image.open(p).resize((W * 2, H * 2), Image.NEAREST), (k * (W * 2 + 8), 0))
        sheet.save(out_dir / f"{name}_stills.png")
        return out_dir / f"{name}_stills.png"

    video = work / "video.mp4"
    ffmpeg("-framerate", str(DRAW_FPS), "-i", str(frames_dir / "f%05d.png"),
           "-vf", f"scale={W * SCALE}:{H * SCALE}:flags=neighbor,fps={FPS}",
           "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", str(video))
    final = out_dir / f"{name}.mp4"
    if silent:
        shutil.copy(video, final)
    else:
        raw = mix(story, starts, total, cues, work)
        ffmpeg("-i", str(video), "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(RATE),
               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(final))
    with open(out_dir / f"{name}.srt", "w") as fh:
        for k, (a, b, text) in enumerate(srt, 1):
            def ts(x): return f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"
            fh.write(f"{k}\n{ts(a)} --> {ts(b)}\n{text}\n\n")
    meta = dict(story.METADATA, duration=round(total, 2), format=fmt, profile="Pixel Chronicle (style skill 20)",
                narration=[sc.narration for sc in story.SCENES])
    (out_dir / f"{name}.json").write_text(json.dumps(meta, indent=1))
    if not keep_frames:
        shutil.rmtree(frames_dir)
    return final


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("story")
    ap.add_argument("--out", default="out/pixel")
    ap.add_argument("--silent", action="store_true", help="no voice: estimated timings, video only")
    ap.add_argument("--stills", action="store_true", help="two stills per scene and a contact sheet only")
    ap.add_argument("--keep-frames", action="store_true")
    a = ap.parse_args()
    print(build(a.story, Path(a.out), a.silent, a.stills, a.keep_frames))


if __name__ == "__main__":
    main()
