"""Level-2 Alicante vineyard, 1909 (from the approved benchmark), split for 2.5D: sky+land plate, vine rows + ox cart,
pickers, foreground vines. Works on BG-sized canvases: ox, oy = where frame (0,0) sits on the canvas."""
import numpy as np
from illus import *
import figure2
from figure2 import grower2

def vineyard_bg(L, W, H, rng, HOR, ox=0):
    L.rect(0, 0, W, HOR + 60, '#7FB6E0', grad=0.5, light=(0, -1), rough=0); L.glow(W * 0.82, HOR - 620, 300, '#FFF6DC', 0.75); L.glow(W * 0.5, HOR, 500, '#F2E6CC', 0.5)
    for cx, cy, w in ((260, HOR - 460, 300), (760, HOR - 540, 380), (1100, HOR - 340, 240), (520, HOR - 290, 200)): cloud(L, cx + ox, cy, w, rng)
    xs, ys = hill_band(L, W, HOR - 150, 120, '#9C9AB4', rng, n=12, H=H, texture=False)
    for _ in range(50): px = rng.uniform(0, W); py = np.interp(px, xs, ys) + rng.uniform(5, 60); L.stroke([(px, py), (px + rng.uniform(20, 60), py + rng.uniform(-5, 5))], '#8A88A4', 3, alpha=0.5)
    xs, ys = hill_band(L, W, HOR - 60, 150, '#B8987A', rng, n=9, H=H)
    cx0 = 300 + ox; cy0 = np.interp(cx0, xs, ys) + 6
    for k in range(7):
        oxk = cx0 - 110 + k * 36 + rng.uniform(-8, 8); oh = rng.uniform(30, 60)
        pts = [(oxk - 30, cy0 + 40), (oxk - 18, cy0 + 10 - oh * 0.3), (oxk + 6, cy0 + 4 - oh * 0.2), (oxk + 26, cy0 + 40)]
        L.poly(pts, '#B8A88E', smooth=False, grad=0.3, light=(0.6, -0.8)); L.poly([pts[1], pts[2], (oxk + 2, cy0 + 40), (oxk - 20, cy0 + 40)], shade('#B8A88E', 0.25), smooth=False, alpha=0.5)
    L.poly([(cx0 - 76, cy0 + 12), (cx0 - 66, cy0 - 62), (cx0 + 74, cy0 - 66), (cx0 + 84, cy0 + 12)], '#E2D6BE', smooth=False, grad=0.35, light=(0.6, -0.8))
    L.poly([(cx0 - 76, cy0 + 12), (cx0 - 66, cy0 - 62), (cx0 - 40, cy0 - 62), (cx0 - 46, cy0 + 12)], shade('#E2D6BE', 0.3), smooth=False, alpha=0.7)
    for k in range(7): L.rect(cx0 - 64 + k * 21, cy0 - 76, cx0 - 54 + k * 21, cy0 - 62, '#E2D6BE', rough=0)
    for k in range(5): L.stroke([(cx0 - 60, cy0 - 50 + k * 12), (cx0 + 76, cy0 - 52 + k * 12)], shade('#E2D6BE', 0.15), 1.5, alpha=0.4)
    L.rect(cx0 + 8, cy0 - 132, cx0 + 50, cy0 - 62, '#EADFC8', grad=0.3, light=(0.6, -0.8), rough=0); L.rect(cx0 + 8, cy0 - 132, cx0 + 20, cy0 - 62, shade('#EADFC8', 0.3), rough=0, alpha=0.7)
    for k in range(4): L.rect(cx0 + 8 + k * 11.5, cy0 - 142, cx0 + 15 + k * 11.5, cy0 - 132, '#EADFC8', rough=0)
    L.rect(cx0 + 28, cy0 - 112, cx0 + 33, cy0 - 98, '#4A4058', rough=0); L.rect(cx0 - 10, cy0 - 40, cx0 - 4, cy0 - 28, '#4A4058', rough=0); L.rect(cx0 + 40, cy0 - 36, cx0 + 46, cy0 - 24, '#4A4058', rough=0)
    L.stroke([(cx0 + 30, cy0 - 142), (cx0 + 30, cy0 - 172)], '#5A4A40', 2); L.poly([(cx0 + 31, cy0 - 172), (cx0 + 52, cy0 - 166), (cx0 + 31, cy0 - 160)], '#C83A30', smooth=False)
    for _ in range(14): L.ellipse(cx0 + rng.uniform(-130, 130), cy0 + rng.uniform(20, 46), rng.uniform(5, 10), rng.uniform(3, 6), rng.choice(['#7A8A5A', '#6A7A50']), alpha=0.9)
    for k in range(6): yk = HOR - 40 + k * 22; L.stroke([(0, yk + 26), (W * 0.35, yk + 8), (W * 0.7, yk + 2), (W, yk + 18)], '#A8885E', 4, alpha=0.6)
    for _ in range(70): L.ellipse(rng.uniform(0, W), HOR - 60 + rng.uniform(0, 160), rng.uniform(4, 9), rng.uniform(3, 6), rng.choice(['#7A8A5A', '#8A9A62', '#6A7A50']), alpha=0.85)
    for x in (60, 400, 520, 900, 1250): almond_tree(L, x + ox, HOR + rng.uniform(0, 30), rng.uniform(70, 100), rng)
    olive_tree(L, 130 + ox, HOR + 50, 170, rng); olive_tree(L, 960 + ox, HOR + 30, 150, rng); olive_tree(L, 1060 + ox, HOR + 70, 190, rng); olive_tree(L, 20, HOR + 40, 160, rng)
    masia(L, 640 + ox, HOR + 60, 230, 125, rng)
    stone_wall(L, -10, W + 10, HOR + 62, 24, rng)
    for k in range(12): L.rect(0, HOR - 200 + k * 20, W, HOR - 180 + k * 20, '#E8E0D8', alpha=0.035 * (1 - abs(k - 7) / 8), rough=0)
    soil_rows(L, W, HOR + 86, H, W * 0.56, 9, rng, col='#C89C66')
    for _ in range(260):
        yy = HOR + 90 + (H - HOR - 90) * rng.uniform(0, 1) ** 1.3; xx = rng.uniform(0, W); sz = 3 + (yy - HOR) / (H - HOR) * 26
        for j in range(5): a = rng.uniform(-1.0, 1.0); L.stroke([(xx, yy), (xx + np.sin(a) * sz, yy - np.cos(a) * sz)], rng.choice(['#A89A52', '#8A8A48', '#C8B070', '#7A7A40']), max(1, sz * 0.12), 0.5, alpha=0.85)
        L.poly(ell_pts(xx + sz * 0.3, yy + 2, sz * 0.9, sz * 0.18, 0, 10), '#6A4A3A', alpha=0.2)
    for t in ('autumn sky', 'cumulus clouds', 'far sierra', 'castle on a rock', 'terraces', 'almond trees', 'olive trees', 'masia farmhouse', 'dry-stone wall', 'ploughed red soil', 'grass tufts'): L.tag(t)

