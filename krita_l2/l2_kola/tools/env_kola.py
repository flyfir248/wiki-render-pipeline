"""Level-2 Kola Superdeep Borehole environments: overcast Arctic sky, snow tundra with drifts and sastrugi, dead birches,
abandoned concrete drilling hall with broken glass and rebar, lattice steel derrick, the welded borehole cap, rock
cross-section with textured strata, Soviet lab and control room, six-wheel truck. One cool key light upper right."""
import numpy as np
from illus import mix, shade, light, ell_pts, outline, INK

RUST, RUST_D, STEEL, SNOW, SNOW_SH, CONC = '#A0522D', '#6E3A22', '#7A8288', '#EEF2F4', '#B8C4D4', '#9A9A94'
LT = (0.6, -0.8)

def arctic_sky(L, W, y1, rng, top='#5E6E86', bottom='#D4D2D8', sun=None):
    L.rect(0, 0, W, y1 + 4, top, grad=0.45, light=(0, 1), rough=0)
    for k in range(30): L.rect(0, y1 * (0.25 + 0.75 * k / 30), W, y1 + 4, bottom, alpha=0.035, rough=0)   # cumulative gradient to the pale horizon
    if sun: L.glow(sun[0], sun[1], 260, '#FFE6C0', 0.55); L.ellipse(sun[0], sun[1], 40, 40, '#FFF0D8', alpha=0.9)
    for k in range(7):   # soft overcast banks: lit upper edge, darker belly, feathered ends
        y = y1 * (0.08 + k * 0.12) + rng.uniform(-30, 30); cx = rng.uniform(0, W); w = rng.uniform(500, 900) * (1 - k * 0.06); hh = rng.uniform(50, 100) * (1 - k * 0.08)
        base = mix(top, '#E8E6EA', 0.3 + k * 0.08)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-0.3, 0.3) * w, y + j * hh * 0.15, w * (0.5 - j * 0.08), hh * (0.6 - j * 0.1), 0, 24, 0.06, rng), base, grad=0.35, light=LT, alpha=0.35)
        L.stroke([(cx - w * 0.3, y - hh * 0.45), (cx + w * 0.1, y - hh * 0.55), (cx + w * 0.35, y - hh * 0.4)], light(base, 0.4), hh * 0.12, alpha=0.35)
        L.poly(ell_pts(cx, y + hh * 0.35, w * 0.4, hh * 0.15, 0, 20), shade(base, 0.2), alpha=0.3)
    L.tag('overcast Arctic sky'); L.tag('stratus banks')

def power_line(L, x0, x1, base, h, n, rng, col='#3A3A40'):
    xs = np.linspace(x0, x1, n)
    for x in xs: L.stroke([(x, base), (x, base - h)], col, max(2, h * 0.04)); L.stroke([(x - h * 0.18, base - h * 0.9), (x + h * 0.18, base - h * 0.9)], col, max(1.5, h * 0.03)); L.stroke([(x, base - h * 1.02), (x, base - h)], '#FFFFFF', max(1.5, h * 0.03))
    for a, b in zip(xs, xs[1:]):
        for d in (-1, 1): L.stroke([(a + d * h * 0.16, base - h * 0.9), ((a + b) / 2 + d * h * 0.16, base - h * 0.78), (b + d * h * 0.16, base - h * 0.9)], col, 1.2, alpha=0.8)
    L.tag('power line')

def far_town(L, x0, x1, base, rng):
    """Distant mining town: panel blocks with a few lit windows, two chimneys with steam."""
    x = x0
    while x < x1:
        w = rng.uniform(40, 90); h = rng.uniform(30, 80); L.rect(x, base - h, x + w, base, '#8A90A0', grad=0.3, light=LT, rough=0)
        for _ in range(int(w * h / 300)): wx, wy = rng.uniform(x + 3, x + w - 6), rng.uniform(base - h + 4, base - 6); L.rect(wx, wy, wx + 3, wy + 4, '#FFE2A0', alpha=0.8, rough=0)
        L.stroke([(x, base - h), (x + w, base - h)], '#FFFFFF', 3); x += w + rng.uniform(4, 20)
    for cx in (x0 + (x1 - x0) * 0.3, x0 + (x1 - x0) * 0.7):
        L.rect(cx - 6, base - 150, cx + 6, base, '#7A7A84', rough=0); [L.rect(cx - 6, base - 150 + k * 30, cx + 6, base - 140 + k * 30, '#C9302C', rough=0) for k in range(0, 4, 2)]
        for k in range(6): L.poly(ell_pts(cx + k * 22, base - 160 - k * 18, 16 + k * 5, 12 + k * 3, 0, 12, 0.1, rng), '#E8E8EC', alpha=0.7 - k * 0.08)
    L.tag('distant mining town'); L.tag('chimney steam')

