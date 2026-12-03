"""PLACEHOLDER art for pipeline test T1 (code-painted). Real art comes from the image model."""
import sys; sys.path.insert(0, '/home/user/b2d')
from paint import *;
from warren import *
import numpy as np
import os as _os
if _os.environ.get('B2D_REC'):
    from record import RecLayer as Layer
    def layer_png(L, path): L.save(path.replace('.png', '.ops.json'))
D = '/home/user/b2d/t1/'
H = 1080
def person(L, x, ground, h, coat, hat=None, skin='#E3A882', dress=False, basket=False, sit=False, paper=False):
    s = h / 7
    if not sit:
        if dress:
            L.poly([(x - s * 0.9, ground - h * 0.55), (x + s * 0.9, ground - h * 0.55), (x + s * 1.2, ground - h * 0.12), (x - s * 1.2, ground - h * 0.12)], coat, smooth=False, grad=0.2)
            for lx in (-0.35, 0.35): L.rect(x + lx * s - s * 0.12, ground - h * 0.13, x + lx * s + s * 0.12, ground - 4, skin)
        else:
            for lx in (-0.4, 0.4): L.rect(x + lx * s - s * 0.25, ground - h * 0.48, x + lx * s + s * 0.25, ground - 4, '#3E3A36')
    top = ground - h * (0.82 if not sit else 0.62)
    L.poly([(x - s * 0.95, top + s * 0.2), (x, top), (x + s * 0.95, top + s * 0.2), (x + s * 0.85, top + h * 0.38), (x - s * 0.85, top + h * 0.38)], coat, grad=0.25, light=(0.7, -1))
    L.ellipse(x, top - s * 0.55, s * 0.5, s * 0.6, skin, grad=0.2, light=(1, -1))
    if hat: L.ellipse(x, top - s * 1.0, s * 0.85, s * 0.18, hat); L.ellipse(x, top - s * 1.18, s * 0.5, s * 0.3, hat)
    if basket: L.ellipse(x + s * 1.0, top + h * 0.32, s * 0.55, s * 0.35, '#B88A50', streak=0.2)
    if sit:
        L.rect(x - s * 0.8, ground - h * 0.25, x + s * 1.6, ground - h * 0.17, '#3E3A36')
        L.rect(x + s * 1.3, ground - h * 0.25, x + s * 1.6, ground - 4, '#3E3A36')
    if paper: L.poly([(x - s * 1.4, top + s * 0.4), (x + s * 1.3, top + s * 0.3), (x + s * 1.2, top + s * 2.3), (x - s * 1.3, top + s * 2.4)], '#ECE4D0', smooth=False, grad=0.1)

# ---------- BG plate ----------
W = 2400; bg = Layer(W, H, 'BG')
bg.rect(0, 0, W, H, '#F3D9A4', grad=0.25, light=(0.3, 1), mottle=0.05, rough=0)
bg.ellipse(1900, 150, 260, 60, '#FBEACB', alpha=0.6); bg.ellipse(600, 110, 320, 50, '#FBEACB', alpha=0.5)
bg.poly([(1420, 560), (1440, 260), (1460, 560)], '#B9A58E', smooth=False, tag='church steeple'); bg.rect(1380, 520, 1500, 700, '#C2AE96', tag='church')
for i, x in enumerate(range(-50, W, 260)):
    hgt = 300 + (i * 73) % 120
    col = ['#B4614A', '#A8583F', '#C07455', '#9E5844'][i % 4]
    bg.rect(x, 700 - hgt, x + 250, 820, col, grad=0.2, light=(1, -1), streak=0.08, tag=f'brick building {i}')
    for wy in range(720 - hgt + 50, 760, 90):
        for wx in range(x + 30, x + 230, 70):
            bg.rect(wx, wy, wx + 38, wy + 52, '#5E6E80', grad=0.3)
            bg.rect(wx, wy, wx + 38, wy + 8, '#E9D9B8', alpha=0.6)
    bg.rect(x + 20, 700 - hgt + 15, x + 230, 700 - hgt + 60, '#E8D6B4', alpha=0.45)   # blank painted wall sign
for x in (180, 980, 1700, 2250):
    bg.rect(x - 12, 400, x + 12, 830, '#7A5E44', tag='tree trunk'); bg.poly([(x - 170, 520), (x - 120, 360), (x, 300), (x + 150, 350), (x + 190, 500), (x, 560)], '#7E8F55', grad=0.25, light=(1, -1), streak=0.08, tag=f'elm tree {x}')
