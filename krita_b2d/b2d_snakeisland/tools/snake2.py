"""Snake Island kit: a fictional Brazilian herpetologist on the Buffett rig, Queimada Grande, golden lancehead (friendly stylised, no strike), lighthouse, navy boat."""
import numpy as np
from warren2 import AGE, Rig, bust, LINE
from kit2 import person, crowd
from props import hand
AGE['herp'] = {**AGE['young'], 'hair': '#1E1410', 'hair_hi': '#4A3428', 'brow': '#1A1410', 'glasses': None, 'suit': None, 'base': 'young', 'skin': '#C08060', 'blush': '#D87A66', 'head_scale': (0.98, 1.0)}
FIELD = {'top': '#5A7A52', 'top_hi': '#7A9A6E', 'shirt': '#E8E0C8'}
OCEAN, OCEAN2, JUNGLE, JUNGLE2, ROCK, GOLD, GOLD2 = '#1E6A9A', '#4A9AC8', '#2E5A32', '#4A7A42', '#7A746A', '#D8A83A', '#B8862A'

def herp(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True, cap=True):
    fm = bust(L, cx, cy, size, 'herp', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=FIELD, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['herp']['head_scale']
    if body:
        Rb = Rig(L, cx, cy, size, flip)
        for x in (300, 780): Rb.poly([(x - 70, 1250), (x + 70, 1250), (x + 70, 1350), (x - 70, 1350)], '#4A6A44', smooth=False)
        Rb.poly([(470, 1160), (650, 1160), (640, 1240), (480, 1240)], '#E8D04A', smooth=False)   # ICMBio-style badge patch, no text
    if cap:
        R.poly([(250, 300), (290, 140), (430, 70), (660, 70), (800, 150), (830, 300)], '#C9B88A', grad=0.25, light=(1, -1), streak=0.1)
        R.poly([(790, 270), (990, 300), (920, 340), (780, 320)], '#A8986A', smooth=False)
    return fm

def lancehead(L, pts, w=34, head=True, tongue=False, col=GOLD):
    """Stylised golden lancehead along a path: smooth body, saddle marks, calm eye. Pure body language, no strike."""
    P = np.array(pts, float)
    L.stroke([tuple(p) for p in P], col, w, w * 0.35)
    n = len(P)
    for k in range(1, n - 1, 1):
        a, b = P[k - 1], P[k + 1]; m = P[k]
        L.ellipse(m[0], m[1], w * 0.28, w * 0.22, GOLD2, alpha=0.8)
    if head:
        hx, hy = P[0]; d = P[0] - P[1]; d = d / (np.hypot(*d) + 1e-6)
        L.poly([(hx - d[1] * w * 0.6, hy + d[0] * w * 0.6), (hx + d[0] * w * 1.3, hy + d[1] * w * 1.3), (hx + d[1] * w * 0.6, hy - d[0] * w * 0.6), (hx - d[0] * w * 0.4, hy - d[1] * w * 0.4)], col, grad=0.2, light=(1, -1))
        ex, ey = hx + d[0] * w * 0.5 - d[1] * w * 0.3, hy + d[1] * w * 0.5 + d[0] * w * 0.3
        L.ellipse(ex, ey, w * 0.14, w * 0.14, '#2A1E10'); L.ellipse(ex + w * 0.04, ey - w * 0.04, w * 0.04, w * 0.04, '#FFF6D8')
        if tongue: L.stroke([(hx + d[0] * w * 1.3, hy + d[1] * w * 1.3), (hx + d[0] * w * 2.0, hy + d[1] * w * 2.0)], '#C9302C', 4)

def island(L, cx, base, w, h, rng, lit=False):
    L.poly([(cx - w * 0.5, base), (cx - w * 0.42, base - h * 0.55), (cx - w * 0.2, base - h * 0.9), (cx + w * 0.05, base - h), (cx + w * 0.3, base - h * 0.7), (cx + w * 0.5, base)], ROCK, grad=0.3, light=(1, -1), streak=0.15)
    for _ in range(26):
        x = rng.uniform(cx - w * 0.38, cx + w * 0.38); top = base - h * (0.95 - abs(x - cx) / w * 1.3)
        L.ellipse(x, top + rng.uniform(10, h * 0.25), w * rng.uniform(0.05, 0.09), h * rng.uniform(0.08, 0.14), [JUNGLE, JUNGLE2][rng.integers(2)])
    lighthouse(L, cx + w * 0.22, base - h * 0.68, h * 0.35, lit)

def lighthouse(L, x, base, h, lit=False):
    L.poly([(x - h * 0.12, base), (x - h * 0.08, base - h), (x + h * 0.08, base - h), (x + h * 0.12, base)], '#F2EEE6', grad=0.2, light=(1, -1), smooth=False)
    for k in range(3): L.rect(x - h * 0.11 + k * h * 0.012, base - h * (0.3 + k * 0.3), x + h * 0.11 - k * h * 0.012, base - h * (0.2 + k * 0.3), '#C9302C')
    L.rect(x - h * 0.1, base - h * 1.15, x + h * 0.1, base - h, '#FFE6A0' if lit else '#C9D8E4'); L.poly([(x - h * 0.12, base - h * 1.15), (x, base - h * 1.28), (x + h * 0.12, base - h * 1.15)], '#3A3A3E', smooth=False)
    if lit: L.glow(x, base - h * 1.08, h * 0.5, '#FFE6A0', 0.8)

def navyboat(L, x, base, s):
    L.poly([(x - s * 0.5, base - s * 0.12), (x + s * 0.5, base - s * 0.15), (x + s * 0.38, base), (x - s * 0.42, base)], '#8A929A', grad=0.2, smooth=False)
    L.rect(x - s * 0.2, base - s * 0.3, x + s * 0.15, base - s * 0.13, '#D8DCE0', grad=0.1); [L.rect(x - s * 0.15 + k * s * 0.08, base - s * 0.26, x - s * 0.1 + k * s * 0.08, base - s * 0.2, '#3A4A5A') for k in range(4)]
    L.stroke([(x, base - s * 0.3), (x, base - s * 0.5)], '#3A3A3E', 4, smooth=False); L.poly([(x, base - s * 0.5), (x + s * 0.1, base - s * 0.47), (x, base - s * 0.44)], '#2E8A4A', smooth=False)
    L.rect(x - s * 0.42, base - s * 0.1, x + s * 0.45, base - s * 0.07, '#2E8A4A')

def bird(L, x, y, s, col='#8A6A4A'):
    L.ellipse(x, y, s * 0.5, s * 0.35, col, grad=0.2, light=(1, -1)); L.ellipse(x + s * 0.4, y - s * 0.25, s * 0.22, s * 0.2, col)
    L.poly([(x + s * 0.6, y - s * 0.28), (x + s * 0.8, y - s * 0.24), (x + s * 0.6, y - s * 0.2)], '#3A2A1E', smooth=False); L.ellipse(x + s * 0.46, y - s * 0.3, s * 0.05, s * 0.05, '#1A1A1A')
    L.poly([(x - s * 0.4, y - s * 0.1), (x - s * 0.8, y - s * 0.3), (x - s * 0.7, y + s * 0.05)], col, smooth=False)
