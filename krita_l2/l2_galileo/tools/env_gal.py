"""Galileo's moons (7 Jan) environment library, Level-2. Padua in January 1610: terracotta roofs, bell towers and
loggias under a frosty starfield with Jupiter blazing low in the east; Galileo's roof terrace (his brass-and-leather
telescope on a wooden stand, lantern, star charts); the eyepiece view (Jupiter with its moons in a line); his study
(candle, quill, ink, ground lenses, the notebook of nightly sketches, armillary sphere); a Venetian press printing the
Sidereus Nuncius; and today's view of the four Galilean moons. Palette: night indigo, candle amber, brass, terracotta,
parchment, Jupiter cream and tan bands, Io sulphur, Europa ice, Ganymede grey-brown, Callisto dark."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
NIGHT, NIGHT_L = '#141A3A', '#3A4A7A'
BRASS, BRASS_D = '#C8A048', '#7A5A28'
LEATHER = '#6A3A22'
TERRA, TERRA_D = '#B8603A', '#7A3A26'
CANDLE = '#FFD27A'
PARCH = '#EADBB4'
JUP = ['#F2E4C8', '#C89A6A', '#E8D2A8', '#B8805A', '#F0DEC0', '#C8946A']


def night_sky(L, W, y1, rng, n=420, jupiter=(0.72, 0.3), moons=True, glow=True):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#0A0E26', '#3A3A6A', (k / 79) ** 1.6), rough=0, grad=0.0, mottle=0.0)
    for _ in range(n):
        x, y = rng.uniform(0, W), rng.uniform(0, y1 * 0.95); r = rng.uniform(0.8, 2.6) if rng.random() < 0.9 else rng.uniform(3, 4.5)
        L.ellipse(x, y, r, r, rng.choice(['#FFFFFF', '#E8EEFF', '#FFF2D8']), alpha=rng.uniform(0.5, 1.0))
        if r > 3: L.glow(x, y, r * 6, '#E8EEFF', 0.25)
    L.tag('frosty starfield')
    for k in range(60): t = k / 59; L.ellipse(W * (0.1 + 0.8 * t), y1 * (0.2 + 0.25 * np.sin(t * 3)), W * 0.06, W * 0.02, '#8A8AC8', alpha=0.04)
    L.tag('Milky Way haze')
    if jupiter:
        jx, jy = W * jupiter[0], y1 * jupiter[1]
        if glow: L.glow(jx, jy, 90, '#FFF4D8', 0.55)
        L.ellipse(jx, jy, 7, 7, '#FFF8E8'); L.tag('Jupiter, bright in the east')
        if moons:
            for dx in (-34, -18, 22): L.ellipse(jx + dx, jy + dx * 0.04, 1.6, 1.6, '#FFFFFF')
    L.ellipse(W * 0.15, y1 * 0.15, 30, 30, '#F4F0E0', alpha=0.9); L.ellipse(W * 0.15 + 10, y1 * 0.15 - 6, 26, 26, '#141A3A'); L.glow(W * 0.15, y1 * 0.15, 90, '#F4F0E0', 0.2); L.tag('crescent moon')


def padua_roofs(L, W, y, rng, lit=0.4, h=520):
    """Padua's roofscape: terracotta pantiles, ochre and pink walls, a campanile, the domes of the Santo, loggias."""
    L.rect(-20, y - 60, W + 20, y + 400, '#2A2438', rough=0)
    x = -40
    while x < W:
        w = rng.uniform(110, 210); hh = rng.uniform(h * 0.35, h * 0.7); wall = mix(rng.choice(['#C88A6A', '#D8A878', '#B87A6A', '#C8A080']), NIGHT, 0.55)
        L.rect(x, y - hh, x + w, y + 400, wall, grad=0.2, rough=0)
        L.poly([(x - 10, y - hh), (x + w / 2, y - hh - w * 0.22), (x + w + 10, y - hh)], mix(TERRA, NIGHT, 0.45), grad=0.3, light=LT, smooth=False)
        for k in range(int(w / 14)): L.stroke([(x + k * 14, y - hh - 2), (x + w / 2 + (k * 14 - w / 2) * 0.1, y - hh - w * 0.2)], mix(TERRA_D, NIGHT, 0.5), 2, alpha=0.5, smooth=False)
        for j in range(int(hh / 90)):
            for i in range(int(w / 50)):
                wx, wy = x + 16 + i * 50, y - hh + 50 + j * 90
                if wy > y - 30: continue
                lit_w = rng.random() < lit
                L.rect(wx, wy, wx + 20, wy + 36, CANDLE if lit_w else '#1E2036', rough=0); L.poly(ell_pts(wx + 10, wy, 10, 8, 0, 10), CANDLE if lit_w else '#1E2036')
                if lit_w: L.glow(wx + 10, wy + 18, 30, CANDLE, 0.2)
                L.rect(wx - 6, wy - 2, wx - 2, wy + 38, '#3A3A4A', rough=0); L.rect(wx + 22, wy - 2, wx + 26, wy + 38, '#3A3A4A', rough=0)
        if rng.random() < 0.5: L.rect(x + w * 0.7, y - hh - 60, x + w * 0.7 + 18, y - hh - 10, '#4A3A3A', rough=0); L.poly(ell_pts(x + w * 0.7 + 9, y - hh - 62, 14, 6, 0, 8), '#3A2A2A')
        x += w - 4
    L.tag('terracotta roofs'); L.tag('shuttered windows, candlelit'); L.tag('chimney pots')
    cx = W * 0.82; L.rect(cx - 36, y - h * 1.3, cx + 36, y, mix('#C88A6A', NIGHT, 0.5), grad=0.3, light=LT, rough=0)
    for k in range(3): L.poly(ell_pts(cx - 16 + k * 16, y - h * 1.2, 6, 16, 0, 10), '#1E2036')
    L.poly([(cx - 44, y - h * 1.3), (cx, y - h * 1.55), (cx + 44, y - h * 1.3)], mix(TERRA, NIGHT, 0.4), smooth=False); L.tag('campanile')
    dx = W * 0.3
    for k, (ox, r) in enumerate(((-70, 50), (0, 70), (70, 50))):
        L.poly(ell_pts(dx + ox, y - h * 0.8, r, r * 0.9, 0, 20), mix('#8A9AA0', NIGHT, 0.5), grad=0.4, light=LT); L.rect(dx + ox - 4, y - h * 0.8 - r * 0.9 - 30, dx + ox + 4, y - h * 0.8 - r * 0.9, '#5A5A6A', rough=0)
    L.rect(dx - 130, y - h * 0.8, dx + 130, y, mix('#C8A080', NIGHT, 0.5), rough=0); L.tag('domes of the Santo')


