"""Golden Gate Bridge (5 Jan) environment library, Level-2. The strait in 1933-37: Pacific swell and whitecaps, the
Marin Headlands (golden grass, dark chaparral gullies), the San Francisco shore with Fort Point and a 1930s skyline,
rolling fog banks, the art-deco towers at any height (stepped portal struts, recessed panels, rivet rows, red-lead
primer then International Orange), the main cables and suspenders, the deck truss, catwalks, the cable-spinning wheel,
the safety net, derricks, barges, gulls, and a sunset finish. Palette: International Orange, fog whites, Pacific
teal, headland gold, steel greys and red-lead primer."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
ORANGE, ORANGE_L, ORANGE_D = '#C8462A', '#E8704A', '#8A2E1E'
PRIMER = '#9A4A3A'
STEEL, STEEL_L, STEEL_D = '#6A7078', '#9AA0A8', '#3A3E44'
SEA, SEA_D, SEA_L = '#2E6A80', '#1A4458', '#7AB0C0'
FOG = '#EEF0F2'


def sky(L, W, y1, rng, mode='day'):
    top, bot = {'day': ('#6AA0D0', '#E8EEF2'), 'fog': ('#B8C4CC', '#EEF0F2'), 'sunset': ('#3A4A8A', '#F8A868'), 'dusk': ('#2A3460', '#E89A78')}[mode]
    n = max(80, int(y1 / 4))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    if mode in ('sunset', 'dusk'):
        L.glow(W * 0.72, y1 - 60, W * 0.5, '#FFC888', 0.6); L.poly(ell_pts(W * 0.72, y1 - 70, 60, 60, 0, 24), '#FFE8B8'); L.tag('setting sun')
        for k in range(5): L.poly(ell_pts(rng.uniform(0, W), y1 * rng.uniform(0.25, 0.75), rng.uniform(200, 380), rng.uniform(10, 22), 0, 16, 0.1, rng), rng.choice(['#F8B890', '#E88A7A', '#C87A9A']), alpha=0.7)
        L.tag('glowing cloud streaks')
    else:
        for _ in range(5):
            cx, cy, w = rng.uniform(0, W), rng.uniform(80, y1 * 0.5), rng.uniform(160, 320)
            for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy - rng.uniform(0, w * 0.12), w * 0.22, w * 0.1, 0, 14, 0.15, rng), '#FFFFFF', grad=0.35, light=LT, alpha=0.85)
        L.tag('clouds')
    L.tag('sky over the Golden Gate')


def headlands(L, W, y, rng, side='right', mode='day', h=420):
    """Marin Headlands: rounded golden hills, dark chaparral gullies, a cliff into the water."""
    gold, gul = {'day': ('#C8A860', '#5A6A3A'), 'fog': ('#B8AE90', '#7A806A'), 'sunset': ('#C88A5A', '#5A3A3A'), 'dusk': ('#7A5A5A', '#3A2E3A')}[mode]
    xs = np.linspace(0, W * 0.55, 20) if side == 'right' else np.linspace(W * 0.45, W, 20)
    pts = []
    for x in xs:
        t = (x - xs[0]) / (xs[-1] - xs[0]); tt = t if side == 'left' else 1 - t
        pts.append((W - x + xs[0] if side == 'right' else x, y - h * (0.25 + 0.75 * np.sin(np.pi * min(1, tt * 1.2)) ** 0.8) * (0.85 + 0.15 * np.sin(x / 50))))
    base = [(pts[-1][0], y + 10), (pts[0][0], y + 10)]
    L.poly(pts + base, gold, grad=0.4, light=LT)
    for k in range(9):   # chaparral gullies running down the slopes
        j = int(rng.integers(1, len(pts) - 2)); (gx, gy) = pts[j]
        L.stroke([(gx, gy + 10), (gx + rng.uniform(-30, 30), gy + (y - gy) * 0.5), (gx + rng.uniform(-50, 50), y)], gul, rng.uniform(14, 30), 6, alpha=0.7)
    for _ in range(30): L.ellipse(rng.uniform(min(p[0] for p in pts), max(p[0] for p in pts)), rng.uniform(y - h * 0.4, y - 6), rng.uniform(6, 14), rng.uniform(4, 8), gul, alpha=0.6)
    L.poly([(p[0], p[1] + 4) for p in pts[:8]] + [(pts[7][0], pts[7][1] + 40), (pts[0][0], pts[0][1] + 40)], light(gold, 0.3), alpha=0.3)
    L.tag('Marin Headlands' if side == 'right' else 'San Francisco hills'); L.tag('chaparral gullies')


def city_shore(L, W, y, rng, mode='day', x0=0, x1=None):
    """1930s San Francisco on the south shore: low hills of pastel houses, a few towers, Fort Point's brick fort."""
    x1 = x1 or W * 0.45; c = {'day': None, 'fog': '#C8CCD0', 'sunset': '#8A6A6A', 'dusk': '#4A4058'}[mode]
    L.poly([(x0, y), (x0, y - 90)] + [(x, y - 90 - 60 * np.sin((x - x0) / (x1 - x0) * np.pi) ** 2) for x in np.linspace(x0, x1, 12)] + [(x1, y)], c or '#8A9A6A', grad=0.3, light=LT)
    for _ in range(70):
        x = rng.uniform(x0 + 10, x1 - 10); yy = y - rng.uniform(10, 120); w = rng.uniform(8, 16)
        col = rng.choice(['#F4E8D0', '#E8D0B0', '#D8E0E8', '#F0D8C8', '#FFFFFF']); col = mix(col, c, 0.5) if c else col
        L.rect(x, yy - w * 0.8, x + w, yy, col, rough=0); L.rect(x + 2, yy - w * 0.55, x + 5, yy - w * 0.3, '#5A6A7A' if mode != 'dusk' else '#FFD88A', rough=0)
    for x, h in ((x0 + (x1 - x0) * 0.3, 90), (x0 + (x1 - x0) * 0.45, 130), (x0 + (x1 - x0) * 0.55, 70)):
        col = '#E8E0D0' if not c else mix('#E8E0D0', c, 0.5); L.rect(x, y - 120 - h, x + 26, y - 110, col, grad=0.3, light=LT, rough=0)
        for k in range(int(h / 12)): L.stroke([(x + 4, y - 120 - h + 8 + k * 12), (x + 22, y - 120 - h + 8 + k * 12)], '#5A6A7A' if mode != 'dusk' else '#FFD88A', 2, alpha=0.7, smooth=False)
    L.tag('San Francisco skyline, 1930s'); L.tag('pastel houses on the hills')
    fx = x1 - 60; L.rect(fx - 50, y - 40, fx + 50, y + 4, '#A8604A', grad=0.3, light=LT, rough=0); [L.rect(fx - 44 + k * 14, y - 30, fx - 38 + k * 14, y - 20, '#3A2A2A', rough=0) for k in range(7)]
    L.tag('Fort Point')


