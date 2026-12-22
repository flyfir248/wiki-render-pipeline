"""Huygens on Titan (14 Jan 2005) environment library, Level-2. Space near Saturn: stars, the ringed planet, Titan's
orange haze globe; the Cassini spacecraft with its big white dish, gold foil and the Huygens probe on its side; the
probe under its parachute falling through layered haze; the orange plain of Titan strewn with rounded water-ice
pebbles; and the ESA control room in Darmstadt, 2005. Palette: haze orange, butterscotch, deep space navy, gold
foil, ice white, control-room blue."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
HAZE, HAZE_D, HAZE_L = '#D8903A', '#8A4A1A', '#F4C07A'
SPACE = '#0A0C1E'
FOIL, FOIL_D = '#E8B830', '#9A7010'
ICE = '#E8E4DA'


def stars(L, W, H, rng, n=180):
    L.rect(0, 0, W, H, SPACE, rough=0)
    for _ in range(n): L.ellipse(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 3), rng.uniform(1, 3), '#F4F0E8', alpha=rng.uniform(0.3, 1.0))
    L.poly(ell_pts(W * 0.3, H * 0.3, W * 0.5, H * 0.08, -0.4, 20), '#3A2A5A', alpha=0.25); L.tag('starfield'); L.tag('Milky Way glow')


def saturn(L, x, y, r, rng, tilt=-0.35):
    L.poly(ell_pts(x, y, r * 2.2, r * 0.5, tilt, 40), '#C8B488', alpha=0.5)
    L.poly(ell_pts(x, y, r, r, 0, 40), '#E0C890', grad=0.5, light=LT)
    for k in range(5): L.poly(ell_pts(x, y - r * 0.5 + k * r * 0.25, r * 0.95, r * 0.05, tilt * 0.3, 20), mix('#C8A870', '#F0DCA8', k / 4), alpha=0.6)
    L.poly([(x - r, y + r * 0.1), (x + r, y - r * 0.3), (x + r, y + r), (x - r, y + r)], '#1A1420', alpha=0.45, smooth=False)
    L.poly(ell_pts(x, y, r * 2.2, r * 0.5, tilt, 40, 0.0), '#E8D8B0', alpha=0.0)
    for k, w in enumerate((2.2, 1.9, 1.6)): L.stroke([(x + np.cos(a) * r * w * np.cos(tilt) - np.sin(a) * r * w * 0.22 * np.sin(tilt), y + np.cos(a) * r * w * np.sin(tilt) + np.sin(a) * r * w * 0.22) for a in np.linspace(0, 3.14, 40)], ['#E8D8B0', '#C8B488', '#F4E8C8'][k], max(3, r * 0.06), alpha=0.85)
    L.tag('Saturn'); L.tag('Saturn\'s rings')


def titan_globe(L, x, y, r, rng):
    L.poly(ell_pts(x, y, r * 1.06, r * 1.06, 0, 48), HAZE_L, alpha=0.35)
    L.poly(ell_pts(x, y, r, r, 0, 48), '#C8782E', grad=0.6, light=LT)
    for k in range(4): L.poly(ell_pts(x, y - r * 0.6 + k * r * 0.35, r * 0.9, r * 0.08, 0, 24), HAZE_L, alpha=0.25)
    for k in range(6): L.poly(ell_pts(x + r * (0.15 + k * 0.05), y + r * (0.1 + k * 0.04), r * (0.95 - k * 0.12), r * (0.95 - k * 0.12), 0, 40), '#3A1A0A', alpha=0.08)
    L.tag('Titan, wrapped in orange haze')


def haze_layers(L, W, y0, y1, rng, n=8):
    for k in range(n):
        y = y0 + (y1 - y0) * k / n; L.rect(-20, y, W + 20, y + (y1 - y0) / n + 4, mix(HAZE_L, HAZE_D, k / n), alpha=0.85, rough=0)
        for _ in range(4): L.poly(ell_pts(rng.uniform(0, W), y + rng.uniform(0, 40), rng.uniform(150, 320), rng.uniform(10, 24), 0, 14, 0.2, rng), mix(HAZE_L, '#FFF0D0', 0.4), alpha=0.35)
    L.tag('layered orange haze'); L.tag('haze streaks')


def huygens(L, x, y, s, rng, shield=True, glow=0.0, landed=False):
    """The Huygens probe: a squat disc with a conical heat shield, gold foil, antennas."""
    if glow > 0: L.poly(ell_pts(x, y + s * 0.3, s * 1.1, s * 0.6, 0, 20), '#FFB060', alpha=0.35 * glow); L.poly(ell_pts(x, y + s * 0.4, s * 0.8, s * 0.4, 0, 18), '#FFE0A0', alpha=0.4 * glow)
    if shield: L.poly([(x - s, y), (x + s, y), (x + s * 0.3, y + s * 0.45), (x - s * 0.3, y + s * 0.45)], '#C8BCA8', grad=0.4, light=LT, smooth=False); L.tag('heat shield')
    L.rect(x - s * 0.7, y - s * 0.35, x + s * 0.7, y, FOIL, grad=0.5, light=LT, rough=0)
    for k in range(6): L.stroke([(x - s * 0.7 + k * s * 0.28, y - s * 0.35), (x - s * 0.66 + k * s * 0.28, y)], FOIL_D, 2, alpha=0.6, smooth=False)
    L.poly(ell_pts(x, y - s * 0.35, s * 0.7, s * 0.12, 0, 20), '#E8E4DA', grad=0.3, light=LT); L.tag('gold-foil probe body')
    L.stroke([(x + s * 0.3, y - s * 0.4), (x + s * 0.5, y - s * 0.7)], '#E8E4DA', max(2, s * 0.03)); L.stroke([(x - s * 0.4, y - s * 0.4), (x - s * 0.45, y - s * 0.6)], '#E8E4DA', max(2, s * 0.03)); L.tag('antennas')
    L.ellipse(x - s * 0.2, y - s * 0.15, s * 0.08, s * 0.06, '#1A1A22'); L.ellipse(x - s * 0.2, y - s * 0.15, s * 0.04, s * 0.03, '#FFF4C8'); L.tag('camera and lamp')


def parachute(L, x, y, s, rng, sway=0.0):
    cx = x + sway * s
    L.poly([(cx - s, y)] + [(cx + np.cos(a) * s, y + np.sin(a) * s * 0.55) for a in np.linspace(3.14, 6.28, 20)] + [(cx + s, y)], '#F4F0E8', grad=0.4, light=LT)
    for k in range(6): L.stroke([(cx - s + k * s * 0.4, y), (cx - s * 0.9 + k * s * 0.36, y - s * 0.4)], '#C9502C', max(3, s * 0.05), alpha=0.7)
    for k in range(7): L.stroke([(cx - s + k * s / 3, y), (x, y + s * 1.6)], '#D8D4CC', 2, alpha=0.8)
    L.tag('parachute'); L.tag('shroud lines')


def cassini(L, x, y, s, rng):
    L.rect(x - s * 0.25, y - s * 0.2, x + s * 0.25, y + s * 1.2, FOIL, grad=0.5, light=LT, rough=0); [L.stroke([(x - s * 0.25, y + k * s * 0.14), (x + s * 0.25, y + k * s * 0.14)], FOIL_D, 2, alpha=0.5) for k in range(9)]; L.tag('Cassini, wrapped in gold foil')
    L.poly(ell_pts(x, y - s * 0.25, s * 0.6, s * 0.18, 0, 30), '#F4F2EC', grad=0.4, light=LT); L.poly(ell_pts(x, y - s * 0.3, s * 0.4, s * 0.1, 0, 24), '#D8D4CC', alpha=0.7); L.stroke([(x, y - s * 0.25), (x, y - s * 0.5)], '#E8E4DA', 4); L.tag('big white dish antenna')
    L.stroke([(x - s * 0.25, y + s * 0.6), (x - s * 1.4, y + s * 0.3)], '#3A3A40', max(3, s * 0.02)); L.tag('magnetometer boom')
    for dx in (0.4,): L.rect(x + s * 0.25, y + s * 0.8, x + s * 0.55, y + s * 1.1, '#3A3A40', rough=0); L.tag('nuclear power units')
    L.poly(ell_pts(x - s * 0.36, y + s * 0.5, s * 0.14, s * 0.32, 0, 20), '#C8BCA8', grad=0.4, light=LT); L.tag('the Huygens probe on its side')
    L.poly([(x - s * 0.15, y + s * 1.2), (x + s * 0.15, y + s * 1.2), (x + s * 0.22, y + s * 1.45), (x - s * 0.22, y + s * 1.45)], '#5A5A64', smooth=False); L.tag('main engine')


def titan_ground(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#B8703A', rough=0, grad=0.3); L.tag('orange Titan plain')
    for _ in range(80): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(30, 120), rng.uniform(6, 20), rng.choice(['#9A5A2A', '#C88048', '#A8683A']), alpha=0.6)
    L.tag('damp sand, like wet snow')
    for k in range(3): L.stroke([(rng.uniform(0, W), y + rng.uniform(10, 60)), (rng.uniform(0, W), y + rng.uniform(80, 200))], '#7A4220', 8, alpha=0.5)
    L.tag('dry stream channels')


def pebbles(L, W, y, H, rng, n=40, big=False, x0=0):
    for _ in range(n):
        py = rng.uniform(y, H); sc = (0.4 + (py - y) / max(1, H - y)) * (2.5 if big else 1.0)
        px = rng.uniform(x0, W); rw, rh = rng.uniform(14, 36) * sc, rng.uniform(9, 22) * sc
        L.ellipse(px + rw * 0.2, py + rh * 0.5, rw, rh * 0.4, '#6A3A18', alpha=0.5)
        L.poly(ell_pts(px, py, rw, rh, rng.uniform(-0.3, 0.3), 16, 0.12, rng), mix(ICE, '#C8A880', rng.uniform(0.2, 0.6)), grad=0.45, light=LT)
    L.tag('rounded pebbles of water ice')


def drizzle(L, W, H, rng, n=60):
    for _ in range(n): x, y = rng.uniform(0, W), rng.uniform(0, H); L.stroke([(x, y), (x - 6, y + 40)], '#F4D8A8', 2, alpha=0.35)
    L.tag('methane drizzle')


def control_room(L, W, H, rng):
    """ESA's control room in Darmstadt, 2005: a big front screen wall, rows of desks, CRT and flat monitors, flags."""
    L.rect(0, 0, W, H * 0.62, '#2A3448', grad=0.25, light=LT, rough=0); L.tag('control room walls')
    L.rect(W * 0.05, H * 0.08, W * 0.95, H * 0.36, '#0E1424', rough=0)
    for i in range(4):
        for j in range(2):
            L.rect(W * (0.07 + i * 0.22), H * (0.1 + j * 0.13), W * (0.27 + i * 0.22), H * (0.21 + j * 0.13), rng.choice(['#1E4A8A', '#2A6A4A', '#3A3A6A', '#8A5A2A']), rough=0)
            [L.stroke([(W * (0.08 + i * 0.22), H * (0.12 + j * 0.13) + k * 10), (W * (0.2 + i * 0.22), H * (0.12 + j * 0.13) + k * 10)], '#BFD8FF', 2, alpha=0.5, smooth=False) for k in range(4)]
    L.tag('front screen wall'); L.tag('telemetry plots')
    L.rect(W * 0.4, H * 0.02, W * 0.6, H * 0.06, '#E8E8EC', rough=0); L.tag('mission clock')
    for k in range(6): L.rect(W * 0.02 + k * 40, H * 0.4, W * 0.02 + k * 40 + 30, H * 0.46, rng.choice(['#1E3A8A', '#C9302C', '#F4D03A', '#2A8A4A']), rough=0)
    L.tag('flags of the member states')
    L.rect(0, H * 0.62, W, H, '#3A4250', rough=0); L.tag('carpet floor')


