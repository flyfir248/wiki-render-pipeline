"""Outer Space Treaty (27 Jan 1967) environment library, Level-2. A 1960s signing room with wood panels, chandeliers and
three flags; the treaty folder and fountain pens; the Moon with no flags; a 1960s satellite with no weapons; a 1960s
astronaut floating as an envoy; a globe dotted with member countries; the empty lunar surface with Earthrise.
Palette: walnut and brass, treaty cream, space navy, Moon grey, Earth blue, warm signing-room gold."""
import numpy as np
from illus import *
from env_nh import stars, planet, earth, SPACE, LT

WOOD, WOOD_D, BRASS, CREAM = '#6A4428', '#3A2414', '#C8A048', '#F2E8D0'
MOON, MOON_D = '#C8C4BC', '#8A867E'


def hall(L, W, H, rng):
    L.rect(0, 0, W, H, WOOD, grad=0.3, light=LT, rough=0); L.tag('wood-panelled signing room')
    for x in np.arange(40, W, 220): L.rect(x, 300, x + 180, H * 0.62, WOOD_D, alpha=0.5, rough=0); L.rect(x + 14, 314, x + 166, H * 0.62 - 14, '#7A5434', alpha=0.6, rough=0)
    L.tag('carved panels')
    for x in (W * 0.25, W * 0.75):
        L.stroke([(x, 0), (x, 160)], BRASS, 4); [L.poly(ell_pts(x + dx, 200, 26, 14, 0, 12), '#FFE8B0', alpha=0.9) for dx in (-80, -40, 0, 40, 80)]; L.poly(ell_pts(x, 200, 140, 50, 0, 20), '#FFF4D8', alpha=0.25)
    L.tag('crystal chandeliers')
    for k, x in enumerate((W * 0.3, W * 0.5, W * 0.7)): flag(L, x, 520, 140, k)
    L.tag('flags of the USA, the UK and the USSR')
    L.rect(0, H * 0.62, W, H, '#5A2A2A', rough=0); [L.stroke([(0, y), (W, y)], '#4A2020', 3, alpha=0.6) for y in np.arange(H * 0.64, H, 60)]; L.tag('red carpet')
    L.rect(W * 0.08, 560, W * 0.16, 1100, '#E8E0C8', alpha=0.6, rough=0); L.rect(W * 0.84, 560, W * 0.92, 1100, '#E8E0C8', alpha=0.6, rough=0); L.tag('tall curtained windows')


def flag(L, x, y, s, k):
    L.stroke([(x, y - s * 0.2), (x, y + s * 3)], BRASS, 5)
    if k == 0:
        for j in range(7): L.rect(x + 4, y + j * s * 0.1, x + s * 1.3, y + (j + 0.5) * s * 0.1, '#B8282C' if j % 2 == 0 else '#F4F2EC', rough=0)
        L.rect(x + 4, y, x + s * 0.55, y + s * 0.38, '#1E2A5A', rough=0)
    elif k == 1:
        L.rect(x + 4, y, x + s * 1.3, y + s * 0.7, '#1E2A6A', rough=0); L.stroke([(x + 4, y), (x + s * 1.3, y + s * 0.7)], '#F4F2EC', s * 0.08); L.stroke([(x + 4, y + s * 0.7), (x + s * 1.3, y)], '#F4F2EC', s * 0.08)
        L.rect(x + s * 0.55, y, x + s * 0.75, y + s * 0.7, '#F4F2EC', rough=0); L.rect(x + 4, y + s * 0.27, x + s * 1.3, y + s * 0.43, '#F4F2EC', rough=0); L.rect(x + s * 0.6, y, x + s * 0.7, y + s * 0.7, '#B8282C', rough=0); L.rect(x + 4, y + s * 0.31, x + s * 1.3, y + s * 0.39, '#B8282C', rough=0)
    else:
        L.rect(x + 4, y, x + s * 1.3, y + s * 0.7, '#C8282C', rough=0); L.poly(ell_pts(x + s * 0.24, y + s * 0.1, s * 0.035, s * 0.035, 0, 5), '#F4D03A', smooth=False)
        L.stroke([(x + s * 0.16 + s * 0.09 * np.cos(t), y + s * 0.27 - s * 0.09 * np.sin(t)) for t in np.linspace(-0.6, 2.6, 10)], '#F4D03A', max(2, s * 0.025)); L.stroke([(x + s * 0.14, y + s * 0.36), (x + s * 0.3, y + s * 0.2)], '#F4D03A', max(2, s * 0.03)); L.stroke([(x + s * 0.24, y + s * 0.17), (x + s * 0.32, y + s * 0.25)], '#F4D03A', max(2, s * 0.04))
    L.poly(ell_pts(x, y - s * 0.22, s * 0.05, s * 0.05, 0, 8), BRASS)


