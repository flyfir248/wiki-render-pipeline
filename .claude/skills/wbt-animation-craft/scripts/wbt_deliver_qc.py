#!/usr/bin/env python3
"""Weird But True delivery QC: the motion faults, thumbnail numbers and upload specs that wbt_frame_qc.py
(style skill section 14) does not check. See wbt-animation-craft SKILL.md sections 8 and 13.

  python wbt_deliver_qc.py motion <video.mp4 | frame-dir> [--loop] [--fps 30]
  python wbt_deliver_qc.py thumb  <image> [--kind long|short] [--sombre] [--sheet out.png]
  python wbt_deliver_qc.py upload <video.mp4> --kind short|long [--platforms youtube,instagram,threads]
  python wbt_deliver_qc.py gif    <video.mp4> <out.gif> [--start 0] [--dur 3] [--width 480] [--fps 12]

motion  one-frame pops, frozen spans of 12+ frames, black or white frames, an end hold over 1.4 s, and with --loop
        the seam between the last frame and the first (animation-craft section 8.4).
thumb   style section 11 numbers that can be measured: size and aspect, mean luma, where the most saturated area
        sits, and busy edges in the duration-badge corner. --sheet writes the image at full, 360 px and 168 px
        (feed size) side by side for the squint test (section 13.1).
upload  resolution, aspect, duration per platform, frame rate, audio, loudness and true peak (style M-21).
gif     a small looping review GIF (palette of 128 colours), for chat review or a community post.

Every command prints one line per finding and exits 1 if anything fails. Needs numpy, Pillow and ffmpeg/ffprobe on
PATH.
"""
import argparse, glob, json, os, re, subprocess, sys
import numpy as np
from PIL import Image

W = 160  # analysis width for motion checks: enough to see a pop, cheap on a laptop

# Platform limits checked 21 Dec 2026 (YouTube Help 72431 for thumbnails; YouTube Shorts up to 3 min since
# Oct 2024; Instagram Reels 3 s to 3 min; Threads video up to 5 min). Re-check when a platform changes them.
PLATFORMS = {
    "youtube": dict(short=(1, 180), long=(1, 12 * 3600)),
    "instagram": dict(short=(3, 180), long=(3, 180)),
    "threads": dict(short=(1, 300), long=(1, 300)),
}
SIZES = {"short": (1080, 1920), "long": (1920, 1080)}
FPS_OK = (23.976, 24, 25, 29.97, 30, 48, 50, 59.94, 60)


def ffprobe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def gray_frames(src, fps=30.0):
    """All frames as small grey arrays (n, h, W). A folder is read as sorted images at --fps."""
    if os.path.isdir(src):
        files = sorted(glob.glob(os.path.join(src, "*.png")) + glob.glob(os.path.join(src, "*.jpg")))
        if not files:
            sys.exit(f"no frames in {src}")
        out = []
        for f in files:
            im = Image.open(f).convert("L")
            out.append(np.asarray(im.resize((W, max(2, round(im.height * W / im.width))), Image.BILINEAR)))
        return np.stack(out), fps
    info = ffprobe(src)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    num, den = (v.get("avg_frame_rate") or "30/1").split("/")
    fps = float(num) / float(den or 1) if float(den or 1) else fps
    h = max(2, round(int(v["height"]) * W / int(v["width"]) / 2) * 2)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{h}", "-f", "rawvideo",
                          "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, W), fps