def sea(L, W, y0, y1, rng, mode='day'):
    top, bot = {'day': (SEA_L, SEA_D), 'fog': ('#9AB0B8', '#4A6A78'), 'sunset': ('#E8A880', '#2A3A5A'), 'dusk': ('#8A6A8A', '#1A2440')}[mode]
    n = 60
    for k in range(n): L.rect(-20, y0 + (y1 - y0) * k / n, W + 20, y0 + (y1 - y0) * (k + 1) / n + 3, mix(top, bot, k / (n - 1)), rough=0, grad=0.0, mottle=0.0)
    for _ in range(140):   # chop and whitecaps, bigger toward the viewer
        t = rng.uniform(0, 1) ** 0.7; yy = y0 + (y1 - y0) * t; ww = 8 + 60 * t
        L.stroke([(x := rng.uniform(0, W), yy), (x + ww * 0.5, yy - ww * 0.06), (x + ww, yy)], '#FFFFFF' if rng.random() < 0.35 else light(top, 0.3), max(1, ww * 0.06), alpha=0.65)
    L.tag('Pacific chop'); L.tag('whitecaps')
    if mode in ('sunset', 'dusk'): L.poly([(W * 0.62, y0), (W * 0.82, y0), (W * 0.95, y1), (W * 0.5, y1)], '#FFC888', alpha=0.25, smooth=False); L.tag('sun glitter')