def far_hills(L, W, y, rng, col='#76809A'):
    xs = np.linspace(-50, W + 50, 14); ys = y - np.abs(np.sin(xs / 210 + 1.3)) * 90 - rng.uniform(0, 40, len(xs))
    L.poly(list(zip(xs, ys)) + [(W + 50, y + 30), (-50, y + 30)], col, grad=0.3, light=LT)
    for x, yy in zip(xs, ys): L.stroke([(x, yy + 4), (x + 40, yy + 30), (x + 20, yy + 60)], '#F2F4F8', 6, 2, alpha=0.7)   # snow in the gullies
    L.rect(-10, y - 20, W + 10, y + 30, '#D8DCE4', alpha=0.2, rough=0)   # haze
    L.tag('distant snowy hills')

def tundra2(L, W, H, y, rng):
    """Snowfield: blue-violet drift shadows, lit crests, sastrugi ripples, dead grass and rocks poking through."""
    L.rect(0, y, W, H, SNOW, grad=0.25, light=(0, -1), rough=0)
    for k in range(16):
        yy = y + (H - y) * (k / 16) ** 1.4 + rng.uniform(0, 20); xx = rng.uniform(-100, W); w = rng.uniform(200, 600) * (0.5 + (yy - y) / (H - y))
        L.poly(ell_pts(xx, yy, w, w * 0.08, rng.uniform(-0.05, 0.05), 20, 0.1, rng), SNOW_SH, alpha=0.45)   # drift shadow
        L.stroke([(xx - w * 0.9, yy - w * 0.07), (xx, yy - w * 0.1), (xx + w * 0.9, yy - w * 0.06)], '#FFFFFF', 3 + w * 0.01, alpha=0.7)   # lit crest
    for _ in range(int(W * 0.12)):   # sastrugi ripples
        yy = y + (H - y) * rng.uniform(0, 1) ** 1.3; xx = rng.uniform(0, W); ln = 10 + (yy - y) / (H - y) * 70
        L.stroke([(xx, yy), (xx + ln * 0.5, yy - ln * 0.05), (xx + ln, yy)], shade(SNOW, 0.15), max(1, ln * 0.04), alpha=0.5)
    for _ in range(int(W * 0.06)):   # grass tufts and stones through the snow
        yy = y + (H - y) * rng.uniform(0, 1) ** 1.2; xx = rng.uniform(0, W); sz = 3 + (yy - y) / (H - y) * 22
        if rng.random() < 0.6:
            for j in range(5): a = rng.uniform(-0.9, 0.9); L.stroke([(xx, yy), (xx + np.sin(a) * sz, yy - np.cos(a) * sz)], rng.choice(['#8A7A5A', '#A08A60', '#6A5E48']), max(1, sz * 0.1), 0.5)
        else: L.poly(ell_pts(xx, yy, sz, sz * 0.5, 0, 10, 0.2, rng), '#5A5A60', grad=0.35, light=LT); L.stroke([(xx - sz * 0.8, yy - sz * 0.35), (xx + sz * 0.6, yy - sz * 0.45)], '#FFFFFF', sz * 0.2, alpha=0.8)
    L.tag('snow tundra'); L.tag('drift shadows'); L.tag('dead grass')

def birch(L, x, base, h, rng, dead=True):
    """Dwarf Arctic birch: white bark with black lenticels, twisted, bare branches."""
    pts = [(x, base), (x + rng.uniform(-8, 8), base - h * 0.4), (x + rng.uniform(-14, 14), base - h * 0.75), (x + rng.uniform(-10, 10), base - h)]
    L.stroke(pts, '#E8E4DC', h * 0.05, h * 0.015); L.stroke([(p[0] - h * 0.015, p[1]) for p in pts], shade('#E8E4DC', 0.35), h * 0.015, h * 0.005, alpha=0.7)
    for k in range(10): t = rng.uniform(0.05, 0.9); px = x + (pts[2][0] - x) * t; py = base - h * t; L.stroke([(px - h * 0.02, py), (px + h * 0.02, py)], '#2A2A2A', h * 0.008)
    for k in range(7):
        t = rng.uniform(0.35, 0.95); px = x + (pts[2][0] - x) * t; py = base - h * t; d = rng.choice([-1, 1])
        L.stroke([(px, py), (px + d * h * rng.uniform(0.12, 0.28), py - h * rng.uniform(0.05, 0.2)), (px + d * h * rng.uniform(0.2, 0.34), py - h * rng.uniform(0.15, 0.3))], '#5A4E48', h * 0.012, h * 0.003)
    L.stroke([(x - h * 0.15, base), (x + h * 0.15, base)], '#FFFFFF', h * 0.04, alpha=0.9)   # snow at the foot
    L.tag('dead birch')

