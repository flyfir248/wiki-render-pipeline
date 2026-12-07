"""Annie Moore kit: a 17-year-old Irish girl (1892) on the Buffett rig, her brothers, an inspector, the 1892 wooden Ellis Island station, steamship, gold coin."""
import numpy as np
from warren2 import AGE, Rig, bust, LINE
from kit2 import person, crowd
from props import hand
AGE['annie'] = {**AGE['teen'], 'hair': '#6A2E1A', 'hair_hi': '#9A4A2A', 'brow': '#5A2A18', 'glasses': None, 'suit': None, 'base': 'teen', 'skin': '#F2C2A2', 'blush': '#F09A86', 'head_scale': (0.95, 1.0)}
AGE['annie_old'] = {**AGE['middle'], 'hair': '#7A5A4A', 'hair_hi': '#A88A78', 'brow': '#5A3A2A', 'glasses': None, 'suit': None, 'base': 'middle', 'skin': '#EEB898', 'blush': '#E89A86', 'head_scale': (1.0, 0.98)}
AGE['boy'] = {**AGE['child'], 'hair': '#7A3A1E', 'hair_hi': '#A85A32', 'brow': '#6A3018', 'base': 'child', 'skin': '#F2C2A2', 'blush': '#F09A86', 'head_scale': (0.96, 0.95)}
AGE['inspector'] = {**AGE['middle'], 'hair': '#4A3A30', 'hair_hi': '#6A5A4E', 'brow': '#3A2A20', 'glasses': None, 'suit': ('#1E2A4A', '#3A4A6A', '#1E2A4A'), 'base': 'middle', 'skin': '#E8B090', 'head_scale': (1.06, 0.96)}
SHAWL = {'top': '#3E5A3A', 'top_hi': '#5A7A52', 'shirt': '#E8DCC4'}
SHAWL_OLD = {'top': '#4A3A4E', 'top_hi': '#6A5A6E', 'shirt': '#EEE6D6'}
JACKET = {'top': '#5A4A3A', 'top_hi': '#7A6A54', 'shirt': '#E8E0CC'}
HARBOUR, HARBOUR2, PINE, PINE2, SLATE, COPPER = '#3A5A72', '#5A7A92', '#D8B884', '#B8945E', '#5A6A7A', '#6AAA98'

def annie(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True, old=False):
    k = 'annie_old' if old else 'annie'
    R0 = Rig(L, cx, cy, size, flip); R0.hx, R0.hy = AGE[k]['head_scale']
    R0.ell(250, 330, 110, 100, AGE[k]['hair'], grad=0.2, light=(1, -1))   # pinned-up bun at the back of the head
    fm = bust(L, cx, cy, size, k, expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=SHAWL_OLD if old else SHAWL, body=body)
    R1 = Rig(L, cx, cy, size, flip); R1.hx, R1.hy = AGE[k]['head_scale']
    R1.stroke([(420, 300), (380, 420), (400, 560), (370, 640)], AGE[k]['hair'], 26, 8)   # loose lock by the ear
    R1.stroke([(470, 190), (620, 200), (760, 250)], AGE[k]['hair_hi'], 14, 6, alpha=0.8)   # side-swept fringe
    R1.ell(640, 840, 40, 14, '#D88A7A', alpha=0.5)   # soft lip colour
    if body:
        Rb = Rig(L, cx, cy, size, flip)
        Rb.poly([(150, 1150), (420, 1060), (560, 1260), (700, 1060), (970, 1150), (980, 1250), (560, 1340), (140, 1250)], '#2E4A30' if not old else '#3A2E3E', grad=0.2, light=(1, -1))   # knitted shawl
        for j in range(7): Rb.stroke([(200 + j * 110, 1180), (230 + j * 110, 1230)], '#7A9A6A' if not old else '#7A6A7E', 6, alpha=0.6)
        Rb.ell(560, 1290, 26, 26, '#C9A24A')   # shawl pin
    return fm

