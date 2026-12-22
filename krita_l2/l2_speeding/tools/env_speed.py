"""First speeding charge (Paddock Wood, Kent, 20 Jan 1896) environment library, Level-2. A grey-gold January afternoon in
the Weald: oast houses with white cowls, hop gardens of bare poles and wires, brick-and-tile cottages with tall chimneys,
a muddy village street with puddles, hedges, a pub sign and a church tower; Walter Arnold's little Benz-type motor carriage
(tall spoked wheels, bench seat, tiller, brass lamps); the 1865 Act notice; and Tonbridge magistrates' court with its
bench, dock and four summonses. Palette: Kent brick red, oast cream, hop-pole brown, winter field green, carriage black
and brass, court oak."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
BRICK, BRICK_D, TILE, OAST = '#A8543A', '#6A3424', '#8A4A34', '#EEE4D0'
OAK, OAK_D, BRASS = '#7A5232', '#4A3220', '#D8A84A'


def wsky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#8AA0B8', '#F0E2C8', (k / 79) ** 1.2), rough=0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(80, y1 * 0.6), rng.uniform(200, 360)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.24, w * 0.07, 0, 14, 0.15, rng), '#E8E4DC', alpha=0.6)
    L.tag('winter sky'); L.tag('low clouds')


def oast(L, x, base, s, rng):
    L.rect(x - s * 0.5, base - s * 0.9, x + s * 0.5, base, BRICK, grad=0.35, light=LT, mottle=0.1)
    L.poly([(x - s * 0.36, base - s * 0.9), (x - s * 0.08, base - s * 1.9), (x + s * 0.08, base - s * 1.9), (x + s * 0.36, base - s * 0.9)], TILE, grad=0.35, light=LT, smooth=False)
    L.poly([(x - s * 0.12, base - s * 1.9), (x + s * 0.14, base - s * 1.9), (x + s * 0.18, base - s * 2.1), (x - s * 0.02, base - s * 2.25), (x - s * 0.14, base - s * 2.08)], OAST, grad=0.3, light=LT, smooth=False)
    L.stroke([(x + s * 0.02, base - s * 2.25), (x + s * 0.3, base - s * 2.2)], '#3A3A40', 3)
    L.rect(x + s * 0.5, base - s * 0.7, x + s * 1.5, base, '#E8DCC4', grad=0.3, light=LT, rough=0); L.poly([(x + s * 0.46, base - s * 0.7), (x + s * 1.0, base - s * 1.05), (x + s * 1.54, base - s * 0.7)], TILE, smooth=False)
    L.rect(x - s * 0.1, base - s * 0.4, x + s * 0.1, base, '#4A3424', rough=0)


def hop_garden(L, x0, x1, base, h, rng):
    for x in np.arange(x0, x1, 46): L.stroke([(x, base), (x + rng.uniform(-3, 3), base - h)], '#6A5038', 3)
    for k in range(3): L.stroke([(x0, base - h * (0.98 - k * 0.02)), (x1, base - h * (0.98 - k * 0.02))], '#5A4A3A', 1, alpha=0.6)
    for x in np.arange(x0, x1, 23): L.stroke([(x, base), (x + 23, base - h)], '#7A6A50', 1, alpha=0.35)


def cottage(L, x, base, w, h, rng, door='#2E4A3A'):
    L.rect(x - w / 2, base - h, x + w / 2, base, BRICK, grad=0.35, light=LT, mottle=0.1)
    for k in range(int(h / 14)): L.stroke([(x - w / 2, base - k * 14), (x + w / 2, base - k * 14)], BRICK_D, 1, alpha=0.25)
    L.rect(x - w / 2, base - h, x + w / 2, base - h * 0.55, '#C8603A', alpha=0.4, rough=0); [L.stroke([(x - w / 2, base - h + k * 10), (x + w / 2, base - h + k * 10)], '#6A3424', 1.5, alpha=0.4) for k in range(int(h * 0.45 / 10))]   # hung tiles
    L.poly([(x - w * 0.56, base - h + 4), (x - w * 0.3, base - h - w * 0.42), (x + w * 0.3, base - h - w * 0.42), (x + w * 0.56, base - h + 4)], TILE, grad=0.3, light=LT, smooth=False)
    for cx in (x - w * 0.3, x + w * 0.3): L.rect(cx - 10, base - h - w * 0.62, cx + 10, base - h - w * 0.35, BRICK_D, rough=0); L.rect(cx - 6, base - h - w * 0.68, cx + 6, base - h - w * 0.62, '#C8603A', rough=0)
    for fx, fy in ((-0.28, 0.7), (0.28, 0.7), (-0.28, 0.3), (0.28, 0.3)):
        wx, wy = x + fx * w, base - h * fy; L.rect(wx - w * 0.1, wy - h * 0.1, wx + w * 0.1, wy + h * 0.1, '#F4F0E8', rough=0); L.rect(wx - w * 0.085, wy - h * 0.085, wx + w * 0.085, wy + h * 0.085, '#3A4A5A', rough=0)
        L.stroke([(wx, wy - h * 0.085), (wx, wy + h * 0.085)], '#F4F0E8', 2); L.stroke([(wx - w * 0.085, wy), (wx + w * 0.085, wy)], '#F4F0E8', 2)
    L.rect(x - w * 0.07, base - h * 0.3, x + w * 0.07, base, door, rough=0); L.ellipse(x + w * 0.04, base - h * 0.15, 3, 3, BRASS)


def church(L, x, base, s):
    L.rect(x - s * 0.25, base - s * 1.6, x + s * 0.25, base, '#B8B0A0', grad=0.35, light=LT, mottle=0.1)
    for k in range(5): L.rect(x - s * 0.27 + k * s * 0.12, base - s * 1.7, x - s * 0.21 + k * s * 0.12, base - s * 1.6, '#B8B0A0', rough=0)
    L.rect(x - s * 0.06, base - s * 1.3, x + s * 0.06, base - s * 1.1, '#2A2A30', rough=0); L.stroke([(x + s * 0.18, base - s * 1.7), (x + s * 0.18, base - s * 1.95)], '#3A3A40', 2)


def street(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#8A7A5A', rough=0, grad=0.25)
    for _ in range(10): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y + 40, H), rng.uniform(40, 110), rng.uniform(8, 18), 0, 14, 0.2, rng), '#9AA8B4', alpha=0.6)
    for k in range(4): L.stroke([(W * (0.3 + k * 0.1), y), (W * (0.1 + k * 0.25), H)], '#6A5A40', 4, alpha=0.4)
    L.tag('a muddy village street'); L.tag('puddles'); L.tag('cart ruts')


def hedge(L, x0, x1, base, h, rng, col='#3A5A2E'):
    for x in np.arange(x0, x1, 30): L.poly(ell_pts(x, base - h * 0.5, 34, h * 0.55, 0, 12, 0.3, rng), rng.choice([col, shade(col, 0.15), light(col, 0.1)]))


def pub_sign(L, x, base, h):
    L.stroke([(x, base), (x, base - h)], '#3A2A1E', 8); L.stroke([(x, base - h), (x + h * 0.4, base - h)], '#3A2A1E', 6)
    L.rect(x + h * 0.1, base - h * 0.95, x + h * 0.38, base - h * 0.62, '#2E4A3A', rough=0); L.rect(x + h * 0.13, base - h * 0.92, x + h * 0.35, base - h * 0.65, '#C8A048', rough=0); L.poly(ell_pts(x + h * 0.24, base - h * 0.78, h * 0.07, h * 0.06, 0, 12), '#C9302C')


def carriage(L, x, base, s, rng, spin=0.0, facing=1, driver=True):
    """Arnold's Benz-type motor carriage: two big rear wheels, two smaller front, a bench on a black body, tiller, brass lamps."""
    f = facing
    def wheel(cx, cy, r):
        L.poly(ell_pts(cx, cy, r, r, 0, 32), '#1A1A1E'); L.poly(ell_pts(cx, cy, r * 0.88, r * 0.88, 0, 32), '#5A4A3A', alpha=0.0)
        for k in range(12): a = spin + k * np.pi / 6; L.stroke([(cx, cy), (cx + np.cos(a) * r * 0.86, cy + np.sin(a) * r * 0.86)], '#C8B088', max(2, r * 0.05))
        L.stroke([(cx + np.cos(a) * r * 0.88, cy + np.sin(a) * r * 0.88) for a in np.linspace(0, 6.3, 30)], '#8A6A4A', max(2, r * 0.06)); L.poly(ell_pts(cx, cy, r * 0.12, r * 0.12, 0, 12), BRASS, grad=0.4, light=LT)
    rx, fx = x - s * 0.45 * f, x + s * 0.5 * f
    L.poly([(x - s * 0.7 * f, base - s * 0.55), (x + s * 0.65 * f, base - s * 0.55), (x + s * 0.72 * f, base - s * 0.8), (x - s * 0.6 * f, base - s * 0.95)], '#1A1A1E', grad=0.4, light=LT, smooth=False)
    L.stroke([(x - s * 0.66 * f, base - s * 0.62), (x + s * 0.62 * f, base - s * 0.62)], '#C9302C', max(2, s * 0.015))   # coachline
    L.poly([(x - s * 0.6 * f, base - s * 0.95), (x - s * 0.1 * f, base - s * 0.95), (x - s * 0.1 * f, base - s * 1.1), (x - s * 0.62 * f, base - s * 1.3)], '#5A2A22', grad=0.4, light=LT, smooth=False)   # buttoned leather bench
    L.stroke([(x + s * 0.35 * f, base - s * 0.8), (x + s * 0.15 * f, base - s * 1.25)], '#2A2A2E', max(3, s * 0.02)); L.stroke([(x + s * 0.15 * f, base - s * 1.25), (x + s * 0.0 * f, base - s * 1.22)], '#2A2A2E', max(3, s * 0.02))   # tiller
    for lx in (x + s * 0.68 * f,): L.rect(lx - s * 0.05, base - s * 1.0, lx + s * 0.05, base - s * 0.85, BRASS, grad=0.4, light=LT, rough=0); L.ellipse(lx + s * 0.05 * f, base - s * 0.93, s * 0.025, s * 0.025, '#FFF4C8')
    L.rect(x - s * 0.62 * f - s * 0.08, base - s * 0.55, x - s * 0.62 * f + s * 0.08, base - s * 0.4, '#3A3A40', rough=0)   # engine box
    wheel(rx, base - s * 0.38, s * 0.38); wheel(fx, base - s * 0.25, s * 0.25)
    L.stroke([(rx, base - s * 0.38), (fx, base - s * 0.25)], '#2A2A2E', max(2, s * 0.02))
    L.poly(ell_pts(x, base + 4, s * 0.9, s * 0.05, 0, 18), '#2A1E14', alpha=0.3)