def hall(L, x, base, w, h, rng, broken=True, label='drilling hall'):
    """Abandoned Soviet concrete hall: panel joints, rust stains below fixings, ribbon windows with shattered glass,
    exposed rebar at a broken corner, snow on every ledge, a sagging roof edge."""
    L.rect(x, base - h, x + w, base, CONC, grad=0.3, light=LT, rough=0)
    L.rect(x, base - h, x + w * 0.12, base, shade(CONC, 0.3), alpha=0.6, rough=0)   # side wall in shadow
    for k in range(1, int(w / 90)): L.stroke([(x + k * 90, base - h), (x + k * 90, base)], shade(CONC, 0.3), 2, alpha=0.6)
    for k in range(1, 4): L.stroke([(x, base - h * k / 4), (x + w, base - h * k / 4)], shade(CONC, 0.25), 2, alpha=0.5)   # panel joints
    for _ in range(int(w / 40)): sx = rng.uniform(x, x + w); sy = base - h * rng.uniform(0.3, 0.95); L.stroke([(sx, sy), (sx + rng.uniform(-4, 4), sy + rng.uniform(30, 120))], RUST, rng.uniform(3, 8), 1, alpha=0.45)   # rust streaks
    for _ in range(int(w / 30)): L.ellipse(rng.uniform(x, x + w), base - h * rng.uniform(0, 1), rng.uniform(4, 14), rng.uniform(3, 8), shade(CONC, rng.uniform(0.1, 0.35)), alpha=0.5)   # damp patches
    wy = base - h * 0.62; wh = h * 0.18
    for k in range(int(w / 70)):
        wx = x + 20 + k * 70
        L.rect(wx, wy, wx + 54, wy + wh, '#2A3038', grad=0.3, rough=0)
        if broken and rng.random() < 0.7:
            for j in range(3): L.poly([(wx + rng.uniform(0, 54), wy), (wx + rng.uniform(0, 54), wy + rng.uniform(0, wh)), (wx + rng.uniform(0, 54), wy + rng.uniform(0, wh * 0.4))], '#A8B8C4', alpha=0.6, smooth=False)   # glass shards
        else: L.rect(wx + 3, wy + 3, wx + 51, wy + wh - 3, '#8A9AA8', alpha=0.6, grad=0.4, rough=0); L.stroke([(wx + 8, wy + 6), (wx + 20, wy + wh - 6)], '#FFFFFF', 3, alpha=0.5)
        L.stroke([(wx - 2, wy + wh + 2), (wx + 56, wy + wh + 2)], '#FFFFFF', 5, alpha=0.9)   # snow on the sill
    L.rect(x - 8, base - h - 10, x + w + 8, base - h + 4, shade(CONC, 0.2), rough=0); L.stroke([(x - 8, base - h - 12), (x + w * 0.5, base - h - 16), (x + w + 8, base - h - 10)], '#FFFFFF', 10, 6, alpha=0.95)   # roof edge with snow
    if broken:
        cx = x + w * 0.8; L.poly([(cx, base - h - 12), (x + w + 10, base - h - 12), (x + w + 10, base - h * 0.55), (cx + w * 0.08, base - h * 0.7)], '#5A6070', alpha=0.95, smooth=False)   # collapsed corner (sky-dark hole)
        for k in range(6): L.stroke([(cx + k * w * 0.03, base - h * 0.72 + k * 6), (cx + k * w * 0.03 + rng.uniform(-10, 10), base - h - 30 - rng.uniform(0, 40))], RUST_D, 3)   # rebar
    L.rect(x + w * 0.4, base - h * 0.3, x + w * 0.55, base, '#2A2A2E', rough=0); L.poly([(x + w * 0.4, base - h * 0.3), (x + w * 0.47, base - h * 0.3), (x + w * 0.44, base)], '#6E5A48', smooth=False, alpha=0.9)   # door hanging open
    L.poly(ell_pts(x + w / 2, base, w * 0.6, 18, 0, 20), '#FFFFFF', alpha=0.9)   # drift against the wall
    L.tag(label); L.tag('broken windows'); L.tag('rust streaks')