def boy(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    fm = bust(L, cx, cy, size, 'boy', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=JACKET, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['boy']['head_scale']
    R.poly([(240, 300), (280, 120), (420, 20), (600, 10), (830, 130), (910, 300), (840, 320), (560, 280), (280, 320)], '#4A4038', grad=0.2, light=(1, -1))   # flat cap
    R.poly([(820, 280), (970, 300), (900, 330)], '#3A3028', smooth=False)
    return fm

def inspector(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    fm = bust(L, cx, cy, size, 'inspector', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['inspector']['head_scale']
    R.poly([(710, 655), (770, 630), (850, 636), (880, 676), (830, 690), (770, 684), (720, 692)], '#4A3A30', rough=0.8)   # moustache
    R.poly([(270, 290), (300, 150), (560, 110), (820, 150), (850, 290)], '#1E2A4A', grad=0.2, light=(1, -1)); R.poly([(800, 270), (960, 300), (870, 320), (780, 300)], '#14182A', smooth=False)   # official cap
    R.stroke([(310, 250), (830, 250)], '#C9A24A', 12)
    return fm

def station(L, x, base, w, h, lit=False):
    """The 1892 wooden station: long pine hall, slate roof, four corner towers with flags."""
    L.rect(x, base - h * 0.55, x + w, base, PINE, grad=0.25, light=(1, -1), streak=0.12)
    for j in range(14): L.stroke([(x + 20 + j * w / 14, base - h * 0.5), (x + 20 + j * w / 14, base - 10)], PINE2, 4, smooth=False, alpha=0.6)
    for r in range(2):
        for c in range(9): L.rect(x + 40 + c * w / 9.4, base - h * (0.47 - r * 0.2), x + 40 + c * w / 9.4 + w * 0.05, base - h * (0.34 - r * 0.2), '#FFE2A0' if lit and (r + c) % 2 else '#4A5A6A')
    L.poly([(x - 10, base - h * 0.55), (x + w * 0.1, base - h * 0.72), (x + w * 0.9, base - h * 0.72), (x + w + 10, base - h * 0.55)], SLATE, grad=0.2, smooth=False)
    for tx in (x + w * 0.02, x + w * 0.3, x + w * 0.62, x + w * 0.9):
        L.rect(tx, base - h * 0.95, tx + w * 0.08, base - h * 0.5, PINE, grad=0.2, light=(1, -1))
        L.poly([(tx - 8, base - h * 0.95), (tx + w * 0.04, base - h * 1.08), (tx + w * 0.08 + 8, base - h * 0.95)], SLATE, smooth=False)
        L.stroke([(tx + w * 0.04, base - h * 1.08), (tx + w * 0.04, base - h * 1.2)], '#3A3A3E', 4, smooth=False)
        L.poly([(tx + w * 0.04, base - h * 1.2), (tx + w * 0.1, base - h * 1.17), (tx + w * 0.04, base - h * 1.14)], '#C9302C', smooth=False)
    L.rect(x + w * 0.44, base - h * 0.3, x + w * 0.56, base, '#5A3A28')

def liberty(L, x, base, h, col=COPPER):
    """Distant statue silhouette on its pedestal, no detail."""
    L.rect(x - h * 0.12, base - h * 0.35, x + h * 0.12, base, '#8A8A80', grad=0.2)
    L.poly([(x - h * 0.07, base - h * 0.35), (x - h * 0.05, base - h * 0.85), (x + h * 0.05, base - h * 0.85), (x + h * 0.07, base - h * 0.35)], col, grad=0.2, smooth=False)
    L.ellipse(x, base - h * 0.9, h * 0.04, h * 0.05, col); L.stroke([(x + h * 0.04, base - h * 0.8), (x + h * 0.09, base - h * 1.05)], col, h * 0.025, smooth=False)
    L.glow(x + h * 0.09, base - h * 1.07, h * 0.05, '#FFE6A0', 0.8)

def steamship(L, x, base, s, lit=False):
    L.poly([(x - s * 0.5, base - s * 0.14), (x + s * 0.55, base - s * 0.17), (x + s * 0.42, base), (x - s * 0.44, base)], '#2A2A30', grad=0.2, smooth=False)
    L.rect(x - s * 0.45, base - s * 0.16, x + s * 0.5, base - s * 0.13, '#C9302C')
    L.rect(x - s * 0.25, base - s * 0.27, x + s * 0.3, base - s * 0.16, '#E8E2D2', grad=0.1)
    for k in range(8): L.ellipse(x - s * 0.2 + k * s * 0.06, base - s * 0.215, s * 0.012, s * 0.012, '#FFE2A0' if lit else '#3A4A5A')
    for fx in (-0.08, 0.12): L.rect(x + s * fx, base - s * 0.42, x + s * (fx + 0.06), base - s * 0.27, '#1E1E22'); L.rect(x + s * fx, base - s * 0.42, x + s * (fx + 0.06), base - s * 0.38, '#C9302C')
    for mx in (-0.38, 0.4): L.stroke([(x + s * mx, base - s * 0.14), (x + s * mx, base - s * 0.55)], '#2A1E16', 4, smooth=False)

def coin(L, cx, cy, r):
    L.glow(cx, cy, r * 2.2, '#FFE6A0', 0.6)
    L.ellipse(cx, cy, r, r, '#D8A83A', grad=0.4, light=(1, -1)); L.ellipse(cx, cy, r * 0.82, r * 0.82, '#E8BE52', grad=0.3, light=(1, -1))
    L.ellipse(cx - r * 0.05, cy - r * 0.05, r * 0.35, r * 0.42, '#C9962E')   # profile shape, no lettering
    for k in range(13): a = k * 0.483; L.ellipse(cx + np.cos(a) * r * 0.68, cy + np.sin(a) * r * 0.68, r * 0.035, r * 0.035, '#B8862A')
