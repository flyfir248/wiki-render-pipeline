"""T3: Oracle at his desk, Omaha 2020s (code-painted)."""
import sys; sys.path.insert(0, '/home/user/b2d')
from paint import *;
from warren2 import bust, AGE; from props import *
import numpy as np, os
import os as _os
if _os.environ.get('B2D_REC'):
    from record import RecLayer as Layer
    def layer_png(L, path): L.save(path.replace('.png', '.ops.json'))
D = '/home/user/b2d/t3/'; os.makedirs(D, exist_ok=True); rng = np.random.default_rng(4)
W, H = 2100, 1180
bg = Layer(W, H, 'BG')
bg.rect(0, 0, W, H, '#7A5236', grad=0.2, light=(1, -1), streak=0.12, rough=0)          # wood panelling
for x in range(0, W, 175): bg.rect(x, 0, x + 6, H, '#5A3A26', alpha=0.6, rough=0.4)
bg.tag('wood-panelled wall')
# window with skyline
wx0, wy0, wx1, wy1 = 1150, 90, 1950, 760
bg.rect(wx0 - 24, wy0 - 24, wx1 + 24, wy1 + 24, '#4A3020', grad=0.1)
bg.rect(wx0, wy0, wx1, wy1, '#F2B874', grad=0.5, light=(0, 1), mottle=0.04, rough=0.3)
bg.ellipse(1700, 560, 170, 150, '#FFE6B0', alpha=0.7, rough=1)    # low sun
bg.ellipse(1400, 220, 210, 34, '#F8D8A8', alpha=0.7); bg.ellipse(1750, 300, 160, 26, '#F8D8A8', alpha=0.6)
for i in range(16):
    x = wx0 + i * 52 + rng.integers(-10, 10); h = rng.integers(90, 330)
    if 7 <= i <= 8: h = 400
    bg.rect(x, wy1 - h, x + rng.integers(40, 70), wy1, '#9C6A5A' if i % 2 else '#8A5E56', alpha=0.9, grad=0.2, light=(1, -1))
    for yy in range(int(wy1 - h + 20), wy1 - 10, 26):
        if rng.random() < 0.5: bg.rect(x + 8, yy, x + 16, yy + 10, '#FFD890', alpha=0.8, rough=0)
bg.tag('Omaha skyline at golden hour'); bg.tag('low sun and clouds')
bg.rect(wx0 + 390, wy0, wx0 + 410, wy1, '#4A3020'); bg.rect(wx0, wy0 + 330, wx1, wy0 + 348, '#4A3020')
# bookshelves left
bg.rect(40, 60, 1060, 1180, '#5A3A26', grad=0.15); bg.tag('bookshelves')
for sy in range(260, 1180, 210):
    bg.rect(40, sy, 1060, sy + 18, '#4A2E1E'); books(bg, 60, sy, 1040, 170, rng)
bg.tag('books and binders')
# framed memorabilia
for fx, fy, fw, fh in ((1980, 150, 110, 140), (1970, 360, 120, 90), (1985, 520, 100, 130)):
    bg.rect(fx, fy, fx + fw, fy + fh, '#C9A060', grad=0.2); bg.rect(fx + 12, fy + 12, fx + fw - 12, fy + fh - 12, '#D8CFBE', grad=0.2)
bg.tag('framed memorabilia')
layer_png(bg, D + 'bg.png'); print('BG', bg.count, bg.objects)

# desk (MID) at bottom
mid = Layer(W, H, 'MID')
mid.poly([(-50, 900), (2150, 860), (2150, 1180), (-50, 1180)], '#6A3E26', smooth=False, grad=0.2, light=(1, -1), streak=0.07, tag='desk')
mid.rect(-50, 860, 2150, 890, '#8A5634', grad=0.1)
for k in range(5): mid.rect(220 + k * 4, 860 - k * 34, 520 - k * 3, 892 - k * 34, ['#E9E2D2', '#DCCFB0', '#EFE8DA', '#C9BC9C', '#E2D8C2'][k], grad=0.1, rough=0.6)
mid.tag('stack of annual reports')
for k in range(3): mid.rect(1540 + k * 6, 860 - k * 40, 1800 - k * 4, 898 - k * 40, ['#2F4A52', '#7A2E2A', '#E9E2D2'][k], grad=0.2)
mid.tag('binders')
mid.rect(1300, 770, 1356, 880, '#B8322B', grad=0.3, light=(1, 0), rough=0.4); mid.ellipse(1328, 770, 28, 8, '#D9D2C8'); mid.tag('soda can (no logo)')
mid.ellipse(1450, 860, 90, 26, '#D9D2C8', grad=0.2); [mid.ellipse(1410 + k * 14, 846 - (k % 2) * 8, 12, 9, '#C9965A') for k in range(6)]; mid.tag('bowl of peanuts')
mid.rect(560, 800, 640, 880, '#D9C7A4', grad=0.2); mid.rect(568, 808, 632, 872, '#A89880'); mid.tag('framed family photo')
mid.poly([(680, 870), (820, 860), (830, 880), (690, 890)], '#F2EDE0', smooth=False); mid.stroke([(700, 872), (790, 866)], '#9A9284', 2); mid.tag('notepad')
mid.rect(860, 830, 960, 880, '#2A2A2E', grad=0.3); mid.ellipse(910, 828, 46, 12, '#3A3A3E'); mid.tag('desk phone')
layer_png(mid, D + 'mid.png'); print('MID', mid.count)

# HERO frames: 0 reading, 1 blink, 2 looks to window (paper lowered), 3 blink while looking
A = AGE['elder']
def hero(look, blink, lowered):
    h = Layer(1100, 1180, 'HERO')
    bust(h, 520, 380 + (0 if not lowered else 0), 470, 'elder', expr='focus' if not lowered else 'neutral', look=look, blink=blink)
    py = 640 if not lowered else 760
    newspaper(h, [(300, py), (840, py - 20), (860, py + 420), (290, py + 430)], np.random.default_rng(9))
    hand(h, 300, py + 120, 120, A['skin'], A['sh'], angle=200, flip=True)
    hand(h, 850, py + 100, 120, A['skin'], A['sh'], angle=-20)
    return h
for i, (lk, bl, lo) in enumerate([((0.3, 0.9), 0.0, False), ((0.3, 0.9), 1.0, False), ((1.0, -0.2), 0.0, True), ((1.0, -0.2), 1.0, True)]):
    layer_png(hero(lk, bl, lo), D + f'hero{i}.png')
# FG
fg = Layer(700, 1180, 'FG'); fg.poly([(0, 300), (300, 240), (520, 320), (560, 1180), (0, 1180)], '#6E2A22', grad=0.3, light=(1, -1), streak=0.1); fg.stroke([(60, 300), (300, 250), (510, 330)], '#9A4A3A', 18, 6)
layer_png(fg, D + 'chair.png')
lamp = Layer(500, 900, 'lamp'); lamp.poly([(80, 300), (420, 300), (330, 80), (170, 80)], '#2E5A3E', smooth=False, grad=0.3, light=(0, 1)); lamp.rect(240, 300, 262, 820, '#B8963E', grad=0.3); lamp.ellipse(250, 840, 130, 30, '#B8963E', grad=0.2)
lamp.ellipse(250, 300, 160, 18, '#FFE8B0', alpha=0.6)
layer_png(lamp, D + 'lamp.png')
print('ok')