def derrick(L, x, base, w, h, rng, rust=0.7, lit=False):
    """Lattice steel derrick: tapered legs, K-bracing, platforms and handrails, ladder, crown block, cables, rust."""
    col = mix('#B8B8B0', RUST, rust)
    legs = [(x - w / 2, base), (x - w * 0.12, base - h), (x + w * 0.12, base - h), (x + w / 2, base)]
    for a, b in ((legs[0], legs[1]), (legs[3], legs[2])): L.stroke([a, b], col, w * 0.05, w * 0.03, smooth=False); L.stroke([(a[0] + 3, a[1]), (b[0] + 3, b[1])], light(col, 0.3), w * 0.012, alpha=0.6, smooth=False)
    n = 12
    for k in range(n):
        t0, t1 = k / n, (k + 1) / n
        l0 = (legs[0][0] + (legs[1][0] - legs[0][0]) * t0, base - h * t0); r0 = (legs[3][0] + (legs[2][0] - legs[3][0]) * t0, base - h * t0)
        l1 = (legs[0][0] + (legs[1][0] - legs[0][0]) * t1, base - h * t1); r1 = (legs[3][0] + (legs[2][0] - legs[3][0]) * t1, base - h * t1)
        L.stroke([l0, r0], col, w * 0.015, smooth=False); L.stroke([l0, r1], shade(col, 0.2), w * 0.01, smooth=False); L.stroke([r0, l1], shade(col, 0.2), w * 0.01, smooth=False)
        if rng.random() < rust: L.stroke([l0, (l0[0] + 2, l0[1] + 14)], RUST_D, 4, 1, alpha=0.6)
        if k % 4 == 3:   # platform with snow and handrail
            L.rect(l1[0] - w * 0.08, l1[1] - 4, r1[0] + w * 0.08, l1[1] + 4, shade(col, 0.2), rough=0); L.stroke([(l1[0] - w * 0.08, l1[1] - 5), (r1[0] + w * 0.08, l1[1] - 5)], '#FFFFFF', 4)
            L.stroke([(l1[0] - w * 0.08, l1[1] - 22), (r1[0] + w * 0.08, l1[1] - 22)], col, 2); [L.stroke([(l1[0] - w * 0.08 + j * (r1[0] - l1[0] + w * 0.16) / 5, l1[1] - 22), (l1[0] - w * 0.08 + j * (r1[0] - l1[0] + w * 0.16) / 5, l1[1])], col, 2) for j in range(6)]
    for k in range(int(h / 16)): L.stroke([(x + w * 0.04, base - k * 16), (x + w * 0.09, base - k * 16)], shade(col, 0.3), 2)   # ladder rungs
    L.stroke([(x + w * 0.04, base), (x + w * 0.04, base - h)], shade(col, 0.3), 2); L.stroke([(x + w * 0.09, base), (x + w * 0.09, base - h)], shade(col, 0.3), 2)
    L.rect(x - w * 0.18, base - h - w * 0.12, x + w * 0.18, base - h, shade(col, 0.15), grad=0.3, light=LT, rough=0); L.ellipse(x, base - h - w * 0.06, w * 0.06, w * 0.06, '#3A3A3A')   # crown block
    L.stroke([(x, base - h), (x, base - h * 0.25)], '#2A2A2A', 2); L.stroke([(x + w * 0.1, base - h), (x + w * 0.9, base)], '#2A2A2A', 1.5, alpha=0.7)   # cables
    if lit: [L.glow(x, base - h * t, w * 0.25, '#FFE2A0', 0.6) or L.ellipse(x, base - h * t, w * 0.025, w * 0.025, '#FFF6D0') for t in (0.33, 0.66, 1.0)]
    L.tag('lattice derrick')