def terrace(L, W, y, H, rng):
    """Galileo's roof terrace in Borgo dei Vignali: brick parapet with balusters, flagstones, potted lemon tree."""
    L.rect(-20, y, W + 20, H, '#5A4A48', grad=0.25, light=LT, rough=0)
    for k in range(14):
        yy = y + (H - y) * (k / 14) ** 1.2; L.stroke([(0, yy), (W, yy)], '#4A3A3A', 2, alpha=0.5, smooth=False)
    for k in range(18): L.stroke([(W * k / 18, y), (W * k / 18 + (k - 9) * 20, H)], '#4A3A3A', 2, alpha=0.4, smooth=False)
    L.tag('flagstone terrace')
    L.rect(-20, y - 160, W + 20, y - 130, mix(TERRA, NIGHT, 0.3), rough=0); L.rect(-20, y - 30, W + 20, y, mix(TERRA, NIGHT, 0.4), rough=0)
    for x in np.arange(10, W, 46): L.poly(ell_pts(x, y - 80, 12, 50, 0, 12), mix('#D8B898', NIGHT, 0.35), grad=0.4, light=LT)
    L.tag('balustrade parapet')
    px = W * 0.88; L.poly([(px - 50, y + 10), (px + 50, y + 10), (px + 36, y + 90), (px - 36, y + 90)], TERRA, grad=0.3, light=LT, smooth=False)
    L.stroke([(px, y + 10), (px - 6, y - 140)], '#4A3A28', 10)
    for _ in range(26): L.poly(ell_pts(px + rng.uniform(-80, 80), y - 160 + rng.uniform(-70, 60), 16, 8, rng.uniform(0, 3), 8), rng.choice(['#2E4A2A', '#3A5A2E']))
    for _ in range(5): L.ellipse(px + rng.uniform(-60, 60), y - 160 + rng.uniform(-40, 50), 10, 12, '#E8C840')
    L.tag('potted lemon tree')