def console(L, x0, x1, base, rng, n=4):
    L.rect(x0, base - 120, x1, base, '#C8CCD4', grad=0.3, light=LT, rough=0); L.rect(x0, base - 130, x1, base - 120, '#8A929E', rough=0)
    for k in range(n):
        mx = x0 + 30 + k * (x1 - x0 - 60) / n; L.rect(mx, base - 300, mx + 150, base - 160, '#1A1E26', rough=0); L.rect(mx + 10, base - 290, mx + 140, base - 170, rng.choice(['#1E4A8A', '#2A6A4A', '#2E2E4A']), rough=0)
        [L.stroke([(mx + 16, base - 280 + j * 16), (mx + 130, base - 280 + j * 16)], '#BFD8FF', 2, alpha=0.5, smooth=False) for j in range(5)]; L.rect(mx + 60, base - 160, mx + 90, base - 130, '#3A3A44', rough=0)
    L.tag('console desks'); L.tag('monitors'); L.tag('keyboards'); [L.rect(x0 + 40 + k * 200, base - 128, x0 + 160 + k * 200, base - 122, '#2A2A30', rough=0) for k in range(int((x1 - x0) / 200))]


def image_grid(L, x0, y0, x1, y1, rng, lost=0.0):
    cols, rows = 8, 6; w = (x1 - x0) / cols; h = (y1 - y0) / rows
    L.rect(x0 - 10, y0 - 10, x1 + 10, y1 + 10, '#0E1424', rough=0)
    for i in range(cols):
        for j in range(rows):
            gx, gy = x0 + i * w, y0 + j * h
            if rng.random() < lost: L.rect(gx + 3, gy + 3, gx + w - 3, gy + h - 3, '#2A2E3A', rough=0); L.stroke([(gx + 8, gy + 8), (gx + w - 8, gy + h - 8)], '#5A5E6A', 2, alpha=0.6, smooth=False)
            else:
                L.rect(gx + 3, gy + 3, gx + w - 3, gy + h - 3, rng.choice(['#B8703A', '#C88048', '#9A5A2A']), rough=0)
                for _ in range(3): L.ellipse(gx + rng.uniform(8, w - 8), gy + rng.uniform(h * 0.4, h - 6), rng.uniform(3, 7), rng.uniform(2, 5), ICE)
    L.tag('a grid of Huygens pictures')