def cap(L, cx, cy, r, rng, snow=True):
    """The welded borehole cap: thick rusted plate with a raised boss, ring of hex bolts, weld bead, pitting,
    frost and snow packed in the seams, cast shadow on the concrete pad."""
    L.poly(ell_pts(cx + r * 0.2, cy + r * 0.26, r * 1.6, r * 0.5, 0, 30), '#2A2E3A', alpha=0.35)   # cast shadow
    L.poly(ell_pts(cx, cy + r * 0.12, r * 1.75, r * 0.6, 0, 40, 0.04, rng), '#A8A8A2', grad=0.3, light=LT)   # concrete pad
    for k in range(10): a = rng.uniform(0, 6.28); L.stroke([(cx + np.cos(a) * r * 1.1, cy + r * 0.12 + np.sin(a) * r * 0.4), (cx + np.cos(a) * r * 1.6, cy + r * 0.12 + np.sin(a) * r * 0.55)], shade('#A8A8A2', 0.4), 2, alpha=0.6)   # cracks
    L.poly(ell_pts(cx, cy + r * 0.08, r * 1.08, r * 0.38, 0, 40), RUST_D, grad=0.3, light=LT)   # plate edge
    L.poly(ell_pts(cx, cy, r * 1.05, r * 0.34, 0, 40), RUST, grad=0.4, light=LT)   # plate top
    for _ in range(80): a = rng.uniform(0, 6.28); d = rng.uniform(0, 1) ** 0.6; L.ellipse(cx + np.cos(a) * r * d, cy + np.sin(a) * r * 0.32 * d, rng.uniform(1.5, 6), rng.uniform(1, 3), rng.choice([RUST_D, '#C8703A', '#7A4A2A', '#5A5A58']), alpha=0.7)   # pitting and scale
    for k in range(10): a = rng.uniform(0, 6.28); L.stroke([(cx + np.cos(a) * r * 0.9, cy + np.sin(a) * r * 0.3), (cx + np.cos(a) * r * 1.0, cy + np.sin(a) * r * 0.34 + r * 0.06)], '#C8703A', 3, alpha=0.5)   # rust runs over the edge
    L.stroke([(cx + np.cos(a) * r * 0.42, cy + np.sin(a) * r * 0.14) for a in np.linspace(0, 6.3, 40)], '#5A3A2A', r * 0.05, alpha=0.8)   # weld bead
    for a in np.linspace(0, 6.3, 40)[::2]: L.ellipse(cx + np.cos(a) * r * 0.42, cy + np.sin(a) * r * 0.14 - 1, r * 0.02, r * 0.012, '#B87A4A', alpha=0.8)
    L.poly(ell_pts(cx, cy - r * 0.06, r * 0.36, r * 0.12, 0, 30), mix(RUST, STEEL, 0.4), grad=0.45, light=LT); L.poly(ell_pts(cx, cy - r * 0.02, r * 0.36, r * 0.12, 0, 30), shade(RUST, 0.3), alpha=0.5)   # raised boss
    L.ellipse(cx + r * 0.1, cy - r * 0.1, r * 0.12, r * 0.03, '#E8C8A0', alpha=0.5)
    for k in range(12):
        a = k * np.pi / 6; bx, by = cx + np.cos(a) * r * 0.78, cy + np.sin(a) * r * 0.26
        L.poly(ell_pts(bx, by, r * 0.06, r * 0.03, 0, 6), '#6A6A68', grad=0.4, light=LT, smooth=False); L.ellipse(bx + r * 0.01, by - r * 0.008, r * 0.02, r * 0.01, '#B8B8B0')   # hex bolts
    if snow:
        for k in range(7): a = rng.uniform(2.6, 3.9); L.poly(ell_pts(cx + np.cos(a) * r * 0.95, cy + np.sin(a) * r * 0.3, r * 0.2, r * 0.05, a, 12, 0.2, rng), '#F4F8FC', alpha=0.95)   # snow packed on the shaded rim
        for _ in range(30): a = rng.uniform(0, 6.28); d = rng.uniform(0.5, 1); L.ellipse(cx + np.cos(a) * r * d, cy + np.sin(a) * r * 0.32 * d, 2, 2, '#FFFFFF', alpha=0.8)   # frost
    outline(L, ell_pts(cx, cy + r * 0.08, r * 1.08, r * 0.38, 0, 40), max(2, r * 0.01), alpha=0.5)
    L.tag('the welded borehole cap'); L.tag('hex bolts'); L.tag('concrete pad')

