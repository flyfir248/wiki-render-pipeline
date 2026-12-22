"""Prohibition (16 Jan 1919) environment library, Level-2. Lincoln, Nebraska in January 1919: the domed 1888 state
capitol in snow, Model T cars, temperance campaigners; the legislative chamber with its desks, gallery, 48-star flag and
a ratification tally; federal agents smashing barrels; a 1920 saloon on its last night; a smoky speakeasy with a jazz
band; and the 1933 repeal street party with beer trucks and banners. Palette: capitol limestone, snow grey, oak,
saloon brass and mahogany, speakeasy amber and plum, 1933 bunting red-white-blue."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
LIME, LIME_D = '#D8D0BC', '#9A927E'
OAK, OAK_D = '#8A5A34', '#5A3A1E'
BRASS = '#C8A048'
AMBER = '#FFD890'
PLUM = '#4A2A3A'
RED, BLUE, WHITE = '#B8302C', '#2A3A6A', '#F4F0E8'


def wsky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#7A8494', '#D8DCE0', (k / 79) ** 1.2), rough=0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(200, 340)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.24, w * 0.08, 0, 14, 0.15, rng), '#E8ECEE', alpha=0.65)
    L.tag('snowy prairie sky'); L.tag('clouds')


def capitol1888(L, x0, x1, base, h, rng):
    W = x1 - x0; cx = (x0 + x1) / 2
    L.rect(x0, base - h, x1, base, LIME, grad=0.3, light=LT, rough=0); L.tag('limestone capitol')
    for j in range(3):
        for i in range(int(W / 70)):
            wx = x0 + 24 + i * 70; wy = base - h + 30 + j * h * 0.3
            if abs(wx + 15 - cx) < W * 0.12: continue
            L.rect(wx, wy, wx + 30, wy + h * 0.2, '#4A5664' if rng.random() < 0.6 else AMBER, rough=0); L.rect(wx - 4, wy - 8, wx + 34, wy, LIME_D, rough=0)
    L.tag('rows of tall windows')
    L.rect(cx - W * 0.14, base - h - 40, cx + W * 0.14, base, LIME, grad=0.3, light=LT, rough=0)
    for k in range(6): px = cx - W * 0.12 + k * W * 0.048; L.rect(px - 8, base - h * 0.9, px + 8, base - h * 0.15, '#E8E2D0', grad=0.4, light=LT, rough=0)
    L.poly([(cx - W * 0.15, base - h - 40), (cx, base - h - 120), (cx + W * 0.15, base - h - 40)], LIME, grad=0.3, light=LT, smooth=False); L.tag('columned portico'); L.tag('pediment')
    L.rect(cx - W * 0.08, base - h - 260, cx + W * 0.08, base - h - 120, LIME, grad=0.3, light=LT, rough=0); [L.rect(cx - W * 0.07 + k * W * 0.035, base - h - 240, cx - W * 0.06 + k * W * 0.035, base - h - 140, '#4A5664', rough=0) for k in range(5)]
    L.poly(ell_pts(cx, base - h - 260, W * 0.09, W * 0.09, 3.14, 24), '#8A9AA0', grad=0.4, light=LT); L.rect(cx - 10, base - h - 260 - W * 0.09 - 50, cx + 10, base - h - 260 - W * 0.09, LIME, rough=0); L.tag('the dome'); L.tag('lantern')
    L.stroke([(cx + 30, base - h - 260 - W * 0.09 - 50), (cx + 30, base - h - 260 - W * 0.09 - 140)], '#3A3A40', 3); L.rect(cx + 30, base - h - 260 - W * 0.09 - 140, cx + 90, base - h - 260 - W * 0.09 - 100, RED, rough=0); L.tag('flag on the dome')
    for x in np.linspace(x0, x1, 40): L.ellipse(x + rng.uniform(-10, 10), base - h - 4, rng.uniform(10, 20), 5, '#FFFFFF', alpha=0.9)
    L.tag('snow on the roof')


def model_t(L, x, base, s, col='#1A1A1E'):
    L.rect(x - s * 0.6, base - s * 0.75, x + s * 0.2, base - s * 0.3, col, grad=0.4, light=LT, rough=0); L.rect(x + s * 0.2, base - s * 0.5, x + s * 0.7, base - s * 0.3, col, rough=0)
    L.rect(x - s * 0.5, base - s * 0.7, x + s * 0.1, base - s * 0.5, '#8A9AAA', alpha=0.7, rough=0); L.rect(x + s * 0.68, base - s * 0.5, x + s * 0.74, base - s * 0.32, BRASS, rough=0)
    for wx in (x - s * 0.4, x + s * 0.5): L.stroke([(wx + np.cos(a) * s * 0.18, base - s * 0.18 + np.sin(a) * s * 0.18) for a in np.linspace(0, 6.3, 20)], '#1A1A1E', s * 0.05)
    L.tag('a Model T')


def snow_street(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#C8D0D8', rough=0, grad=0.25)
    for _ in range(140): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(10, 40), rng.uniform(3, 9), rng.choice(['#E8EEF4', '#8A8A94', '#FFFFFF']), alpha=0.6)
    L.tag('snowy street'); L.tag('wheel ruts'); [L.stroke([(-20, y + 100 + k * 40), (W + 20, y + 90 + k * 40)], '#8A8A94', 4, alpha=0.6) for k in range(2)]


def banner(L, x, y, w, h, text_col=WHITE, col=RED, lines=3):
    L.rect(x, y, x + w, y + h, col, rough=0); [L.stroke([(x + w * 0.1, y + h * (0.25 + k * 0.25)), (x + w * 0.9, y + h * (0.25 + k * 0.25))], text_col, max(3, h * 0.08), smooth=False) for k in range(lines)]
    L.stroke([(x, y), (x, y + h * 2.2)], OAK_D, 4); L.stroke([(x + w, y), (x + w, y + h * 2.2)], OAK_D, 4)


def chamber(L, W, H, rng):
    L.rect(0, 0, W, H * 0.62, '#C8B898', grad=0.25, light=LT, rough=0); [L.rect(x, H * 0.08, x + 40, H * 0.55, '#E0D4B8', grad=0.4, light=LT, rough=0) for x in range(60, W, 260)]; L.tag('chamber walls'); L.tag('pilasters')
    L.rect(0, H * 0.18, W, H * 0.26, OAK_D, rough=0); [L.poly(ell_pts(x, H * 0.2, 14, 18, 0, 10), '#E8C0A0', alpha=0.85) for x in range(30, W, 50)]; L.tag('the public gallery, packed')
    for k in range(48): L.ellipse(W * 0.42 + (k % 8) * 18, H * 0.32 + (k // 8) * 16, 4, 4, WHITE)
    L.rect(W * 0.4, H * 0.3, W * 0.58, H * 0.42, BLUE, alpha=0.0, rough=0); L.rect(W * 0.58, H * 0.3, W * 0.8, H * 0.42, RED, rough=0); [L.stroke([(W * 0.58, H * (0.31 + k * 0.022)), (W * 0.8, H * (0.31 + k * 0.022))], WHITE, 6, smooth=False) for k in range(0, 6, 2)]; L.tag('48-star flag')
    L.rect(0, H * 0.62, W, H, '#7A3A2A', rough=0); L.tag('red carpet')


def desks(L, W, y, H, rng):
    for j in range(3):
        for i in range(int(W / 220)):
            dx = i * 220 + j * 60; dy = y + j * (H - y) / 3
            L.rect(dx, dy, dx + 180, dy + 60, OAK, grad=0.3, light=LT, rough=0); L.rect(dx + 20, dy - 10, dx + 70, dy, WHITE, rough=0); L.rect(dx + 120, dy - 14, dx + 140, dy, '#1A1A1E', rough=0)
    L.tag('legislators\' desks'); L.tag('papers'); L.tag('inkwells')


def tally(L, x, y, s, n, rng):
    L.rect(x - s, y - s * 0.7, x + s, y + s * 0.7, '#1E2A22', rough=0); L.rect(x - s - 10, y - s * 0.7 - 10, x + s + 10, y - s * 0.7, OAK, rough=0); L.rect(x - s - 10, y + s * 0.7, x + s + 10, y + s * 0.7 + 10, OAK, rough=0)
    for k in range(n):
        gx, gy = x - s * 0.85 + (k % 5) * s * 0.36, y - s * 0.55 + (k // 5) * s * 0.17; [L.stroke([(gx + j * 8, gy), (gx + j * 8, gy + s * 0.12)], WHITE, 3) for j in range(4 if k % 5 != 4 else 0)]
    L.tag('a chalk tally of states')


def us_map(L, x, y, s, rng, n=36):
    for k in range(48):
        cx, cy = x + (k % 8) * s * 0.25 - s, y + (k // 8) * s * 0.2 - s * 0.6
        L.rect(cx, cy, cx + s * 0.23, cy + s * 0.18, RED if k < n else '#E8E0CC', rough=0)
    L.tag('a map of states that ratified')


def barrels(L, x, base, s, rng, n=5, smashed=False):
    for k in range(n):
        bx = x + (k - n / 2) * s * 0.9; bb = base - (k % 2) * s * 0.1
        L.poly(ell_pts(bx, bb - s * 0.5, s * 0.4, s * 0.5, 0, 20), OAK, grad=0.4, light=LT); [L.stroke([(bx - s * 0.4, bb - s * (0.2 + j * 0.3)), (bx + s * 0.4, bb - s * (0.2 + j * 0.3))], '#3A3A40', max(3, s * 0.05)) for j in range(3)]
        if smashed and k % 2 == 0: L.poly(ell_pts(bx + s * 0.6, bb, s * 0.7, s * 0.12, 0, 14), '#C8A060', alpha=0.6)
    L.tag('oak barrels')
    if smashed: L.tag('beer spilling in the gutter')


def bottles(L, x0, x1, y, rng, n=14):
    for k in range(n):
        bx = x0 + (x1 - x0) * k / n; c = rng.choice(['#2A5A2A', '#5A3A1A', '#C8C8B8', '#8A2A1A'])
        L.rect(bx - 8, y - 50, bx + 8, y, c, alpha=0.9, rough=0); L.rect(bx - 3, y - 70, bx + 3, y - 50, c, rough=0); L.rect(bx - 6, y - 36, bx + 6, y - 22, WHITE, alpha=0.8, rough=0)
    L.tag('rows of bottles')


def saloon(L, W, H, rng, dim=0.0):
    L.rect(0, 0, W, H * 0.62, '#6A3A24', grad=0.25, light=LT, rough=0); L.tag('saloon walls')
    L.rect(W * 0.05, H * 0.08, W * 0.95, H * 0.36, OAK_D, rough=0); L.rect(W * 0.1, H * 0.1, W * 0.9, H * 0.3, '#8A9AA8', alpha=0.6, rough=0); L.tag('a long bar mirror')
    for j in range(2): bottles(L, W * 0.1, W * 0.9, H * (0.2 + j * 0.1), rng, 22)
    L.tag('back bar shelves')
    for x in (W * 0.2, W * 0.5, W * 0.8): L.stroke([(x, 0), (x, H * 0.05)], BRASS, 4); L.poly(ell_pts(x, H * 0.06, 40, 18, 0, 12), AMBER, alpha=0.9); L.poly(ell_pts(x, H * 0.1, 140, 90, 0, 14), AMBER, alpha=0.12)
    L.tag('hanging lamps')
    L.rect(0, H * 0.62, W, H, '#5A3A22', rough=0); L.tag('sawdust floor')
    if dim: L.rect(0, 0, W, H, '#0A0610', alpha=dim, rough=0)


def bar_counter(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, OAK, grad=0.3, light=LT, rough=0); L.rect(-20, y - 20, W + 20, y, OAK_D, rough=0); L.tag('mahogany bar'); L.stroke([(-20, H - 60), (W + 20, H - 60)], BRASS, 10); L.tag('brass foot rail')
    for k in range(5): gx = 120 + k * 240; L.rect(gx - 18, y - 70, gx + 18, y - 20, '#E8D8A0', alpha=0.75, rough=0); L.rect(gx - 18, y - 80, gx + 18, y - 66, '#FFFFFF', alpha=0.8, rough=0)
    L.tag('glasses of beer'); L.rect(W * 0.8, y - 120, W * 0.9, y - 20, '#3A3A40', rough=0); L.tag('a cash register'); [L.ellipse(W * 0.82 + k * 20, y - 90, 6, 6, BRASS) for k in range(4)]


def speakeasy(L, W, H, rng):
    L.rect(0, 0, W, H, PLUM, rough=0, grad=0.25, light=LT); L.tag('a hidden cellar room'); [L.stroke([(0, y), (W, y)], '#3A1E2A', 3, alpha=0.6, smooth=False) for y in range(0, int(H * 0.62), 40)]; L.tag('brick walls')
    L.rect(W * 0.05, H * 0.35, W * 0.4, H * 0.62, '#2A1A22', rough=0); L.tag('a little stage'); L.poly(ell_pts(W * 0.22, H * 0.3, 160, 80, 0, 16), AMBER, alpha=0.2)
    for x in np.arange(80, W, 200): L.ellipse(x, H * 0.08, 16, 16, AMBER); L.poly(ell_pts(x, H * 0.12, 90, 60, 0, 12), AMBER, alpha=0.12)
    L.tag('bare bulbs'); L.rect(W * 0.82, H * 0.2, W * 0.95, H * 0.62, OAK_D, rough=0); L.rect(W * 0.84, H * 0.3, W * 0.86, H * 0.34, BRASS, rough=0); L.tag('the secret door with a peephole')
    L.rect(0, H * 0.62, W, H, '#2A1A16', rough=0); L.tag('cellar floor')
