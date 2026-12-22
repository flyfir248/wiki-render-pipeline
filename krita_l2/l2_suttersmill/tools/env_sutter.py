"""Sutter's Mill (Coloma, California, 24 Jan 1848) environment library, Level-2. A cold clear January morning in the
Sierra foothills: oak and pine slopes, the American River, a half-built timber sawmill with its frame, waterwheel and
tailrace channel; the glint of gold in the water; then the Rush: tents, sluices, rockers, pans and miners crowding the
river; and Sutter's Fort and ranch stripped bare. Palette: foothill gold-green, oak brown, river teal, timber honey,
gold flake yellow, canvas cream."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
TIMBER, TIMBER_D, GOLD, CANVAS = '#C89A5A', '#7A5A34', '#F4C83A', '#E8DCC0'


def csky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#5A90C8', '#E8F0F0', (k / 79) ** 1.2), rough=0)
    for _ in range(4):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.45), rng.uniform(180, 300)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.22, w * 0.07, 0, 14, 0.15, rng), '#FFFFFF', alpha=0.7)
    L.tag('winter sky'); L.tag('clouds')


def foothills(L, W, y, rng):
    L.poly([(-20, y)] + [(x, y - 380 - 160 * np.sin(x / W * 2.6 + 0.5) - rng.uniform(0, 40)) for x in np.linspace(0, W, 30)] + [(W + 20, y)], '#7A8AA0')
    L.poly([(-20, y)] + [(x, y - 220 - 90 * np.sin(x / W * 4 + 2) - rng.uniform(0, 30)) for x in np.linspace(0, W, 36)] + [(W + 20, y)], '#8A9A5A')
    for _ in range(70): x = rng.uniform(0, W); yy = y - rng.uniform(0, 200); L.poly([(x - 9, yy), (x, yy - 34), (x + 9, yy)], '#3A5A3A', smooth=False)
    for _ in range(30): x = rng.uniform(0, W); yy = y - rng.uniform(0, 150); L.poly(ell_pts(x, yy, 20, 14, 0, 10, 0.3, rng), '#5A6A3A')
    L.tag('the Sierra foothills'); L.tag('ponderosa pines'); L.tag('blue oaks')


def river(L, W, y, H, rng, muddy=0.0):
    L.rect(-20, y, W + 20, H, mix('#3A7A8A', '#8A7A5A', muddy), rough=0, grad=0.3)
    for _ in range(50): x = rng.uniform(0, W); yy = rng.uniform(y, H); L.stroke([(x, yy), (x + rng.uniform(30, 90), yy + rng.uniform(-3, 3))], mix('#8AC8D0', '#B8A880', muddy), 2, alpha=0.6)
    for _ in range(14): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y + 20, H), rng.uniform(20, 50), rng.uniform(10, 24), 0, 12, 0.3, rng), '#8A8A80')
    L.tag('the South Fork of the American River'); L.tag('river boulders')


def mill(L, x, base, s, rng, built=1.0):
    """The half-built sawmill: a timber frame on posts, a roof half-shingled, the undershot wheel and the flume."""
    for k in range(5): px = x - s + k * s * 0.5; L.rect(px - s * 0.03, base - s * 1.0, px + s * 0.03, base, TIMBER, grad=0.3, light=LT, rough=0)
    for yy in (base - s * 1.0, base - s * 0.5): L.rect(x - s * 1.05, yy - s * 0.04, x + s * 1.05, yy + s * 0.02, TIMBER_D, rough=0)
    for k in range(4): L.stroke([(x - s + k * s * 0.5, base - s * 0.5), (x - s * 0.5 + k * s * 0.5, base - s * 1.0)], TIMBER_D, max(2, s * 0.02))
    L.poly([(x - s * 1.1, base - s * 1.0), (x, base - s * 1.45), (x + s * 1.1, base - s * 1.0)], '#5A4A34', alpha=0.25, smooth=False)
    for k in range(int(10 * built)): L.stroke([(x - s * 1.1 + k * s * 0.11, base - s * 1.0 - k * s * 0.045), (x - s * 1.1 + (k + 1) * s * 0.11, base - s * 1.0 - (k + 1) * s * 0.045)], '#8A6A44', max(3, s * 0.05))
    for k in range(6): L.stroke([(x + s * (0.05 + k * 0.18), base - s * 1.4 + k * s * 0.07), (x + s * (0.05 + k * 0.18), base - s * 1.0)], TIMBER_D, 2, alpha=0.8)   # bare rafters
    wx, wy, wr = x + s * 1.25, base - s * 0.15, s * 0.35
    L.stroke([(wx + np.cos(a) * wr, wy + np.sin(a) * wr) for a in np.linspace(0, 6.3, 30)], TIMBER_D, max(3, s * 0.03))
    for k in range(12): a = k * np.pi / 6; L.stroke([(wx, wy), (wx + np.cos(a) * wr, wy + np.sin(a) * wr)], TIMBER, max(2, s * 0.02))
    L.rect(x - s * 1.4, base - s * 0.55, x - s * 1.0, base - s * 0.48, TIMBER_D, rough=0)


def tailrace(L, x0, x1, y, w, rng, glint=0.0):
    L.poly([(x0, y - w), (x1, y - w * 0.6), (x1, y + w * 0.6), (x0, y + w)], '#4A8A9A', grad=0.3, light=LT, smooth=False)
    for k in range(8): L.stroke([(x0 + (x1 - x0) * k / 8, y - w * 0.5), (x0 + (x1 - x0) * (k + 0.6) / 8, y - w * 0.45)], '#A8D8E0', 2, alpha=0.7)
    L.poly([(x0, y - w - 10), (x1, y - w * 0.6 - 10), (x1, y - w * 0.6), (x0, y - w)], '#8A6A44', smooth=False); L.poly([(x0, y + w), (x1, y + w * 0.6), (x1, y + w * 0.6 + 10), (x0, y + w + 10)], '#8A6A44', smooth=False)
    if glint:
        for _ in range(8): gx = rng.uniform(x0 + (x1 - x0) * 0.3, x0 + (x1 - x0) * 0.6); gy = y + rng.uniform(-w * 0.3, w * 0.3); L.poly(ell_pts(gx, gy, 5, 3, 0, 8), GOLD); L.glow(gx, gy, 18 * glint, '#FFF4A0', 0.6 * glint)


def flake(L, x, y, s, rng, glint=1.0):
    pts = [(x + np.cos(a) * s * rng.uniform(0.6, 1.0), y + np.sin(a) * s * rng.uniform(0.4, 0.8)) for a in np.linspace(0, 6.3, 9)[:-1]]
    L.poly(pts, GOLD, grad=0.5, light=LT, smooth=False); L.poly(ell_pts(x - s * 0.2, y - s * 0.15, s * 0.25, s * 0.12, -0.4, 10), '#FFF8C8', alpha=0.8)
    if glint: L.glow(x, y, s * 3 * glint, '#FFF4A0', 0.5 * glint); [L.stroke([(x, y), (x + np.cos(a) * s * 2.2 * glint, y + np.sin(a) * s * 2.2 * glint)], '#FFF8D8', 2, alpha=0.6) for a in (0, 1.57, 3.14, 4.71)]


def palm(L, x, y, s, skin='#E0A07A'):
    L.poly(ell_pts(x, y, s, s * 0.8, 0, 20), skin, grad=0.4, light=LT)
    for k in range(4): L.poly([(x - s * 0.7 + k * s * 0.45, y - s * 0.5), (x - s * 0.6 + k * s * 0.45, y - s * 1.8 + abs(k - 1.5) * s * 0.3), (x - s * 0.35 + k * s * 0.45, y - s * 1.8 + abs(k - 1.5) * s * 0.3), (x - s * 0.3 + k * s * 0.45, y - s * 0.5)], skin, grad=0.3, light=LT)
    L.poly([(x + s * 0.8, y - s * 0.2), (x + s * 1.5, y - s * 0.9), (x + s * 1.7, y - s * 0.7), (x + s * 1.0, y + s * 0.2)], skin, grad=0.3, light=LT)
    for k in range(3): L.stroke([(x - s * 0.6, y - s * 0.1 + k * s * 0.2), (x + s * 0.5, y - s * 0.05 + k * s * 0.2)], shade(skin, 0.25), 2, alpha=0.6)


def tent(L, x, base, s, col=CANVAS):
    L.poly([(x - s, base), (x, base - s * 0.9), (x + s, base)], col, grad=0.35, light=LT, smooth=False); L.poly([(x - s * 0.15, base), (x, base - s * 0.5), (x + s * 0.15, base)], '#3A2A1E', smooth=False)
    L.stroke([(x, base - s * 0.9), (x, base - s * 1.05)], TIMBER_D, 3)


def sluice(L, x0, x1, y, rng):
    L.poly([(x0, y), (x1, y + 40), (x1, y + 70), (x0, y + 30)], TIMBER, grad=0.3, light=LT, smooth=False)
    for k in range(10): t = k / 9; L.stroke([(x0 + (x1 - x0) * t, y + 40 * t + 4), (x0 + (x1 - x0) * t, y + 40 * t + 28)], TIMBER_D, 3)
    L.stroke([(x0 + 10, y + 14), (x1 - 10, y + 52)], '#8AC8D0', 4, alpha=0.7)
    for x in (x0 + 20, x0 + (x1 - x0) * 0.5): L.stroke([(x, y + 30), (x, y + 120)], TIMBER_D, 5)


def pan(L, x, y, s, gold=0.0):
    L.poly(ell_pts(x, y, s, s * 0.35, 0, 20), '#5A5A60', grad=0.4, light=LT); L.poly(ell_pts(x, y, s * 0.8, s * 0.26, 0, 18), '#8A7A5A')
    for k in range(int(6 * gold)): L.poly(ell_pts(x - s * 0.3 + k * s * 0.12, y + s * 0.05, 4, 3, 0, 8), GOLD)


def fort(L, x, base, s, rng, ruined=0.0):
    L.rect(x - s, base - s * 0.35, x + s, base, '#E8DCC4', grad=0.3, light=LT, mottle=0.1); L.tag('Sutter\'s Fort adobe walls')
    L.rect(x - s * 0.3, base - s * 0.7, x + s * 0.3, base - s * 0.35, '#D8C8A8', grad=0.3, light=LT, rough=0); L.poly([(x - s * 0.36, base - s * 0.7), (x, base - s * 0.95), (x + s * 0.36, base - s * 0.7)], '#8A5A3A', smooth=False)
    L.rect(x - s * 0.1, base - s * 0.25, x + s * 0.1, base, '#4A3424', rough=0)
    for wx in (x - s * 0.2, x + s * 0.12): L.rect(wx, base - s * 0.6, wx + s * 0.08, base - s * 0.48, '#2A2A30', rough=0)
    if ruined:
        for _ in range(int(8 * ruined)): cx = x + rng.uniform(-s, s); L.poly([(cx - 30, base - s * 0.35), (cx, base - s * 0.35 + 40), (cx + 30, base - s * 0.35)], '#8A7A5A', smooth=False)
        L.stroke([(x - s * 0.1, base - s * 0.25), (x + s * 0.1, base)], '#2A1E14', 4)


def millstone(L, x, y, r, rng):
    L.poly(ell_pts(x, y, r, r * 0.45, 0, 26), '#8A8A84', grad=0.45, light=LT); L.poly(ell_pts(x, y - r * 0.08, r * 0.95, r * 0.4, 0, 24), '#A8A8A0', alpha=0.7)
    L.poly(ell_pts(x, y - r * 0.08, r * 0.15, r * 0.07, 0, 12), '#3A3A38'); [L.stroke([(x, y - r * 0.08), (x + np.cos(a) * r * 0.9, y - r * 0.08 + np.sin(a) * r * 0.36)], '#6A6A64', 2) for a in np.linspace(0, 6.3, 10)[:-1]]


def cow(L, x, base, s, f=1, col='#7A4A2A'):
    L.poly(ell_pts(x, base - s * 0.7, s * 0.6, s * 0.3, 0, 16), col, grad=0.4, light=LT); L.poly(ell_pts(x + s * 0.65 * f, base - s * 0.8, s * 0.2, s * 0.15, 0, 12), col)
    for dx in (-0.4, -0.2, 0.25, 0.45): L.stroke([(x + dx * s, base - s * 0.5), (x + dx * s, base)], shade(col, 0.3), max(3, s * 0.06))
    L.stroke([(x + s * 0.7 * f, base - s * 0.92), (x + s * 0.85 * f, base - s * 1.05)], '#E8E0D0', 3)