def truck(L, x, base, s, rng, col='#5E6E5A', snow=True):
    """Six-wheel 1970s Soviet truck (generic): cab with windscreen, bonnet grille, canvas-covered bed, three axles."""
    L.poly(ell_pts(x + s * 0.5, base + s * 0.02, s * 0.75, s * 0.05, 0, 16), '#2A2E3A', alpha=0.35)
    L.rect(x + s * 0.3, base - s * 0.52, x + s * 1.15, base - s * 0.18, '#6A6A52', grad=0.3, light=LT, rough=0)   # canvas bed
    for k in range(5): L.stroke([(x + s * (0.35 + k * 0.18), base - s * 0.52), (x + s * (0.35 + k * 0.18), base - s * 0.18)], shade('#6A6A52', 0.3), 3)
    L.poly([(x - s * 0.1, base - s * 0.18), (x - s * 0.1, base - s * 0.38), (x + s * 0.02, base - s * 0.55), (x + s * 0.28, base - s * 0.55), (x + s * 0.28, base - s * 0.18)], col, grad=0.35, light=LT, smooth=False)   # cab
    L.poly([(x + s * 0.03, base - s * 0.52), (x + s * 0.25, base - s * 0.52), (x + s * 0.25, base - s * 0.4), (x - s * 0.04, base - s * 0.4)], '#9AB0C0', grad=0.4, smooth=False); L.stroke([(x + s * 0.05, base - s * 0.5), (x + s * 0.12, base - s * 0.42)], '#FFFFFF', 3, alpha=0.6)
    L.rect(x - s * 0.28, base - s * 0.35, x - s * 0.1, base - s * 0.18, col, grad=0.3, light=LT, rough=0); [L.stroke([(x - s * 0.27, base - s * (0.33 - k * 0.025)), (x - s * 0.11, base - s * (0.33 - k * 0.025))], shade(col, 0.5), 2) for k in range(6)]   # bonnet and grille
    L.ellipse(x - s * 0.27, base - s * 0.3, s * 0.025, s * 0.025, '#FFF2C0')
    for wx in (x - s * 0.12, x + s * 0.65, x + s * 0.92):
        L.ellipse(wx, base - s * 0.08, s * 0.1, s * 0.1, '#1E1E20'); L.ellipse(wx, base - s * 0.08, s * 0.05, s * 0.05, '#5A5A56'); [L.stroke([(wx + np.cos(a) * s * 0.07, base - s * 0.08 + np.sin(a) * s * 0.07), (wx + np.cos(a) * s * 0.1, base - s * 0.08 + np.sin(a) * s * 0.1)], '#3A3A3A', 3) for a in np.linspace(0, 6.3, 12)]
    if snow: L.stroke([(x - s * 0.1, base - s * 0.56), (x + s * 0.28, base - s * 0.56)], '#FFFFFF', 6); L.stroke([(x + s * 0.3, base - s * 0.53), (x + s * 1.15, base - s * 0.53)], '#FFFFFF', 8)
    for _ in range(8): L.stroke([(x + rng.uniform(-s * 0.2, s * 1.1), base - s * rng.uniform(0.2, 0.5)), (x + rng.uniform(-s * 0.2, s * 1.1), base - s * rng.uniform(0.2, 0.5))], RUST, 2, alpha=0.3)
    L.tag('six-wheel truck')

def strata(L, W, y0, y1, rng, cols):
    """Rock cross-section: folded strata bands with grain, quartz veins, faults, fossil flecks, glowing hot base."""
    n = len(cols); hh = (y1 - y0) / n
    for k, c in enumerate(cols):
        top = [(x, y0 + k * hh + np.sin(x / 260 + k) * 40 + rng.uniform(-6, 6)) for x in np.linspace(-20, W + 20, 16)]
        L.poly(top + [(W + 20, y1 + 20), (-20, y1 + 20)], c, grad=0.15, light=(0.4, -0.8))
        L.stroke(top, light(c, 0.25), 6, alpha=0.6)
        for _ in range(int(W * hh / 2500)): L.ellipse(rng.uniform(0, W), y0 + k * hh + rng.uniform(30, hh), rng.uniform(2, 9), rng.uniform(1.5, 5), rng.choice([light(c, 0.3), shade(c, 0.3), '#E8E2D0']), alpha=0.7)   # grain
        for _ in range(3):
            sx, sy = rng.uniform(0, W), y0 + k * hh + rng.uniform(20, hh)
            L.stroke([(sx, sy), (sx + rng.uniform(-200, 200), sy + rng.uniform(40, 200)), (sx + rng.uniform(-300, 300), sy + rng.uniform(150, 350))], '#F2ECE0', rng.uniform(3, 8), 1, alpha=0.75)   # quartz vein
    for _ in range(2): fx = rng.uniform(200, W - 200); fy = y0 + rng.uniform(0, (y1 - y0) * 0.6); L.stroke([(fx, fy), (fx + rng.uniform(-80, 80), fy + 900)], '#1E1A18', 3, alpha=0.5)   # faults
    L.tag('folded rock strata'); L.tag('quartz veins'); L.tag('faults')
