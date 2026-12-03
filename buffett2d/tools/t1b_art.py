import sys; sys.path.insert(0, '/home/user/b2d')
from paint import *;
from warren2 import bust, AGE; from props import *
import numpy as np
import os as _os
if _os.environ.get('B2D_REC'):
    from record import RecLayer as Layer
    def layer_png(L, path): L.save(path.replace('.png', '.ops.json'))
D = '/home/user/b2d/t1/'; A = AGE['child']
def bottle(L, x, y, s):
    L.poly([(x - 0.16 * s, y), (x + 0.16 * s, y), (x + 0.17 * s, y - 0.55 * s), (x + 0.07 * s, y - 0.8 * s), (x + 0.05 * s, y - 1.0 * s), (x - 0.05 * s, y - 1.0 * s), (x - 0.07 * s, y - 0.8 * s), (x - 0.17 * s, y - 0.55 * s)], '#6E8A6E', smooth=False, grad=0.3, light=(1, 0), alpha=0.95)
    L.rect(x - 0.13 * s, y - 0.48 * s, x + 0.13 * s, y - 0.12 * s, '#3A1E14', alpha=0.85, rough=0.3)
    L.rect(x - 0.06 * s, y - 1.04 * s, x + 0.06 * s, y - 0.97 * s, '#C8322B', rough=0.2)
    L.stroke([(x + 0.08 * s, y - 0.5 * s), (x + 0.1 * s, y - 0.15 * s)], '#E8F2E0', 0.03 * s, alpha=0.7)
for i, (bl, ex) in enumerate([(0, 'smile'), (1, 'smile')]):
    h = Layer(1200, 1500, 'HERO')
    bust(h, 560, 420, 470, 'child', expr=ex, look=(1, 0), blink=bl, outfit=dict(top='#E9DCC2', top_hi='#F6EEDC', braces='#7A3B2E', shirt='#EFE6D2'))
    # carrier
    cx, cy, s = 700, 1000, 140
    h.rect(cx - 2.0 * s * 0.6, cy - 0.35 * s, cx + 2.0 * s * 0.6, cy + 0.05 * s, '#8A6A44', grad=0.2, rough=0.5)
    for k in range(3): bottle(h, cx - 0.8 * s + k * 0.8 * s * 1.0, cy - 0.3 * s, s)
    for k in range(3): bottle(h, cx - 0.4 * s + k * 0.8 * s, cy - 0.1 * s, s * 1.05)
    h.rect(cx - 1.2 * s, cy - 0.1 * s, cx + 1.2 * s, cy + 0.25 * s, '#9A7A50', grad=0.2, rough=0.5)
    h.stroke([(cx - 0.9 * s, cy - 0.2 * s), (cx - 0.6 * s, cy - 1.45 * s), (cx + 0.6 * s, cy - 1.45 * s), (cx + 0.9 * s, cy - 0.2 * s)], '#6E6A62', 9, 9)
    # arm + hand on handle
    h.stroke([(860, 820), (800, 760), (720, 790)], "#E9DCC2", 70, 55, smooth=True)
    hand(h, cx - 10, cy - 1.45 * s, 105, A['skin'], A['sh'], angle=90, grip=True)
    # coins in other hand
    hand(h, 330, 900, 100, A["skin"], A["sh"], angle=-60, grip=False)
    for k in range(3): h.ellipse(330 + k * 22, 860 - k * 6, 18, 16, '#C9C2B0', grad=0.4, rough=0.2)
    layer_png(h, D + f'kid{i}.png')
print('ok')