def motion_faults(fr, fps, loop=False, pop=6.0, still=0.6, hold_max=1.4):
    """Returns a list of (kind, frame_from_1, detail). `pop` and `still` are mean absolute grey differences."""
    f = fr.astype(np.int16)
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2)) if len(f) > 1 else np.zeros(0)  # d[i] = |f[i+1] - f[i]|
    out = []
    for i in range(1, len(f) - 1):  # frame i differs from both neighbours while they match each other
        if d[i - 1] > pop and d[i] > pop and np.abs(f[i + 1] - f[i - 1]).mean() < 0.35 * min(d[i - 1], d[i]):
            out.append(("pop", i + 1, f"differs from both neighbours by {min(d[i - 1], d[i]):.1f}"))
    # Frozen spans: compare each frame with the FIRST frame of the run, not only with its neighbour. A slow push-in
    # (style section 7) changes well under `still` per frame yet plenty over a second, so neighbour-only differences
    # flagged real camera moves as frozen. The end hold is judged on its own.
    i = 0
    while i < len(f) - 1:
        j = i + 1
        while j < len(f) and np.abs(f[j] - f[i]).mean() < still:
            j += 1
        n = j - i  # frames i .. j-1 show the same picture
        if n >= 12 or (j == len(f) and n > 1):
            at_end = j == len(f)
            if at_end and n / fps > hold_max:
                out.append(("end-hold", i + 1, f"{n / fps:.2f} s held at the end (max {hold_max} s)"))
            elif not at_end:
                out.append(("frozen", i + 1, f"{n} frames ({n / fps:.2f} s) with no change"))
        i = j
    mean = f.mean(axis=(1, 2))
    for i, m in enumerate(mean):
        if m < 8 or m > 247:
            out.append(("black" if m < 8 else "white", i + 1, f"mean grey {m:.0f}"))
    if loop and len(f) > 2:
        seam, typical = np.abs(f[0] - f[-1]).mean(), float(np.median(d)) if len(d) else 0
        if seam > max(2.5 * typical, 1.5):
            out.append(("loop-seam", len(f), f"last-to-first change {seam:.1f} vs typical step {typical:.1f}"))
    return out


def lab_l(rgb):
    c = rgb / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    y = c @ np.array([0.2126, 0.7152, 0.0722])
    return np.where(y > 0.008856, 116 * np.cbrt(y) - 16, 903.3 * y)