def fog_bank(L, W, y, rng, n=10, a=0.6, h=80, col=FOG):
    for _ in range(n): L.poly(ell_pts(rng.uniform(-120, W + 120), y + rng.uniform(-h * 0.6, h * 0.6), rng.uniform(220, 480), rng.uniform(h * 0.4, h), 0, 18, 0.12, rng), col, alpha=a * rng.uniform(0.6, 1.0))
    L.tag('rolling fog')


def tower(L, x, base, s, rng, height=1.0, col=ORANGE, scaffold=False, lit=None):
    """Art-deco suspension tower: two tapering legs, four stepped portal struts, recessed vertical panels, rivet rows.
    s = full tower height in px; height = how much has been built (0..1)."""
    top = base - s * height; cl, cd = light(col, 0.35), shade(col, 0.35)
    wb, wt = s * 0.06, s * 0.045; gap = s * 0.13
    for d in (-1, 1):
        lx = x + d * gap
        pts = [(lx - wb, base), (lx - wb + (wb - wt) * height, top), (lx + wb - (wb - wt) * height, top), (lx + wb, base)]
        L.poly(pts, col, grad=0.35, light=LT, smooth=False)
        L.poly([(lx + wb * 0.25, base), (lx + wb * 0.25, top), (lx + wb - (wb - wt) * height, top), (lx + wb, base)], cd, alpha=0.5, smooth=False)   # shadow face
        for k in range(3):   # recessed vertical panels
            px = lx - wb * 0.6 + k * wb * 0.45; L.stroke([(px, base - 6), (px, top + 6)], cd, max(2, s * 0.006), alpha=0.6, smooth=False)
        L.stroke([(lx - wb * 0.9, base), (lx - wt * 0.9, top)], cl, max(2, s * 0.005), alpha=0.7, smooth=False)   # lit edge
        for yy in np.arange(top + 10, base, max(6, s * 0.02)): L.stroke([(lx - wb * 0.8, yy), (lx + wb * 0.8, yy)], cd, 1, alpha=0.25, smooth=False)   # plate seams
        for yy in np.arange(top + 12, base, max(12, s * 0.06)): [L.ellipse(lx - wb * 0.8 + j * wb * 0.32, yy, max(1, s * 0.0025), max(1, s * 0.0025), cl, alpha=0.6) for j in range(6)]   # rivets
    for k, fy in enumerate((0.92, 0.78, 0.62, 0.3)):   # portal struts with stepped art-deco panels
        if fy > height + 0.02: continue
        yy = base - s * fy; hh = s * (0.05 if k == 0 else 0.035)
        L.rect(x - gap, yy, x + gap, yy + hh, col, grad=0.3, light=LT, rough=0)
        for j in range(4): L.rect(x - gap * (0.8 - j * 0.18), yy + hh * 0.2, x + gap * (0.8 - j * 0.18), yy + hh * 0.85, cd if j % 2 == 0 else col, alpha=0.6, rough=0)
        L.stroke([(x - gap, yy + hh), (x + gap, yy + hh)], cd, max(2, s * 0.004), smooth=False)
    if height >= 1.0:
        for d in (-1, 1): L.rect(x + d * gap - wt * 1.1, top - s * 0.025, x + d * gap + wt * 1.1, top, cd, rough=0); L.poly(ell_pts(x + d * gap, top - s * 0.03, wt * 0.9, s * 0.012, 0, 12), STEEL, grad=0.3, light=LT)   # cable saddles
        if lit: [L.glow(x + d * gap, top - s * 0.04, s * 0.04, lit, 0.6) for d in (-1, 1)]
    else:   # under construction: creeper derricks riding the legs
        for d in (-1, 1):
            lx = x + d * gap; L.stroke([(lx, top), (lx + d * s * 0.02, top - s * 0.12)], STEEL_D, max(2, s * 0.006), smooth=False); L.stroke([(lx + d * s * 0.02, top - s * 0.12), (lx + d * s * 0.1, top - s * 0.04)], STEEL_D, max(1.5, s * 0.004), smooth=False)
            L.stroke([(lx + d * s * 0.1, top - s * 0.04), (lx + d * s * 0.1, top + s * 0.05)], '#2A2A2E', 1.5, smooth=False); L.rect(lx + d * s * 0.1 - s * 0.012, top + s * 0.05, lx + d * s * 0.1 + s * 0.012, top + s * 0.062, col, rough=0)
            L.rect(lx - wt * 1.3, top - s * 0.006, lx + wt * 1.3, top + s * 0.004, '#8A6A4A', rough=0)   # timber work deck
    if scaffold:
        for yy in np.arange(top + s * 0.05, base - s * 0.2, s * 0.08): L.stroke([(x - gap - wb * 1.6, yy), (x - gap + wb * 1.6, yy)], '#8A6A4A', 2, alpha=0.8, smooth=False)
    L.poly(ell_pts(x, base + 4, gap * 2.2, s * 0.02, 0, 16), '#E8E0D0', alpha=0.85)   # concrete pier and fender
    L.rect(x - gap * 1.6, base - s * 0.02, x + gap * 1.6, base + s * 0.015, '#C8C0B0', grad=0.3, light=LT, rough=0)