def vine_rows(L, W, base_y, rng, vp_x, rows=5, cart=None, cluster_scale=1.0):
    for r in range(rows, 0, -1):
        yb = base_y + r ** 1.7 * 22; hh = 44 + r * 24
        for c in range(-3, 14):
            x = vp_x + (c - 4.5) * (64 + r * 50) + (r % 2) * 30
            if -60 < x < W + 60:
                L.poly(ell_pts(x - hh * 0.25, yb + hh * 0.05, hh * 0.6, hh * 0.09, 0, 14), '#5A3A3A', alpha=0.25)
                vine_bush(L, x, yb, hh, rng, clusters=1 if r < 3 else 2, leaves=5 + r * 3, line=r > 2, detail=0.45 + r * 0.1, autumn=0.2)
    for k in range(5):   # full baskets waiting along the rows, a water jug, a ladder
        bx = W * (0.15 + k * 0.17) + rng.uniform(-30, 30); by = base_y + rng.uniform(1, 4.5) ** 1.7 * 22 + 30; bs = 26 + (by - base_y) * 0.08
        L.poly(ell_pts(bx + bs * 0.3, by + bs * 0.5, bs * 1.2, bs * 0.2, 0, 12), '#5A3A3A', alpha=0.25)
        L.poly([(bx - bs, by - bs * 0.6), (bx + bs, by - bs * 0.6), (bx + bs * 0.8, by + bs * 0.5), (bx - bs * 0.8, by + bs * 0.5)], '#B08850', grad=0.35, light=(0.6, -0.8))
        for j in range(4): L.stroke([(bx - bs * 0.95, by - bs * 0.4 + j * bs * 0.25), (bx + bs * 0.95, by - bs * 0.4 + j * bs * 0.25)], shade('#B08850', 0.35), max(1, bs * 0.06), alpha=0.7)
        for j in range(6): L.ellipse(bx - bs * 0.6 + j * bs * 0.24, by - bs * 0.68 - (j % 2) * bs * 0.1, bs * 0.16, bs * 0.16, '#B8C85A', grad=0.3, light=(0.6, -0.8))
    jx, jy = W * 0.82, base_y + 120
    L.poly([(jx - 18, jy), (jx - 26, jy - 30), (jx - 10, jy - 52), (jx + 10, jy - 52), (jx + 26, jy - 30), (jx + 18, jy)], '#D8A878', grad=0.35, light=(0.6, -0.8)); L.stroke([(jx + 6, jy - 52), (jx + 16, jy - 66)], '#C8986A', 6)   # botijo
    if cart: ox_cart(L, *cart, rng)
    for t in ('vine rows heavy with grapes', 'cast shadows', 'ox cart full of grapes', 'draught ox', 'full baskets', 'botijo water jug', 'vine stakes', 'trodden paths'): L.tag(t)