def telescope(L, x, y, s, rng, ang=-0.5, stand=True):
    """Galileo's 1609 telescope: a long tapering tube of wood and paper covered in tooled red leather with brass
    rings, objective at the far end, eyepiece at the near end, on a wooden tripod."""
    c, sn = np.cos(ang), np.sin(ang)
    P = lambda u, v: (x + u * c - v * sn, y + u * sn + v * c)
    r0, r1 = s * 0.035, s * 0.05
    L.poly([P(0, -r0), P(s, -r1), P(s, r1), P(0, r0)], LEATHER, grad=0.5, light=LT, smooth=False)
    for t in np.linspace(0.05, 0.95, 14): L.stroke([P(t * s, -r0 - (r1 - r0) * t), P(t * s, r0 + (r1 - r0) * t)], '#C8A048', 1.2, alpha=0.6)
    L.stroke([P(0.02 * s, 0), P(0.98 * s, 0)], '#8A4A2A', r0 * 0.4, alpha=0.4)
    for t in (0.0, 0.5, 1.0):
        rr = r0 + (r1 - r0) * t; L.poly([P(t * s - s * 0.015, -rr * 1.2), P(t * s + s * 0.015, -rr * 1.2), P(t * s + s * 0.015, rr * 1.2), P(t * s - s * 0.015, rr * 1.2)], BRASS, grad=0.5, light=LT, smooth=False)
    ox, oy = P(s, 0); L.poly(ell_pts(ox, oy, r1 * 0.5, r1 * 1.1, ang, 14), '#8AA8C8', grad=0.5, light=LT)
    ex, ey = P(-s * 0.04, 0); L.poly(ell_pts(ex, ey, r0 * 0.6, r0 * 0.9, ang, 12), BRASS_D)
    if stand:
        mx, my = P(s * 0.45, 0)
        for dx in (-0.25, 0.0, 0.25): L.stroke([(mx, my + r1), (mx + dx * s, my + s * 0.6)], '#5A3A22', s * 0.018)
        L.poly(ell_pts(mx, my + r1, s * 0.03, s * 0.02, 0, 10), BRASS)
    L.tag('Galileo\'s telescope, leather and brass')


def lantern(L, x, y, s):
    L.rect(x - s * 0.3, y - s * 0.8, x + s * 0.3, y, '#2A2A2E', rough=0); L.rect(x - s * 0.24, y - s * 0.74, x + s * 0.24, y - s * 0.06, CANDLE, alpha=0.9, rough=0)
    L.poly([(x - s * 0.36, y - s * 0.8), (x, y - s * 1.1), (x + s * 0.36, y - s * 0.8)], '#2A2A2E', smooth=False); L.stroke([(x, y - s * 1.1), (x, y - s * 1.25)], '#2A2A2E', 3)
    L.glow(x, y - s * 0.4, s * 2.0, CANDLE, 0.45); L.tag('oil lantern')


def star_chart(L, x, y, w, h, rng, rot=0.1):
    c, sn = np.cos(rot), np.sin(rot); P = lambda u, v: (x + u * c - v * sn, y + u * sn + v * c)
    L.poly([P(-w / 2, -h / 2), P(w / 2, -h / 2), P(w / 2, h / 2), P(-w / 2, h / 2)], PARCH, grad=0.3, light=LT, smooth=False)
    for _ in range(30): L.ellipse(*P(rng.uniform(-w * 0.4, w * 0.4), rng.uniform(-h * 0.4, h * 0.4)), 2, 2, '#3A2A1A')
    for _ in range(6): a, b = P(rng.uniform(-w * 0.4, w * 0.4), rng.uniform(-h * 0.4, h * 0.4)), P(rng.uniform(-w * 0.4, w * 0.4), rng.uniform(-h * 0.4, h * 0.4)); L.stroke([a, b], '#5A3A26', 1.2, alpha=0.6)
    L.tag('star chart')


