"""Samoa kit: a Samoan shopkeeper on the Buffett rig, Apia waterfront, fale, calendar, Pacific globe with the date line, port, 1892 ships."""
import numpy as np
from warren2 import AGE, Rig, bust, LINE
from kit2 import person, crowd
from props import hand
AGE['sina'] = {**AGE['young'], 'hair': '#1A1210', 'hair_hi': '#3A2A22', 'brow': '#1A1210', 'glasses': None, 'suit': None, 'base': 'young', 'skin': '#B87A54', 'blush': '#C86A5A', 'long': True, 'head_scale': (0.96, 1.0)}
PULETASI = {'top': '#2E8A8A', 'top_hi': '#4AAAAA', 'shirt': '#F2E8D0'}
SEA, LAGOON, PALM, PALM2, SAND, NIGHT = '#1E6A9A', '#4AC4C8', '#3E8A4A', '#5AAA5A', '#F2E2B8', '#141E3A'

def sina(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    R0 = Rig(L, cx, cy, size, flip); R0.hx, R0.hy = AGE['sina']['head_scale']
    R0.poly([(300, 220), (210, 520), (200, 900), (250, 1120), (400, 1150), (470, 900), (460, 500), (420, 240)], '#1A1210', grad=0.2, light=(1, -1), streak=0.15)   # long hair down the back
    fm = bust(L, cx, cy, size, 'sina', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=PULETASI, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['sina']['head_scale']
    for k in range(6): a = k * 1.047; R.ell(300 + np.cos(a) * 45, 330 + np.sin(a) * 45, 34, 22, '#E84A5A')   # hibiscus behind the ear
    R.ell(300, 330, 20, 20, '#F2C84A')
    if body:
        Rb = Rig(L, cx, cy, size, flip)
        for k in range(5): Rb.stroke([(180 + k * 170, 1250), (240 + k * 170, 1200), (300 + k * 170, 1250)], '#F2E8D0', 8, alpha=0.7)   # siapo-style pattern
        for k in range(5): Rb.ell(230 + k * 170, 1330, 20, 20, '#1E5A5A')
    return fm

def palm(L, x, base, h, rng, lean=0.15):
    top = (x + h * lean, base - h)
    L.stroke([(x, base), (x + h * lean * 0.4, base - h * 0.5), top], '#7A5A3A', h * 0.05, h * 0.03)
    for k in range(8):
        a = -2.9 + k * 0.42; ex = top[0] + np.cos(a) * h * 0.38; ey = top[1] + np.sin(a) * h * 0.2 + h * 0.08
        L.stroke([top, ((top[0] + ex) / 2, min(top[1], ey) - h * 0.06), (ex, ey)], [PALM, PALM2][k % 2], h * 0.05, h * 0.01)

def fale(L, x, base, w, h, lit=False):
    for k in range(6): L.stroke([(x + k * w / 5, base), (x + k * w / 5, base - h * 0.5)], '#7A5A3A', w * 0.03, smooth=False)
    L.poly([(x - w * 0.1, base - h * 0.5), (x + w / 2, base - h), (x + w * 1.1, base - h * 0.5)], '#B8945E', grad=0.2, smooth=True)
    L.rect(x, base - 10, x + w, base, '#9A8A6A')
    if lit: L.glow(x + w / 2, base - h * 0.25, w * 0.6, '#FFD88A', 0.5)

def calendar(L, x, y, w, h, missing=True, torn=False):
    L.rect(x, y, x + w, y + h, '#F6F2EA', grad=0.1); L.rect(x, y, x + w, y + h * 0.18, '#C9302C')
    for k in range(2): L.ellipse(x + w * (0.3 + k * 0.4), y, w * 0.03, w * 0.05, '#3A3A3E')
    cw, ch = w / 7, h * 0.82 / 5
    for r in range(5):
        for c in range(7):
            cx0, cy0 = x + c * cw, y + h * 0.18 + r * ch
            L.rect(cx0 + 4, cy0 + 4, cx0 + cw - 4, cy0 + ch - 4, '#E8E2D6')
            n = r * 7 + c
            for d in range(1 + n % 3): L.ellipse(cx0 + cw * (0.25 + d * 0.2), cy0 + ch * 0.35, cw * 0.06, cw * 0.06, '#8A8478')
            if missing and r == 4 and c == 5:
                L.rect(cx0 + 4, cy0 + 4, cx0 + cw - 4, cy0 + ch - 4, '#2E6AB0' if not torn else '#F6F2EA', alpha=0.9)
                L.stroke([(cx0 + 10, cy0 + 10), (cx0 + cw - 10, cy0 + ch - 10)], '#C9302C', cw * 0.08); L.stroke([(cx0 + cw - 10, cy0 + 10), (cx0 + 10, cy0 + ch - 10)], '#C9302C', cw * 0.08)

def globe(L, cx, cy, r, rng, shift=0.0):
    L.ellipse(cx, cy, r, r, '#2E7AB8', grad=0.4, light=(1, -1))
    for (dx, dy, rx, ry) in ((-0.55, -0.1, 0.35, 0.5), (0.55, 0.35, 0.3, 0.22), (0.35, -0.45, 0.25, 0.15)): L.ellipse(cx + dx * r, cy + dy * r, rx * r, ry * r, '#6AA04A', grad=0.2)
    pts = [(cx + (0.05 + 0.08 * np.sin(t * 3)) * r + (0.12 * r if (t > -0.3 and t < 0.2) else 0) * (1 - shift) - (0.12 * r if (t > -0.3 and t < 0.2) else 0) * shift * 0, cy + t * r) for t in np.linspace(-0.95, 0.95, 30)]
    L.stroke(pts, '#F2E8D0', r * 0.015, alpha=0.9)
    L.ellipse(cx + (0.12 - 0.2 * shift) * r, cy - 0.05 * r, r * 0.03, r * 0.03, '#E84A5A')

def ship(L, x, base, s):
    L.poly([(x - s * 0.5, base - s * 0.12), (x + s * 0.5, base - s * 0.15), (x + s * 0.4, base), (x - s * 0.42, base)], '#3A2A1E', grad=0.2, smooth=False)
    for k, mx in enumerate((-0.22, 0.05, 0.3)):
        L.stroke([(x + s * mx, base - s * 0.12), (x + s * mx, base - s * (0.8 - k * 0.06))], '#2A1E16', 4, smooth=False)
        for j in range(3): L.rect(x + s * mx - s * 0.1, base - s * (0.75 - k * 0.06 - j * 0.2), x + s * mx + s * 0.1, base - s * (0.6 - k * 0.06 - j * 0.2), '#EAE2CE', grad=0.2)
