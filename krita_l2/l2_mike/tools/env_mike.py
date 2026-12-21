"""Mike the headless chicken (27 Dec) environment library, Level-2. Fruita, Colorado, 1945 and today. Cartoon, no gore:
the headless Mike ends in a neat feather ruff, and the axe is only ever shown resting or stuck in the block.
Palette: dry Colorado gold, red barn, big blue sky with the Book Cliffs and Colorado National Monument, white-and-black laced Wyandotte."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
BARN, BARN_S = '#A83A2E', '#7A2820'
CLIFF, CLIFF_S = '#C8784A', '#9A5A3A'
GRASS, GRASS_D = '#C8B060', '#8A7A40'
PLUM, LACE = '#F4F0E8', '#2E2E36'


def sky(L, W, y1, rng, mode='day'):
    top, bot = {'day': ('#4A88C8', '#DCEAF2'), 'dawn': ('#6A7AB8', '#F8C890'), 'dusk': ('#3A4A8A', '#F0A070')}[mode]
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    for _ in range(5):
        cx, cy, w = rng.uniform(0, W), rng.uniform(120, y1 * 0.6), rng.uniform(180, 360)
        for j in range(6): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy - rng.uniform(0, w * 0.15), w * 0.22, w * 0.12, 0, 16, 0.15, rng), '#FFFFFF' if mode == 'day' else '#FFD8B8', grad=0.35, light=LT, alpha=0.9)
    if mode != 'day': L.glow(W * 0.75, y1 * 0.92, 420, '#FFD080', 0.6); L.tag('low sun')
    L.tag('big Colorado sky'); L.tag('cumulus')


def mesas(L, W, y, rng, col=CLIFF):
    """Colorado National Monument / Book Cliffs: flat-topped mesas with vertical red sandstone walls and talus."""
    for k, (x0, x1, h) in enumerate(((-40, 420, 170), (360, 820, 120), (760, 1360, 200))):
        c = mix(col, '#8A9AC0', 0.35 - k * 0.08)
        L.poly([(x0, y), (x0 + 40, y - h), (x1 - 50, y - h - rng.uniform(-10, 10)), (x1, y)], c, grad=0.3, light=LT, mottle=0.1, smooth=False)
        for j in range(int((x1 - x0) / 26)): xx = x0 + 50 + j * 26; L.stroke([(xx, y - h + 6), (xx + rng.uniform(-4, 4), y - h * 0.35)], shade(c, 0.18), 3, alpha=0.5)   # vertical joints in the wall
        L.poly([(x0, y), (x0 + 30, y - h * 0.3), (x1 - 30, y - h * 0.35), (x1, y)], light(c, 0.08), alpha=0.6)   # talus apron
    L.tag('red sandstone mesas'); L.tag('Colorado National Monument')


def fields(L, W, y0, y1, rng):
    for k in range(10):
        a = y0 + (y1 - y0) * (k / 10) ** 1.4; b = y0 + (y1 - y0) * ((k + 1) / 10) ** 1.4
        L.rect(0, a, W, b + 2, [GRASS, '#A8B868', '#D8C078', '#8AA858'][k % 4], grad=0.2, light=LT, rough=0, mottle=0.12)
    for k in range(30): x = rng.uniform(0, W); L.stroke([(x, y0 + 4), (W / 2 + (x - W / 2) * 3, y1)], shade(GRASS, 0.12), 2, alpha=0.4)   # furrows converging
    L.tag('orchards and fields')


def yard(L, W, y0, y1, rng):
    L.rect(0, y0, W, y1, '#B8A07A', grad=0.3, light=LT, rough=0, mottle=0.14)
    for _ in range(200): x, y = rng.uniform(0, W), rng.uniform(y0, y1); L.stroke([(x, y), (x + rng.uniform(-4, 4), y - rng.uniform(4, 14) * (0.4 + (y - y0) / (y1 - y0)))], rng.choice([GRASS, GRASS_D, '#9AA050']), 1.5, alpha=0.7)
    for _ in range(40): x, y = rng.uniform(0, W), rng.uniform(y0, y1); L.ellipse(x, y, rng.uniform(2, 5), rng.uniform(1, 3), '#E8D8A8', alpha=0.7)   # scattered grain
    L.tag('farmyard'); L.tag('scattered grain')


def barn(L, x, base, w, h, rng):
    L.poly([(x, base), (x, base - h * 0.62), (x + w * 0.12, base - h * 0.86), (x + w * 0.5, base - h), (x + w * 0.88, base - h * 0.86), (x + w, base - h * 0.62), (x + w, base)], BARN, grad=0.35, light=LT, smooth=False, mottle=0.12)
    for k in range(int(w / 14)): L.stroke([(x + k * 14, base - h * 0.62 - (min(k * 14, w - k * 14) / (w / 2)) * h * 0.36), (x + k * 14, base)], BARN_S, 1.5, alpha=0.5)   # board and batten
    L.stroke([(x - 6, base - h * 0.6), (x + w * 0.12, base - h * 0.86), (x + w * 0.5, base - h - 6), (x + w * 0.88, base - h * 0.86), (x + w + 6, base - h * 0.6)], '#3A3A40', 12)   # roof edge
    L.stroke([(x, base - h * 0.62), (x + w * 0.12, base - h * 0.86), (x + w * 0.5, base - h), (x + w * 0.88, base - h * 0.86), (x + w, base - h * 0.62)], '#F4F0E8', 4)   # white trim
    dx0, dx1 = x + w * 0.3, x + w * 0.7
    L.rect(dx0, base - h * 0.5, dx1, base, '#8A2A22', rough=0); L.stroke([(dx0, base - h * 0.5), (dx1, base), ], '#F4F0E8', 5); L.stroke([(dx1, base - h * 0.5), (dx0, base)], '#F4F0E8', 5); L.rect(dx0, base - h * 0.5, dx1, base, '#F4F0E8', rough=0, alpha=0.0)
    for e in ((dx0, base - h * 0.5, dx1, base - h * 0.5), (dx0, base, dx1, base)): L.stroke([(e[0], e[1]), (e[2], e[3])], '#F4F0E8', 5)
    L.rect(x + w * 0.42, base - h * 0.8, x + w * 0.58, base - h * 0.66, '#2A1E1A', rough=0); L.tag('red barn'); L.tag('hayloft door')


def farmhouse(L, x, base, w, h, rng, lit=False):
    L.rect(x, base - h * 0.6, x + w, base, '#F0E8D8', grad=0.3, light=LT, rough=0.4)
    for k in range(int(h * 0.6 / 10)): L.stroke([(x, base - k * 10), (x + w, base - k * 10)], '#C8C0B0', 1.2, alpha=0.6)   # clapboard
    L.poly([(x - 14, base - h * 0.6), (x + w * 0.5, base - h), (x + w + 14, base - h * 0.6)], '#5A4A44', grad=0.3, light=LT, smooth=False)
    for wx in (x + w * 0.15, x + w * 0.7):
        L.rect(wx, base - h * 0.48, wx + w * 0.15, base - h * 0.22, '#FFD890' if lit else '#3A4A5A', rough=0); L.stroke([(wx + w * 0.075, base - h * 0.48), (wx + w * 0.075, base - h * 0.22)], '#F0E8D8', 2)
        if lit: L.glow(wx + w * 0.075, base - h * 0.35, w * 0.2, '#FFC870', 0.5)
    L.rect(x + w * 0.42, base - h * 0.42, x + w * 0.56, base, '#5A7A5A', rough=0); L.poly([(x + w * 0.3, base - h * 0.42), (x + w * 0.7, base - h * 0.42), (x + w * 0.75, base - h * 0.36), (x + w * 0.25, base - h * 0.36)], '#7A6A60')   # porch roof
    L.rect(x + w * 0.72, base - h * 0.98, x + w * 0.8, base - h * 0.78, '#8A4A3A', rough=0); L.tag('white clapboard farmhouse'); L.tag('porch')


def windmill(L, x, base, h, rng, ang=0.3):
    for d in (-1, 1): L.stroke([(x + d * h * 0.12, base), (x + d * h * 0.02, base - h)], '#7A7A80', max(2, h * 0.012))
    for k in range(5): y = base - h * (0.15 + k * 0.17); L.stroke([(x - h * 0.12 * (1 - (base - y) / h * 0.85), y), (x + h * 0.12 * (1 - (base - y) / h * 0.85), y)], '#7A7A80', max(1.5, h * 0.008))
    cx, cy = x, base - h
    for k in range(16): a = ang + k * np.pi / 8; L.poly([(cx, cy), (cx + np.cos(a - 0.08) * h * 0.22, cy + np.sin(a - 0.08) * h * 0.22), (cx + np.cos(a + 0.08) * h * 0.22, cy + np.sin(a + 0.08) * h * 0.22)], '#C8CCD4', grad=0.3, light=LT)
    L.poly([(cx, cy), (cx - h * 0.28, cy - h * 0.03), (cx - h * 0.3, cy + h * 0.06)], '#C9302C'); L.tag('farm windmill')


def fence(L, x0, x1, y, h, rng, col='#8A7058'):
    for x in np.arange(x0, x1 + 1, 90): L.rect(x - 5, y - h, x + 5, y, col, grad=0.3, light=LT, rough=0.4)
    for f in (0.3, 0.7): L.stroke([(x0, y - h * f), (x1, y - h * f)], col, max(2, h * 0.07))
    L.tag('split-rail fence')


def coop(L, x, base, s, rng):
    L.rect(x - s * 0.6, base - s * 0.7, x + s * 0.6, base - s * 0.1, '#C8A070', grad=0.3, light=LT, rough=0.4); [L.stroke([(x - s * 0.6 + k * s * 0.12, base - s * 0.7), (x - s * 0.6 + k * s * 0.12, base - s * 0.1)], '#A8805A', 1.5, alpha=0.6) for k in range(11)]
    L.poly([(x - s * 0.7, base - s * 0.7), (x, base - s * 1.05), (x + s * 0.7, base - s * 0.7)], '#6A5A50', grad=0.3, light=LT, smooth=False)
    L.rect(x - s * 0.12, base - s * 0.4, x + s * 0.12, base - s * 0.1, '#2A1E1A', rough=0); L.stroke([(x - s * 0.1, base - s * 0.1), (x - s * 0.3, base + s * 0.05)], '#8A7058', s * 0.04)   # pop-hole and ramp
    for d in (-0.5, 0.5): L.stroke([(x + d * s, base - s * 0.1), (x + d * s, base)], '#6A5A4A', s * 0.04)
    L.tag('chicken coop')


def stump(L, x, base, s, axe=True):
    L.poly([(x - s * 0.5, base), (x - s * 0.45, base - s * 0.6), (x + s * 0.45, base - s * 0.6), (x + s * 0.5, base)], '#7A5A3A', grad=0.4, light=LT)
    L.poly(ell_pts(x, base - s * 0.6, s * 0.45, s * 0.12, 0, 18), '#C8A070', grad=0.3, light=LT); [L.poly(ell_pts(x, base - s * 0.6, s * (0.1 + k * 0.1), s * (0.025 + k * 0.025), 0, 16), '#A8805A', alpha=0.0) for k in range(3)]
    for k in range(3): L.stroke([(x + np.cos(a) * s * (0.1 + k * 0.1), base - s * 0.6 + np.sin(a) * s * (0.025 + k * 0.025)) for a in np.linspace(0, 6.3, 20)], '#A8805A', 1.5, alpha=0.7)   # growth rings
    for k in range(5): L.stroke([(x - s * 0.4 + k * s * 0.2, base - s * 0.55), (x - s * 0.42 + k * s * 0.21, base - s * 0.02)], '#5A4028', 2, alpha=0.6)   # bark
    if axe:   # resting, blade stuck in the block (no action shown)
        L.stroke([(x + s * 0.05, base - s * 0.66), (x + s * 0.65, base - s * 1.4)], '#B8905A', s * 0.06, s * 0.05); L.poly([(x - s * 0.14, base - s * 0.62), (x + s * 0.12, base - s * 0.8), (x + s * 0.18, base - s * 0.68), (x - s * 0.02, base - s * 0.55)], '#8A8E96', grad=0.5, light=LT)
        L.tag('axe resting in the block')
    L.tag('chopping block')


def rooster(L, x, base, s, rng, head=True, pose='stand', facing=1, col=PLUM, lace=LACE, crow=False):
    """Silver-laced Wyandotte rooster. pose: stand, walk_a, walk_b, peck, crow. head=False: Mike after 1945,
    the neck ends in a neat ruff of hackle feathers (cartoon, no wound shown)."""
    f = facing; u = s / 10; P = lambda a, b: (x + a * u * f, base - b * u)
    lean = {'peck': -0.4, 'crow': 0.35}.get(pose, 0.0)
    step = {'walk_a': (0.6, -0.4), 'walk_b': (-0.4, 0.6)}.get(pose, (0.2, -0.2))
    for k, (hx, st) in enumerate(((-0.3, step[0]), (0.3, step[1]))):   # yellow legs with scales and spurs
        hip = P(hx, 3.0); ank = P(hx + st, 0.4)
        L.stroke([hip, ((hip[0] + ank[0]) / 2 - u * 0.2 * f, (hip[1] + ank[1]) / 2), ank], '#E8B83A' if k else shade('#E8B83A', 0.2), u * 0.32, u * 0.22)
        for j in range(5): t = 0.5 + j * 0.1; p = (hip[0] + (ank[0] - hip[0]) * t, hip[1] + (ank[1] - hip[1]) * t); L.stroke([(p[0] - u * 0.12, p[1]), (p[0] + u * 0.12, p[1])], '#B8882A', 1.5, alpha=0.7)
        for a in (-0.3, 0.0, 0.35): L.stroke([ank, (ank[0] + np.cos(a) * u * 0.9 * f, ank[1] + np.sin(a) * u * 0.2 + u * 0.3)], '#E8B83A', u * 0.12, u * 0.06)
        L.stroke([ank, (ank[0] - u * 0.5 * f, ank[1] + u * 0.2)], '#E8B83A', u * 0.1)
        L.stroke([(ank[0], ank[1] - u * 0.7), (ank[0] - u * 0.35 * f, ank[1] - u * 0.6)], '#C8983A', u * 0.08, u * 0.02)   # spur
    # tail sickles (black-green, sweeping)
    for k in range(7):
        a0 = 0.5 + k * 0.17 - lean * 0.5; ln = u * (4.6 - k * 0.3)
        root = P(-1.9, 5.2 + lean); tip = (root[0] - np.cos(a0) * ln * f, root[1] - np.sin(a0) * ln * 0.55)
        mid = (root[0] - np.cos(a0) * ln * 0.5 * f, root[1] - np.sin(a0) * ln * 0.55 - u * 1.6)
        L.stroke([root, mid, tip], '#1E2A2A' if k % 2 else '#2A3A36', u * 0.5, u * 0.12)
        L.stroke([root, mid, tip], '#4A8A7A', u * 0.06, u * 0.02, alpha=0.6)   # beetle-green sheen
    body = ell_pts(*P(0.1, 4.5 + lean), 2.6 * u, 1.85 * u, -0.15 * f + lean * f, 22)
    L.poly(body, col, grad=0.45, light=LT, mottle=0.1)
    for row in range(5):   # silver lacing: rows of scalloped feather edges, each a white centre with a black rim
        yy = 3.4 + lean + row * 0.42; half = 2.3 * np.sqrt(max(0.05, 1 - ((yy - 4.5 - lean) / 1.85) ** 2))
        for xx in np.arange(-half + 0.3, half - 0.1, 0.62):
            cx_, cy_ = P(0.1 + xx + (row % 2) * 0.3, yy)
            L.stroke([(cx_ - u * 0.3, cy_ - u * 0.12), (cx_ - u * 0.15, cy_ + u * 0.12), (cx_ + u * 0.15, cy_ + u * 0.12), (cx_ + u * 0.3, cy_ - u * 0.12)], lace, u * 0.09, u * 0.06, alpha=0.8)
    L.poly([P(-1.6, 5.2 + lean), P(1.2, 5.6 + lean), P(1.6, 4.2 + lean), P(-0.6, 3.6 + lean)], shade(col, 0.1), grad=0.35, light=LT)   # folded wing
    for j in range(5): L.stroke([P(-1.2 + j * 0.5, 5.1 - j * 0.1 + lean), P(-1.0 + j * 0.55, 3.9 - j * 0.05 + lean)], lace, u * 0.1, u * 0.04, alpha=0.8)   # wing bars
    outline(L, body, max(1.5, u * 0.07), alpha=0.5)
    nb = P(1.8, 5.7 + lean * 2)   # neck base
    if pose == 'peck': ntop = P(3.6, 3.4)
    elif pose == 'crow' or crow: ntop = P(2.6, 9.2)
    else: ntop = P(2.6, 8.2)
    neck = [nb, ((nb[0] + ntop[0]) / 2 + u * 0.3 * f, (nb[1] + ntop[1]) / 2), ntop]
    if head:
        L.stroke(neck, col, u * 1.5, u * 1.0)
        for j in range(16): t = j / 15; p = (nb[0] + (ntop[0] - nb[0]) * t, nb[1] + (ntop[1] - nb[1]) * t); L.stroke([(p[0] + u * 0.3 * f, p[1]), (p[0] - u * 0.3 * f, p[1] + u * 0.9)], '#E8E4DA' if j % 2 else '#B8B4AC', u * 0.12, u * 0.04, alpha=0.8)   # hackle streaks
        hx, hy = ntop; L.poly(ell_pts(hx + u * 0.2 * f, hy - u * 0.4, u * 0.75, u * 0.62, 0, 16), col, grad=0.4, light=LT)
        L.poly([(hx - u * 0.3 * f, hy - u * 0.9), (hx, hy - u * 1.3), (hx + u * 0.2 * f, hy - u * 1.05), (hx + u * 0.45 * f, hy - u * 1.35), (hx + u * 0.7 * f, hy - u * 1.0), (hx + u * 0.6 * f, hy - u * 0.75)], '#D8302A', grad=0.35, light=LT)   # rose comb
        bill = [(hx + u * 0.75 * f, hy - u * 0.55), (hx + u * 1.35 * f, hy - u * (0.3 if not crow and pose != 'crow' else 0.6)), (hx + u * 0.8 * f, hy - u * 0.2)]
        L.poly(bill, '#E8B83A', grad=0.3, light=LT)
        if crow or pose == 'crow': L.poly([(hx + u * 0.8 * f, hy - u * 0.35), (hx + u * 1.3 * f, hy - u * 0.05), (hx + u * 0.8 * f, hy - u * 0.15)], '#E8B83A'); L.poly([(hx + u * 0.82 * f, hy - u * 0.33), (hx + u * 1.2 * f, hy - u * 0.2), (hx + u * 0.82 * f, hy - u * 0.22)], '#6A1A1A')
        L.poly(ell_pts(hx + u * 0.6 * f, hy + u * 0.25, u * 0.22, u * 0.4, 0, 12), '#D8302A', grad=0.35, light=LT)   # wattle
        L.ellipse(hx + u * 0.4 * f, hy - u * 0.55, u * 0.16, u * 0.16, '#E8A030'); L.ellipse(hx + u * 0.44 * f, hy - u * 0.55, u * 0.08, u * 0.08, '#1A1A1A'); L.ellipse(hx + u * 0.46 * f, hy - u * 0.6, u * 0.03, u * 0.03, '#FFFFFF')
        L.poly(ell_pts(hx + u * 0.2 * f, hy - u * 0.35, u * 0.2, u * 0.14, 0, 10), '#E8E4DA')   # white earlobe
    else:
        short = (nb[0] + (ntop[0] - nb[0]) * 0.45, nb[1] + (ntop[1] - nb[1]) * 0.45)
        L.stroke([nb, short], col, u * 1.5, u * 1.25)
        for j in range(8): t = j / 7; p = (nb[0] + (short[0] - nb[0]) * t, nb[1] + (short[1] - nb[1]) * t); L.stroke([(p[0] + u * 0.3 * f, p[1]), (p[0] - u * 0.3 * f, p[1] + u * 0.9)], '#E8E4DA' if j % 2 else '#B8B4AC', u * 0.12, u * 0.04, alpha=0.8)
        for j in range(9): a = -np.pi / 2 + (j - 4) * 0.28; L.stroke([short, (short[0] + np.cos(a) * u * 0.55, short[1] + np.sin(a) * u * 0.5)], '#F4F0E8', u * 0.22, u * 0.05)   # neat ruff of hackles
        L.tag('headless')
    L.poly(ell_pts(x, base + u * 0.3, u * 2.6, u * 0.4, 0, 14), '#2A1E1A', alpha=0.25)
    L.tag('Mike the rooster')


def hen(L, x, base, s, rng, facing=1, peck=False, col=None):
    col = col or rng.choice(['#B8682A', '#E8E0D0', '#3A3A3A', '#C88A4A'])
    u = s / 10; f = facing; P = lambda a, b: (x + a * u * f, base - b * u)
    for hx in (-0.3, 0.3): L.stroke([P(hx, 2.4), P(hx + 0.1, 0.3)], '#E8B83A', u * 0.25); L.stroke([P(hx + 0.1, 0.3), P(hx + 0.8, 0.1)], '#E8B83A', u * 0.12)
    L.poly([P(-2.0, 4.9), P(-2.8, 6.4), P(-1.2, 5.5)], shade(col, 0.2))   # short tail
    body = ell_pts(*P(0, 3.9), 2.4 * u, 1.7 * u, -0.1 * f, 18); L.poly(body, col, grad=0.45, light=LT, mottle=0.12); outline(L, body, max(1, u * 0.06), alpha=0.45)
    for j in range(14): r0 = rng.uniform(0, 0.8); a = rng.uniform(0, 6.3); px, py = P(np.cos(a) * 2.0 * r0, 3.9 + np.sin(a) * 1.3 * r0); L.stroke([(px - u * 0.2, py), (px, py + u * 0.15), (px + u * 0.2, py)], shade(col, 0.25), u * 0.06, alpha=0.6)
    hx, hy = P(2.9, 2.2) if peck else P(2.2, 6.2)
    L.stroke([P(1.6, 4.7), (hx, hy)], col, u * 1.1, u * 0.8); L.poly(ell_pts(hx, hy - u * 0.3, u * 0.6, u * 0.5, 0, 14), col, grad=0.4, light=LT)
    L.poly([(hx - u * 0.1 * f, hy - u * 0.8), (hx + u * 0.3 * f, hy - u * 1.0), (hx + u * 0.4 * f, hy - u * 0.75)], '#D8302A'); L.poly([(hx + u * 0.55 * f, hy - u * 0.4), (hx + u * 1.0 * f, hy - u * 0.2), (hx + u * 0.55 * f, hy - u * 0.1)], '#E8B83A')
    L.ellipse(hx + u * 0.3 * f, hy - u * 0.45, u * 0.1, u * 0.1, '#1A1A1A')


def feathers(L, x0, x1, y0, y1, rng, n=12):
    """Loose Wyandotte feathers: curved vane with a dark laced tip and a quill, lying flat."""
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); a = rng.uniform(-0.6, 0.6) + (np.pi if rng.uniform() < 0.5 else 0); s = rng.uniform(16, 30)
        c, d = np.cos(a), np.sin(a) * 0.45
        L.poly(ell_pts(x, y, s * 0.55, s * 0.2, np.arctan2(d, c), 12, 0.15, rng), '#F4F0E8', grad=0.35, light=LT)
        L.poly(ell_pts(x + c * s * 0.35, y + d * s * 0.35, s * 0.18, s * 0.17, 0, 10), LACE, alpha=0.0)
        L.stroke([(x + c * s * 0.2, y + d * s * 0.2), (x + c * s * 0.5, y + d * s * 0.5)], LACE, s * 0.22, s * 0.05, alpha=0.75)
        L.stroke([(x - c * s * 0.75, y - d * s * 0.75), (x + c * s * 0.45, y + d * s * 0.45)], '#B8B0A0', 1.4, alpha=0.8)
        L.ellipse(x + 2, y + s * 0.12, s * 0.5, s * 0.08, '#2A1E1A', alpha=0.15)
    L.tag('loose feathers')


def track(L, W, y0, y1, x_far, x_near, rng):
    """Dirt farm track with wheel ruts and a grass crown, receding to the barn."""
    L.poly([(x_far - 30, y0), (x_far + 30, y0), (x_near + 260, y1), (x_near - 260, y1)], '#A88A62', grad=0.3, light=LT, mottle=0.15)
    for dx in (-0.55, 0.55):
        L.stroke([(x_far + dx * 30, y0), (x_near + dx * 260, y1)], '#8A6E4C', 4, 22, alpha=0.7)
    L.stroke([(x_far, y0), (x_near, y1)], '#9AA050', 2, 18, alpha=0.6)
    for _ in range(40): t = rng.uniform(0, 1) ** 0.7; yy = y0 + (y1 - y0) * t; xx = x_far + (x_near - x_far) * t + rng.uniform(-1, 1) * (30 + 230 * t); L.ellipse(xx, yy, 2 + 8 * t, 1 + 4 * t, '#C8B08A', grad=0.4, light=LT)
    L.tag('dirt farm track with ruts')


def tufts(L, W, y0, y1, rng, n=60):
    for _ in range(n):
        t = rng.uniform(0, 1) ** 0.8; y = y0 + (y1 - y0) * t; x = rng.uniform(0, W); h = 8 + 46 * t
        for j in range(7): a = -np.pi / 2 + (j - 3) * 0.22 + rng.uniform(-0.1, 0.1); L.stroke([(x + (j - 3) * h * 0.06, y), (x + np.cos(a) * h, y + np.sin(a) * h)], rng.choice([GRASS, GRASS_D, '#9AA050', '#D8C878']), max(1, h * 0.08), 0.5)
    L.tag('dry grass tufts')


def hay_wagon(L, x, base, s, rng):
    L.poly([(x - s * 0.6, base - s * 0.35), (x + s * 0.6, base - s * 0.35), (x + s * 0.55, base - s * 0.2), (x - s * 0.55, base - s * 0.2)], '#8A6A48', grad=0.3, light=LT, smooth=False)
    for k in range(3): L.poly(ell_pts(x - s * 0.3 + k * s * 0.3, base - s * 0.55, s * 0.26, s * 0.22, 0, 14, 0.1, rng), '#D8B860', grad=0.4, light=LT, mottle=0.12)
    for wx in (x - s * 0.4, x + s * 0.4):
        L.ellipse(wx, base - s * 0.15, s * 0.15, s * 0.15, '#5A4632'); L.ellipse(wx, base - s * 0.15, s * 0.11, s * 0.11, '#A88A62')
        for a in np.linspace(0, np.pi, 4, endpoint=False): L.stroke([(wx - np.cos(a) * s * 0.11, base - s * 0.15 - np.sin(a) * s * 0.11), (wx + np.cos(a) * s * 0.11, base - s * 0.15 + np.sin(a) * s * 0.11)], '#5A4632', max(1, s * 0.015))
    L.stroke([(x - s * 0.6, base - s * 0.25), (x - s * 0.95, base - s * 0.1)], '#6A5038', max(2, s * 0.025)); L.tag('hay wagon')


def tent(L, x, base, w, h, rng, c1='#C9302C', c2='#F2EEE6'):
    """Sideshow tent: striped canvas, scalloped valance, pennant on the king pole, a painted banner line."""
    n = 10
    for k in range(n):
        a, b = x + w * k / n, x + w * (k + 1) / n
        L.poly([(x + w / 2, base - h), (a, base - h * 0.45), (b, base - h * 0.45)], c1 if k % 2 else c2, grad=0.3, light=LT, smooth=False)
        L.rect(a, base - h * 0.45, b, base, c1 if k % 2 else c2, grad=0.3, light=LT, rough=0)
    for k in range(n): a = x + w * k / n; L.poly([(a, base - h * 0.45), (a + w / n, base - h * 0.45), (a + w / n / 2, base - h * 0.38)], c1 if k % 2 == 0 else c2)   # valance scallops
    L.rect(x + w * 0.4, base - h * 0.4, x + w * 0.6, base, '#2A1A14', rough=0); L.stroke([(x + w / 2, base - h), (x + w / 2, base - h * 1.18)], '#5A4A3A', 4); L.poly([(x + w / 2, base - h * 1.18), (x + w / 2 + 40, base - h * 1.14), (x + w / 2, base - h * 1.1)], '#E8C04A')
    L.tag('striped sideshow tent')


def banner(L, x, y, w, h, rng, col='#E8C04A'):
    L.rect(x, y, x + w, y + h, col, grad=0.3, light=LT, rough=0.5); L.rect(x + 10, y + 10, x + w - 10, y + h - 10, '#C9302C', rough=0, alpha=0.0)
    L.stroke([(x + 8, y + 8), (x + w - 8, y + 8), (x + w - 8, y + h - 8), (x + 8, y + h - 8), (x + 8, y + 8)], '#C9302C', 5, smooth=False)
    cx, cy = x + w * 0.5, y + h * 0.55; rooster(L, cx, cy + h * 0.32, h * 0.6, rng, head=False)   # painted headless rooster on the banner
    for k in range(5): L.rect(x + w * 0.1 + k * w * 0.16, y + h * 0.12, x + w * 0.2 + k * w * 0.16, y + h * 0.2, '#1A1A1A', rough=0)   # lettering blocks (no readable text)
    L.tag('painted sideshow banner')


def bunting(L, x0, x1, y, rng, n=14, sag=30):
    pts = [(x0 + (x1 - x0) * t, y + sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, n + 1)]
    L.stroke(pts, '#5A4A3A', 2)
    for k in range(n): a, b = pts[k], pts[k + 1]; L.poly([a, b, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 34)], ['#C9302C', '#E8C04A', '#2E6AC8', '#F2EEE6'][k % 4], grad=0.2, light=LT)
    L.tag('bunting')


def booth(L, x, base, s, rng):
    L.rect(x - s * 0.5, base - s * 1.2, x + s * 0.5, base, '#C9302C', grad=0.3, light=LT, rough=0); L.rect(x - s * 0.35, base - s * 1.0, x + s * 0.35, base - s * 0.6, '#2A1E1A', rough=0)
    L.poly([(x - s * 0.6, base - s * 1.2), (x, base - s * 1.55), (x + s * 0.6, base - s * 1.2)], '#E8C04A', grad=0.3, light=LT, smooth=False); L.rect(x - s * 0.45, base - s * 0.6, x + s * 0.45, base - s * 0.52, '#E8C04A', rough=0); L.tag('ticket booth')


def truck1940(L, x, base, s, rng, col='#3A5A4A'):
    k = s / 100
    L.poly([(x - 110 * k, base - 25 * k), (x - 110 * k, base - 60 * k), (x - 10 * k, base - 60 * k), (x - 5 * k, base - 105 * k), (x + 55 * k, base - 105 * k), (x + 65 * k, base - 70 * k), (x + 120 * k, base - 62 * k), (x + 128 * k, base - 30 * k)], col, grad=0.35, light=LT)
    L.poly(ell_pts(x + 100 * k, base - 52 * k, 32 * k, 14 * k, 0, 14), shade(col, 0.1), grad=0.3, light=LT); L.rect(x + 5 * k, base - 98 * k, x + 50 * k, base - 72 * k, '#3A4A5A', rough=0)
    for wx in (x - 70 * k, x + 85 * k): L.poly(ell_pts(wx, base - 30 * k, 30 * k, 16 * k, 0, 14), shade(col, 0.25)); L.ellipse(wx, base - 16 * k, 20 * k, 20 * k, '#1E1E1E'); L.ellipse(wx, base - 16 * k, 9 * k, 9 * k, '#C8C8C8')   # fenders, wheels
    L.ellipse(x + 125 * k, base - 50 * k, 7 * k, 7 * k, '#F4F0C8'); L.tag('1940s pickup truck')


def stall(L, x, base, w, rng, col='#2E6AC8'):
    L.rect(x, base - w * 0.55, x + w, base, '#E8DCC8', grad=0.3, light=LT, rough=0.4)
    for k in range(6): L.poly([(x + k * w / 6, base - w * 0.7), (x + (k + 1) * w / 6, base - w * 0.7), (x + (k + 0.5) * w / 6, base - w * 0.58)], col if k % 2 else '#F2EEE6')
    L.rect(x - 6, base - w * 0.75, x + w + 6, base - w * 0.68, col, rough=0)
    for k in range(5): L.ellipse(x + w * (0.15 + k * 0.17), base - w * 0.5, w * 0.05, w * 0.05, rng.choice(['#E8C04A', '#C9302C', '#F4F0E8']))
    L.tag('festival stall')


def mike_statue(L, x, base, s, rng):
    """Fruita's scrap-metal Mike: a rusty welded rooster without a head on a stone plinth."""
    L.rect(x - s * 0.5, base - s * 0.35, x + s * 0.5, base, '#A8A098', grad=0.4, light=LT, rough=0.6); L.rect(x - s * 0.55, base - s * 0.38, x + s * 0.55, base - s * 0.32, '#8A8278', rough=0)
    L.rect(x - s * 0.25, base - s * 0.24, x + s * 0.25, base - s * 0.12, '#C8A040', rough=0)   # plaque
    rooster(L, x, base - s * 0.35, s * 0.95, rng, head=False, col='#9A5A34', lace='#5A3020')
    for _ in range(40): L.ellipse(x + rng.uniform(-0.3, 0.3) * s, base - s * rng.uniform(0.5, 1.0), s * 0.01, s * 0.01, '#C8783A', alpha=0.7)   # weld beads
    L.tag('scrap-metal statue of Mike')