def eyepiece_view(L, cx, cy, R, rng, night=0, n_moons=3):
    """What Galileo saw: Jupiter as a small bright disc, moons as points in a line along the ecliptic."""
    L.poly(ell_pts(cx, cy, R, R, 0, 60), '#05071A')
    for _ in range(40): a = rng.uniform(0, 6.28); rr = R * np.sqrt(rng.uniform(0, 0.95)); L.ellipse(cx + np.cos(a) * rr, cy + np.sin(a) * rr, 1.5, 1.5, '#C8D0FF', alpha=0.6)
    L.glow(cx, cy, R * 0.25, '#FFF4D8', 0.5); L.poly(ell_pts(cx, cy, R * 0.07, R * 0.07, 0, 24), '#FFF4E0')
    for k in range(3): L.stroke([(cx - R * 0.06, cy - R * 0.02 + k * R * 0.02), (cx + R * 0.06, cy - R * 0.02 + k * R * 0.02)], '#E8C8A0', 1.2, alpha=0.4)
    positions = [[-0.38, -0.2, 0.3], [-0.3, 0.18, 0.42], [0.22, 0.33, -0.5], [-0.45, -0.15, 0.25, 0.6]][night % 4]
    for dx in positions[:n_moons if n_moons < 4 else 4]: L.ellipse(cx + dx * R, cy + dx * R * 0.03, R * 0.012, R * 0.012, '#FFFFFF'); L.glow(cx + dx * R, cy, R * 0.04, '#FFFFFF', 0.4)


def notebook(L, x, y, w, h, rng, nights=4):
    """Galileo's observation notes: rows of a circle (Jupiter) and asterisks (the moons) with dates."""
    L.poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2 + 6), (x + w / 2 - 4, y + h / 2), (x - w / 2 + 4, y + h / 2 - 4)], PARCH, grad=0.3, light=LT, smooth=False)
    L.stroke([(x, y - h / 2 + 4), (x, y + h / 2 - 2)], '#B89C6A', 3)
    lay = [[-0.38, -0.2, 0.3], [-0.3, 0.18, 0.42], [0.22, 0.33, -0.5], [-0.45, -0.15, 0.25, 0.6], [0.4, -0.3, 0.15, -0.55], [0.3, 0.5, -0.2, -0.4]]
    for k in range(min(nights, 6)):
        side = -1 if k < 3 else 1; rx = x + side * w * 0.25; ry = y - h * 0.36 + (k % 3) * h * 0.3
        L.stroke([(rx - w * 0.2, ry - h * 0.1), (rx - w * 0.1, ry - h * 0.1)], '#3A2A1A', 2, alpha=0.8)
        L.stroke([(rx - w * 0.08, ry - h * 0.1), (rx + w * 0.02, ry - h * 0.11)], '#3A2A1A', 2, alpha=0.6)
        L.stroke([(rx + np.cos(a) * w * 0.02, ry + np.sin(a) * w * 0.02) for a in np.linspace(0, 6.3, 16)], '#2A1E14', 2)
        for dx in lay[k]:
            sx = rx + dx * w * 0.4
            L.stroke([(sx - 5, ry), (sx + 5, ry)], '#2A1E14', 1.6); L.stroke([(sx, ry - 5), (sx, ry + 5)], '#2A1E14', 1.6)
        for j in range(3): L.stroke([(rx - w * 0.2, ry + h * 0.07 + j * 8), (rx + w * 0.18, ry + h * 0.07 + j * 8)], '#6A5A4A', 1.2, alpha=0.5)