def main_cable(L, xa, ya, xb, yb, sag, w, col=ORANGE, suspenders=True, deck_y=None, n=40):
    pts = [(xa + (xb - xa) * t, ya + (yb - ya) * t + sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, n)]
    L.stroke(pts, shade(col, 0.2), w, w); L.stroke([(p[0], p[1] - w * 0.3) for p in pts], light(col, 0.3), w * 0.35, w * 0.35, alpha=0.7)
    if suspenders and deck_y is not None:
        for p in pts[2:-2:2]: L.stroke([p, (p[0], deck_y(p[0]))], col, max(1, w * 0.18), smooth=False, alpha=0.9)
    return pts


def deck(L, x0, x1, y, h, rng, col=ORANGE, built=1.0, truss=True):
    xe = x0 + (x1 - x0) * built
    L.rect(x0, y, xe, y + h * 0.35, col, grad=0.3, light=LT, rough=0)
    if truss:
        L.rect(x0, y + h * 0.35, xe, y + h, shade(col, 0.15), alpha=0.9, rough=0)
        for xx in np.arange(x0, xe, h * 0.9): L.stroke([(xx, y + h), (xx + h * 0.45, y + h * 0.35), (xx + h * 0.9, y + h)], shade(col, 0.4), max(1.5, h * 0.08), smooth=False)
        L.stroke([(x0, y + h), (xe, y + h)], shade(col, 0.4), max(2, h * 0.1), smooth=False)
    L.stroke([(x0, y), (xe, y)], light(col, 0.35), max(1.5, h * 0.06), smooth=False)
    for xx in np.arange(x0, xe, h * 0.5): L.stroke([(xx, y - h * 0.18), (xx, y)], shade(col, 0.2), 1.2, smooth=False)   # railing posts
    L.stroke([(x0, y - h * 0.18), (xe, y - h * 0.18)], col, 1.5, smooth=False)


