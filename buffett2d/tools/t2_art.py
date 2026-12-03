"""T2: the partnership in the spare room, Omaha 1956, night (code-painted)."""
import sys; sys.path.insert(0, '/home/user/b2d')
from paint import *;
from warren2 import bust, AGE; from props import *
import numpy as np, os
import os as _os
if _os.environ.get('B2D_REC'):
    from record import RecLayer as Layer
    def layer_png(L, path): L.save(path.replace('.png', '.ops.json'))
D = '/home/user/b2d/t2/'; os.makedirs(D, exist_ok=True); rng = np.random.default_rng(6)
W, H = 2150, 1200
bg = Layer(W, H, 'BG')
bg.rect(0, 0, W, H, '#3E5A5A', grad=0.3, light=(-1, -1), rough=0); bg.tag('1950s patterned wallpaper')
for y in range(30, H, 90):
    for x in range(30 + (y // 90 % 2) * 60, W, 120):
        bg.ellipse(x, y, 9, 14, '#5A7670', alpha=0.55, rough=0.6); bg.stroke([(x, y + 14), (x, y + 34)], '#5A7670', 3, alpha=0.4)
# window with venetian blinds + night street
wx0, wy0, wx1, wy1 = 1250, 120, 1850, 700
bg.rect(wx0 - 22, wy0 - 22, wx1 + 22, wy1 + 30, '#E2D6BC', grad=0.2)
bg.rect(wx0, wy0, wx1, wy1, '#1E2C3E', grad=0.3, light=(0, 1))
for i in range(4):
    x = wx0 + 10 + i * 150; h = rng.integers(110, 160)
    bg.rect(x, wy1 - h, x + 120, wy1, '#2A3A4E', alpha=0.95)
    bg.poly([(x - 14, wy1 - h), (x + 60, wy1 - h - 70), (x + 134, wy1 - h)], '#1E2836', smooth=False)
    for k in range(2):
        if rng.random() < 0.7: bg.rect(x + 20 + k * 54, wy1 - h + 30, x + 44 + k * 54, wy1 - h + 58, '#F2C873', alpha=0.85, rough=0)
for x in (wx0 + 140, wx0 + 450): bg.ellipse(x, wy1 - 210, 70, 90, '#1A2A26', alpha=0.95)
bg.rect(wx0 + 300, wy1 - 260, wx0 + 306, wy1, '#141A22'); bg.ellipse(wx0 + 303, wy1 - 262, 14, 10, '#FFE0A0')
bg.ellipse(1700, 230, 40, 40, '#F4EBCF', alpha=0.9); bg.tag('night street with houses, trees, streetlamp'); bg.tag('moon')
for k in range(12): bg.rect(wx0, wy0 + 10 + k * 34, wx1, wy0 + 22 + k * 34, '#D9CDB4', alpha=0.85 if k < 5 else 0.0, rough=0.3)
bg.tag('venetian blinds')
bg.rect(60, 120, 760, 1200, '#4A3020', grad=0.2); bg.tag('bookshelf')
for sy in range(330, 1200, 200): bg.rect(60, sy, 760, sy + 16, '#3A2416'); books(bg, 76, sy, 744, 165, rng, palette=('#6E2E2A', '#2A3E46', '#4E6A44', '#A07A38', '#3E2E4E', '#C9B890', '#5E4430'))
bg.tag('Moody\'s manuals')
bg.rect(1960, 140, 1990, 170, '#6E4E36'); bg.ellipse(1975, 205, 80, 26, '#4A4038'); bg.ellipse(1975, 180, 48, 34, '#4A4038'); bg.tag('fedora on coat hook')
bg.rect(940, 160, 1140, 420, '#EFE6D2', grad=0.15); bg.rect(960, 180, 1120, 220, '#B8322B', alpha=0.8); 
for r in range(5):
    for c in range(7): bg.rect(962 + c * 23, 235 + r * 36, 978 + c * 23, 255 + r * 36, '#9A9284', alpha=0.5, rough=0.2)
bg.tag('wall calendar (blank)')
layer_png(bg, D + 'bg.png'); print('BG', bg.count)
mid = Layer(W, H, 'MID')
mid.poly([(-60, 860), (2200, 840), (2200, 1200), (-60, 1200)], '#5A3A22', smooth=False, grad=0.25, light=(-1, -1), streak=0.06, tag='wooden desk')
mid.rect(-60, 840, 2200, 868, '#7A5032')
mid.rect(1380, 700, 1640, 860, '#3A3A3E', grad=0.3, light=(-1, -1)); [mid.ellipse(1410 + (k % 6) * 40, 730 + (k // 6) * 34, 13, 11, '#E9E2D2') for k in range(12)]; mid.rect(1600, 640, 1615, 720, '#5A5A5E'); mid.tag('adding machine')
mid.rect(1700, 790, 1840, 860, '#1E1E22', grad=0.3); mid.ellipse(1770, 790, 66, 18, '#2A2A2E'); mid.ellipse(1770, 828, 30, 22, '#9A9284', alpha=0.7); mid.tag('rotary telephone')
mid.rect(240, 760, 330, 860, '#EFE6D2', grad=0.2); mid.ellipse(285, 762, 45, 10, '#4A2E1E'); mid.tag('coffee cup')
for k in range(6): mid.rect(1900 + k * 3, 840 - k * 26, 2140 - k * 4, 866 - k * 26, ['#E9E2D2', '#DCCFB0', '#EFE8DA', '#C9BC9C', '#E2D8C2', '#D6CBB0'][k], grad=0.1)
mid.tag('pile of annual reports')
mid.rect(60, 700, 220, 860, '#8A6A44', grad=0.2, streak=0.1); mid.tag('file box')
mid.poly([(380, 1060), (520, 1060), (500, 1200), (400, 1200)], '#6E6A62', smooth=False); mid.ellipse(450, 1060, 70, 14, '#4A4640'); mid.ellipse(430, 1050, 26, 18, '#EFE6D2'); mid.tag('wastepaper basket with crumpled paper')
layer_png(mid, D + 'mid.png'); print('MID', mid.count)
A = AGE['young']
def hero(blink, pen):
    h = Layer(1200, 1200, 'HERO')
    bust(h, 560, 400, 460, 'young', expr='focus', look=(0.6, 1.0), blink=blink)
    # open ledger
    h.poly([(260, 860), (600, 830), (640, 1000), (240, 1040)], '#EFE8D4', smooth=False, grad=0.1)
    h.poly([(600, 830), (950, 850), (990, 1030), (640, 1000)], '#F4EEDC', smooth=False, grad=0.1)
    for r in range(8):
        h.stroke([(280 + r * -2, 880 + r * 18), (600, 852 + r * 18)], '#7A9A8A', 1.5, alpha=0.7, smooth=False)
        h.stroke([(620, 856 + r * 18), (950 + r * 4, 874 + r * 18)], '#7A9A8A', 1.5, alpha=0.7, smooth=False)
    for r in range(5): h.stroke([(640, 870 + r * 18), (640 + 60 + (r * 37) % 90, 870 + r * 18 + 2)], '#3A3A44', 2.5, alpha=0.8, smooth=False)
    px = 760 + pen * 40; py = 900 + pen * 4
    hand(h, px - 30, py - 10, 110, A['skin'], A['sh'], angle=150, flip=True)
    h.stroke([(px - 10, py + 20), (px + 90, py - 90)], '#D9A23A', 10, 8); h.stroke([(px - 14, py + 24), (px - 6, py + 14)], '#2A2A2A', 6)
    hand(h, 330, 940, 110, A['skin'], A['sh'], angle=-30, grip=False)
    return h
for i, (bl, pen) in enumerate([(0, 0), (1, 0), (0, 1), (1, 1)]): layer_png(hero(bl, pen), D + f'hero{i}.png')
fg = Layer(700, 1200, 'FG'); fg.poly([(170, 480), (560, 480), (450, 220), (290, 220)], '#2E6A4E', smooth=False, grad=0.3, light=(0, 1)); fg.ellipse(365, 480, 200, 22, '#FFE09A', alpha=0.8); fg.rect(350, 480, 380, 1200, '#B8963E', grad=0.3)
layer_png(fg, D + 'lamp.png')
fg2 = Layer(700, 900, 'FG2'); [fg2.rect(40 + k * 8, 600 - k * 70, 560 - k * 6, 668 - k * 70, ['#2A3E46', '#6E2E2A', '#4E6A44', '#A07A38', '#3E2E4E', '#C9B890', '#5E4430', '#2A3E46'][k], grad=0.2) for k in range(8)]
layer_png(fg2, D + 'manuals.png')
print('ok')