def thumb_check(path, kind="long", sombre=False):
    """Returns (fails, notes). Style section 11 wins; these are the measurable parts of it."""
    im = Image.open(path).convert("RGB")
    w, h = im.size
    fails, notes = [], []
    want = 16 / 9 if kind == "long" else 9 / 16
    if abs(w / h - want) > 0.01:
        fails.append(f"aspect {w}x{h} is not {'16:9' if kind == 'long' else '9:16'}")
    if (kind == "long" and w < 1280) or (kind == "short" and h < 1920 * 2 // 3):
        fails.append(f"{w}x{h} is below {'1280x720' if kind == 'long' else '720x1280'}")
    if os.path.getsize(path) > 50 * 1024 * 1024:
        fails.append("file over YouTube's 50 MB thumbnail limit")
    small = np.asarray(im.resize((256, round(256 * h / w)), Image.BILINEAR), dtype=np.float32)
    y = small @ np.array([0.2126, 0.7152, 0.0722])
    floor = 80 if sombre else 100
    (fails if y.mean() < floor else notes).append(f"mean luma {y.mean():.0f} (floor {floor})")
    mx, mn = small.max(-1), small.min(-1)
    sat = np.where(mx > 38, (mx - mn) / np.maximum(mx, 1), 0)  # near-black pixels carry no usable hue
    gh, gw = (6, 8) if kind == "long" else (8, 6)
    cells = np.array([[sat[i * sat.shape[0] // gh:(i + 1) * sat.shape[0] // gh, j * sat.shape[1] // gw:(j + 1) * sat.shape[1] // gw].mean()
                       for j in range(gw)] for i in range(gh)])
    i, j = np.unravel_index(cells.argmax(), cells.shape)
    cy, cx = (i + 0.5) / gh, (j + 0.5) / gw
    if kind == "short":  # Shorts covers keep the subject in the central 3:2 area (full width, w / 1.5 tall)
        inside = abs(cy - 0.5) * h <= (w / 1.5) / 2
    else:
        inside = 0.08 <= cx <= 0.92 and 0.08 <= cy <= 0.92
    (notes if inside else fails).append(f"most saturated area at x {cx:.0%}, y {cy:.0%}" + ("" if inside else " (outside the subject area)"))
    L = lab_l(small)
    hot = np.zeros(sat.shape, bool)
    hot[i * sat.shape[0] // gh:(i + 1) * sat.shape[0] // gh, j * sat.shape[1] // gw:(j + 1) * sat.shape[1] // gw] = True
    dl = abs(float(L[hot].mean()) - float(L[~hot].mean()))
    notes.append(f"subject-area vs rest lightness difference dL* {dl:.0f} (style wants >= 30 or a complementary hue: check by eye)")
    if kind == "long":  # duration badge: bottom-right 20% x 15%; busy high-contrast edges there usually mean text
        g = np.abs(np.diff(y, axis=1))
        by, bx = int(y.shape[0] * 0.85), int(y.shape[1] * 0.80)
        busy = float((g[by:, bx:] > 60).mean())
        (fails if busy > 0.04 else notes).append(f"duration-badge corner edge density {busy:.1%}" + (" (text there?)" if busy > 0.04 else ""))
    return fails, notes


def thumb_sheet(path, out):
    im = Image.open(path).convert("RGB")
    sizes = [min(im.width, 1280), 360, 168]
    tiles = [im.resize((s, round(s * im.height / im.width)), Image.LANCZOS) for s in sizes]
    sheet = Image.new("RGB", (sum(t.width for t in tiles) + 20 * (len(tiles) + 1), max(t.height for t in tiles) + 40), (40, 40, 40))
    x = 20
    for t in tiles:
        sheet.paste(t, (x, 20)); x += t.width + 20
    sheet.save(out)


def loudness(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = err[err.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    p = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", tail)
    return (float(i.group(1)) if i else None, float(p.group(1)) if p and p.group(1) != "-inf" else None)


def upload_check(path, kind, platforms):
    fails, notes = [], []
    info = ffprobe(path)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if v is None:
        return ["no video stream"], notes
    w, h = int(v["width"]), int(v["height"])
    if (w, h) != SIZES[kind]:
        fails.append(f"{w}x{h}, final {kind} renders are {SIZES[kind][0]}x{SIZES[kind][1]} (style section 8)")
    num, den = v["avg_frame_rate"].split("/")
    fps = float(num) / float(den) if float(den) else 0
    if not any(abs(fps - f) < 0.02 for f in FPS_OK):
        fails.append(f"frame rate {fps:.3f} is not a standard rate")
    dur = float(info["format"].get("duration", 0))
    for p in platforms:
        lo, hi = PLATFORMS[p][kind]
        if not lo <= dur <= hi:
            fails.append(f"{dur:.1f} s is outside {p}'s {lo}-{hi} s for a {kind}")
    notes.append(f"{w}x{h} {fps:.2f} fps {dur:.1f} s")
    if a is None:
        fails.append("no audio stream")
    else:
        lufs, peak = loudness(path)
        if lufs is None or abs(lufs + 14) > 1:
            fails.append(f"integrated loudness {lufs} LUFS (target -14 ±1, style M-21)")
        if peak is not None and peak > -1:
            fails.append(f"true peak {peak} dBTP (max -1)")
        notes.append(f"loudness {lufs} LUFS, true peak {peak} dBTP")
    return fails, notes


def gif(src, out, start, dur, width, fps):
    vf = f"fps={fps},scale={width}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-t", str(dur), "-i", src, "-vf", vf, "-loop", "0", out], check=True)
    print(f"wrote {out} ({os.path.getsize(out) / 1024:.0f} KB)")


def report(fails, notes):
    for n in notes:
        print("ok    ", n)
    for f in fails:
        print("FAIL  ", f)
    return 1 if fails else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("motion"); m.add_argument("src"); m.add_argument("--loop", action="store_true"); m.add_argument("--fps", type=float, default=30.0)
    t = sub.add_parser("thumb"); t.add_argument("src"); t.add_argument("--kind", choices=["long", "short"], default="long")
    t.add_argument("--sombre", action="store_true"); t.add_argument("--sheet")
    u = sub.add_parser("upload"); u.add_argument("src"); u.add_argument("--kind", choices=["short", "long"], required=True)
    u.add_argument("--platforms", default="youtube")
    g = sub.add_parser("gif"); g.add_argument("src"); g.add_argument("out"); g.add_argument("--start", type=float, default=0)
    g.add_argument("--dur", type=float, default=3); g.add_argument("--width", type=int, default=480); g.add_argument("--fps", type=int, default=12)
    a = ap.parse_args(argv)
    if a.cmd == "motion":
        fr, fps = gray_frames(a.src, a.fps)
        faults = motion_faults(fr, fps, loop=a.loop)
        return report([f"{k} at frame {n}: {d}" for k, n, d in faults], [f"{len(fr)} frames at {fps:.2f} fps"])
    if a.cmd == "thumb":
        if a.sheet:
            thumb_sheet(a.src, a.sheet)
        return report(*thumb_check(a.src, a.kind, a.sombre))
    if a.cmd == "upload":
        plats = [p.strip() for p in a.platforms.split(",") if p.strip()]
        bad = [p for p in plats if p not in PLATFORMS]
        if bad:
            sys.exit(f"unknown platform: {', '.join(bad)}")
        return report(*upload_check(a.src, a.kind, plats))
    gif(a.src, a.out, a.start, a.dur, a.width, a.fps)
    return 0


if __name__ == "__main__":
    sys.exit(main())