def safety_net(L, x0, x1, y, depth, rng, sag=40, col='#E8E0C8'):
    """The rope safety net slung under the deck, out past the edges: diamond mesh with a heavier border rope."""
    top = lambda x: y + sag * 4 * ((x - x0) / (x1 - x0)) * (1 - (x - x0) / (x1 - x0))
    for k in range(int((x1 - x0) / 26) + 1):
        xa = x0 + k * 26; L.stroke([(xa, top(xa)), (xa + depth * 0.4, top(xa) + depth)], col, 1.5, alpha=0.75, smooth=False); L.stroke([(xa, top(xa)), (xa - depth * 0.4, top(xa) + depth)], col, 1.5, alpha=0.75, smooth=False)
    L.stroke([(x, top(x)) for x in np.linspace(x0, x1, 20)], col, 4); L.stroke([(x, top(x) + depth) for x in np.linspace(x0, x1, 20)], shade(col, 0.2), 4)
    for xx in np.arange(x0, x1, 120): L.stroke([(xx, top(xx) - 30), (xx, top(xx))], STEEL_D, 3, smooth=False)   # outrigger hangers
    L.tag('the safety net')


def net_close(L, W, H, rng, col='#E8DCC0', a=0.9):
    """A foreground mesh of rope, knotted at each crossing."""
    s = 110
    for k in range(-int(H / s), int(W / s) + int(H / s)):
        L.stroke([(k * s, 0), (k * s + H, H)], col, 7, 5, alpha=a); L.stroke([(k * s + H, 0), (k * s, H)], shade(col, 0.15), 7, 5, alpha=a)
    for i in range(-2, int(W / s) + 3):
        for j in range(0, int(H / s) + 2): L.ellipse(i * s + (j % 2) * s / 2, j * s / 2, 9, 9, shade(col, 0.25), grad=0.3, light=LT)
    L.tag('rope mesh of the net')


def spinning_wheel(L, x, y, r, rng, col=STEEL):
    """The cable-spinning wheel: a grooved sheave running along the catwalk, pulling loops of wire from shore to shore."""
    L.poly(ell_pts(x, y, r, r, 0, 36), col, grad=0.45, light=LT)
    L.poly(ell_pts(x, y, r * 0.84, r * 0.84, 0, 32), STEEL_D, alpha=0.6)
    for k in range(8): a = k * np.pi / 4 + 0.2; L.stroke([(x, y), (x + np.cos(a) * r * 0.84, y + np.sin(a) * r * 0.84)], STEEL_L, r * 0.07, r * 0.05)
    L.poly(ell_pts(x, y, r * 0.18, r * 0.18, 0, 16), STEEL_L, grad=0.4, light=LT); L.ellipse(x, y, r * 0.07, r * 0.07, '#2A2A2E')
    L.stroke([(x + np.cos(a) * r, y + np.sin(a) * r) for a in np.linspace(-0.2, 3.3, 30)], '#D8DCE0', r * 0.05, alpha=0.9)   # wire riding the groove
    L.stroke([(x - r * 1.1, y - r * 1.4), (x, y - r * 1.05), (x + r * 1.1, y - r * 1.4)], STEEL_D, r * 0.08, smooth=False)   # hanger
    L.rect(x - r * 0.12, y - r * 1.9, x + r * 0.12, y - r * 1.35, STEEL_D, rough=0)


def catwalk(L, x0, y0, x1, y1, rng, w=40, col='#8A6A4A'):
    L.stroke([(x0, y0), (x1, y1)], col, w, w)
    for t in np.linspace(0, 1, int(np.hypot(x1 - x0, y1 - y0) / 20)): px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; L.stroke([(px - 3, py - w * 0.5), (px + 3, py + w * 0.5)], shade(col, 0.3), 2, alpha=0.6, smooth=False)
    L.stroke([(x0, y0 - w * 1.6), (x1, y1 - w * 1.6)], STEEL_D, 3); [L.stroke([(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - w * 1.6), (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t)], STEEL_D, 2, smooth=False) for t in np.linspace(0, 1, 9)]
    L.tag('timber catwalk')