def pickers(L, pts, rng):
    pals = [('#2E2E3C', '#B02A26', '#E0C98E', '#EFE6D4', '#6A5038'), ('#5A3A2A', '#2E5A8A', '#C8B47A', '#E8DCC0', '#4A4A3A'), ('#3A4A3A', '#C88A2A', '#E8D8A8', '#D8D0C8', '#7A5A40'), ('#4A2E2E', '#6A8A3A', '#D8C890', '#F2ECDC', '#5A4A38')]
    for k, (x, base, h) in enumerate(pts):
        figure2.VEST, figure2.SASH, figure2.HAT, figure2.SHIRT, figure2.CORD = pals[k % 3]; grower2(L, x, base, h, rng, line=h > 300)
    figure2.VEST, figure2.SASH, figure2.HAT, figure2.SHIRT, figure2.CORD = '#2E2E3C', '#B02A26', '#E0C98E', '#EFE6D4', '#6A5038'
    L.tag('grape pickers'); L.tag('wicker baskets')

def vine_fg(L, W, H, rng, y0):
    """Foreground cane, big leaves and heavy clusters framing left and right, plus stones."""
    L.stroke([(-30, y0 + 420), (90, y0 + 200), (200, y0 + 100), (300, y0 + 20)], '#6A5038', 34, 18); L.stroke([(-30, y0 + 420), (90, y0 + 200), (200, y0 + 100)], light('#6A5038', 0.3), 8, alpha=0.5)
    vine_leaf(L, 60, y0 + 20, 200, 0.6, rng, autumn=0.1); vine_leaf(L, 170, y0 + 230, 240, -0.3, rng, autumn=0.45)
    grape_cluster(L, 320, y0 + 260, 360, rng, n=70)
    vine_leaf(L, W - 70, y0 + 60, 210, -0.7, rng, autumn=0.25); vine_leaf(L, W - 100, y0 + 330, 250, 0.4, rng, autumn=0.1)
    grape_cluster(L, W - 80, y0 + 290, 210, rng, n=40, base='#A8B850')
    L.tag('vine, left'); L.tag('vine, right'); L.tag('grape clusters, close')