for x in (420, 1240, 2060):
    bg.rect(x - 6, 280, x + 6, 830, '#5E4A3A', rough=0.5, tag=f'telephone pole {x}'); bg.rect(x - 50, 300, x + 50, 310, '#5E4A3A')
bg.stroke([(0, 330), (420, 305), (1240, 305), (2060, 305), (2400, 330)], '#4A3C30', 2.5, smooth=True)
bg.stroke([(0, 360), (420, 335), (1240, 335), (2060, 335), (2400, 360)], '#4A3C30', 2, smooth=True)
bg.rect(0, 790, W, 860, '#9C8C76', grad=0.1, rough=0)  # street far side
layer_png(bg, D + 'bg.png'); print('bg', bg.count)

# ---------- MID plate (storefront + street) ----------
W = 2700; mid = Layer(W, H, 'MID')
mid.rect(0, 860, W, 960, '#8E8070', grad=0.1, rough=0.5)        # road
mid.rect(0, 950, W, H, '#D9C7A4', grad=0.15, light=(1, -1), rough=0.3)   # sidewalk
for x in range(0, W, 140): mid.stroke([(x, 955), (x - 40, H)], '#B8A584', 2, alpha=0.6)
mid.rect(700, 420, 1500, 952, '#C77A56', grad=0.2, light=(1, -1), streak=0.08, tag='grocery storefront')
mid.rect(760, 610, 1180, 900, '#4E6170', grad=0.25, tag='shop window')
for i in range(9): mid.ellipse(790 + i * 45, 880, 22, 18, ['#D9A13A', '#B8442E', '#8FA24A'][i % 3], tag='window produce' if i == 0 else None)
for i in range(6): mid.rect(800 + i * 60, 790, 840 + i * 60, 840, ['#C8322B', '#D9C27A', '#6E8FA8'][i % 3], tag='canned goods' if i == 0 else None)
mid.rect(1250, 640, 1440, 952, '#5E4030', grad=0.2, tag='shop door')
mid.poly([(690, 540), (1510, 540), (1560, 640), (640, 640)], '#E9DCC2', smooth=False, tag='striped awning')
for i in range(0, 920, 70): mid.poly([(690 + i * 0.89, 540), (725 + i * 0.89, 540), (690 + i * 0.97 - 50 + 35, 640), (690 + i * 0.97 - 50, 640)], '#3F6E5A', smooth=False, rough=0.6)
mid.rect(720, 450, 1480, 520, '#2F3E36', tag='shop sign (blank, lettered in edit)')
mid.rect(1560, 700, 1580, 950, '#E9DCC2', tag='barber pole'); [mid.stroke([(1558, 710 + k * 40), (1582, 730 + k * 40)], '#B8352E', 7) for k in range(6)]
mid.rect(1600, 380, 2500, 952, '#A9614A', grad=0.2, light=(1, -1), streak=0.08, tag='barber shop building')
mid.rect(1660, 600, 1950, 880, '#4E6170', grad=0.25); mid.rect(2050, 640, 2200, 952, '#4A3428')
mid.rect(0, 360, 680, 952, '#B87458', grad=0.2, light=(1, -1), streak=0.08, tag='hardware store')
mid.rect(80, 600, 420, 880, '#4E6170', grad=0.25)
for k in range(3): mid.rect(1480 - k * 10, 870 - k * 40, 1560 - k * 10, 910 - k * 40, '#B88A50', streak=0.2)
mid.tag('fruit crate stack')
mid.rect(1700, 900, 1960, 915, '#6E4E36'); mid.rect(1710, 915, 1725, 952, '#3E3A36'); mid.rect(1935, 915, 1950, 952, '#3E3A36'); mid.tag('bench')
person(mid, 1800, 952, 230, '#E8DFC9', hat='#5A4A3A', sit=True, paper=True); mid.tag('man reading newspaper')
mid.ellipse(560, 930, 22, 22, 'none' if False else '#2E2A26', alpha=0); 
import numpy as _np
for (x0, y0, x1, y1) in ((0, 360, 680, 952), (1600, 380, 2500, 952), (700, 420, 1500, 640)):
    reg = _np.zeros((H, W), _np.float32); reg[y0:y1, x0:x1] = 1
    reg[600:900, 80:420] = 0; reg[600:880, 1660:1950] = 0
    mid.hatch(reg, '#8E4A36', angle=0, spacing=16, width=1.6, alpha=0.55)
    mid.hatch(reg, '#8E4A36', angle=90, spacing=34, width=1.2, alpha=0.30, length=8)