def study(L, W, H, rng):
    L.rect(0, 0, W, H, '#3A2A22', grad=0.3, light=LT, rough=0)
    for k in range(int(W / 90) + 1): L.stroke([(k * 90, 0), (k * 90, H * 0.6)], '#2E2018', 3, alpha=0.4, smooth=False)
    L.tag('dark panelled study')
    wx = W * 0.15; L.rect(wx, H * 0.1, wx + W * 0.22, H * 0.5, '#2A2E48', rough=0); L.poly(ell_pts(wx + W * 0.11, H * 0.1, W * 0.11, W * 0.08, 0, 16), '#2A2E48')
    for _ in range(30): L.ellipse(wx + rng.uniform(10, W * 0.21), H * 0.1 + rng.uniform(-W * 0.06, H * 0.38), 1.5, 1.5, '#FFFFFF', alpha=0.8)
    L.stroke([(wx + W * 0.11, H * 0.02), (wx + W * 0.11, H * 0.5)], '#3A2A22', 8); L.stroke([(wx, H * 0.3), (wx + W * 0.22, H * 0.3)], '#3A2A22', 8); L.tag('arched window, night outside')
    bx = W * 0.55
    for r in range(5):
        y = H * (0.08 + r * 0.1); L.rect(bx, y + H * 0.08, bx + W * 0.4, y + H * 0.09, '#5A3A26', rough=0); x = bx + 6
        while x < bx + W * 0.39:
            ww = rng.uniform(18, 36); hh = H * rng.uniform(0.05, 0.075); L.rect(x, y + H * 0.08 - hh, x + ww, y + H * 0.08, rng.choice(['#6A2A22', '#3A4A2A', '#5A4A2A', '#2A2A3A', '#7A5A3A']), grad=0.2, rough=0)
            L.stroke([(x + 3, y + H * 0.08 - hh * 0.6), (x + ww - 3, y + H * 0.08 - hh * 0.6)], BRASS, 1.5); x += ww + 2
    L.tag('vellum-bound books'); L.tag('gilt spines')
    L.rect(W * 0.42, H * 0.2, W * 0.52, H * 0.42, PARCH, rough=0); L.stroke([(W * 0.47 + np.cos(a) * 30, H * 0.31 + np.sin(a) * 30) for a in np.linspace(0, 6.3, 30)], '#5A3A26', 2); L.tag('pinned diagram of the Moon')
    L.rect(0, H * 0.6, W, H, '#4A3226', grad=0.2, rough=0); L.tag('wooden floor')


def candle(L, x, y, s):
    L.rect(x - s * 0.12, y - s, x + s * 0.12, y, '#F4ECD8', grad=0.4, light=LT, rough=0); L.poly(ell_pts(x, y, s * 0.3, s * 0.08, 0, 12), BRASS)
    L.poly(ell_pts(x, y - s * 1.12, s * 0.06, s * 0.14, 0, 10), '#FFE8A0'); L.glow(x, y - s * 1.1, s * 2.4, CANDLE, 0.5)
    L.stroke([(x + s * 0.1, y - s * 0.9), (x + s * 0.12, y - s * 0.5)], '#E8DCC0', 3); L.tag('candle')


