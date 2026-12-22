"""First transcontinental telephone call (25 Jan 1915) environment library, Level-2. AT&T's New York office at
15 Dey Street: dark panelled room, tall windows over a winter Manhattan, a desk with a candlestick telephone, officials
and reporters; Watson's room in San Francisco with the bay and hills behind; and the line itself, poles and wires
crossing plains, deserts and the Rockies. Palette: walnut and brass, Manhattan grey, San Francisco gold, telegraph-pole
brown, copper wire orange, desert ochre."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
WALNUT, BRASS, COPPER = '#5A3A24', '#D8A84A', '#D8803A'


def sky(L, W, y1, rng, top='#6A8AB0', bot='#E8ECEC'):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix(top, bot, (k / 79) ** 1.1), rough=0)
    for _ in range(5):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(180, 320)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.22, w * 0.07, 0, 14, 0.15, rng), '#FFFFFF', alpha=0.6)
    L.tag('sky'); L.tag('clouds')


def office(L, W, H, rng, city='ny'):
    L.rect(0, 0, W, H, '#6A4A30', grad=0.25, light=LT, rough=0)
    for x in np.arange(0, W, 200): L.rect(x + 10, H * 0.5, x + 190, H * 0.75, WALNUT, rough=0); L.rect(x + 25, H * 0.53, x + 175, H * 0.72, shade(WALNUT, 0.2), alpha=0.5, rough=0)
    L.tag('walnut panelling')
    for wx in (W * 0.1, W * 0.62):
        L.rect(wx, H * 0.08, wx + W * 0.28, H * 0.45, '#2A2A30', rough=0)
        if city == 'ny':
            L.rect(wx + 6, H * 0.08 + 6, wx + W * 0.28 - 6, H * 0.45 - 6, '#B8C4D0', rough=0)
            for k in range(6): bx = wx + 10 + k * W * 0.045; L.rect(bx, H * (0.2 + 0.03 * (k % 3)), bx + W * 0.035, H * 0.45 - 6, mix('#6A7080', '#8A90A0', k / 5), rough=0)
        else:
            L.rect(wx + 6, H * 0.08 + 6, wx + W * 0.28 - 6, H * 0.45 - 6, '#F4D8A8', rough=0); L.poly([(wx + 6, H * 0.34), (wx + W * 0.14, H * 0.24), (wx + W * 0.28 - 6, H * 0.32), (wx + W * 0.28 - 6, H * 0.45 - 6), (wx + 6, H * 0.45 - 6)], '#8A9A6A'); L.rect(wx + 6, H * 0.4, wx + W * 0.28 - 6, H * 0.45 - 6, '#4A7AA0', rough=0)
        L.stroke([(wx + W * 0.14, H * 0.08), (wx + W * 0.14, H * 0.45)], '#2A2A30', 6); L.stroke([(wx, H * 0.26), (wx + W * 0.28, H * 0.26)], '#2A2A30', 6)
    L.tag('tall windows'); L.tag('the city outside' if city == 'ny' else 'the bay outside')
    L.rect(W * 0.42, H * 0.1, W * 0.58, H * 0.32, '#C8A048', grad=0.3, light=LT, rough=0); L.rect(W * 0.43, H * 0.11, W * 0.57, H * 0.31, '#3A4A3A', rough=0); L.tag('a framed map of the line')
    L.stroke([(W * 0.44, H * 0.2), (W * 0.5, H * 0.18), (W * 0.56, H * 0.21)], COPPER, 4)
    L.poly(ell_pts(W * 0.5, H * 0.04, 60, 20, 0, 14), BRASS); L.stroke([(W * 0.5, 0), (W * 0.5, H * 0.03)], '#2A2A30', 3); L.tag('a brass light fitting')


def candlestick(L, x, base, s, lift=0.0):
    L.poly(ell_pts(x, base, s * 0.3, s * 0.08, 0, 20), '#1A1A1E', grad=0.4, light=LT); L.rect(x - s * 0.04, base - s * 1.0, x + s * 0.04, base, '#1A1A1E', grad=0.4, light=LT, rough=0)
    L.poly([(x - s * 0.14, base - s * 1.0), (x + s * 0.14, base - s * 1.0), (x + s * 0.2, base - s * 1.18), (x - s * 0.2, base - s * 1.18)], '#1A1A1E', smooth=False); L.poly(ell_pts(x, base - s * 1.18, s * 0.2, s * 0.06, 0, 14), '#3A3A40')
    L.stroke([(x + s * 0.04, base - s * 0.75), (x + s * 0.2, base - s * 0.8)], '#1A1A1E', 3)
    if not lift: L.poly([(x + s * 0.2, base - s * 0.9), (x + s * 0.3, base - s * 0.9), (x + s * 0.28, base - s * 0.6), (x + s * 0.22, base - s * 0.6)], '#1A1A1E', smooth=False)
    L.stroke([(x, base), (x - s * 0.5, base + s * 0.05), (x - s * 0.9, base + s * 0.02)], '#3A2A1E', 2)


def earpiece(L, x, y, s):
    L.poly([(x - s * 0.1, y - s * 0.4), (x + s * 0.1, y - s * 0.4), (x + s * 0.08, y), (x - s * 0.08, y)], '#1A1A1E', grad=0.4, light=LT, smooth=False); L.poly(ell_pts(x, y - s * 0.4, s * 0.2, s * 0.08, 0, 14), '#2A2A30')
    L.stroke([(x, y), (x + s * 0.1, y + s * 0.4), (x - s * 0.2, y + s * 0.8)], '#3A2A1E', 2)


def desk(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, WALNUT, grad=0.3, light=LT, rough=0); L.stroke([(-20, y), (W + 20, y)], shade(WALNUT, 0.4), 4)
    L.tag('a walnut desk')


def poles(L, x0, x1, base, h, rng, n=8, wires=4, col='#6A4A30', persp=0.0):
    xs = np.linspace(x0, x1, n); tops = []
    for k, x in enumerate(xs):
        sc = 1 - persp * k / max(1, n - 1); hh = h * sc; b = base - persp * k / max(1, n - 1) * h * 0.3
        L.stroke([(x, b), (x, b - hh)], col, max(2, 8 * sc)); L.stroke([(x - 30 * sc, b - hh * 0.95), (x + 30 * sc, b - hh * 0.95)], col, max(2, 5 * sc))
        tops.append((x, b - hh * 0.95, sc))
    for w in range(wires):
        off = -24 + w * 16
        for (xa, ya, sa), (xb, yb, sb) in zip(tops[:-1], tops[1:]):
            L.stroke([(xa + off * sa + t * ((xb + off * sb) - (xa + off * sa)), ya + t * (yb - ya) + 14 * np.sin(np.pi * t) * sa) for t in np.linspace(0, 1, 10)], COPPER, 1.5, alpha=0.8)


def desert(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#D8B080', rough=0, grad=0.3)
    for _ in range(40): x = rng.uniform(0, W); yy = rng.uniform(y + 20, H); L.poly(ell_pts(x, yy, rng.uniform(10, 26), rng.uniform(6, 14), 0, 10, 0.3, rng), '#8A9A5A')
    L.tag('sagebrush desert')


def mesas(L, W, y, rng):
    for x in (W * 0.15, W * 0.6, W * 0.9): L.poly([(x - 140, y), (x - 110, y - 160), (x + 110, y - 170), (x + 150, y)], '#B86A4A', grad=0.3, light=LT, smooth=False)
    L.tag('red mesas')


def rockies(L, W, y, rng):
    L.poly([(-20, y)] + [(x, y - 400 - 200 * abs(np.sin(x / W * 7)) - rng.uniform(0, 60)) for x in np.linspace(0, W, 22)] + [(W + 20, y)], '#6A7A90', smooth=False)
    for x in np.linspace(40, W, 11): L.poly([(x - 50, y - 420), (x, y - 560 - rng.uniform(0, 60)), (x + 50, y - 420)], '#F4F6F8', alpha=0.85, smooth=False)
    L.tag('the Rocky Mountains'); L.tag('snowy peaks')


def lineman(L, x, y, s):
    L.rect(x - s * 0.15, y - s * 0.5, x + s * 0.15, y, '#3A4A6A', rough=0); L.poly(ell_pts(x, y - s * 0.62, s * 0.12, s * 0.12, 0, 12), '#E0A07A'); L.poly(ell_pts(x, y - s * 0.72, s * 0.15, s * 0.05, 0, 12), '#6A5A44')
    L.stroke([(x - s * 0.15, y - s * 0.4), (x - s * 0.4, y - s * 0.6)], '#3A4A6A', max(2, s * 0.08)); L.stroke([(x, y), (x - s * 0.1, y + s * 0.5)], '#3A3A44', max(2, s * 0.1)); L.stroke([(x, y), (x + s * 0.15, y + s * 0.5)], '#3A3A44', max(2, s * 0.1))


def wire_spool(L, x, base, s):
    L.poly(ell_pts(x, base - s * 0.5, s * 0.5, s * 0.5, 0, 24), WALNUT, grad=0.4, light=LT); L.poly(ell_pts(x, base - s * 0.5, s * 0.38, s * 0.38, 0, 22), COPPER, grad=0.4, light=LT); L.poly(ell_pts(x, base - s * 0.5, s * 0.08, s * 0.08, 0, 12), '#2A2A30')
    for k in range(6): L.stroke([(x + np.cos(a) * s * 0.38, base - s * 0.5 + np.sin(a) * s * 0.38) for a in np.linspace(k, k + 0.6, 6)], '#F4A860', 2, alpha=0.6)


def map_us(L, x, y, w, rng, prog=1.0):
    pts = [(0.02, 0.06), (0.1, 0.03), (0.3, 0.05), (0.52, 0.06), (0.6, 0.1), (0.68, 0.08), (0.78, 0.12), (0.88, 0.05), (0.96, 0.02), (0.98, 0.1), (0.9, 0.2), (0.88, 0.3), (0.82, 0.38), (0.84, 0.5), (0.8, 0.55), (0.72, 0.46), (0.62, 0.48), (0.5, 0.5), (0.46, 0.6), (0.4, 0.52), (0.3, 0.46), (0.2, 0.44), (0.1, 0.36), (0.04, 0.28), (0.0, 0.16)]
    L.poly([(x + px * w, y + py * w) for px, py in pts], '#C8B888', grad=0.3, light=LT); outline(L, [(x + px * w, y + py * w) for px, py in pts], 3, alpha=0.6)
    a, b = (x + 0.9 * w, y + 0.16 * w), (x + 0.04 * w, y + 0.26 * w)
    L.poly(ell_pts(*a, 10, 10, 0, 10), '#C9302C'); L.poly(ell_pts(*b, 10, 10, 0, 10), '#C9302C')
    n = int(30 * prog); [L.ellipse(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - 0.05 * w * np.sin(np.pi * t), 4, 4, COPPER) for t in np.linspace(0, prog, max(1, n))]
