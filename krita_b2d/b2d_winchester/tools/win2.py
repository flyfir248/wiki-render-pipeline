"""Winchester House kit: Sarah Winchester (stylised, not a likeness) on the Buffett rig, Victorian house that grows, door to nowhere, stairs to the ceiling, tiny-step stairs, 1906 tower."""
import numpy as np
from warren2 import AGE, Rig, bust, LINE
from kit2 import person, crowd, tree
from props import hand
AGE['sarah'] = {**AGE['middle'], 'hair': '#3A2A22', 'hair_hi': '#5A4438', 'brow': '#2E2018', 'glasses': None, 'suit': None, 'base': 'middle', 'skin': '#F0C2A4', 'blush': '#E89A8A', 'head_scale': (0.92, 1.0)}
MOURNING = {'top': '#2A2430', 'top_hi': '#463E4C', 'shirt': '#2A2430'}
PAINT, PAINT2, TRIM, ROOF, ROOF2, LAWN, GRAVEL = '#E8D2A8', '#D4BC90', '#8A3A2E', '#7A4A3E', '#5A3A30', '#7AAA5A', '#D8CCB4'

def sarah(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    R0 = Rig(L, cx, cy, size, flip); R0.hx, R0.hy = AGE['sarah']['head_scale']
    R0.ell(300, 230, 110, 100, AGE['sarah']['hair'], grad=0.2, light=(1, -1))   # bun
    fm = bust(L, cx, cy, size, 'sarah', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=MOURNING, body=body)
    if body:
        Rb = Rig(L, cx, cy, size, flip)
        Rb.poly([(430, 1000), (690, 1000), (680, 1130), (440, 1130)], '#F2ECE0', smooth=False)   # high lace collar
        for k in range(6): Rb.ell(450 + k * 46, 1135, 22, 14, '#F2ECE0')
        Rb.ell(560, 1180, 30, 30, '#C9A24A'); Rb.ell(560, 1180, 16, 16, '#4A2A5A')   # brooch
    return fm

def house(L, x, base, s, wings=0, towers=0, rng=None, lit=False, scaffold=False, broken=False):
    """Victorian house at scale s; wings and towers add on, each slightly different."""
    def block(x0, w, h, col=PAINT, gable=True):
        L.rect(x0, base - h, x0 + w, base, col, grad=0.2, light=(1, -1), streak=0.06)
        if gable: L.poly([(x0 - 10, base - h), (x0 + w / 2, base - h - w * 0.45), (x0 + w + 10, base - h)], ROOF, grad=0.2, smooth=False)
        else: L.rect(x0 - 10, base - h - 20, x0 + w + 10, base - h, ROOF2)
        nr = max(1, int(h // (s * 0.32))); nc = max(1, int(w // (s * 0.22)))
        for r in range(nr):
            for c in range(nc):
                wx = x0 + (c + 0.5) * w / nc; wy = base - h + (r + 0.35) * h / nr
                L.rect(wx - s * 0.05, wy, wx + s * 0.05, wy + s * 0.14, '#FFE2A0' if lit and (r + c) % 3 == 0 else '#4A5A6A'); L.rect(wx - s * 0.06, wy - 6, wx + s * 0.06, wy, TRIM)
    block(x, s, s * 0.8)
    L.rect(x + s * 0.42, base - s * 0.25, x + s * 0.58, base, '#5A3A28'); L.rect(x - s * 0.05, base - s * 0.3, x + s * 1.05, base - s * 0.27, TRIM)
    for k in range(wings):
        side = 1 if k % 2 == 0 else -1; off = (k // 2 + 1)
        w = s * (0.55 + 0.1 * (k % 3)); h = s * (0.6 + 0.25 * (k % 4))
        x0 = x + s + (off - 1) * s * 0.6 if side > 0 else x - off * s * 0.6
        block(x0, w, h, [PAINT, PAINT2][k % 2], gable=k % 3 != 1)
    for k in range(towers):
        tx = x + s * (0.1 + 0.55 * k) if k < 2 else x + s * (1.2 + 0.5 * (k - 2)); th = s * (1.3 + 0.35 * (k % 3))
        if broken and k == 0:
            L.poly([(tx, base - s * 0.8), (tx + s * 0.18, base - s * 0.8), (tx + s * 0.6, base - th * 0.9), (tx + s * 0.45, base - th * 0.95)], PAINT2, grad=0.2, smooth=False); continue
        L.rect(tx, base - th, tx + s * 0.18, base - s * 0.75, PAINT2, grad=0.2, light=(1, -1)); L.poly([(tx - 8, base - th), (tx + s * 0.09, base - th - s * 0.25), (tx + s * 0.18 + 8, base - th)], ROOF2, smooth=False)
        L.rect(tx + s * 0.05, base - th + s * 0.08, tx + s * 0.13, base - th + s * 0.2, '#4A5A6A')
    if scaffold:
        for k in range(5): L.stroke([(x + s * 1.0 + k * s * 0.15, base), (x + s * 1.0 + k * s * 0.15, base - s * 1.0)], '#B8945E', 6, smooth=False)
        for k in range(4): L.stroke([(x + s * 0.98, base - k * s * 0.25 - s * 0.1), (x + s * 1.62, base - k * s * 0.25 - s * 0.1)], '#B8945E', 6, smooth=False)

def stairs(L, x, base, w, steps, rise, run, col='#8A5A3A', ceiling=None):
    for k in range(steps):
        L.rect(x + k * run, base - (k + 1) * rise, x + k * run + run + 4, base, col if k % 2 else '#7A4A30', grad=0.1)
        L.rect(x + k * run, base - (k + 1) * rise - 6, x + k * run + run + 4, base - (k + 1) * rise, '#A87A52')
    L.stroke([(x, base - rise * 4), (x + steps * run, base - rise * (steps + 4))], '#5A3A28', 10)
    if ceiling: L.rect(x - 200, ceiling - 80, x + steps * run + 200, ceiling, '#E8DCC8', grad=0.1)

def door(L, x, y, w, h, open_=True):
    L.rect(x - 14, y - 14, x + w + 14, y + h, TRIM); L.rect(x, y, x + w, y + h, '#1E2A3E' if open_ else '#5A3A28')
    if open_: L.poly([(x + w, y), (x + w + w * 0.6, y + h * 0.06), (x + w + w * 0.6, y + h * 0.94), (x + w, y + h)], '#6A4A30', grad=0.2, smooth=False); L.ellipse(x + w + w * 0.5, y + h * 0.5, 8, 8, '#C9A24A')