def mud_spray(L, x, base, s, rng, n=12, f=1):
    for _ in range(n): L.poly(ell_pts(x - f * rng.uniform(0, s), base - rng.uniform(0, s * 0.4), rng.uniform(4, 10), rng.uniform(3, 7), 0, 8), '#5A4A34', alpha=0.7)


def act_notice(L, x, y, w, h):
    L.rect(x, y, x + w, y + h, '#EEE6D0', grad=0.25, light=LT, rough=0); L.rect(x + w * 0.06, y + h * 0.05, x + w * 0.94, y + h * 0.16, '#2A2A30', rough=0)
    for k in range(10): L.stroke([(x + w * 0.1, y + h * (0.24 + k * 0.06)), (x + w * (0.9 if k % 4 else 0.6), y + h * (0.24 + k * 0.06))], '#5A5048', 2, alpha=0.7)
    L.rect(x + w * 0.25, y + h * 0.84, x + w * 0.75, y + h * 0.94, '#C9302C', rough=0)


def courtroom(L, W, H, rng):
    L.rect(0, 0, W, H, '#D8CCB0', grad=0.25, light=LT, rough=0); L.tag('Tonbridge magistrates\' court')
    for x in np.arange(0, W, 180): L.rect(x, H * 0.38, x + 170, H * 0.62, OAK, grad=0.3, light=LT, rough=0); L.rect(x + 14, H * 0.41, x + 156, H * 0.59, OAK_D, alpha=0.4, rough=0)
    L.tag('oak panelling')
    L.poly(ell_pts(W * 0.5, H * 0.16, 90, 80, 0, 24), '#C8A048', grad=0.4, light=LT); L.poly(ell_pts(W * 0.5, H * 0.16, 60, 55, 0, 20), '#8A2A2A'); L.tag('royal coat of arms')
    for x in (W * 0.12, W * 0.8): L.rect(x, H * 0.06, x + 150, H * 0.3, '#B8C8D8', rough=0); [L.stroke([(x + k * 50, H * 0.06), (x + k * 50, H * 0.3)], '#5A4A3A', 4) for k in range(4)]
    L.tag('tall windows'); L.rect(W * 0.4, H * 0.3, W * 0.48, H * 0.36, '#F4F0E8', rough=0); L.ellipse(W * 0.44, H * 0.33, 18, 18, '#1A1A1E'); L.tag('a wall clock')


def summons(L, x, y, w, rng, k=0):
    pts = [(x, y), (x + w, y - w * 0.04), (x + w * 1.02, y + w * 1.3), (x + w * 0.02, y + w * 1.34)]
    L.poly(pts, '#F2EAD6', grad=0.3, light=LT, smooth=False); outline(L, pts, 2, alpha=0.5)
    L.rect(x + w * 0.12, y + w * 0.08, x + w * 0.88, y + w * 0.2, '#2A2A30', rough=0)
    for j in range(8): L.stroke([(x + w * 0.12, y + w * (0.32 + j * 0.11)), (x + w * (0.88 if j % 3 else 0.5), y + w * (0.32 + j * 0.11))], '#6A6058', 2, alpha=0.7)
    L.poly(ell_pts(x + w * 0.75, y + w * 1.15, w * 0.1, w * 0.1, 0, 12), '#B8302C')
