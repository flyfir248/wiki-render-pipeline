"""Pixel Chronicle core: palette, native canvas, dither, outlines, text and transitions.

Style skill section 20. Everything is drawn on a small native canvas (Shorts 180x320, long 320x180) with
whole-pixel coordinates and the pinned palette, then upscaled 6x with nearest-neighbour by ffmpeg.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from fyt.config import ROOT

SCALE = 6
# Native canvas per format. "fine" formats (270 x 480, 4x) carry the painterly, scenic look (skill 20.1).
SIZES = {"short": (180, 320), "long": (320, 180), "short_fine": (270, 480), "long_fine": (480, 270)}
SCALES = {"short": 6, "long": 6, "short_fine": 4, "long_fine": 4}
FPS = 24          # encoded frame rate
DRAW_FPS = 12     # drawings per second (animation on twos)
FONT_DIR = ROOT / "assets" / "fonts" / "pixel"


def hx(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# Pinned palette (skill 4.2), sombre palette (4.3), skies, and one darker / lighter ramp step per family.
_PALETTE = dict(
    golden="#F2B53A", amber="#E08A2E", peach="#F4B38A", leaf="#7DBA4E", forest="#2F7A4A", turq="#2FB3A6",
    sky="#7EC4EA", wood="#A8703F", cream="#F3E6C8", sand="#D8B58A", brick="#B65E48", teal="#2A8C9A",
    bluegrey="#6E8496", navy="#2E4566", charcoal="#33363B", wgrey="#8C847A", offwhite="#F6F1E7", signal="#FFD23F",
    ash="#5E5A57", smoke="#8A8580", bone="#D9D2C5", slate="#263240", dusk="#3E4E66", moss="#4F6247",
    day_z="#5FA8E6", day_m="#BFE2F5", day_h="#F6E6C8", gold_z="#6C8FD0", gold_m="#F4C08A", gold_h="#F7A867",
    night_z="#1B2A4A", night_h="#3A4D78",
    forest_d="#1F5236", forest_dd="#173C2C", hill_far="#8C9CC0", hill_mid="#5E7398", wood_d="#6E4628",
    brick_d="#7E3E33", cream_d="#CDBB98", sand_d="#B89668", sand_l="#E9D2AE", road="#7A7470", road_d="#5C5754",
    grass="#5E8F45", grass_d="#4A7338", wheat="#E3C46A", wheat_d="#C9A64B", window="#FFE08A",
    olive="#5B6B3A", olive_d="#3E4A28", sea="#3D8FB8", sea_d="#2A6E94", foam="#E8F4F8",
    skin1="#F1C9A5", skin2="#E0AE84", skin3="#C68B5E", skin4="#A06842", skin5="#7A4B2E", skin6="#55331F",
    hair1="#1F1A17", hair2="#3B2A20", hair3="#6B4A2E", hair4="#A77B4F", hair5="#D8C08A", hair6="#B9B4AC",
    trooper="#6F7378", trooper_d="#4C5055", hat="#8A6A3E", glow="#BFEFFF", smoke1="#9FD3EE", smoke2="#6FA9C9",
    smoke3="#58758F", leafb="#8E5A2E", leafo="#C9772F", white="#FFFFFF", outline="#1E2130",
    office="#C9C2B0", office_d="#A59E8C", steel="#8F9AA3", steel_d="#6B757D", whale="#5B5F6B", whale_d="#43464F",
    blubber="#E7D3C1", emu="#5A4A3A", emu_d="#3E3228", emu_l="#7C6A55",
    # sunset family for the scenic look (skill 20.2): hue-shifted from gold through rose to violet
    sunglow="#FFE3A0", coral="#F0805E", rose="#D9668A", mauve="#9461A6", violet="#6E4C9C", violet_d="#4A3A74",
    teal_d="#1E5F63", saffron="#F29A2E", india_green="#2E8B3E", flag_navy="#263D7A", flag_red="#B83A3A",
)
C: dict[str, tuple[int, int, int]] = {k: hx(v) for k, v in _PALETTE.items()}

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0


def A(name: str) -> tuple[int, int, int, int]:
    """Palette colour with full alpha, for drawing on RGBA layers."""
    return (*C[name], 255)


def rgba(w: int, h: int) -> Image.Image:
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def dither_grad(w: int, h: int, stops: list[tuple[float, tuple[int, int, int]]]) -> Image.Image:
    """Vertical gradient as a 4x4 ordered dither between neighbouring palette colours (no blended colours)."""
    img = np.zeros((h, w, 3), np.uint8)
    xs = np.arange(w) % 4
    for y in range(h):
        f = y / max(1, h - 1)
        a, b = stops[0], stops[-1]
        for i in range(len(stops) - 1):
            if stops[i][0] <= f <= stops[i + 1][0]:
                a, b = stops[i], stops[i + 1]
                break
        t = (f - a[0]) / max(1e-6, b[0] - a[0])
        pick = t > BAYER[y % 4][xs]
        img[y] = np.where(pick[:, None], np.array(b[1]), np.array(a[1]))
    return Image.fromarray(img).convert("RGBA")


def dither_disc(img: Image.Image, cx: float, cy: float, rings: list[tuple[float, tuple[int, int, int]]],
                squash: float = 1.0) -> Image.Image:
    """Concentric dithered glow: rings = [(radius, colour)] from the outside in."""
    a = np.array(img)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.sqrt((xx - cx) ** 2 + ((yy - cy) * squash) ** 2)
    thr = BAYER[yy % 4, xx % 4]
    for rad, col in rings:
        m = (dist < rad) & (thr > (dist - rad * 0.6) / (rad * 0.4))
        a[m, :3] = col
        a[m, 3] = 255
    return Image.fromarray(a)


def outlined(layer: Image.Image, col: tuple[int, int, int] = C["outline"]) -> Image.Image:
    """1-px selective outline around every opaque cluster (sprites only; scenery has none)."""
    a = np.array(layer)
    m = a[..., 3] > 0
    d = m.copy()
    d[1:] |= m[:-1]
    d[:-1] |= m[1:]
    d[:, 1:] |= m[:, :-1]
    d[:, :-1] |= m[:, 1:]
    a[d & ~m] = (*col, 255)
    return Image.fromarray(a)


def paste(base: Image.Image, layer: Image.Image, x: float = 0, y: float = 0) -> None:
    base.alpha_composite(layer, (int(round(x)), int(round(y))))


def lighten(img: Image.Image, amount: int) -> Image.Image:
    a = np.array(img)
    a[..., :3] = np.clip(a[..., :3].astype(np.int16) + amount, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def shake(img: Image.Image, f: int, start: int, length: int = 4, amp: int = 2) -> Image.Image:
    """Whole-pixel impact shake for `length` drawings from `start` (skill 20.4: <= 0.3 s, 1-2 px)."""
    if not 0 <= f - start < length:
        return img
    dx = [amp, -amp, amp // 2 or 1, 0][(f - start) % 4]
    dy = [0, amp // 2 or 1, -1, 0][(f - start) % 4]
    out = Image.new("RGBA", img.size, img.getpixel((0, 0)))
    out.alpha_composite(img, (dx, dy))
    return out


def beam_mask(w: int, h: int, x0: float, y0: float, ang: float, length: float, spread: float) -> np.ndarray:
    """A dithered light cone (torch, searchlight) as a boolean mask."""
    yy, xx = np.mgrid[0:h, 0:w]
    dx, dy = xx - x0, yy - y0
    r = np.hypot(dx, dy)
    da = np.abs((np.arctan2(dy, dx) - ang + np.pi) % (2 * np.pi) - np.pi)
    return (da < spread) & (r < length) & (r > 3) & (BAYER[yy % 4, xx % 4] > 0.35 + r / length * 0.5)


def apply_mask(img: Image.Image, mask: np.ndarray, col: tuple[int, int, int], k: float = 0.7) -> Image.Image:
    a = np.array(img)
    a[mask, :3] = (a[mask, :3].astype(np.int16) * (1 - k) + np.array(col) * k).astype(np.uint8)
    return Image.fromarray(a)


# ------------------------------------------------------------------ text
_fonts: dict[tuple[str, int], ImageFont.FreeTypeFont] = {}


def font(kind: str = "hook", size: int = 8) -> ImageFont.FreeTypeFont:
    """hook: Press Start 2P (also all digits); cap: Silkscreen. 8 px native (16 px on fine canvases), SIL OFL."""
    name = {"hook": "PressStart2P.ttf", "cap": "Silkscreen.ttf"}[kind]
    key = (name, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(str(FONT_DIR / name), size)
    return _fonts[key]


def text_size(img: Image.Image) -> int:
    """Text stays 48-64 px tall on the final 1080-wide frame: 8 px on 180-wide canvases, 16 px on fine ones."""
    return 16 if min(img.size) >= 270 else 8


def text_lines(img: Image.Image, lines: list[tuple[str, tuple[int, int, int]] | str], y: int, kind: str = "hook",
               box: bool = False, line_h: int | None = None) -> None:
    """Centred pixel text with a 1 px outline and drop shadow; optional caption box (skill 20.5)."""
    sz = text_size(img)
    f = font(kind, sz)
    k = sz // 8
    line_h = (line_h or (12 if kind == "hook" else 9)) * k
    W = img.width
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    items = [(ln, C["offwhite"]) if isinstance(ln, str) else ln for ln in lines]
    widths = [d.textlength(s, font=f) for s, _ in items]
    if box and items:
        bw = int(max(widths)) + 8 * k
        bh = line_h * len(items) + 4 * k
        bx = (W - bw) // 2
        d.rectangle([bx, y - 3 * k, bx + bw, y - 3 * k + bh], fill=A("outline"))
    for i, ((s, col), wdt) in enumerate(zip(items, widths)):
        x = (W - int(wdt)) // 2
        yy = y + i * line_h
        for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1)):
            d.text((x + ox * k, yy + oy * k), s, font=f, fill=A("outline"))
        d.text((x, yy), s, font=f, fill=(*col, 255))


def caption_kind(text: str) -> str:
    """Silkscreen digits misread at 1x (skill 20.5): any digit moves the caption to Press Start 2P."""
    return "hook" if any(ch.isdigit() for ch in text) else "cap"


def wrap_caption(words: list[str], max_chars: int) -> list[str]:
    lines, cur = [], ""
    for w in words:
        nxt = (cur + " " + w).strip()
        if len(nxt) > max_chars and cur:
            lines.append(cur)
            cur = w
        else:
            cur = nxt
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ transitions
def dither_dissolve(a: Image.Image, b: Image.Image, k: int, steps: int = 6) -> Image.Image:
    """Drawing k (0-based) of a Bayer-threshold dissolve from a to b (no blended colours)."""
    aa, bb = np.array(a.convert("RGB")), np.array(b.convert("RGB"))
    h, w = aa.shape[:2]
    thr = BAYER[np.arange(h)[:, None] % 4, np.arange(w)[None, :] % 4]
    m = thr > (k + 1) / (steps + 1)
    bb[m] = aa[m]
    return Image.fromarray(bb)


def ease(t: float) -> float:
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def arc(p0: tuple[float, float], p1: tuple[float, float], t: float, lift: float) -> tuple[float, float]:
    """Point on a parabolic arc from p0 to p1 rising `lift` px at the middle."""
    t = min(1.0, max(0.0, t))
    return lerp(p0[0], p1[0], t), lerp(p0[1], p1[1], t) - lift * math.sin(math.pi * t)


def save_frame(img: Image.Image, path: Path) -> None:
    img.convert("RGB").save(path)


def brick_texture(layer: Image.Image, colours: list[str], course: int = 3, brick: int = 6, dark: int = 26) -> Image.Image:
    """Mortar courses and staggered joints over every pixel of the given wall colours (gives walls the
    small-scale detail the empty-space gate and the eye expect; skill 20.6)."""
    a = np.array(layer)
    m = np.zeros(a.shape[:2], bool)
    for c in colours:
        m |= np.all(a[..., :3] == np.array(C[c]), axis=-1) & (a[..., 3] > 0)
    h, w = m.shape
    yy, xx = np.mgrid[0:h, 0:w]
    joint = (yy % course == 0) | (((xx + (yy // course % 2) * (brick // 2)) % brick) == 0)
    sel = m & joint
    a[sel, :3] = np.clip(a[sel, :3].astype(np.int16) - dark, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def grit(d: ImageDraw.ImageDraw, box: tuple[int, int, int, int], n: int, cols: list[str], rnd) -> None:
    """Scatter 1-2 px marks (grit, litter, grass tufts) inside a box."""
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rnd.randint(x0, x1), rnd.randint(y0, y1)
        c = A(rnd.choice(cols))
        if rnd.random() < 0.3:
            d.line([(x, y), (x + 1, y)], fill=c)
        else:
            d.point((x, y), fill=c)
