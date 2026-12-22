"""Cook crosses the Antarctic Circle (17 Jan 1773) environment library, Level-2. The Southern Ocean in summer:
leaden sky, low sun, grey-green swell, pack ice and towering tabular icebergs; HMS Resolution and Adventure, three-masted
ships under reefed sails; the frosted deck with rigging, a capstan, a binnacle and the masthead lookout; Cook's chart
table with a sextant and a chronometer; and the hidden Antarctic coast with glaciers, penguins and seals. Palette:
ice white and cyan, sea slate, sail canvas, hull ochre and black, polar sun gold."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
SEA, SEA_D = '#4A6470', '#2A3E48'
ICE, ICE_S, ICE_D = '#F4F8FA', '#BFE0EC', '#7AA8C0'
CANVAS = '#E8DCC0'
HULL, HULL_D = '#C89A4A', '#1E1A18'
WOOD, WOOD_D = '#8A6A44', '#5A4228'
GOLD = '#E0B048'


def psky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#6A7A8A', '#E8E4D8', (k / 79) ** 1.4), rough=0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.55), rng.uniform(220, 380)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.26, w * 0.07, 0, 14, 0.15, rng), '#D8DCE0', alpha=0.6)
    L.ellipse(W * 0.2, y1 * 0.82, 40, 40, '#FFF0C8'); L.poly(ell_pts(W * 0.2, y1 * 0.82, 160, 80, 0, 16), '#FFE8B0', alpha=0.25)
    L.tag('polar summer sky'); L.tag('low midnight sun'); L.tag('clouds')


def ocean(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, SEA, rough=0, grad=0.3)
    for _ in range(160):
        wy = rng.uniform(y, H); sc = 0.3 + (wy - y) / max(1, H - y); wx = rng.uniform(0, W)
        L.stroke([(wx - 40 * sc, wy), (wx, wy - 6 * sc), (wx + 40 * sc, wy)], rng.choice(['#6A8A98', '#E8F0F4', SEA_D]), max(2, 4 * sc), alpha=0.6)
    L.tag('grey-green swell'); L.tag('whitecaps')


def floes(L, W, y, H, rng, n=30):
    for _ in range(n):
        fy = rng.uniform(y, H); sc = 0.3 + (fy - y) / max(1, H - y); fx = rng.uniform(0, W)
        L.poly(ell_pts(fx, fy, rng.uniform(40, 120) * sc, rng.uniform(10, 26) * sc, 0, 10, 0.3, rng), ICE, grad=0.3, light=LT); L.ellipse(fx + 10, fy + 8 * sc, 50 * sc, 6 * sc, ICE_D, alpha=0.5)
    L.tag('pack ice floes')


def iceberg(L, x, base, w, h, rng, tabular=True):
    if tabular: pts = [(x - w, base), (x - w * 0.96, base - h), (x + w * 0.94, base - h * 1.02), (x + w, base)]
    else: pts = [(x - w, base)] + [(x - w + t * 2 * w, base - h * (0.4 + 0.6 * np.sin(t * 3.14)) * rng.uniform(0.8, 1.1)) for t in np.linspace(0.1, 0.9, 7)] + [(x + w, base)]
    L.poly(pts, ICE, grad=0.45, light=LT, smooth=not tabular)
    L.poly([(x + w * 0.2, base), (x + w * 0.3, base - h * 0.9), (x + w, base - h * 0.95 if tabular else base - h * 0.3), (x + w, base)], ICE_S, alpha=0.7, smooth=False)
    for k in range(4): L.stroke([(x - w * 0.8 + k * w * 0.45, base - h * 0.95), (x - w * 0.75 + k * w * 0.45, base - h * 0.2)], ICE_D, 2, alpha=0.4)
    L.poly([(x - w, base), (x + w, base), (x + w * 0.8, base + h * 0.25), (x - w * 0.8, base + h * 0.25)], '#5A8A9A', alpha=0.35, smooth=False)
    L.tag('a tabular iceberg' if tabular else 'a pinnacle iceberg')


def ship(L, x, base, s, rng, roll=0.0, f=1, frost=0.0):
    """A three-masted 1770s ship (ex-collier, like Resolution): bluff ochre-and-black hull, reefed sails."""
    c, sn = np.cos(roll), np.sin(roll)
    R = lambda a, b: (x + f * (a * c - b * sn), base - (a * sn + b * c))
    L.poly([R(-s, s * 0.05), R(-s * 1.05, s * 0.32), R(s * 0.9, s * 0.34), R(s * 1.1, s * 0.2), R(s * 0.95, s * 0.02)], HULL_D, grad=0.3, light=LT, smooth=False)
    L.poly([R(-s, s * 0.22), R(-s * 1.05, s * 0.32), R(s * 0.9, s * 0.34), R(s * 1.0, s * 0.25)], HULL, smooth=False); L.tag('bluff ochre-and-black hull')
    for mx, mh in ((-0.55, 1.5), (0.05, 1.8), (0.6, 1.4)):
        L.stroke([R(s * mx, s * 0.34), R(s * mx, s * (0.34 + mh))], WOOD_D, max(3, s * 0.03))
        for j, (yy, ww) in enumerate(((0.6, 0.38), (1.0, 0.3), (1.35, 0.22))):
            if yy > mh: continue
            L.poly([R(s * (mx - ww), s * (0.34 + yy)), R(s * (mx + ww), s * (0.34 + yy)), R(s * (mx + ww * 0.95), s * (0.34 + yy - 0.3)), R(s * (mx - ww * 0.95), s * (0.34 + yy - 0.3))], mix(CANVAS, ICE, frost), grad=0.3, light=LT, smooth=False)
            L.stroke([R(s * (mx - ww), s * (0.34 + yy)), R(s * (mx + ww), s * (0.34 + yy))], WOOD_D, 2)
    L.tag('reefed square sails'); L.tag('three masts')
    L.stroke([R(s * 1.0, s * 0.3), R(s * 1.5, s * 0.6)], WOOD_D, max(2, s * 0.02)); L.poly([R(s * 0.65, s * 1.2), R(s * 1.45, s * 0.6), R(s * 0.65, s * 0.5)], mix(CANVAS, ICE, frost), alpha=0.9, smooth=False); L.tag('jib and bowsprit')
    for mx in (-0.55, 0.05, 0.6): L.stroke([R(s * mx, s * 1.5), R(s * (mx - 0.45), s * 0.34)], '#3A3028', 1, alpha=0.7); L.stroke([R(s * mx, s * 1.5), R(s * (mx + 0.45), s * 0.34)], '#3A3028', 1, alpha=0.7)
    L.tag('rigging'); L.stroke([R(-s * 0.98, s * 0.35), R(-s * 0.98, s * 0.75)], WOOD_D, 2); L.poly([R(-s * 0.98, s * 0.75), R(-s * 0.7, s * 0.7), R(-s * 0.98, s * 0.62)], '#C8302C', smooth=False); L.tag('red ensign')


def penguin(L, x, base, s, f=1):
    L.poly(ell_pts(x, base - s * 0.5, s * 0.22, s * 0.5, 0, 16), '#1A1A22', grad=0.3, light=LT); L.poly(ell_pts(x + f * s * 0.06, base - s * 0.45, s * 0.14, s * 0.4, 0, 14), '#F4F4F0')
    L.poly(ell_pts(x, base - s * 1.0, s * 0.14, s * 0.13, 0, 12), '#1A1A22'); L.poly([(x + f * s * 0.12, base - s * 1.0), (x + f * s * 0.3, base - s * 0.96), (x + f * s * 0.12, base - s * 0.94)], '#E8902A', smooth=False)
    L.ellipse(x + f * s * 0.05, base - s * 0.9, s * 0.06, s * 0.04, '#F4C83A')


def albatross(L, x, y, s):
    L.stroke([(x - s, y + s * 0.1), (x - s * 0.4, y - s * 0.08), (x, y), (x + s * 0.4, y - s * 0.08), (x + s, y + s * 0.1)], '#F4F4F0', max(3, s * 0.08)); L.stroke([(x - s, y + s * 0.1), (x - s * 0.7, y)], '#2A2A30', max(3, s * 0.08)); L.stroke([(x + s, y + s * 0.1), (x + s * 0.7, y)], '#2A2A30', max(3, s * 0.08))
    L.tag('a wandering albatross')


def spout(L, x, y, s):
    for k in range(6): L.poly(ell_pts(x + (k - 3) * s * 0.1, y - s * (0.4 + k * 0.1), s * 0.12, s * 0.18, 0, 10), '#F4F8FA', alpha=0.5)
    L.ellipse(x, y, s * 0.4, s * 0.06, '#2A3038'); L.tag('a whale spouting')


def deck(L, W, y, H, rng, frost=0.4):
    L.rect(-20, y, W + 20, H, WOOD, rough=0, grad=0.3); [L.stroke([(-20, y + k * 30), (W + 20, y + k * 30)], WOOD_D, 2, alpha=0.5, smooth=False) for k in range(int((H - y) / 30))]; L.tag('deck planks')
    for _ in range(int(60 * frost)): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(20, 70), rng.uniform(4, 10), ICE, alpha=0.6)
    L.tag('frost on the deck')
    L.rect(-20, y - 70, W + 20, y, WOOD_D, rough=0); L.tag('bulwark rail')
    L.poly(ell_pts(W * 0.3, y + 120, 60, 24, 0, 14), WOOD_D); L.rect(W * 0.3 - 40, y + 20, W * 0.3 + 40, y + 120, WOOD, rough=0); [L.stroke([(W * 0.3, y + 70), (W * 0.3 + np.cos(a) * 90, y + 70 + np.sin(a) * 20)], WOOD_D, 6) for a in np.linspace(0, 6.28, 7)]; L.tag('a capstan')
    L.rect(W * 0.75, y + 40, W * 0.85, y + 160, '#C8A048', rough=0); L.poly(ell_pts(W * 0.8, y + 40, 50, 20, 0, 12), '#E8D8A8'); L.tag('the binnacle')
    for k in range(4): L.stroke([(W * (0.1 + k * 0.25), y - 70), (W * (0.2 + k * 0.25), 0)], '#3A3028', 3, alpha=0.8)
    L.tag('shrouds and ratlines'); L.poly(ell_pts(W * 0.55, y + 200, 50, 30, 0, 14), '#8A7A5A'); L.tag('coiled rope')


def chart_table(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, WOOD, rough=0, grad=0.3); L.tag('the chart table')
    L.rect(100, y - 30, 700, y + 160, '#E8DCC0', rough=0); [L.stroke([(120, y + k * 20), (680, y + k * 22)], '#7A9AB0', 2, alpha=0.6) for k in range(7)]; L.stroke([(200, y - 10), (300, y + 60), (420, y + 30), (560, y + 120)], '#C9302C', 3); L.tag('a chart with his route in red')
    L.poly([(800, y + 60), (900, y - 40), (1000, y + 60)], GOLD, alpha=0.0, smooth=False); L.stroke([(800, y + 60), (900, y - 40), (1000, y + 60)], '#C8A048', 6); L.poly(ell_pts(900, y + 60, 100, 20, 3.14, 12), '#C8A048', alpha=0.6); L.tag('a brass sextant')
    L.rect(1050, y - 20, 1200, y + 90, WOOD_D, rough=0); L.ellipse(1125, y + 30, 50, 50, '#F4F0E8'); L.stroke([(1125, y + 30), (1125, y)], '#1A1A1E', 3); L.tag('a marine chronometer')
    L.rect(30, y - 80, 70, y, '#E8D8A8', rough=0); L.ellipse(50, y - 90, 12, 18, '#FFD890'); L.tag('a candle lantern'); L.stroke([(720, y + 100), (780, y)], '#F4F0E8', 3); L.tag('a quill and log')


def antarctica(L, W, y, H, rng):
    for k in range(4):
        pts = [(-20, y)] + [(x, y - rng.uniform(160, 420) * (1 - k * 0.2)) for x in np.linspace(0, W, 12)] + [(W + 20, y)]
        L.poly(pts, mix('#E8EEF4', '#9AB4C8', k * 0.25), grad=0.4, light=LT, smooth=False)
    L.tag('snow mountains'); L.tag('nunataks')
    L.rect(-20, y, W + 20, y + 120, ICE, rough=0, grad=0.2); L.rect(-20, y + 100, W + 20, y + 130, ICE_S, rough=0); L.tag('an ice shelf cliff')
    for k in range(3): gx = rng.uniform(0, W); L.poly([(gx - 60, y), (gx, y - 300), (gx + 60, y)], ICE_S, alpha=0.7, smooth=False)
    L.tag('glaciers')
