"""Christmas Island red crab kit: a fictional park ranger on the Buffett rig, red crabs (detailed hero + light swarm), rainforest, road, crab bridge, cliffs, beach."""
import numpy as np
from warren2 import AGE, Rig, bust, LINE
from kit2 import person, crowd
from props import hand
AGE['ranger'] = {**AGE['young'], 'hair': '#2A1E16', 'hair_hi': '#5A4030', 'brow': '#241812', 'glasses': None, 'suit': None, 'base': 'young', 'skin': '#D89A74', 'blush': '#E08070', 'bob': True, 'head_scale': (0.94, 0.98)}
PARKS = {'top': '#4A6A4A', 'top_hi': '#6A8A62', 'shirt': '#E8E0C8'}
CRAB, CRAB2, CRAB_SH, FOREST, FOREST2, OCEAN, OCEAN2, SAND, ROAD = '#D8301E', '#F2503A', '#8A1E14', '#2E6A3A', '#4A8A4A', '#1E6AA0', '#4A9AD0', '#E8D8B8', '#5A5A5E'

def ranger(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    fm = bust(L, cx, cy, size, 'ranger', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=PARKS, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['ranger']['head_scale']
    R.poly([(120, 330), (400, 270), (700, 270), (980, 330), (900, 370), (560, 345), (200, 370)], '#7A6A4A', grad=0.2, light=(1, -1))   # bush hat brim
    R.poly([(320, 310), (360, 150), (470, 90), (640, 90), (740, 150), (780, 310)], '#8A7A56', grad=0.25, light=(1, -1))
    R.stroke([(330, 280), (770, 280)], '#3A2A1E', 22, 22)
    if body:
        Rb = Rig(L, cx, cy, size, flip); Rb.ell(780, 1240, 60, 60, '#C9A24A'); Rb.ell(780, 1240, 34, 34, CRAB)   # badge with a crab colour
    return fm

def crab(L, x, y, s, col=CRAB, face=True, claw_up=0.0):
    for side in (-1, 1):
        for k in range(4):
            a = 0.35 + k * 0.32
            L.stroke([(x + side * s * 0.35, y + s * 0.05), (x + side * s * (0.35 + 0.35 * np.cos(a)), y - s * 0.12 + s * 0.1 * k), (x + side * s * (0.55 + 0.35 * np.cos(a)), y + s * 0.35)], CRAB_SH, s * 0.08, s * 0.04)
        L.stroke([(x + side * s * 0.3, y - s * 0.12), (x + side * s * 0.55, y - s * (0.35 + 0.2 * claw_up))], col, s * 0.12, s * 0.1)
        L.ellipse(x + side * s * 0.6, y - s * (0.42 + 0.2 * claw_up), s * 0.16, s * 0.12, col, grad=0.3, light=(1, -1))
    L.ellipse(x, y, s * 0.45, s * 0.3, col, grad=0.35, light=(1, -1)); L.ellipse(x - s * 0.1, y - s * 0.1, s * 0.15, s * 0.07, CRAB2, alpha=0.7)
    if face:
        for side in (-1, 1): L.stroke([(x + side * s * 0.12, y - s * 0.2), (x + side * s * 0.15, y - s * 0.36)], col, s * 0.05); L.ellipse(x + side * s * 0.15, y - s * 0.38, s * 0.06, s * 0.06, '#1A1210')

def crab_dot(L, x, y, s, col=CRAB):
    """Cheap swarm crab: 4 ops."""
    L.stroke([(x - s * 0.8, y + s * 0.3), (x - s * 0.5, y - s * 0.2), (x + s * 0.5, y - s * 0.2), (x + s * 0.8, y + s * 0.3)], CRAB_SH, s * 0.18)
    L.ellipse(x - s * 0.55, y - s * 0.35, s * 0.2, s * 0.15, col); L.ellipse(x + s * 0.55, y - s * 0.35, s * 0.2, s * 0.15, col)
    L.ellipse(x, y, s * 0.45, s * 0.3, col, grad=0.3, light=(1, -1))

def swarm(L, rng, n, x0, x1, y0, y1, s0, s1, col=CRAB):
    pts = sorted([(rng.uniform(x0, x1), rng.uniform(y0, y1)) for _ in range(n)], key=lambda p: p[1])
    for x, y in pts: crab_dot(L, x, y, s0 + (s1 - s0) * (y - y0) / max(1, y1 - y0), [col, CRAB2, '#C02A1A'][int(x) % 3])

def palm_tree(L, x, base, h, lean=0.1):
    top = (x + h * lean, base - h)
    L.stroke([(x, base), (x + h * lean * 0.4, base - h * 0.5), top], '#7A5A3A', h * 0.05, h * 0.03)
    for k in range(7):
        a = -2.9 + k * 0.45; ex = top[0] + np.cos(a) * h * 0.36; ey = top[1] + np.sin(a) * h * 0.18 + h * 0.1
        L.stroke([top, ((top[0] + ex) / 2, min(top[1], ey) - h * 0.05), (ex, ey)], [FOREST, FOREST2][k % 2], h * 0.05, h * 0.01)

def crab_bridge(L, x0, x1, y, h):
    for x in (x0, x1): L.rect(x - 20, y, x + 20, y + h, '#8A8A86', grad=0.2)
    L.poly([(x0 - 60, y), (x1 + 60, y), (x1 + 60, y + 30), (x0 - 60, y + 30)], '#9A9A94', grad=0.2, smooth=False)
    for k in range(int((x1 - x0) / 40) + 3): L.stroke([(x0 - 60 + k * 40, y), (x0 - 60 + k * 40, y - 60)], '#6A6A66', 5, smooth=False)
    L.stroke([(x0 - 60, y - 60), (x1 + 60, y - 60)], '#6A6A66', 6, smooth=False)