def table(L, x0, x1, y, rng):
    L.rect(x0, y, x1, y + 60, WOOD_D, grad=0.3, light=LT, rough=0); L.rect(x0 + 20, y + 60, x1 - 20, y + 260, '#2A4A3A', rough=0); L.tag('the signing table, green baize')
    for x in np.linspace(x0 + 120, x1 - 120, 3): L.rect(x - 70, y - 20, x + 70, y + 6, CREAM, rough=0); L.stroke([(x - 50, y - 10), (x + 40, y - 10)], '#5A4A3A', 2)
    L.tag('treaty folders'); [L.stroke([(x, y - 4), (x + 30, y - 30)], '#1A1A1E', 5) for x in np.linspace(x0 + 200, x1 - 200, 3)]; L.tag('fountain pens'); L.rect(x0 + 40, y - 40, x0 + 90, y, '#E8E8F0', alpha=0.7, rough=0); L.tag('water glasses')


def document(L, x, y, w, h, rng, ink=1.0):
    L.rect(x, y, x + w, y + h, CREAM, grad=0.2, light=LT, rough=0); L.rect(x + 10, y + 10, x + w - 10, y + h - 10, '#E8DCC0', alpha=0.4, rough=0)
    for k in range(10): L.stroke([(x + w * 0.1, y + h * (0.12 + k * 0.06)), (x + w * (0.9 - 0.2 * (k % 3 == 2)), y + h * (0.12 + k * 0.06))], '#6A5A4A', 3, alpha=0.6)
    L.tag('the treaty text')
    if ink: L.stroke([(x + w * 0.15 + j * w * 0.6 * ink / 8, y + h * 0.82 + (12 if j % 2 else -10)) for j in range(9)], '#1A2A5A', 5); L.tag('a fresh signature')


def moon(L, x, y, r, rng, phase=0.0):
    planet(L, x, y, r, MOON, rng)
    for _ in range(18): cx, cy, cr = x + rng.uniform(-0.7, 0.7) * r, y + rng.uniform(-0.7, 0.7) * r, r * rng.uniform(0.04, 0.12); L.poly(ell_pts(cx, cy, cr, cr * 0.9, 0, 14), MOON_D, alpha=0.6); L.poly(ell_pts(cx - cr * 0.2, cy - cr * 0.2, cr * 0.7, cr * 0.6, 0, 12), '#D8D4CC', alpha=0.5)
    L.tag('craters'); [L.poly(ell_pts(x + dx * r, y + dy * r, r * 0.25, r * 0.16, 0.3, 14, 0.3, rng), '#7A766E', alpha=0.5) for dx, dy in ((-0.3, -0.2), (0.2, 0.1), (-0.1, 0.4))]; L.tag('the dark lunar seas')
    if phase: L.poly(ell_pts(x + r * (1 - phase), y, r * phase * 1.02, r * 1.02, 0, 30), SPACE, alpha=0.75)
    L.tag('the Moon')


def satellite(L, x, y, s, rng, glint=0.0):
    L.poly(ell_pts(x, y, s * 0.3, s * 0.3, 0, 8), '#B8B4AC', grad=0.5, light=LT, smooth=False); L.tag('satellite body')
    for sgn in (-1, 1):
        x0, x1 = sorted((x + sgn * s * 0.35, x + sgn * s * 1.2)); L.rect(x0, y - s * 0.18, x1, y + s * 0.18, '#2A3A7A', rough=0)
        for k in range(5): xx = x0 + (x1 - x0) * k / 5; L.stroke([(xx, y - s * 0.18), (xx, y + s * 0.18)], '#8AA0D8', 2)
    L.tag('solar panels'); L.stroke([(x, y - s * 0.3), (x, y - s * 0.7)], '#D8D4CC', 3); L.poly(ell_pts(x, y - s * 0.72, s * 0.1, s * 0.05, 0, 10), '#E8E4DA'); L.tag('radio antenna')
    if glint: L.poly(ell_pts(x - s * 0.8, y - s * 0.1, s * 0.3 * glint, s * 0.05, 0, 10), '#FFFFFF', alpha=0.7)


