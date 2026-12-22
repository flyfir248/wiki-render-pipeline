"""First cryopreservation (12 Jan 1967) environment library, Level-2. Glendale, California, January 1967: palms, a
low mid-century nursing home with a flat roof and big windows, finned sedans; the pale-green hospital room (crank bed,
venetian blinds, IV stand, bedside radio, flowers); the first cryocapsule, a steel cylinder frosting over in liquid
nitrogen vapour; a 1970s box truck on an Arizona desert highway; and a warehouse of tall steel dewars at the cryonics
facility. Palette: California gold and teal, hospital mint, stainless steel, frost white, nitrogen blue."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
MINT, MINT_D = '#BFD8C8', '#8AB0A0'
STEEL, STEEL_D, STEEL_HI = '#A8B0B8', '#5A6470', '#E8EEF4'
FROST = '#EEF6FA'
N2 = '#BFE0F4'
STUCCO = '#EFE2C8'


def csky(L, W, y1, rng, dusk=False):
    top, low = ('#5A7AB0', '#F4C890') if dusk else ('#5A9AD8', '#D8ECF4')
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix(top, low, (k / 79) ** 1.1), rough=0)
    for _ in range(5):
        cx, cy, w = rng.uniform(0, W), rng.uniform(80, y1 * 0.45), rng.uniform(160, 300)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.22, w * 0.07, 0, 14, 0.15, rng), '#FFF4E8', alpha=0.65)
    L.tag('winter sun, California sky'); L.tag('clouds')


def hills(L, W, y, rng, col='#8A9A7A'):
    pts = [(-20, y)] + [(x, y - 120 - 90 * np.sin(x / 210) - rng.uniform(0, 40)) for x in np.linspace(0, W, 24)] + [(W + 20, y)]
    L.poly(pts, col, grad=0.2, light=LT, alpha=0.8); L.tag('Verdugo hills')


def palm(L, x, base, h, rng):
    lean = rng.uniform(-0.08, 0.08)
    pts = [(x + lean * h * t * t, base - h * t) for t in np.linspace(0, 1, 12)]
    L.stroke(pts, '#7A6248', max(6, h * 0.035)); [L.stroke([(p[0] - h * 0.02, p[1]), (p[0] + h * 0.02, p[1])], '#5A4632', 2, alpha=0.5, smooth=False) for p in pts[1:-1]]
    tx, ty = pts[-1]
    for a in np.linspace(-2.9, -0.2, 9):
        ex, ey = tx + np.cos(a) * h * 0.32, ty + np.sin(a) * h * 0.18 + h * 0.12
        L.stroke([(tx, ty), ((tx + ex) / 2, ty + np.sin(a) * h * 0.2), (ex, ey)], rng.choice(['#3A6A3A', '#4A7A3A', '#2E5A34']), max(4, h * 0.03))
    L.tag('palm trees')


def nursing_home(L, x0, x1, base, h, rng):
    """A low 1960s nursing home: stucco walls, flat roof with a deep overhang, ribbon windows, a glass entrance, a sign."""
    W = x1 - x0
    L.rect(x0, base - h, x1, base, STUCCO, grad=0.25, light=LT, rough=0); L.tag('stucco walls')
    L.rect(x0 - 30, base - h - 26, x1 + 30, base - h, '#F4F0E8', rough=0); L.rect(x0 - 30, base - h, x1 + 30, base - h + 14, '#6A5A4A', alpha=0.5, rough=0); L.tag('flat roof overhang')
    for i in range(int(W / 110)):
        wx = x0 + 30 + i * 110
        L.rect(wx, base - h * 0.75, wx + 80, base - h * 0.35, '#5A7A8A' if rng.random() < 0.7 else '#FFE8B8', rough=0); L.stroke([(wx + 40, base - h * 0.75), (wx + 40, base - h * 0.35)], '#F4F0E8', 3, smooth=False)
    L.tag('ribbon windows')
    cx = x0 + W * 0.62; L.rect(cx - 70, base - h * 0.8, cx + 70, base, '#7AA0B0', alpha=0.85, rough=0); L.stroke([(cx, base - h * 0.8), (cx, base)], '#E8E8E4', 4, smooth=False); L.tag('glass entrance')
    L.rect(cx - 120, base - h - 90, cx + 120, base - h - 30, '#2E6A6A', rough=0); [L.rect(cx - 100 + k * 26, base - h - 74, cx - 86 + k * 26, base - h - 46, '#F4E8C8', rough=0) for k in range(8)]; L.tag('nursing home sign')
    L.rect(x0, base - 30, x1, base, '#8A7A6A', rough=0); [L.ellipse(x0 + 20 + k * 60, base - 34, 28, 18, '#4A7A3A') for k in range(int(W / 60))]; L.tag('planter of shrubs')


def car60(L, x, base, s, col='#C8D8D0', facing=1):
    f = facing
    L.poly([(x - s, base - s * 0.2), (x - s, base - s * 0.42), (x - s * 0.95 * f if f < 0 else x - s * 0.95, base - s * 0.48), (x + s, base - s * 0.42), (x + s, base - s * 0.2)], col, grad=0.35, light=LT, smooth=False)
    L.poly([(x - s * 0.5, base - s * 0.42), (x - s * 0.35, base - s * 0.66), (x + s * 0.35, base - s * 0.66), (x + s * 0.55, base - s * 0.42)], mix(col, '#FFFFFF', 0.3), grad=0.2, light=LT, smooth=False)
    L.poly([(x - s * 0.42, base - s * 0.44), (x - s * 0.3, base - s * 0.62), (x + s * 0.3, base - s * 0.62), (x + s * 0.46, base - s * 0.44)], '#5A6A78', alpha=0.85, smooth=False)
    L.stroke([(x - s, base - s * 0.3), (x + s, base - s * 0.3)], STEEL_HI, max(2, s * 0.03), smooth=False)
    L.poly([(x - s, base - s * 0.42), (x - s * 1.08, base - s * 0.56), (x - s * 0.8, base - s * 0.44)], col, smooth=False)
    for wx in (x - s * 0.6, x + s * 0.6): L.ellipse(wx, base - s * 0.18, s * 0.17, s * 0.17, '#1A1A1E'); L.ellipse(wx, base - s * 0.18, s * 0.08, s * 0.08, STEEL_HI)
    L.ellipse(x + s * 0.96, base - s * 0.32, s * 0.05, s * 0.05, '#FFF4C8'); L.rect(x - s * 1.0, base - s * 0.36, x - s * 0.94, base - s * 0.28, '#C9302C', rough=0)
    L.tag('finned 1960s sedan')


def street(L, W, y, H, rng):
    L.rect(-20, y, W + 20, y + 40, '#D8D0C0', rough=0); L.tag('sidewalk')
    L.rect(-20, y - 60, W + 20, y, '#6A9A4A', rough=0); L.tag('lawn')
    L.rect(-20, y + 40, W + 20, H, '#4A4A50', rough=0, grad=0.2); [L.rect(x, y + 190, x + 90, y + 200, '#E8D890', rough=0) for x in range(0, W, 200)]; L.tag('asphalt street, lane line')
    for _ in range(40): L.ellipse(rng.uniform(0, W), rng.uniform(y + 50, H), rng.uniform(6, 20), 3, '#3A3A40', alpha=0.5)


def hroom(L, W, H, rng):
    """A 1967 hospital room: mint walls, venetian blinds over a window with palms, a curtain rail, a wall clock, an outlet panel."""
    L.rect(0, 0, W, H * 0.62, MINT, grad=0.2, light=LT, rough=0); L.rect(0, H * 0.55, W, H * 0.62, MINT_D, rough=0); L.rect(0, H * 0.62, W, H, '#C8BCA8', rough=0)
    [L.stroke([(0, H * 0.62 + k * 60), (W, H * 0.62 + k * 60)], '#B8AC98', 2, alpha=0.5, smooth=False) for k in range(int(H * 0.38 / 60))]
    L.tag('mint walls'); L.tag('speckled vinyl floor')
    wx0, wx1, wy0, wy1 = W * 0.08, W * 0.55, H * 0.08, H * 0.4
    L.rect(wx0, wy0, wx1, wy1, '#9ACAE8', rough=0)
    for k in range(4): px = wx0 + 60 + k * 140; L.stroke([(px, wy1), (px + 10, wy0 + 120)], '#7A6248', 8); [L.stroke([(px + 10, wy0 + 120), (px + 10 + np.cos(a) * 80, wy0 + 140 + np.sin(a) * 40)], '#3A6A3A', 6) for a in np.linspace(-2.8, -0.3, 6)]
    for j in range(int((wy1 - wy0) / 22)): L.stroke([(wx0, wy0 + j * 22), (wx1, wy0 + j * 22)], '#F4F0E8', 8, alpha=0.75, smooth=False)
    L.tag('window with venetian blinds'); L.tag('palms outside')
    L.stroke([(0, H * 0.04), (W, H * 0.04)], STEEL, 6, smooth=False); L.rect(wx1 + 20, H * 0.04, wx1 + 140, H * 0.58, '#E8D8B0', grad=0.4, light=LT, rough=0); L.tag('curtain on a rail')
    L.ellipse(W * 0.82, H * 0.14, 34, 34, '#F4F0E8'); outline(L, ell_pts(W * 0.82, H * 0.14, 34, 34, 0, 18), 3, INK, 0.8); L.stroke([(W * 0.82, H * 0.14), (W * 0.82, H * 0.14 - 24)], INK, 3); L.stroke([(W * 0.82, H * 0.14), (W * 0.82 + 16, H * 0.14 + 6)], INK, 3); L.tag('wall clock')
    L.rect(W * 0.7, H * 0.28, W * 0.95, H * 0.34, '#D8D4CC', rough=0); [L.ellipse(W * 0.73 + k * 50, H * 0.31, 8, 8, '#4A4A50') for k in range(5)]; L.tag('oxygen and call-button panel')


def hbed(L, x, base, s, rng, occupied=True):
    L.rect(x - s, base - s * 0.55, x + s, base - s * 0.4, '#F4F4F0', grad=0.3, light=LT, rough=0)
    L.stroke([(x - s, base - s * 0.4), (x - s, base)], STEEL_D, s * 0.03); L.stroke([(x + s, base - s * 0.4), (x + s, base)], STEEL_D, s * 0.03)
    L.stroke([(x - s, base - s * 0.85), (x - s, base - s * 0.4)], STEEL, s * 0.04); L.stroke([(x - s, base - s * 0.85), (x - s * 0.8, base - s * 0.85)], STEEL, s * 0.04)
    L.ellipse(x - s * 0.75, base - s * 0.6, s * 0.18, s * 0.08, '#FFFFFF')
    if occupied: L.poly([(x - s * 0.6, base - s * 0.55), (x - s * 0.5, base - s * 0.68), (x + s * 0.8, base - s * 0.62), (x + s * 0.95, base - s * 0.55)], '#E8ECF0', grad=0.3, light=LT)
    L.stroke([(x + s * 0.9, base - s * 0.2), (x + s * 1.1, base - s * 0.25)], STEEL_D, s * 0.02); L.tag('crank hospital bed'); L.tag('white sheets')


def iv_stand(L, x, base, s):
    L.stroke([(x, base), (x, base - s)], STEEL, max(3, s * 0.02)); L.stroke([(x - s * 0.15, base), (x + s * 0.15, base)], STEEL_D, max(3, s * 0.02))
    L.rect(x - s * 0.06, base - s * 0.95, x + s * 0.06, base - s * 0.78, '#E8F0F4', alpha=0.8, rough=0); L.stroke([(x, base - s * 0.78), (x - s * 0.1, base - s * 0.4)], '#D8E0E8', 2); L.tag('IV stand and drip')


def bedside(L, x, base, s, rng):
    L.rect(x - s * 0.4, base - s * 0.8, x + s * 0.4, base, '#C8B8A0', grad=0.3, light=LT, rough=0); L.rect(x - s * 0.35, base - s * 0.5, x + s * 0.35, base - s * 0.45, '#8A7A6A', rough=0); L.tag('bedside cabinet')
    L.rect(x - s * 0.32, base - s * 1.05, x - s * 0.02, base - s * 0.8, '#7A3A2A', rough=0); L.ellipse(x - s * 0.17, base - s * 0.92, s * 0.06, s * 0.06, '#E8D8B0'); L.tag('transistor radio')
    L.rect(x + s * 0.08, base - s * 1.0, x + s * 0.2, base - s * 0.8, '#D8ECF4', alpha=0.7, rough=0); L.tag('water jug')
    for k in range(5): L.ellipse(x + s * 0.3 + rng.uniform(-0.06, 0.06) * s, base - s * 1.15 - rng.uniform(0, 0.15) * s, s * 0.06, s * 0.06, rng.choice(['#E85A7A', '#F4C83A', '#F4F0E8']))
    L.rect(x + s * 0.24, base - s * 1.02, x + s * 0.36, base - s * 0.8, '#8AB0C8', rough=0); L.tag('flowers in a vase')


def plan_doc(L, x, y, s, rng, signed=True):
    L.poly([(x - s * 0.4, y - s * 0.5), (x + s * 0.4, y - s * 0.52), (x + s * 0.42, y + s * 0.5), (x - s * 0.38, y + s * 0.52)], '#F8F4E8', grad=0.15, light=LT, smooth=False)
    outline(L, [(x - s * 0.4, y - s * 0.5), (x + s * 0.4, y - s * 0.52), (x + s * 0.42, y + s * 0.5), (x - s * 0.38, y + s * 0.52)], 2, INK, 0.6)
    for k in range(12): L.stroke([(x - s * 0.3, y - s * 0.38 + k * s * 0.06), (x + s * (0.3 - rng.uniform(0, 0.15)), y - s * 0.38 + k * s * 0.06)], '#4A4A54', 2, alpha=0.6, smooth=False)
    if signed: L.stroke([(x - s * 0.1 + t * s * 0.35, y + s * 0.4 + np.sin(t * 14) * s * 0.03) for t in np.linspace(0, 1, 20)], '#1A2A6A', 3)
    L.tag('his signed plan')


def capsule(L, x, base, s, frost, rng):
    """The first cryocapsule: a tall stainless cylinder with a domed top, valves and gauges, frosting over."""
    w = s * 0.3
    L.rect(x - w, base - s, x + w, base - s * 0.05, '#7E8892', grad=0.6, light=LT, rough=0)
    L.poly(ell_pts(x, base - s, w, w * 0.35, 0, 24), STEEL, grad=0.3, light=LT)
    L.stroke([(x - w * 0.6, base - s), (x - w * 0.6, base - s * 0.05)], STEEL_HI, max(3, s * 0.02), alpha=0.6, smooth=False)
    for k in range(4): L.stroke([(x - w, base - s * (0.2 + k * 0.22)), (x + w, base - s * (0.2 + k * 0.22))], STEEL_D, max(2, s * 0.008), alpha=0.6, smooth=False)
    L.tag('steel cryocapsule')
    L.ellipse(x + w * 0.55, base - s * 0.8, w * 0.16, w * 0.16, '#F4F0E8'); L.stroke([(x + w * 0.55, base - s * 0.8), (x + w * 0.62, base - s * 0.8 - w * 0.12)], '#C9302C', 2); L.tag('pressure gauge')
    L.stroke([(x - w * 0.3, base - s * 1.08), (x - w * 0.3, base - s * 1.22), (x - w * 0.9, base - s * 1.22)], STEEL_D, max(3, s * 0.02)); L.tag('nitrogen valve and pipe')
    for _ in range(int(frost * 140)):
        fy = base - s * rng.uniform(0.05, 0.4 + 0.6 * frost); fx = x + rng.uniform(-w, w)
        L.ellipse(fx, fy, rng.uniform(10, 30) * s / 600, rng.uniform(3, 7) * s / 600, FROST, alpha=0.7)
    if frost > 0: L.rect(x - w, base - s * (0.05 + 0.5 * frost), x + w, base - s * 0.05, FROST, alpha=0.35 * frost, rough=0); L.tag('frost creeping up')
    for k in range(int(4 + frost * 8)): L.poly(ell_pts(x + rng.uniform(-w * 1.6, w * 1.6), base - rng.uniform(0, s * 0.15), rng.uniform(40, 90) * s / 600, rng.uniform(14, 30) * s / 600, 0, 12, 0.2, rng), '#FFFFFF', alpha=0.35)
    L.tag('liquid nitrogen vapour')


def truck70(L, x, base, s, col='#E8E4D8', facing=1):
    f = facing
    L.rect(x - s, base - s * 0.9, x + s * 0.4, base - s * 0.15, col, grad=0.3, light=LT, rough=0); L.stroke([(x - s, base - s * 0.55), (x + s * 0.4, base - s * 0.55)], '#C9502C', s * 0.05, smooth=False); L.tag('box truck')
    cx = x + s * 0.4 if f > 0 else x - s * 1.4
    L.rect(cx, base - s * 0.65, cx + s * 0.55, base - s * 0.15, '#2E6A8A', grad=0.3, light=LT, rough=0); L.rect(cx + s * 0.1, base - s * 0.6, cx + s * 0.45, base - s * 0.4, '#C8E0EC', alpha=0.8, rough=0); L.tag('truck cab')
    for wx in (x - s * 0.7, x + s * 0.1, cx + s * 0.32): L.ellipse(wx, base - s * 0.12, s * 0.13, s * 0.13, '#1A1A1E'); L.ellipse(wx, base - s * 0.12, s * 0.05, s * 0.05, STEEL)


def desert(L, W, y, H, rng):
    for k in range(3):
        mx = rng.uniform(0, W); L.poly([(mx - 300, y), (mx - 220, y - 220 - k * 40), (mx + 200, y - 230 - k * 40), (mx + 280, y)], mix('#C8704A', '#E8B890', k * 0.3), grad=0.3, light=LT, smooth=False)
    L.tag('red mesas')
    L.rect(-20, y, W + 20, H, '#D8B888', rough=0, grad=0.2); L.tag('desert floor')
    for _ in range(30): L.ellipse(rng.uniform(0, W), rng.uniform(y + 20, H), rng.uniform(14, 40), rng.uniform(6, 14), '#8A8A5A', alpha=0.7)
    L.tag('creosote bushes')


def saguaro(L, x, base, h):
    L.stroke([(x, base), (x, base - h)], '#4A7A4A', h * 0.12); L.stroke([(x, base - h * 0.45), (x - h * 0.22, base - h * 0.45), (x - h * 0.22, base - h * 0.75)], '#4A7A4A', h * 0.08)
    L.stroke([(x, base - h * 0.6), (x + h * 0.2, base - h * 0.6), (x + h * 0.2, base - h * 0.85)], '#4A7A4A', h * 0.08); L.tag('saguaro cactus')


def highway(L, W, y, H):
    L.poly([(W * 0.45, y), (W * 0.55, y), (W + 200, H), (-200, H)], '#4A4A50', smooth=False); L.poly([(W * 0.497, y), (W * 0.503, y), (W * 0.53, H), (W * 0.47, H)], '#E8C84A', smooth=False); L.tag('desert highway')
    for k in range(8): px = W * 0.62 + k * 90 * (1 + k * 0.3); L.stroke([(px, y + 20 + k * 30), (px, y - 60 - k * 20)], '#6A5240', 3 + k); L.tag('telegraph poles')


def facility(L, W, H, rng):
    """The cryonics warehouse: corrugated walls, roof trusses, strip lights, bulk nitrogen pipes, floor markings."""
    L.rect(0, 0, W, H * 0.62, '#C8CED4', grad=0.2, light=LT, rough=0); [L.stroke([(x, 0), (x, H * 0.62)], '#B0B8C0', 6, alpha=0.6, smooth=False) for x in range(0, W, 40)]; L.tag('corrugated steel walls')
    for k in range(6): L.stroke([(0, H * 0.02 + k * 18), (W, H * 0.02 + k * 18)], '#8A929A', 4, smooth=False)
    [L.stroke([(x, H * 0.02), (x + 60, H * 0.12)], '#8A929A', 4, smooth=False) for x in range(0, W, 120)]; L.tag('roof trusses')
    for x in range(80, W, 320): L.rect(x, H * 0.14, x + 200, H * 0.15, '#FFFFFF', rough=0); L.poly(ell_pts(x + 100, H * 0.2, 160, 60, 0, 14), '#FFFFFF', alpha=0.12)
    L.tag('strip lights')
    L.stroke([(0, H * 0.3), (W, H * 0.3)], STEEL_D, 14, smooth=False); L.stroke([(0, H * 0.33), (W, H * 0.33)], '#3A6AA0', 10, smooth=False); L.tag('nitrogen supply pipes')
    L.rect(W * 0.78, H * 0.36, W * 0.84, H * 0.42, '#F4D03A', rough=0); L.rect(W * 0.86, H * 0.36, W * 0.92, H * 0.42, '#2E6AC8', rough=0); L.tag('safety signs')
    L.rect(0, H * 0.62, W, H, '#7A848C', rough=0, grad=0.2); L.stroke([(0, H * 0.8), (W, H * 0.8)], '#F4D03A', 10, smooth=False); L.tag('epoxy floor, yellow line')


def dewar(L, x, base, s, rng, frost=0.3, label=True):
    w = s * 0.22
    L.rect(x - w, base - s, x + w, base, STEEL, grad=0.55, light=LT, rough=0); L.poly(ell_pts(x, base - s, w, w * 0.3, 0, 20), STEEL_HI, grad=0.3, light=LT)
    L.stroke([(x - w * 0.55, base - s), (x - w * 0.55, base)], STEEL_HI, max(2, s * 0.02), alpha=0.6, smooth=False)
    L.rect(x - w * 0.5, base - s * 1.08, x + w * 0.5, base - s * 1.0, STEEL_D, rough=0)
    if label: L.rect(x - w * 0.5, base - s * 0.62, x + w * 0.5, base - s * 0.5, '#F4F0E8', rough=0); L.stroke([(x - w * 0.35, base - s * 0.56), (x + w * 0.3, base - s * 0.56)], '#3A3A44', 2, smooth=False)
    for _ in range(int(frost * 30)): L.ellipse(x + rng.uniform(-w, w), base - s * rng.uniform(0.02, 0.25), rng.uniform(3, 9) * s / 500, 3 * s / 500, FROST, alpha=0.8)


def clipboard(L, x, y, s):
    L.rect(x - s * 0.35, y - s * 0.5, x + s * 0.35, y + s * 0.5, '#8A6A48', rough=0); L.rect(x - s * 0.3, y - s * 0.42, x + s * 0.3, y + s * 0.46, '#F8F4E8', rough=0)
    L.rect(x - s * 0.12, y - s * 0.55, x + s * 0.12, y - s * 0.42, STEEL, rough=0); [L.stroke([(x - s * 0.22, y - s * 0.3 + k * s * 0.1), (x + s * 0.2, y - s * 0.3 + k * s * 0.1)], '#4A4A54', 2, smooth=False) for k in range(7)]