layer_png(mid, D + 'mid.png'); print('mid', mid.count)

# ---------- moving MID sprites ----------
car = Layer(620, 300, 'car')
car.poly([(20, 230), (40, 150), (150, 120), (210, 40), (420, 40), (500, 130), (590, 160), (600, 230)], '#2B2D33', grad=0.3, light=(0.5, -1))
car.poly([(230, 60), (400, 60), (460, 130), (220, 130)], '#8FA3B2', smooth=False, grad=0.3)
for x in (140, 480): car.ellipse(x, 235, 52, 52, '#1E1E20'); car.ellipse(x, 235, 22, 22, '#B9B2A4')
car.ellipse(585, 185, 14, 12, '#F6E4A8')
layer_png(car, D + 'car.png')
for name, kw in (('woman1', dict(coat='#7A5A8A', hat='#3E2E3E', dress=True, basket=True)), ('woman2', dict(coat='#4F6E8A', hat='#C9A070', dress=True))):
    p = Layer(200, 330, name); person(p, 100, 325, 300, **kw); layer_png(p, D + name + '.png')
bike = Layer(260, 170, 'bike')
for x in (55, 205): bike.stroke([(x + 45 * np.cos(a), 115 + 45 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 20)], '#2E2A26', 4, smooth=False)
bike.stroke([(55, 115), (110, 60), (180, 60), (205, 115)], '#8A2E2A', 6, smooth=False); bike.stroke([(110, 60), (130, 115), (55, 115)], '#8A2E2A', 6, smooth=False)
layer_png(bike, D + 'bike.png')
dog = Layer(160, 110, 'dog'); dog.ellipse(75, 65, 50, 22, '#C9A77A'); dog.ellipse(125, 45, 20, 18, '#C9A77A'); [dog.rect(x, 75, x + 9, 105, '#A88458') for x in (40, 60, 95, 110)]; dog.stroke([(28, 60), (10, 40)], '#C9A77A', 6)
layer_png(dog, D + 'dog.png')

# ---------- HERO: child Warren (2-frame bob) ----------
outfit = dict(top='#E9DCC2', pants='#5B4A3A', shorts=True, socks='#CDBEA2', braces='#7A3B2E', shoes='#4A3022')
for i in (0, 1):
    h = Layer(360, 620, 'hero'); S = 92
    hands, _ = body(h, 180, 210, S, 'child', outfit, arm='down')
    head(h, 184, 150, S * 1.08, 'child', turn=0.45, expr='smile', blink=1.0 if i else 0.0)
    hx, hy = hands[1]
    h.rect(hx - 40, hy + 10, hx + 40, hy + 70, '#7A6A50', alpha=0.9)  # wire carrier
    for k in range(3): h.poly([(hx - 34 + k * 26, hy + 70), (hx - 30 + k * 26, hy - 10), (hx - 22 + k * 26, hy - 30), (hx - 14 + k * 26, hy - 10), (hx - 10 + k * 26, hy + 70)], '#B8322B', smooth=False, grad=0.3)
    layer_png(h, D + f'hero{i}.png')

# ---------- FG ----------
crate = Layer(420, 330, 'crate'); crate.rect(20, 110, 400, 320, '#9A6B40', streak=0.25, grad=0.2)
for k in range(6): crate.poly([(50 + k * 58, 120), (58 + k * 58, 30), (70 + k * 58, 10), (82 + k * 58, 30), (90 + k * 58, 120)], '#5E7A6A', alpha=0.85, smooth=False)
crate.rect(20, 180, 400, 200, '#7A5230')
layer_png(crate, D + 'crate.png')
lamp = Layer(220, 1300, 'lamp'); lamp.rect(95, 160, 125, 1300, '#2E3436', grad=0.3, light=(1, 0)); lamp.poly([(60, 160), (160, 160), (140, 60), (80, 60)], '#2E3436', smooth=False); lamp.ellipse(110, 120, 30, 34, '#F6E1A0', alpha=0.9); lamp.rect(70, 1180, 150, 1300, '#2E3436')
layer_png(lamp, D + 'lamp.png')
branch = Layer(900, 420, 'branch'); branch.stroke([(0, 60), (300, 120), (620, 90), (880, 160)], '#5A4632', 18, 6)
for k in range(26): branch.ellipse(40 + k * 32 + (k % 3) * 10, 110 + 60 * np.sin(k), 46, 30, ['#6E8048', '#7E9055', '#5E703E'][k % 3])
layer_png(branch, D + 'branch.png')
print('done')