def astronaut(L, x, y, s, rng, wave=0.0):
    L.poly(ell_pts(x, y + s * 0.15, s * 0.36, s * 0.5, 0, 24), '#F4F2EC', grad=0.4, light=LT); L.tag('a 1960s spacesuit')
    L.rect(x - s * 0.44, y - s * 0.2, x - s * 0.3, y + s * 0.6, '#D8D4CC', rough=0); L.tag('life-support pack')
    for sx in (-1, 1): L.stroke([(x + sx * s * 0.14, y + s * 0.55), (x + sx * s * 0.2, y + s * 0.95)], '#ECE8E0', s * 0.16)
    L.tag('legs'); L.stroke([(x - s * 0.3, y), (x - s * 0.5, y + s * 0.35)], '#ECE8E0', s * 0.13); a = 0.8 + wave * 0.6
    L.stroke([(x + s * 0.3, y), (x + s * 0.3 + s * 0.35 * np.cos(a), y - s * 0.35 * np.sin(a))], '#ECE8E0', s * 0.13); L.poly(ell_pts(x + s * 0.3 + s * 0.38 * np.cos(a), y - s * 0.38 * np.sin(a), s * 0.08, s * 0.08, 0, 10), '#C8C4BC'); L.tag('a waving glove')
    L.poly(ell_pts(x, y - s * 0.38, s * 0.3, s * 0.3, 0, 26), '#F4F2EC', grad=0.4, light=LT); L.poly(ell_pts(x + s * 0.04, y - s * 0.38, s * 0.22, s * 0.18, 0, 22), '#C89A3A', grad=0.5, light=LT); L.poly(ell_pts(x - s * 0.05, y - s * 0.44, s * 0.08, s * 0.04, -0.4, 10), '#FFF4D8', alpha=0.8); L.tag('a gold visor')
    L.rect(x - s * 0.15, y + s * 0.05, x + s * 0.15, y + s * 0.22, '#3A4A6A', rough=0); L.tag('chest control box'); L.stroke([(x - s * 0.44, y + s * 0.4), (x - s * 0.9, y + s * 0.9)], '#D8D4CC', 4); L.tag('a tether line')


def globe(L, x, y, r, rng, lit=1.0):
    earth(L, x, y, r, rng)
    pts = [(x + r * 0.8 * np.cos(t) * rng.uniform(0.2, 1), y + r * 0.8 * np.sin(t) * rng.uniform(0.2, 1)) for t in rng.uniform(0, 6.28, 60)]
    for k, (px, py) in enumerate(pts[:int(60 * lit)]): L.poly(ell_pts(px, py, r * 0.035, r * 0.035, 0, 8), '#F4D03A', alpha=0.95)
    L.tag('member countries lit gold')
    [L.stroke([(x - r * 0.95, y + r * k * 0.3), (x + r * 0.95, y + r * k * 0.3)], '#BFD8FF', 1, alpha=0.3) for k in (-2, -1, 0, 1, 2)]; L.tag('lines of latitude')


def lunar_ground(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#9A968E', grad=0.3, light=LT, rough=0); L.tag('grey lunar dust')
    for _ in range(26): cx, cy = rng.uniform(0, W), rng.uniform(y + 30, H); cr = rng.uniform(20, 90); L.poly(ell_pts(cx, cy, cr, cr * 0.3, 0, 16), '#6A665E', alpha=0.7); L.poly(ell_pts(cx, cy - cr * 0.08, cr * 0.8, cr * 0.2, 0, 14), '#B8B4AC', alpha=0.5)
    L.tag('craters on the ground')
    for _ in range(30): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(6, 20), rng.uniform(4, 12), rng.uniform(0, 3), 8, 0.3, rng), '#7A766E')
    L.tag('scattered rocks')
