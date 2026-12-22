"""USS Nautilus (launched 21 Jan 1954, Groton, Connecticut) environment library, Level-2. A cold bright January morning at
the Electric Boat yard on the Thames River: slipway, hammerhead cranes, flag bunting, a crowd on stands; the long black
hull with its tall sail; a cutaway showing the reactor glowing; the 1955 night signal lamp; the green-black Arctic
underside of the pack ice with blue light leaking through cracks; and the museum berth today. Palette: hull black and
deck grey, bunting red-white-blue, river slate, reactor cyan, Arctic teal and ice white."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
HULL, HULL_L, DECK = '#1E2228', '#3A4048', '#5A6068'
ICE, ICE_D, ARC = '#E8F4F8', '#9AC8D8', '#0E3A48'


def csky(L, W, y1, rng, mode='day'):
    top, bot = {'day': ('#5A8AC0', '#E4EEF4'), 'night': ('#0A1020', '#2A3A58')}[mode]
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix(top, bot, (k / 79) ** 1.1), rough=0)
    if mode == 'night':
        for _ in range(90): L.ellipse(rng.uniform(0, W), rng.uniform(0, y1 * 0.8), 1.5, 1.5, '#F4F0E8', alpha=rng.uniform(0.3, 0.9))
        L.poly(ell_pts(W * 0.8, y1 * 0.2, 40, 40, 0, 20), '#F4F0D8'); L.tag('a winter moon')
    else:
        for _ in range(5):
            cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(180, 320)
            for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.22, w * 0.07, 0, 14, 0.15, rng), '#FFFFFF', alpha=0.7)
        L.tag('clouds')
    L.tag('Connecticut sky')


def far_shore(L, W, y, rng, night=False):
    for x in np.arange(-20, W + 40, 50): L.poly(ell_pts(x, y - rng.uniform(10, 40), 40, 40, 0, 12, 0.3, rng), '#3A4A3A' if not night else '#141C24')
    L.rect(-20, y - 10, W + 20, y + 4, '#4A5A48' if not night else '#141C24', rough=0)
    for x in (W * 0.2, W * 0.55, W * 0.8): L.rect(x, y - 60, x + 50, y - 10, '#E8E4DA' if not night else '#2A3040', rough=0); L.poly([(x - 6, y - 60), (x + 25, y - 85), (x + 56, y - 60)], '#6A3A2A' if not night else '#1A2030', smooth=False)
    L.tag('the far shore of New London'); L.tag('clapboard houses')


def river(L, W, y, H, rng, night=False):
    L.rect(-20, y, W + 20, H, '#4A6478' if not night else '#0E1824', rough=0, grad=0.3)
    for _ in range(40): x = rng.uniform(0, W); yy = rng.uniform(y + 10, H); L.stroke([(x, yy), (x + rng.uniform(30, 90), yy)], '#8AA8C0' if not night else '#3A5070', 2, alpha=0.6)
    L.tag('the Thames River')


def crane(L, x, base, h, rng):
    L.stroke([(x, base), (x, base - h)], '#C88A3A', 14); [L.stroke([(x - 10, base - k * 40), (x + 10, base - k * 40 - 30)], '#9A6A2A', 3) for k in range(int(h / 40))]
    L.rect(x - h * 0.4, base - h - 24, x + h * 0.55, base - h, '#C88A3A', rough=0); L.rect(x - h * 0.4, base - h - 50, x - h * 0.2, base - h - 24, '#9A6A2A', rough=0)
    L.stroke([(x + h * 0.45, base - h), (x + h * 0.45, base - h * 0.6)], '#3A3A40', 2); L.rect(x + h * 0.42, base - h * 0.6, x + h * 0.48, base - h * 0.56, '#3A3A40', rough=0)


def shed(L, x0, x1, base, h, rng):
    L.rect(x0, base - h, x1, base, '#8A8A90', grad=0.3, light=LT, rough=0); L.poly([(x0 - 10, base - h), ((x0 + x1) / 2, base - h * 1.25), (x1 + 10, base - h)], '#5A5A64', smooth=False)
    for x in np.arange(x0 + 20, x1 - 30, 50): L.rect(x, base - h * 0.8, x + 30, base - h * 0.5, '#B8C8D8', rough=0)
    L.rect(x0 + 10, base - h * 0.35, x1 - 10, base - h * 0.3, '#2A3A5A', rough=0)


def bunting(L, x0, x1, y, rng, n=24, sag=40):
    cols = ['#C9302C', '#F4F2EC', '#2A4A8A']
    pts = [(x0 + (x1 - x0) * t, y + sag * np.sin(np.pi * t)) for t in np.linspace(0, 1, n + 1)]
    L.stroke(pts, '#3A3A40', 2)
    for k in range(n):
        a, b = pts[k], pts[k + 1]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 28)
        L.poly([a, b, m], cols[k % 3], smooth=False)


def _rect(L, x0, y0, x1, y1, *a, **k):
    L.rect(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), *a, **k)


def sub(L, x, y, s, rng, f=1, wet=0.0, cut=0.0, glow=1.0, surfaced=True):
    """USS Nautilus side view: a long cigar hull, a tall sail with planes, a raked bow, and a cruciform tail with one screw."""
    pts = [(x - s * 1.0 * f, y), (x - s * 0.9 * f, y - s * 0.11), (x + s * 0.7 * f, y - s * 0.12), (x + s * 0.95 * f, y - s * 0.06), (x + s * 1.02 * f, y + s * 0.02), (x + s * 0.92 * f, y + s * 0.1), (x - s * 0.85 * f, y + s * 0.1)]
    L.poly(pts, HULL, grad=0.45, light=LT); outline(L, pts, max(1, s * 0.004), alpha=0.6)
    L.stroke([(x - s * 0.88 * f, y - s * 0.11), (x + s * 0.7 * f, y - s * 0.12)], HULL_L, max(2, s * 0.008), alpha=0.8)
    sail = [(x + s * 0.18 * f, y - s * 0.12), (x + s * 0.22 * f, y - s * 0.32), (x + s * 0.42 * f, y - s * 0.32), (x + s * 0.48 * f, y - s * 0.12)]
    L.poly(sail, HULL, grad=0.4, light=LT, smooth=False); L.stroke([(x + s * 0.3 * f, y - s * 0.32), (x + s * 0.3 * f, y - s * 0.42)], '#3A3A40', max(2, s * 0.006)); L.stroke([(x + s * 0.36 * f, y - s * 0.32), (x + s * 0.36 * f, y - s * 0.38)], '#3A3A40', max(2, s * 0.005))
    L.poly([(x + s * 0.2 * f, y - s * 0.24), (x + s * 0.06 * f, y - s * 0.23), (x + s * 0.2 * f, y - s * 0.21)], HULL_L, smooth=False)
    L.poly([(x - s * 0.92 * f, y), (x - s * 1.08 * f, y - s * 0.12), (x - s * 1.06 * f, y + s * 0.12)], HULL, smooth=False); L.poly(ell_pts(x - s * 1.1 * f, y, s * 0.015, s * 0.07, 0, 10), '#B8904A')
    L.stroke([(x - s * 0.3 * f, y + s * 0.02), (x + s * 0.8 * f, y + s * 0.0)], '#7A2A22', max(2, s * 0.02), alpha=0.6)   # red boot-top at the waterline
    if surfaced: L.stroke([(x + s * 0.24 * f, y - s * 0.3), (x + s * 0.4 * f, y - s * 0.3)], '#C8C8D0', max(1, s * 0.004)); _rect(L, x + s * 0.5 * f, y - s * 0.14, x + s * 0.53 * f, y - s * 0.12, '#F4F2EC', rough=0)
    if cut:
        _rect(L, x - s * 0.55 * f, y - s * 0.09, x - s * 0.05 * f, y + s * 0.08, '#2A3A44', alpha=cut, rough=0)
        for k in range(6): L.stroke([(x - s * (0.5 - k * 0.08) * f, y - s * 0.09), (x - s * (0.5 - k * 0.08) * f, y + s * 0.08)], '#5A6A74', 2, alpha=cut)
        L.poly(ell_pts(x - s * 0.3 * f, y, s * 0.07, s * 0.07, 0, 20), '#4AE8F4', alpha=cut); L.glow(x - s * 0.3 * f, y, s * 0.22 * glow, '#4AE8F4', 0.6 * cut)
        for a in (0, 1.05, 2.1): L.stroke([(x - s * 0.3 * f + np.cos(a + t) * s * 0.06 * np.cos(t * 2), y + np.sin(a + t) * s * 0.03) for t in np.linspace(0, 6.3, 30)], '#C8F8FF', 2, alpha=cut)
        _rect(L, x + s * 0.0 * f, y - s * 0.07, x + s * 0.15 * f, y + s * 0.06, '#E8C060', alpha=cut * 0.8, rough=0); _rect(L, x + s * 0.2 * f, y - s * 0.07, x + s * 0.6 * f, y + s * 0.06, '#9AB0C0', alpha=cut * 0.6, rough=0)
    if wet: [L.stroke([(x + rng.uniform(-s, s) * 0.9, y - s * 0.1), (x + rng.uniform(-s, s) * 0.9, y + s * 0.05)], '#8AB0C8', 1.5, alpha=wet * 0.5) for _ in range(12)]


def ways(L, x0, x1, y0, y1, rng):
    L.poly([(x0, y0), (x1, y1), (x1, y1 + 40), (x0, y0 + 40)], '#6A5A44', smooth=False)
    for k in range(14): t = k / 13; L.rect(x0 + (x1 - x0) * t - 6, y0 + (y1 - y0) * t, x0 + (x1 - x0) * t + 6, y0 + (y1 - y0) * t + 50, '#4A3A2A', rough=0)
    L.tag('the launching ways')


def stands(L, x0, x1, base, rng):
    for k in range(4): L.rect(x0 + k * 10, base - k * 40, x1, base - k * 40 + 8, '#8A7A60', rough=0)
    L.rect(x0 + (x1 - x0) * 0.4, base - 200, x0 + (x1 - x0) * 0.6, base - 150, '#F4F2EC', rough=0); bunting(L, x0, x1, base - 190, rng, 10, 20)


def ice_ceiling(L, W, y, rng, cracks=4):
    L.rect(-20, -20, W + 20, y, '#C8E4EC', rough=0, grad=0.3)
    pts = [(-20, y)] + [(x, y + rng.uniform(-20, 70)) for x in np.linspace(0, W, 26)] + [(W + 20, y), (W + 20, -20), (-20, -20)]
    L.poly(pts, '#9ACCDC', grad=0.3, light=LT)
    for _ in range(18): x = rng.uniform(0, W); L.poly([(x - 40, y), (x, y + rng.uniform(40, 140)), (x + 40, y)], '#7AB8CC', smooth=False)
    for k in range(cracks): x = rng.uniform(80, W - 80); L.rect(x, -20, x + rng.uniform(10, 30), y + 20, '#F4FCFF', alpha=0.9, rough=0); L.glow(x + 10, y, 120, '#E8FCFF', 0.4)
    L.tag('the underside of the Arctic pack ice'); L.tag('pressure ridges'); L.tag('cracks of daylight')


def arctic_water(L, W, H, rng):
    for k in range(80): L.rect(0, H * k / 80, W, H * (k + 1) / 80 + 3, mix('#3A8A9A', '#061820', (k / 79) ** 0.8), rough=0)
    L.tag('dark Arctic water')


def jelly(L, x, y, s):
    L.poly([(x + np.cos(a) * s, y + np.sin(a) * s * 0.6) for a in np.linspace(np.pi, 2 * np.pi, 14)], '#E8C8F4', alpha=0.55)
    for k in range(5): L.stroke([(x - s * 0.7 + k * s * 0.35, y), (x - s * 0.6 + k * s * 0.35, y + s * 1.4)], '#E8C8F4', 1.5, alpha=0.4)


def cod(L, x, y, s, f=1):
    L.poly(ell_pts(x, y, s, s * 0.3, 0, 14), '#8A9AA0', grad=0.4, light=LT); L.poly([(x - s * 0.9 * f, y), (x - s * 1.4 * f, y - s * 0.3), (x - s * 1.4 * f, y + s * 0.3)], '#7A8A90', smooth=False)


def signal_lamp(L, x, y, s, on=1.0):
    L.rect(x - s * 0.3, y - s * 0.3, x + s * 0.3, y + s * 0.3, '#3A3A40', grad=0.4, light=LT, rough=0); L.poly(ell_pts(x + s * 0.3, y, s * 0.08, s * 0.25, 0, 14), '#FFF4C8' if on else '#4A4A50')
    for k in range(4): L.stroke([(x - s * 0.2, y - s * 0.3 + k * s * 0.18), (x + s * 0.25, y - s * 0.3 + k * s * 0.18)], '#5A5A64', 2)
    if on: L.glow(x + s * 0.4, y, s * 2.2, '#FFF4C8', 0.6 * on); L.poly([(x + s * 0.35, y - s * 0.2), (x + s * 4, y - s * 0.9), (x + s * 4, y + s * 0.9), (x + s * 0.35, y + s * 0.2)], '#FFF4C8', alpha=0.25 * on, smooth=False)


def bottle(L, x, y, s, k=0):
    if k == 0:
        L.poly([(x - s * 0.12, y), (x + s * 0.12, y), (x + s * 0.12, y - s * 0.6), (x + s * 0.04, y - s * 0.8), (x + s * 0.04, y - s * 1.0), (x - s * 0.04, y - s * 1.0), (x - s * 0.04, y - s * 0.8), (x - s * 0.12, y - s * 0.6)], '#2A5A2A', grad=0.4, light=LT, smooth=False)
        L.rect(x - s * 0.12, y - s * 0.45, x + s * 0.12, y - s * 0.25, '#F4E8C8', rough=0); L.stroke([(x - s * 0.08, y - s * 0.55), (x - s * 0.08, y - s * 0.1)], '#FFFFFF', 2, alpha=0.5)
        L.stroke([(x, y - s * 1.0), (x + s * 0.3, y - s * 1.4)], '#C9302C', 4); L.stroke([(x, y - s * 1.0), (x - s * 0.2, y - s * 1.35)], '#2A4A8A', 4)
    else:
        for j in range(14): a = j * 0.45; L.poly([(x + np.cos(a) * s * 0.2 * k, y + np.sin(a) * s * 0.2 * k), (x + np.cos(a + 0.1) * s * 0.4 * k, y + np.sin(a + 0.1) * s * 0.4 * k), (x + np.cos(a - 0.1) * s * 0.35 * k, y + np.sin(a - 0.1) * s * 0.35 * k)], '#4A8A4A', alpha=0.8, smooth=False)
        for j in range(16): a = j * 0.39; L.poly(ell_pts(x + np.cos(a) * s * 0.3 * k, y + np.sin(a) * s * 0.3 * k, s * 0.08, s * 0.08, 0, 10), '#FFF8E8', alpha=0.85)
        L.poly(ell_pts(x, y, s * 0.25 * k, s * 0.2 * k, 0, 16), '#FFFFFF', alpha=0.7)