def work_table(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#5A3A26', grad=0.25, light=LT, rough=0)
    for k in range(10): L.stroke([(0, y + 16 + k * (H - y) / 10), (W, y + 24 + k * (H - y) / 10)], '#4A2E1E', 2, alpha=0.4)
    L.tag('oak table')
    for k in range(4): L.poly(ell_pts(W * 0.08 + k * 46, y + 50, 18, 7, 0, 14), '#AAC8D8', grad=0.5, light=LT, alpha=0.9)
    L.tag('ground lenses')
    L.rect(W * 0.7, y + 20, W * 0.78, y + 60, '#1E1E28', rough=0); L.poly(ell_pts(W * 0.74, y + 20, 22, 7, 0, 12), '#2A2A3A'); L.stroke([(W * 0.76, y + 20), (W * 0.86, y - 110)], '#F4ECD8', 4); L.tag('inkwell and quill')
    L.stroke([(W * 0.5, y + 70), (W * 0.62, y + 40)], BRASS, 5); L.stroke([(W * 0.5, y + 70), (W * 0.6, y + 80)], BRASS, 5); L.tag('brass dividers')
    L.rect(W * 0.86, y + 30, W * 0.96, y + 90, '#7A2E22', grad=0.3, light=LT, rough=0); L.tag('red-bound book')
    for _ in range(6): L.ellipse(rng.uniform(0, W), rng.uniform(y + 80, H), rng.uniform(4, 10), rng.uniform(2, 4), '#E8DCC0', alpha=0.7)
    L.tag('candle wax drips'); L.rect(W * 0.3, y + 100, W * 0.46, y + 130, '#8A7A5A', rough=0); L.tag('lens grinding stone')


def armillary(L, x, y, r, rng, tilt=0.0, jovian=0.0):
    """A brass armillary sphere: rings for the heavens around a tiny Earth; jovian>0 adds Jupiter with moons
    circling it instead of the Earth (the idea that broke the model)."""
    L.stroke([(x, y + r), (x, y + r * 1.5)], BRASS_D, r * 0.08); L.poly(ell_pts(x, y + r * 1.55, r * 0.5, r * 0.12, 0, 16), '#5A3A22', grad=0.4, light=LT)
    for k, (rx, ry, a) in enumerate(((r, r * 0.3, 0.4 + tilt), (r, r * 0.3, -0.4 + tilt), (r * 0.3, r, tilt), (r, r * 0.22, tilt))):
        L.stroke([(x + np.cos(t) * rx * np.cos(a) - np.sin(t) * ry * np.sin(a), y + np.cos(t) * rx * np.sin(a) + np.sin(t) * ry * np.cos(a)) for t in np.linspace(0, 6.3, 50)], BRASS if k != 3 else '#E8C870', r * 0.03)
    L.stroke([(x + np.cos(t) * r, y + np.sin(t) * r) for t in np.linspace(0, 6.3, 60)], BRASS, r * 0.04)
    L.poly(ell_pts(x, y, r * 0.09, r * 0.09, 0, 16), '#4A8AB0', grad=0.4, light=LT)
    if jovian > 0:
        jx, jy = x + r * 0.55, y - r * 0.35; L.poly(ell_pts(jx, jy, r * 0.12, r * 0.12, 0, 20), JUP[1], grad=0.4, light=LT)
        for k in range(4):
            a = jovian * 6 + k * 1.6; rr = r * (0.18 + k * 0.05); L.stroke([(jx + np.cos(t) * rr, jy + np.sin(t) * rr * 0.35) for t in np.linspace(0, 6.3, 30)], '#E8C870', 1.5, alpha=0.6)
            L.ellipse(jx + np.cos(a) * rr, jy + np.sin(a) * rr * 0.35, r * 0.02, r * 0.02, '#FFFFFF')
    L.tag('brass armillary sphere')


def jupiter(L, x, y, r, rng, spot=True):
    L.glow(x, y, r * 1.3, '#FFF0D0', 0.3); L.poly(ell_pts(x, y, r, r * 0.94, 0, 60), JUP[0], grad=0.5, light=LT)
    ry = r * 0.94; edges = np.linspace(-0.92, 0.92, 12)
    for k in range(11):
        ya, yb = edges[k], edges[k + 1]
        ts = np.linspace(ya, yb, 8); left = [(x - r * np.sqrt(max(0, 1 - t * t)), y + t * ry) for t in ts]; right = [(x + r * np.sqrt(max(0, 1 - t * t)), y + t * ry) for t in ts[::-1]]
        L.poly(left + right, JUP[k % 6], alpha=0.7, smooth=False)
        hw = r * np.sqrt(max(0, 1 - ((ya + yb) / 2) ** 2)); yy = y + (ya + yb) / 2 * ry
        for _ in range(4): sx = x + rng.uniform(-hw * 0.8, hw * 0.6); L.stroke([(sx, yy), (sx + r * 0.1, yy - r * 0.01), (sx + r * 0.2, yy + r * 0.01)], light(JUP[k % 6], 0.3), max(1.5, r * 0.012), alpha=0.5)
    if spot: L.poly(ell_pts(x + r * 0.3, y + r * 0.32, r * 0.18, r * 0.09, 0, 18), '#C8604A', grad=0.4, light=LT); L.tag('Great Red Spot')
    L.poly(ell_pts(x - r * 0.2, y - r * 0.2, r * 0.8, r * 0.8, 0, 30), '#FFFFFF', alpha=0.08)
    outline(L, ell_pts(x, y, r, r * 0.94, 0, 60), max(2, r * 0.012), INK, 0.6); L.tag('Jupiter, banded')


def moon_body(L, x, y, r, kind, rng):
    col = {'io': '#E8C850', 'europa': '#E8E0D0', 'ganymede': '#9A8A7A', 'callisto': '#5A4E44'}[kind]
    L.poly(ell_pts(x, y, r, r, 0, 30), col, grad=0.55, light=LT)
    if kind == 'io':
        for _ in range(10): L.ellipse(x + rng.uniform(-r * 0.7, r * 0.7), y + rng.uniform(-r * 0.7, r * 0.7), r * rng.uniform(0.06, 0.15), r * rng.uniform(0.05, 0.12), rng.choice(['#C8602A', '#2A2A2A', '#F4F0A0']), alpha=0.8)
    elif kind == 'europa':
        for _ in range(9): a = rng.uniform(0, 3.1); L.stroke([(x + np.cos(a) * r * 0.8, y + np.sin(a) * r * 0.6), (x - np.cos(a) * r * 0.7, y - np.sin(a) * r * 0.5)], '#B8805A', max(1, r * 0.03), alpha=0.7)
    else:
        for _ in range(16): L.ellipse(x + rng.uniform(-r * 0.75, r * 0.75), y + rng.uniform(-r * 0.75, r * 0.75), r * rng.uniform(0.04, 0.1), r * rng.uniform(0.04, 0.1), '#E8E0D0' if kind == 'callisto' else shade(col, 0.3), alpha=0.7)
    L.poly([(x - r * 0.4, y - r * 0.8), (x + r * 0.2, y - r * 0.85), (x - r * 0.3, y - r * 0.4)], '#FFFFFF', alpha=0.2)
    outline(L, ell_pts(x, y, r, r, 0, 30), max(1.5, r * 0.03), INK, 0.6)


def space(L, W, H, rng):
    L.rect(0, 0, W, H, '#05061A', grad=0.3, rough=0)
    for _ in range(500): L.ellipse(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(0.6, 2.2), rng.uniform(0.6, 2.2), rng.choice(['#FFFFFF', '#C8D0FF', '#FFE8C8']), alpha=rng.uniform(0.4, 1.0))
    for _ in range(6): L.glow(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(150, 300), rng.choice(['#3A2A6A', '#1A3A5A', '#4A2A4A']), 0.35)
    for _ in range(5):
        gx, gy = rng.uniform(0, W), rng.uniform(0, H); L.poly(ell_pts(gx, gy, rng.uniform(12, 26), rng.uniform(4, 8), rng.uniform(0, 3), 12), '#C8B8E8', alpha=0.5); L.ellipse(gx, gy, 3, 3, '#FFFFFF')
    for _ in range(3):
        cx, cy = rng.uniform(0, W), rng.uniform(0, H)
        for _ in range(25): L.ellipse(cx + rng.normal(0, 20), cy + rng.normal(0, 20), 1.2, 1.2, '#FFFFFF', alpha=0.8)
    for _ in range(4): x0 = rng.uniform(0, W); L.stroke([(x0, 0), (x0 + rng.uniform(-200, 200), H * 0.5), (x0 + rng.uniform(-300, 300), H)], '#0A0A10', rng.uniform(30, 70), alpha=0.35)
    L.tag('deep space stars'); L.tag('nebula glow'); L.tag('distant galaxies'); L.tag('star clusters'); L.tag('dark dust lanes')


def press(L, x, base, s, rng):
    """A wooden hand press of a Venetian shop: two upright cheeks, the screw and bar, the platen, a forme of type."""
    for dx in (-0.5, 0.5): L.rect(x + dx * s - s * 0.06, base - s * 1.6, x + dx * s + s * 0.06, base, '#6A4428', grad=0.35, light=LT, rough=0)
    L.rect(x - s * 0.6, base - s * 1.7, x + s * 0.6, base - s * 1.56, '#5A3A22', rough=0); L.rect(x - s * 0.6, base - s * 1.1, x + s * 0.6, base - s * 1.0, '#5A3A22', rough=0)
    L.rect(x - s * 0.05, base - s * 1.56, x + s * 0.05, base - s * 1.1, '#3A3A40', rough=0); [L.stroke([(x - s * 0.05, base - s * 1.5 + k * s * 0.05), (x + s * 0.05, base - s * 1.48 + k * s * 0.05)], '#6A6A70', 2) for k in range(8)]
    L.stroke([(x, base - s * 1.3), (x + s * 0.7, base - s * 1.2)], '#3A3A40', s * 0.03); L.rect(x - s * 0.35, base - s * 1.0, x + s * 0.35, base - s * 0.9, '#7A5A3A', rough=0)
    L.rect(x - s * 0.7, base - s * 0.72, x + s * 0.7, base - s * 0.62, '#5A3A22', rough=0); L.rect(x - s * 0.3, base - s * 0.8, x + s * 0.3, base - s * 0.72, '#2A2A30', rough=0)
    L.tag('wooden hand press'); L.tag('press screw and bar'); L.tag('forme of type')
