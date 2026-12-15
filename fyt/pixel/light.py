"""Scenic lighting for the fine Pixel Chronicle canvases: sun and moon discs, water reflections, light shafts,
painterly cumulus, hue-shifted silhouettes. Everything stays on palette: light is added as dithered pixels of a
lighter palette colour, never by blending (skill 20.2)."""

from __future__ import annotations

import math
import random

import numpy as np
from PIL import Image, ImageDraw

from fyt.pixel.core import BAYER, C


def sun(img: Image.Image, cx: float, cy: float, r: int, core: str = "sunglow", rim: str = "signal",
        halo: tuple[str, ...] = ("gold_h", "coral")) -> Image.Image:
    """A flat disc with a stepped dithered halo (outer rings first)."""
    a = np.array(img)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.hypot(xx - cx, yy - cy)
    thr = BAYER[yy % 4, xx % 4]
    for i, col in enumerate(reversed(halo)):
        outer = r * (2.6 - 0.6 * i)
        m = (dist < outer) & (dist >= r) & (thr > (dist - r) / (outer - r) + 0.15)
        a[m, :3] = C[col]
        a[m, 3] = 255
    a[dist < r, :3] = C[rim]
    a[dist < r - 2, :3] = C[core]
    a[dist < r, 3] = 255
    return Image.fromarray(a)


def reflection(d: ImageDraw.ImageDraw, cx: float, y0: int, y1: int, width: float, f: int, seed: int = 0,
               cols: tuple[str, ...] = ("sunglow", "signal", "gold_h", "coral")) -> None:
    """Broken horizontal streaks under a low sun, narrowing toward the horizon and shimmering on twos."""
    rnd = random.Random(seed * 1000 + f // 2)
    for y in range(y0, y1, 2):
        t = (y - y0) / max(1, y1 - y0)
        half = width * (0.35 + 0.65 * t)
        for _ in range(2 + int(4 * t)):
            x = cx + rnd.uniform(-half, half)
            L = rnd.randint(2, 4 + int(8 * t))
            col = C[cols[min(len(cols) - 1, int(abs(x - cx) / max(1, half) * len(cols)))]]
            d.line([(int(x), y), (int(x) + L, y)], fill=col)


def shafts(img: Image.Image, x0: float, angle: float, widths: list[tuple[float, float]], col: str = "sunglow",
           density: float = 0.3, y0: int = 0, y1: int | None = None) -> Image.Image:
    """Diagonal light shafts as sparse dithered pixels of a light colour. widths = [(offset, width)]."""
    a = np.array(img)
    h, w = a.shape[:2]
    y1 = y1 or h
    yy, xx = np.mgrid[0:h, 0:w]
    u = (xx - x0) * math.cos(angle) + yy * math.sin(angle)
    m = np.zeros((h, w), bool)
    for off, wd in widths:
        m |= (u > off) & (u < off + wd)
    fade = np.clip((yy - y0) / max(1, y1 - y0), 0, 1)
    m &= (BAYER[yy % 4, xx % 4] < density * (1 - fade)) & (yy >= y0) & (yy < y1)
    a[m, :3] = C[col]
    return Image.fromarray(a)


def cumulus(d: ImageDraw.ImageDraw, cx: float, cy: float, w: int, rnd: random.Random,
            ramp: tuple[str, str, str] = ("offwhite", "day_m", "bluegrey")) -> None:
    """Stacked-puff cumulus: lit top, mid body, shaded flat underside (sample-style stepped shading)."""
    lit, mid, shade = (C[c] for c in ramp)
    puffs = []
    for k in range(max(3, w // 7)):
        px = cx + rnd.uniform(-w / 2, w / 2)
        pr = rnd.uniform(w * 0.12, w * 0.24)
        py = cy - pr * rnd.uniform(0.3, 1.1) * (1 - abs(px - cx) / w)
        puffs.append((px, py, pr))
    for px, py, pr in puffs:
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=shade)
    for px, py, pr in puffs:
        d.ellipse([px - pr + 1, py - pr, px + pr - 1, py + pr - 3], fill=mid)
    for px, py, pr in puffs:
        d.ellipse([px - pr * 0.8, py - pr, px + pr * 0.5, py + pr * 0.1], fill=lit)
    d.rectangle([cx - w / 2 - 2, cy, cx + w / 2 + 2, cy + 3], fill=shade)


def streak_clouds(d: ImageDraw.ImageDraw, rows: list[tuple[int, int, int]], cols: tuple[str, str], rnd: random.Random) -> None:
    """Long thin sunset clouds: rows = [(x, y, length)], lit edge on the sun side."""
    lit, body = C[cols[0]], C[cols[1]]
    for x, y, L in rows:
        d.line([(x, y), (x + L, y)], fill=body)
        d.line([(x + 3, y + 1), (x + L - 4, y + 1)], fill=body)
        d.line([(x + 2, y - 1), (x + L // 2, y - 1)], fill=lit)
        for _ in range(L // 10):
            xx = rnd.randint(x, x + L)
            d.point((xx, y + 2), fill=body)


def silhouette_ridge(d: ImageDraw.ImageDraw, w: int, base: int, amp: float, freq: float, col: str, phase: float = 0,
                     rough: int = 2, rnd: random.Random | None = None) -> None:
    rnd = rnd or random.Random(1)
    pts = [(x, base - amp * (0.5 + 0.5 * math.sin(x * freq + phase)) - rnd.randint(0, rough)) for x in range(0, w + 2, 2)]
    d.polygon([(0, 10_000)] + pts + [(w + 2, 10_000)], fill=C[col])
