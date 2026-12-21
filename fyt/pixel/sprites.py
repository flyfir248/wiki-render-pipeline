"""Reusable Pixel Chronicle sprites and set pieces, drawn on whole pixels from the palette.

People, animals and vehicles are drawn onto a sprite layer that the shot outlines once (core.outlined);
buildings, trees and ground pieces are scenery and stay unoutlined. All functions take an ImageDraw on an RGBA
layer and integer-safe coordinates; (x, y) is the bottom centre for figures and the bottom left for buildings.
"""

from __future__ import annotations

import math
import random

from PIL import ImageDraw

from fyt.pixel.core import C


def _i(*v: float) -> list[int]:
    return [int(round(x)) for x in v]


# ------------------------------------------------------------------ people
def villager(d: ImageDraw.ImageDraw, x: float, y: float, shirt, pants, skin, hair, pose: int = 0, point: bool = False,
             face: int = 1, hat=None, female: bool = False, kid: bool = False, arms_up: bool = False,
             carry=None) -> None:
    """About 20 px person for near midground. pose = walk drawing 0-3."""
    x, y = _i(x, y)
    k = 3 if kid else 0
    sw = [0, 1, 0, -1][pose % 4]
    m = max(0, sw)
    if female:
        d.polygon([(x - 3, y - 11 + k), (x + 3, y - 11 + k), (x + 4, y - 5), (x - 4, y - 5)], fill=pants)
        d.line([(x - 2, y - 4), (x - 2 + sw, y - 1)], fill=skin)
        d.line([(x + 1, y - 4), (x + 1 - sw, y - 1)], fill=skin)
    else:
        d.rectangle([x - 3 + m, y - 8 + k // 2, x - 2 + m, y - 1], fill=pants)
        d.rectangle([x + 1 - m, y - 8 + k // 2, x + 2 - m, y - 1], fill=pants)
    d.line([(x - 3 + m, y), (x - 1 + m, y)], fill=C["charcoal"])
    d.line([(x + 1 - m, y), (x + 3 - m, y)], fill=C["charcoal"])
    top = y - 15 + k
    d.rectangle([x - 3, top, x + 3, y - 8 + k // 2], fill=shirt)
    d.line([(x - 3, top), (x + 3, top)], fill=tuple(min(255, c + 25) for c in shirt))
    if arms_up:
        for s in (-1, 1):
            d.line([(x + 3 * s, top + 1), (x + 5 * s, top - 5)], fill=shirt)
            d.point((x + 5 * s, top - 6), fill=skin)
    elif point:
        d.line([(x + 3 * face, top + 1), (x + 6 * face, top - 4)], fill=shirt)
        d.line([(x + 4 * face, top + 1), (x + 7 * face, top - 4)], fill=shirt)
        d.point([(x + 7 * face, top - 5), (x + 8 * face, top - 6)], fill=skin)
        d.line([(x - 4 * face, top + 1), (x - 4 * face, top + 6)], fill=shirt)
        d.point((x - 4 * face, top + 7), fill=skin)
    else:
        d.line([(x - 4, top + 1), (x - 4 - sw, top + 6)], fill=shirt)
        d.point((x - 4 - sw, top + 7), fill=skin)
        d.line([(x + 4, top + 1), (x + 4 + sw, top + 6)], fill=shirt)
        d.point((x + 4 + sw, top + 7), fill=skin)
    if carry is not None:  # a held prop at hip height on the facing side
        d.rectangle([x + 4 * face - (2 if face < 0 else 0), top + 4, x + 4 * face + (0 if face < 0 else 2), top + 7],
                    fill=carry)
    hy = top - 5
    d.rectangle([x - 2, hy, x + 2, hy + 4], fill=skin)
    d.line([(x - 2, hy), (x + 2, hy)], fill=hair)
    d.point((x - 2 * face, hy + 1), fill=hair)
    if female:
        d.rectangle([x - 3 * face, hy, x - 3 * face, hy + 4], fill=hair)
    up = point or arms_up
    d.point((x + face, hy + (1 if up else 2)), fill=C["outline"])
    if up:
        d.point((x + face, hy + 4), fill=C["brick_d"])
    if hat:
        d.line([(x - 3, hy - 1), (x + 3, hy - 1)], fill=hat)
        d.rectangle([x - 2, hy - 3, x + 2, hy - 2], fill=hat)


def tiny_person(d, x: float, y: float, shirt, pants, skin, pose: int = 0, hat=None) -> None:
    """9-10 px distant person for crowds and background life."""
    x, y = _i(x, y)
    lp = [0, 1, 0, -1][pose % 4]
    d.point([(x - 1, y), (x + 1 + lp, y), (x - 1, y - 1), (x + 1, y - 1)], fill=pants)
    d.rectangle([x - 1, y - 5, x + 1, y - 2], fill=shirt)
    d.rectangle([x - 1, y - 7, x + 1, y - 6], fill=skin)
    if hat:
        d.line([(x - 2, y - 8), (x + 2, y - 8)], fill=hat)


def hero_figure(d, x: float, y: float, coat, coat_d, skin, hat_col, tang: float = 0.0, torch: bool = True,
                sway: int = 0, stripe=None, campaign_hat: bool = True, hold=None) -> tuple[int, int]:
    """About 46 px hero for medium shots (trooper, engineer, officer). Returns the hand position."""
    x, y = _i(x, y)
    d.rectangle([x - 5, y - 18, x - 2, y], fill=coat_d)
    d.rectangle([x + 1, y - 18, x + 4, y], fill=coat_d)
    d.rectangle([x - 6, y - 2, x - 1, y], fill=C["outline"])
    d.rectangle([x, y - 2, x + 5, y], fill=C["outline"])
    if stripe:
        d.line([(x - 2, y - 18), (x - 2, y - 3)], fill=stripe)
    d.rectangle([x - 7, y - 36, x + 6, y - 18], fill=coat)
    d.line([(x + 6, y - 36), (x + 6, y - 18)], fill=coat_d)
    d.rectangle([x - 7, y - 21, x + 6, y - 19], fill=C["charcoal"])
    d.point((x + 3, y - 32), fill=C["golden"])
    d.line([(x - 4, y - 36), (x - 1, y - 30), (x + 2, y - 36)], fill=coat_d)
    ax, ay = x + 6, y - 33
    ex, ey = ax + int(9 * math.cos(tang)), ay + 5 + int(9 * math.sin(tang))
    d.line([(ax, ay), (ax + 1, ay + 6), (ex, ey)], fill=coat, width=2)
    if torch:
        d.rectangle([ex - 1, ey - 1, ex + 2, ey + 1], fill=C["charcoal"])
        d.point((ex + 2, ey), fill=C["white"])
    elif hold is not None:
        d.rectangle([ex - 1, ey - 3, ex + 4, ey + 3], fill=hold)
    else:
        d.point([(ex, ey), (ex + 1, ey)], fill=skin)
    d.line([(x - 8, y - 34), (x - 9, y - 22)], fill=coat, width=2)
    hx = x + sway
    d.rectangle([hx - 3, y - 44, hx + 3, y - 37], fill=skin)
    d.point((hx + 2, y - 41), fill=C["outline"])
    d.line([(hx + 1, y - 38), (hx + 2, y - 38)], fill=C["brick_d"])
    if campaign_hat:
        d.rectangle([hx - 7, y - 46, hx + 7, y - 45], fill=hat_col)
        d.polygon([(hx - 4, y - 46), (hx + 4, y - 46), (hx + 2, y - 52), (hx - 2, y - 52)], fill=hat_col)
        d.line([(hx - 1, y - 52), (hx, y - 49), (hx + 1, y - 52)], fill=C["wood_d"])
    else:  # flat cap / hard hat
        d.rectangle([hx - 4, y - 47, hx + 4, y - 44], fill=hat_col)
        d.line([(hx - 5, y - 44), (hx + 6, y - 44)], fill=hat_col)
    return ex, ey


# ------------------------------------------------------------------ animals
def dog(d, x: float, y: float, ph: int) -> None:
    x, y = _i(x, y)
    d.rectangle([x - 3, y - 3, x + 2, y - 2], fill=C["wood"])
    d.rectangle([x + 2, y - 5, x + 4, y - 3], fill=C["wood"])
    d.point((x + 4, y - 4), fill=C["outline"])
    d.point((x + 3, y - 6), fill=C["wood_d"])
    l = ph % 2
    d.point([(x - 3, y - 1 + l), (x - 2, y - 1), (x + 1, y - 1 + (1 - l)), (x + 2, y - 1)], fill=C["wood_d"])
    d.point([(x - 3, y), (x + 2, y)], fill=C["wood_d"])
    d.line([(x - 4, y - 3), (x - 5, y - 5 + l)], fill=C["wood"])


def emu(d, x: float, y: float, ph: int, face: int = 1, run: bool = False, size: int = 1, peck: bool = False) -> None:
    """Emu, about 16 px tall (size 1) or 28 px (size 2). Shaggy body, long neck, two-pose legs."""
    x, y = _i(x, y)
    s = size
    body_w, body_h, leg = 5 * s, 4 * s, 6 * s
    by = y - leg
    l = ph % 2 if run else 0
    # legs (two drawings when running)
    for i, off in enumerate((-1 * s, 1 * s)):
        lx = x + off
        kx = lx + (face * 2 * s if (i == l and run) else 0)
        d.line([(lx, by), (kx, by + leg // 2), (lx + (face * s if (i == l and run) else 0), y)], fill=C["emu_d"])
        d.point((lx + face * s + (face * s if (i == l and run) else 0), y), fill=C["emu_d"])
    # body: shaggy oval with drooping feather tips
    d.ellipse([x - body_w, by - body_h, x + body_w, by + 1], fill=C["emu"])
    for k in range(-body_w + 1, body_w, 2):
        d.point((x + k, by + 1 + (k % 3 == 0)), fill=C["emu_d"])
    d.line([(x - body_w + 1, by - body_h + 1), (x + body_w - 2, by - body_h + 1)], fill=C["emu_l"])
    # neck and head
    nx = x + face * (body_w - 1)
    if peck:
        hx_, hy_ = nx + face * 3 * s, by + 2 * s
        d.line([(nx, by - body_h + 1), (hx_, hy_)], fill=C["bluegrey"], width=s)
    else:
        lean = face * (2 * s if run else s)
        hx_, hy_ = nx + lean, by - body_h - 7 * s
        d.line([(nx, by - body_h + 1), (hx_, hy_)], fill=C["bluegrey"], width=s)
    d.rectangle([hx_ - s, hy_ - s, hx_ + s, hy_ + (s - 1)], fill=C["emu_d"])
    d.point((hx_ + face * s, hy_ - (1 if s > 1 else 0)), fill=C["signal"] if s > 1 else C["amber"])
    d.line([(hx_ + face * (s + 1), hy_), (hx_ + face * (s + 2), hy_)], fill=C["charcoal"])


def whale(d, x: float, y: float, length: int = 70, tilt: int = 0) -> None:
    """Beached sperm whale, side view, head to the left; (x, y) is the bottom left. Square head, wrinkled flank."""
    x, y = _i(x, y)
    L = length
    H = L // 5
    head = L * 2 // 5
    d.rectangle([x, y - H, x + head, y], fill=C["whale"])                      # blocky head
    d.polygon([(x + head, y - H), (x + L - 10, y - H // 2), (x + L - 10, y), (x + head, y)], fill=C["whale"])
    d.polygon([(x + L - 12, y - H // 2 + 1), (x + L, y - H // 2 - 5), (x + L - 3, y), (x + L - 12, y)], fill=C["whale_d"])
    d.line([(x + 1, y - H), (x + head, y - H)], fill=C["bluegrey"])           # top light
    d.line([(x, y - 2), (x + L - 10, y - 2)], fill=C["whale_d"])
    for k in range(head + 3, L - 12, 4):                                     # wrinkles
        d.line([(x + k, y - H // 2 + 2), (x + k + 1, y - 3)], fill=C["whale_d"])
    d.line([(x + 3, y - 4), (x + head - 6, y - 4)], fill=C["whale_d"])        # jaw line
    d.point((x + head // 3, y - H // 2), fill=C["outline"])                   # eye
    d.polygon([(x + head + 4, y - 3), (x + head + 12, y - 1), (x + head + 5, y)], fill=C["whale_d"])  # flipper


# ------------------------------------------------------------------ vehicles
def car60s(d, x: float, y: float, body, face: int = 1, crushed: bool = False) -> None:
    """Generic early-60s/70s sedan, side view, 22 px."""
    x, y = _i(x, y)
    d.rectangle([x, y - 5, x + 21, y - 2], fill=body)
    if crushed:
        d.polygon([(x + 5, y - 5), (x + 8, y - 7), (x + 13, y - 6), (x + 17, y - 5)], fill=body)
        d.line([(x + 8, y - 7), (x + 13, y - 6)], fill=C["outline"])
    else:
        d.polygon([(x + 5, y - 5), (x + 7, y - 9), (x + 15, y - 9), (x + 17, y - 5)], fill=body)
        d.rectangle([x + 7, y - 8, x + 10, y - 6], fill=C["sky"])
        d.rectangle([x + 12, y - 8, x + 15, y - 6], fill=C["sky"])
    d.line([(x, y - 4), (x + 21, y - 4)], fill=C["offwhite"])
    for wx in (x + 4, x + 16):
        d.rectangle([wx - 1, y - 2, wx + 2, y + 1], fill=C["outline"])
        d.point((wx, y - 1), fill=C["wgrey"])
    hxp = x + 21 if face > 0 else x
    d.point([(hxp, y - 4), (hxp, y - 3)], fill=C["signal"])


def army_truck(d, x: float, y: float, face: int = 1, star: bool = True) -> None:
    """6x6 cargo truck with canvas back, 53 px long; faces right when face=1."""
    x, y = _i(x, y)
    def X(v): return x + v if face > 0 else x + 52 - v
    def R(a, b, c, e, col): d.rectangle([min(X(a), X(c)), b, max(X(a), X(c)), e], fill=col)
    R(0, y - 22, 34, y - 6, C["olive"])
    for k in range(4):
        d.line([(X(2 + k * 9), y - 22), (X(2 + k * 9), y - 6)], fill=C["olive_d"])
    R(34, y - 16, 46, y - 6, C["olive"])
    R(37, y - 15, 43, y - 11, C["night_h"])
    R(46, y - 10, 52, y - 6, C["olive_d"])
    R(0, y - 6, 52, y - 4, C["charcoal"])
    for wx in (6, 16, 42):
        cx = X(wx)
        d.ellipse([cx - 3, y - 7, cx + 3, y - 1], fill=C["outline"])
        d.point((cx, y - 4), fill=C["wgrey"])
    if star:
        R(18, y - 20, 24, y - 16, C["offwhite"])
        d.point((X(21), y - 18), fill=C["olive"])
    d.point([(X(52), y - 9), (X(52), y - 8)], fill=C["signal"])


def flatbed_truck(d, x: float, y: float, body, face: int = 1) -> None:
    """1930s light truck with a flat tray (Lewis gun mount in the Emu War shots), 34 px long."""
    x, y = _i(x, y)
    def X(v): return x + v if face > 0 else x + 33 - v
    def R(a, b, c, e, col): d.rectangle([min(X(a), X(c)), b, max(X(a), X(c)), e], fill=col)
    R(0, y - 8, 20, y - 5, C["wood"])
    R(0, y - 9, 20, y - 9, C["wood_d"])
    R(20, y - 14, 27, y - 5, body)
    R(22, y - 13, 26, y - 10, C["sky"])
    R(27, y - 9, 33, y - 5, body)
    R(0, y - 5, 33, y - 4, C["charcoal"])
    for wx in (6, 27):
        cx = X(wx)
        d.ellipse([cx - 3, y - 6, cx + 3, y], fill=C["outline"])
        d.point((cx, y - 3), fill=C["wgrey"])


# ------------------------------------------------------------------ buildings and scenery
def house(d, x: float, y: float, w: int, h: int, wall, roof, lit: list[int], chimney: bool = True) -> None:
    """Front-gable frame house; (x, y) bottom left."""
    x, y = _i(x, y)
    d.rectangle([x, y - h, x + w, y], fill=wall)
    d.line([(x + w, y - h), (x + w, y)], fill=C["cream_d"] if wall == C["cream"] else C["outline"])
    for yy in range(y - h + 2, y, 3):
        d.line([(x + 1, yy), (x + w - 1, yy)], fill=tuple(max(0, c - 18) for c in wall))
    d.polygon([(x - 2, y - h), (x + w + 2, y - h), (x + w // 2, y - h - w // 2 - 2)], fill=roof)
    d.line([(x - 2, y - h), (x + w // 2, y - h - w // 2 - 2), (x + w + 2, y - h)], fill=C["outline"])
    if chimney:
        d.rectangle([x + w - 4, y - h - w // 2 - 1, x + w - 2, y - h - 3], fill=C["brick_d"])
    for i, xx in enumerate([x + 2, x + w - 5]):
        for yy in (y - h + 3, y - 7):
            on = lit[(i * 2 + (yy > y - h + 3)) % len(lit)]
            d.rectangle([xx, yy, xx + 2, yy + 2], fill=C["window"] if on else C["navy"])
            d.point((xx + 1, yy + 1), fill=C["golden"] if on else C["bluegrey"])
    dx = x + w // 2 - 1
    d.rectangle([dx, y - 5, dx + 2, y], fill=C["wood_d"])
    d.line([(x - 1, y - 6), (x + w + 1, y - 6)], fill=C["wood"])


def chimney_top(x: float, y: float, w: int, h: int) -> tuple[int, int]:
    """Where a house() chimney's smoke starts."""
    return int(x + w - 3), int(y - h - w // 2 - 2)


def bare_tree(d, x: float, y: float, h: int, col, rnd: random.Random, spread: float = 1.0) -> None:
    x, y = _i(x, y)
    d.line([(x, y), (x, y - h)], fill=col)
    d.line([(x + 1, y), (x + 1, y - h // 2)], fill=col)
    for i in range(int(h / 3)):
        yy = y - h // 3 - i * 2
        L = int(rnd.randint(2, 6) * spread * (1 - i / (h / 3 + 1)))
        s = 1 if i % 2 else -1
        d.line([(x, yy), (x + s * L, yy - L // 2 - 1)], fill=col)


def pine(d, x: float, y: float, h: int, col, light=None) -> None:
    x, y = _i(x, y)
    for k in range(3):
        top = y - h + k * h // 4
        half = 2 + k * h // 7
        d.polygon([(x, top), (x - half, top + h // 3), (x + half, top + h // 3)], fill=col)
        if light:
            d.line([(x, top + 1), (x + half - 1, top + h // 3 - 1)], fill=light)
    d.line([(x, y - h // 4), (x, y)], fill=C["wood_d"])


def gum_tree(d, x: float, y: float, h: int, rnd: random.Random) -> None:
    """Australian eucalypt: pale trunk, open clumped crown."""
    x, y = _i(x, y)
    d.line([(x, y), (x, y - h)], fill=C["offwhite"])
    d.line([(x + 1, y), (x + 1, y - h + 4)], fill=C["cream_d"])
    for k in range(4):
        cx = x + rnd.randint(-h // 3, h // 3)
        cy = y - h + rnd.randint(-3, h // 4)
        r = rnd.randint(3, 5)
        d.line([(x, y - h + h // 4), (cx, cy)], fill=C["cream_d"])
        d.ellipse([cx - r, cy - r + 1, cx + r, cy + r - 1], fill=C["moss"])
        d.point([(cx - 1, cy - 1), (cx + 1, cy - 2)], fill=C["leaf"])


def fence_posts(d, x0: int, x1: int, y: int, gap: int, col, wire=None) -> None:
    for x in range(x0, x1, gap):
        d.line([(x, y), (x, y - 6)], fill=col)
    if wire:
        for k in (2, 5):
            d.line([(x0, y - k), (x1, y - k)], fill=wire)


def crate(d, x: float, y: float, w: int, h: int, col, label: str | None = None) -> None:
    x, y = _i(x, y)
    d.rectangle([x, y - h, x + w, y], fill=col)
    d.rectangle([x, y - h, x + w, y], outline=C["wood_d"])
    d.line([(x, y - h), (x + w, y)], fill=C["wood_d"])
    if label:
        d.rectangle([x + 2, y - h + 2, x + w - 2, y - h + 4], fill=C["brick"])
