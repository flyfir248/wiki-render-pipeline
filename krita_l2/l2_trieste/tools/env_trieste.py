"""Bathyscaphe Trieste (Challenger Deep, 23 Jan 1960) environment library, Level-2. A grey, choppy Pacific over the
Mariana Trench with the escort ship and a rubber boat; Trieste on the surface, a long grey float with a little conning
tower and the steel sphere slung underneath; a cutaway of the float's gasoline tanks; the descent from sunlit blue
through twilight to total black with marine snow and glowing creatures; the cramped sphere with its single cone window;
the cracked outer window; and the pale ooze of the seabed lit by one lamp. Palette: Pacific slate, float grey and
white, sphere steel, gasoline amber, abyss navy to black, ooze cream."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
FLOAT, FLOAT_D, STEEL = '#7E868E', '#4A5058', '#5A6470'
GAS, OOZE = '#E8B040', '#D8CCAA'


def psky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#7A8A9A', '#D8DCDC', (k / 79) ** 1.1), rough=0)
    for _ in range(7):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.6), rng.uniform(200, 360)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.24, w * 0.08, 0, 14, 0.15, rng), '#9AA4AC', alpha=0.6)
    L.tag('overcast Pacific sky'); L.tag('rain clouds')


def sea(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#3A5A6A', rough=0, grad=0.3)
    for _ in range(90): x = rng.uniform(0, W); yy = rng.uniform(y, H); L.poly([(x - 30, yy), (x, yy - rng.uniform(6, 16)), (x + 30, yy)], rng.choice(['#5A7A8A', '#2A4A5A', '#E8F0F0']), alpha=0.7, smooth=False)
    L.tag('a choppy Pacific swell'); L.tag('whitecaps')


def escort(L, x, base, s, rng):
    L.poly([(x - s, base - s * 0.1), (x + s * 0.9, base - s * 0.1), (x + s, base - s * 0.25), (x - s * 1.05, base - s * 0.25)], '#5A6470', grad=0.3, light=LT, smooth=False)
    L.rect(x - s * 0.3, base - s * 0.5, x + s * 0.3, base - s * 0.25, '#C8CCD0', rough=0); L.rect(x - s * 0.1, base - s * 0.75, x + s * 0.05, base - s * 0.5, '#3A3A40', rough=0)
    L.stroke([(x + s * 0.4, base - s * 0.25), (x + s * 0.4, base - s * 0.9)], '#3A3A40', 3); L.stroke([(x - s * 0.6, base - s * 0.25), (x - s * 0.6, base - s * 0.7)], '#3A3A40', 3)
    L.tag('the escort ship USS Wandank')


def trieste(L, x, y, s, rng, cut=0.0, lamp=0.0, surfaced=True):
    """Float 15 m long, grey with a white top, conning tower amidships; sphere slung below; ballast silos."""
    pts = [(x - s, y), (x - s * 0.9, y - s * 0.16), (x + s * 0.85, y - s * 0.16), (x + s * 1.0, y - s * 0.02), (x + s * 0.9, y + s * 0.14), (x - s * 0.9, y + s * 0.14)]
    L.poly(pts, FLOAT, grad=0.45, light=LT); outline(L, pts, max(1, s * 0.004), alpha=0.6); L.stroke([(x - s * 0.9, y - s * 0.15), (x + s * 0.85, y - s * 0.15)], '#D8DCDC', max(2, s * 0.008))
    L.rect(x - s * 0.1, y - s * 0.38, x + s * 0.12, y - s * 0.16, FLOAT_D, grad=0.4, light=LT, rough=0); L.rect(x - s * 0.12, y - s * 0.4, x + s * 0.14, y - s * 0.37, '#3A3A40', rough=0); L.stroke([(x, y - s * 0.4), (x, y - s * 0.55)], '#3A3A40', 2)
    L.stroke([(x - s * 0.95, y - s * 0.05), (x - s * 1.1, y - s * 0.2)], '#3A3A40', 3); L.poly([(x - s * 1.1, y - s * 0.2), (x - s * 1.15, y - s * 0.32), (x - s * 1.02, y - s * 0.25)], '#C9302C', smooth=False)
    for dx in (-0.35, 0.35): L.rect(x + s * dx - s * 0.06, y + s * 0.14, x + s * dx + s * 0.06, y + s * 0.3, FLOAT_D, rough=0)   # shot ballast silos
    L.stroke([(x - s * 0.08, y + s * 0.14), (x - s * 0.08, y + s * 0.24)], '#3A3A40', 4); L.stroke([(x + s * 0.08, y + s * 0.14), (x + s * 0.08, y + s * 0.24)], '#3A3A40', 4)
    L.poly(ell_pts(x, y + s * 0.34, s * 0.13, s * 0.13, 0, 28), STEEL, grad=0.55, light=LT); outline(L, ell_pts(x, y + s * 0.34, s * 0.13, s * 0.13, 0, 28), max(1, s * 0.004), alpha=0.6)
    L.poly(ell_pts(x - s * 0.1, y + s * 0.34, s * 0.025, s * 0.025, 0, 12), '#2A3A44'); L.poly(ell_pts(x - s * 0.105, y + s * 0.335, s * 0.01, s * 0.01, 0, 8), '#8AD0E8')
    if lamp: L.poly([(x - s * 0.12, y + s * 0.4), (x - s * 0.6, y + s * 1.4), (x + s * 0.2, y + s * 1.4)], '#FFF4C8', alpha=0.25 * lamp, smooth=False); L.glow(x - s * 0.12, y + s * 0.42, s * 0.15, '#FFF4C8', 0.6 * lamp)
    if cut:
        for k in range(6):
            cx = x - s * 0.75 + k * s * 0.3
            if abs(cx - x) < s * 0.1: continue
            L.rect(cx - s * 0.12, y - s * 0.12, cx + s * 0.12, y + s * 0.11, GAS, alpha=cut * 0.85, rough=0); L.stroke([(cx - s * 0.12, y - s * 0.02), (cx + s * 0.12, y - s * 0.02)], '#F8D888', 2, alpha=cut)
        L.tag('gasoline tanks')


def depth_water(L, W, H, rng, depth=0.0):
    """depth 0 surface blue to 1 abyss black."""
    top = mix('#3A8AB0', '#020408', min(1, depth * 1.2)); bot = mix('#0A3A5A', '#000002', depth)
    for k in range(80): L.rect(0, H * k / 80, W, H * (k + 1) / 80 + 3, mix(top, bot, k / 79), rough=0)
    if depth < 0.4: [L.poly([(x, 0), (x + 60, 0), (x + 180, H * 0.5), (x + 110, H * 0.5)], '#8AD0E8', alpha=0.12 * (1 - depth * 2), smooth=False) for x in rng.uniform(0, W, 4)]


def marine_snow(L, W, H, rng, n=120):
    for _ in range(n): L.ellipse(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1.5, 4), rng.uniform(1.5, 4), '#E8E4D8', alpha=rng.uniform(0.3, 0.8))


def glowfish(L, x, y, s, rng, col='#4AE8F4'):
    L.poly(ell_pts(x, y, s, s * 0.35, 0, 14), '#1A2A34'); [L.ellipse(x - s * 0.7 + k * s * 0.25, y + s * 0.15, s * 0.06, s * 0.06, col) for k in range(6)]
    L.stroke([(x + s * 0.8, y - s * 0.2), (x + s * 1.3, y - s * 0.8)], '#1A2A34', 2); L.ellipse(x + s * 1.3, y - s * 0.8, s * 0.1, s * 0.1, col); L.glow(x + s * 1.3, y - s * 0.8, s * 0.6, col, 0.5)


def jelly(L, x, y, s, col='#E86AF4'):
    L.poly([(x + np.cos(a) * s, y + np.sin(a) * s * 0.6) for a in np.linspace(np.pi, 2 * np.pi, 14)], col, alpha=0.5); L.glow(x, y - s * 0.2, s * 1.2, col, 0.35)
    for k in range(6): L.stroke([(x - s * 0.8 + k * s * 0.32, y), (x - s * 0.7 + k * s * 0.32, y + s * 1.6)], col, 1.5, alpha=0.4)


def sphere_inside(L, W, H, rng):
    L.rect(0, 0, W, H, '#2A3038', rough=0)
    for k in range(10): L.poly(ell_pts(W * 0.5, H * 0.5, W * (0.9 - k * 0.04), H * (0.7 - k * 0.03), 0, 40), mix('#3A4450', '#1A2028', k / 9), alpha=0.4)
    L.tag('inside the steel sphere'); L.tag('curved steel walls')
    for k in range(14): L.poly(ell_pts(W * 0.5 + np.cos(k * 0.45) * W * 0.42, H * 0.5 + np.sin(k * 0.45) * H * 0.33, 8, 8, 0, 8), '#8A949E')
    L.tag('rivets'); L.rect(W * 0.08, H * 0.2, W * 0.28, H * 0.42, '#3A4048', rough=0); [L.poly(ell_pts(W * 0.13 + j * W * 0.07, H * 0.28, 18, 18, 0, 14), '#E8E4D8') for j in range(3)]; L.tag('depth gauges')
    L.stroke([(W * 0.7, H * 0.1), (W * 0.9, H * 0.4)], '#C88A3A', 6); L.stroke([(W * 0.72, H * 0.12), (W * 0.95, H * 0.3)], '#3A6AC8', 6); L.tag('cables')


def window(L, x, y, r, rng, crack=0.0, dark=1.0):
    L.poly(ell_pts(x, y, r * 1.3, r * 1.3, 0, 30), '#5A646E', grad=0.4, light=LT); L.poly(ell_pts(x, y, r, r, 0, 28), mix('#1A4A6A', '#02060A', dark))
    if crack:
        for k in range(7):
            a = rng.uniform(0, 6.3); p = [(x + np.cos(a) * r * 0.1, y + np.sin(a) * r * 0.1)]
            for j in range(4): a += rng.uniform(-0.5, 0.5); p.append((p[-1][0] + np.cos(a) * r * 0.25 * crack, p[-1][1] + np.sin(a) * r * 0.25 * crack))
            L.stroke(p, '#E8F4FF', 2, alpha=0.8)
    L.poly(ell_pts(x - r * 0.35, y - r * 0.35, r * 0.2, r * 0.1, -0.6, 10), '#FFFFFF', alpha=0.25)


def seabed(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, OOZE, rough=0, grad=0.4)
    for _ in range(60): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(20, 60), rng.uniform(4, 10), 0, 10), rng.choice(['#C8BC9A', '#E8DCC0', '#B8AC8A']), alpha=0.6)
    for _ in range(12): x = rng.uniform(0, W); yy = rng.uniform(y, H); L.stroke([(x, yy), (x + 20, yy - 6), (x + 40, yy)], '#A89A7A', 2)
    L.tag('diatom ooze'); L.tag('tracks in the ooze')


def flatfish(L, x, y, s, alpha=0.8):
    L.poly(ell_pts(x, y, s, s * 0.4, 0, 18), '#E8DCC0', alpha=alpha); L.poly([(x - s * 0.95, y), (x - s * 1.4, y - s * 0.3), (x - s * 1.4, y + s * 0.3)], '#E8DCC0', alpha=alpha, smooth=False)
    L.ellipse(x + s * 0.5, y - s * 0.12, s * 0.06, s * 0.06, '#1A1A1E', alpha=alpha); L.ellipse(x + s * 0.6, y - s * 0.05, s * 0.06, s * 0.06, '#1A1A1E', alpha=alpha)


def silt_cloud(L, x, y, s, rng, n=12):
    for _ in range(n): L.poly(ell_pts(x + rng.uniform(-s, s), y + rng.uniform(-s * 0.4, s * 0.2), rng.uniform(s * 0.2, s * 0.5), rng.uniform(s * 0.1, s * 0.25), 0, 14, 0.2, rng), '#D8CCAA', alpha=0.5)