def barge(L, x, base, s, rng, crane=True):
    L.poly([(x - s, base - s * 0.12), (x + s, base - s * 0.12), (x + s * 0.92, base), (x - s * 0.92, base)], '#4A4A50', grad=0.3, light=LT, smooth=False)
    L.rect(x - s * 0.95, base - s * 0.16, x + s * 0.95, base - s * 0.12, '#8A6A4A', rough=0)
    for k in range(4): L.rect(x - s * 0.8 + k * s * 0.3, base - s * 0.3, x - s * 0.6 + k * s * 0.3, base - s * 0.16, rng.choice(['#8A8E96', '#6A7078', '#C8462A']), grad=0.3, light=LT, rough=0)
    if crane:
        L.stroke([(x + s * 0.5, base - s * 0.16), (x + s * 0.5, base - s * 0.9)], STEEL_D, s * 0.03, smooth=False); L.stroke([(x + s * 0.5, base - s * 0.85), (x - s * 0.3, base - s * 1.2)], STEEL_D, s * 0.025, smooth=False)
        L.stroke([(x - s * 0.3, base - s * 1.2), (x - s * 0.3, base - s * 0.5)], '#2A2A2E', 1.5, smooth=False); L.rect(x - s * 0.4, base - s * 0.5, x - s * 0.2, base - s * 0.44, ORANGE, rough=0)
    L.poly(ell_pts(x - s * 1.05, base - s * 0.02, s * 0.2, s * 0.03, 0, 10), '#FFFFFF', alpha=0.6)   # wake


def tug(L, x, base, s, rng):
    L.poly([(x - s, base - s * 0.2), (x + s * 0.8, base - s * 0.2), (x + s, base - s * 0.35), (x + s * 0.85, base), (x - s * 0.9, base)], '#2A2E36', grad=0.3, light=LT, smooth=False)
    L.rect(x - s * 0.5, base - s * 0.55, x + s * 0.2, base - s * 0.2, '#E8E0D0', grad=0.3, light=LT, rough=0); L.rect(x - s * 0.4, base - s * 0.48, x + s * 0.1, base - s * 0.4, '#3A4A5A', rough=0)
    L.rect(x - s * 0.3, base - s * 0.9, x - s * 0.15, base - s * 0.55, '#C8462A', rough=0); L.rect(x - s * 0.3, base - s * 0.9, x - s * 0.15, base - s * 0.82, '#1A1A1E', rough=0)
    for k in range(6): L.poly(ell_pts(x - s * 0.22 - k * s * 0.12, base - s * 1.0 - k * s * 0.1, s * (0.08 + k * 0.04), s * (0.06 + k * 0.03), 0, 10, 0.2, rng), '#E8E8EC', alpha=0.6 - k * 0.08)
    L.tag('steam tug')


def gulls(L, rng, n, x0, x1, y0, y1, s=1.0, col='#F4F4F4'):
    for _ in range(n):
        x, y, w = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(10, 22) * s
        L.stroke([(x - w, y - w * 0.2), (x - w * 0.4, y - w * 0.4), (x, y)], col, max(1.5, w * 0.12), 1); L.stroke([(x, y), (x + w * 0.4, y - w * 0.4), (x + w, y - w * 0.2)], col, max(1.5, w * 0.12), 1)
    L.tag('gulls')


def bosun_chair(L, x, y, s, rng, who_draw=None):
    """A painter's bosun's chair hanging on two ropes from the cable above, with a bucket of orange paint."""
    L.stroke([(x - s * 0.3, y - s * 3), (x - s * 0.3, y)], '#C8B898', max(2, s * 0.03)); L.stroke([(x + s * 0.3, y - s * 3), (x + s * 0.3, y)], '#C8B898', max(2, s * 0.03))
    L.rect(x - s * 0.4, y, x + s * 0.4, y + s * 0.08, '#8A6A4A', grad=0.3, light=LT, rough=0)
    L.poly([(x + s * 0.45, y + s * 0.3), (x + s * 0.7, y + s * 0.3), (x + s * 0.68, y + s * 0.6), (x + s * 0.47, y + s * 0.6)], STEEL_L, grad=0.3, light=LT, smooth=False); L.rect(x + s * 0.45, y + s * 0.3, x + s * 0.7, y + s * 0.36, ORANGE, rough=0)
    L.stroke([(x + s * 0.45, y + s * 0.3), (x + s * 0.575, y + s * 0.15), (x + s * 0.7, y + s * 0.3)], '#2A2A2E', 2)
