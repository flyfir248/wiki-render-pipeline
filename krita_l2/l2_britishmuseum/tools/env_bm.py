"""British Museum opening (15 Jan 1759) environment library, Level-2. Bloomsbury in January 1759: Montagu House, a
French-style brick mansion with stone quoins and a slate roof behind a courtyard and a domed gatehouse; Georgian
visitors, a sedan chair and a coach; inside, the painted grand staircase, panelled rooms of glass-fronted cabinets with
Sloane's jars, shells, fossils, coins, books and a hanging crocodile; a trustees' office with a strongbox of guineas;
and today's Greek Revival museum with its portico and the glass-roofed Great Court. Palette: Georgian brick and
Portland stone, wainscot green, mahogany, candle gold, winter sky grey, modern white stone."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
BRICK, BRICK_D = '#A8583A', '#6A3020'
PSTONE, PSTONE_D = '#E8E0CC', '#A89E88'
SLATE = '#4A505A'
WAIN, WAIN_D = '#7A8A6A', '#4E5A44'
MAHOG, MAHOG_D = '#7A3A22', '#4A2012'
CANDLE = '#FFD890'
GOLD = '#E0B048'


def gsky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#8A94A4', '#E0DCD4', (k / 79) ** 1.2), rough=0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(200, 340)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.24, w * 0.08, 0, 14, 0.15, rng), '#ECE8E2', alpha=0.65)
    L.tag('grey January sky'); L.tag('clouds')


def london1759(L, W, base, rng):
    for x in range(-40, W, 140):
        h = rng.uniform(220, 380); L.rect(x, base - h, x + 130, base, mix(BRICK, '#C8B8A8', 0.45), rough=0)
        for j in range(int(h / 70)): [L.rect(x + 14 + i * 38, base - h + 20 + j * 70, x + 34 + i * 38, base - h + 54 + j * 70, '#5A6270', rough=0) for i in range(3)]
        L.rect(x + 40, base - h - 50, x + 56, base - h, BRICK_D, rough=0)
    L.tag('Georgian terraces'); L.tag('chimney pots')
    for k in range(3): sx = W * (0.25 + k * 0.3); L.rect(sx - 16, base - 640, sx + 16, base - 300, '#C8C0B0', rough=0); L.poly([(sx - 16, base - 640), (sx, base - 760), (sx + 16, base - 640)], '#C8C0B0', smooth=False)
    L.tag('church spires'); L.tag('chimney smoke'); [L.poly(ell_pts(x, base - 450 - k * 40, 40 + k * 10, 14, 0, 10), '#C8C8CC', alpha=0.4) for x in (200, 700) for k in range(3)]


def montagu(L, x0, x1, base, h, rng):
    """Montagu House: red brick with stone quoins and cornice, tall sash windows, a steep French slate roof, a central
    pediment with a cupola."""
    W = x1 - x0; cx = (x0 + x1) / 2
    L.rect(x0, base - h, x1, base, BRICK, grad=0.3, light=LT, rough=0)
    for k in range(int(h / 12)): L.stroke([(x0, base - k * 12), (x1, base - k * 12)], BRICK_D, 1, alpha=0.2, smooth=False)
    L.tag('red-brick mansion')
    for qx in (x0, cx - W * 0.12, cx + W * 0.12 - 24, x1 - 24):
        for j in range(int(h / 40)): L.rect(qx + (0 if j % 2 else 6), base - (j + 1) * 40, qx + 24 + (6 if j % 2 else 0), base - j * 40 - 4, PSTONE, rough=0)
    L.tag('stone quoins')
    for j in range(2):
        for i in range(int(W / 80)):
            wx = x0 + 34 + i * 80; wy = base - h + 40 + j * h * 0.45
            if abs(wx + 18 - cx) < 40: continue
            L.rect(wx, wy, wx + 38, wy + h * 0.32, '#4A5664', rough=0); [L.stroke([(wx, wy + k * h * 0.08), (wx + 38, wy + k * h * 0.08)], '#F4F0E8', 3, smooth=False) for k in range(1, 4)]; L.stroke([(wx + 19, wy), (wx + 19, wy + h * 0.32)], '#F4F0E8', 3, smooth=False)
            L.rect(wx - 4, wy - 8, wx + 42, wy, PSTONE, rough=0)
    L.tag('tall sash windows'); L.tag('stone window heads')
    L.rect(x0 - 16, base - h - 20, x1 + 16, base - h, PSTONE, rough=0); L.tag('stone cornice')
    L.poly([(x0 - 10, base - h - 20), (x0 + 60, base - h - 200), (x1 - 60, base - h - 200), (x1 + 10, base - h - 20)], SLATE, grad=0.3, light=LT, smooth=False); L.tag('steep French slate roof')
    for k in range(int(W / 140)): dx = x0 + 90 + k * 140; L.rect(dx, base - h - 140, dx + 40, base - h - 70, PSTONE, rough=0); L.rect(dx + 6, base - h - 132, dx + 34, base - h - 80, '#4A5664', rough=0)
    L.tag('dormer windows')
    L.poly([(cx - W * 0.14, base - h - 20), (cx, base - h - 120), (cx + W * 0.14, base - h - 20)], PSTONE, grad=0.3, light=LT, smooth=False); L.tag('central pediment')
    L.rect(cx - 40, base - h - 260, cx + 40, base - h - 180, PSTONE, rough=0); L.poly(ell_pts(cx, base - h - 260, 40, 40, 3.14, 14), SLATE); L.stroke([(cx, base - h - 300), (cx, base - h - 340)], GOLD, 4); L.tag('cupola')
    L.rect(cx - 36, base - h * 0.42, cx + 36, base, '#3A2A1E', rough=0); L.poly(ell_pts(cx, base - h * 0.42, 36, 26, 3.14, 12), '#3A2A1E'); L.rect(cx - 28, base - h * 0.38, cx + 28, base - 10, CANDLE, alpha=0.5, rough=0); L.tag('open front door')


def gatehouse(L, x0, x1, base, h, rng):
    W = x1 - x0; cx = (x0 + x1) / 2
    L.rect(x0, base - h * 0.5, x1, base, PSTONE, grad=0.3, light=LT, rough=0); L.tag('screen wall')
    L.rect(cx - 110, base - h, cx + 110, base, PSTONE, grad=0.3, light=LT, rough=0); L.poly(ell_pts(cx, base - h * 0.55, 60, 70, 3.14, 14), '#3A3A40'); L.rect(cx - 60, base - h * 0.55, cx + 60, base, '#3A3A40', rough=0)
    L.poly(ell_pts(cx, base - h, 70, 60, 3.14, 16), SLATE); L.stroke([(cx, base - h - 60), (cx, base - h - 110)], GOLD, 5); L.tag('domed gatehouse'); L.tag('archway')
    for px in np.arange(x0 + 20, x1, 60):
        if abs(px - cx) > 120: L.rect(px - 8, base - h * 0.5 - 30, px + 8, base - h * 0.5, PSTONE_D, rough=0)
    L.tag('stone urns on the wall')


def courtyard(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#B8B0A0', rough=0, grad=0.2); [L.stroke([(-20, y + k * 40), (W + 20, y + k * 40)], '#9A9282', 2, alpha=0.5, smooth=False) for k in range(int((H - y) / 40))]
    [L.stroke([(x, y), (x + (x - W / 2) * 0.3, H)], '#9A9282', 2, alpha=0.4, smooth=False) for x in range(0, W, 80)]; L.tag('flagstone courtyard')
    for _ in range(30): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(20, 60), rng.uniform(4, 10), '#E8ECEE', alpha=0.5)
    L.tag('frosty puddles')


def sedan_chair(L, x, base, s):
    L.rect(x - s * 0.3, base - s, x + s * 0.3, base - s * 0.15, '#2A3A5A', grad=0.4, light=LT, rough=0); L.poly(ell_pts(x, base - s, s * 0.3, s * 0.08, 3.14, 10), '#2A3A5A')
    L.rect(x - s * 0.2, base - s * 0.85, x + s * 0.2, base - s * 0.5, '#8A9AAA', alpha=0.8, rough=0); L.stroke([(x - s * 0.9, base - s * 0.5), (x + s * 0.9, base - s * 0.5)], MAHOG, max(3, s * 0.04)); L.tag('a sedan chair'); L.tag('carrying poles')


def coach(L, x, base, s, f=1):
    L.poly([(x - s * 0.5, base - s * 0.3), (x - s * 0.55, base - s * 0.85), (x + s * 0.45, base - s * 0.85), (x + s * 0.4, base - s * 0.3)], '#5A1A1A', grad=0.35, light=LT, smooth=False); L.rect(x - s * 0.35, base - s * 0.78, x + s * 0.25, base - s * 0.5, '#8A9AAA', alpha=0.8, rough=0)
    for wx, r in ((x - s * 0.45, 0.28), (x + s * 0.4, 0.2)): L.stroke([(wx + np.cos(a) * s * r, base - s * r + np.sin(a) * s * r) for a in np.linspace(0, 6.3, 22)], '#3A2A1A', s * 0.04); [L.stroke([(wx, base - s * r), (wx + np.cos(a) * s * r, base - s * r + np.sin(a) * s * r)], '#3A2A1A', 2) for a in np.linspace(0, 6.3, 8)]
    hx = x + f * s * 1.0; L.poly(ell_pts(hx, base - s * 0.55, s * 0.38, s * 0.16, 0, 14), '#2A1E16', grad=0.3, light=LT)
    for lx in (hx - s * 0.24, hx + s * 0.24): L.stroke([(lx, base - s * 0.45), (lx, base)], '#2A1E16', s * 0.06)
    L.stroke([(hx + f * s * 0.32, base - s * 0.6), (hx + f * s * 0.5, base - s * 0.85)], '#2A1E16', s * 0.12); L.tag('a coach and horse'); L.tag('a crest on the door'); L.ellipse(x - s * 0.05, base - s * 0.4, s * 0.06, s * 0.06, GOLD)


def staircase(L, W, H, rng):
    """The painted grand staircase of Montagu House: murals on walls and ceiling, a wide stair, a carved balustrade."""
    L.rect(0, 0, W, H, '#C8A878', rough=0, grad=0.3, light=LT)
    L.rect(0, 0, W, H * 0.2, '#8AA8C8', rough=0); [L.poly(ell_pts(rng.uniform(0, W), rng.uniform(20, H * 0.18), rng.uniform(80, 160), 30, 0, 14, 0.2, rng), '#F4F0E8', alpha=0.7) for _ in range(8)]
    for k in range(4): fx = W * (0.15 + k * 0.23); L.poly(ell_pts(fx, H * 0.1, 26, 34, 0, 12), '#E8B898'); L.poly(ell_pts(fx, H * 0.14, 40, 20, 0, 12), rng.choice(['#C9302C', '#2E5A8A', '#E8C04A', '#F4F0E8']))
    L.tag('painted ceiling with gods and clouds')
    for k in range(3): mx = W * (0.05 + k * 0.33); L.rect(mx, H * 0.24, mx + W * 0.26, H * 0.56, '#6A7A5A', rough=0, grad=0.3, light=LT); [L.poly(ell_pts(mx + W * 0.13 + rng.uniform(-60, 60), H * 0.45 + rng.uniform(-40, 40), 30, 50, 0, 12), rng.choice(['#C9302C', '#E8C08A', '#2E5A8A'])) for _ in range(3)]
    L.tag('wall murals'); L.tag('gilded frames'); [L.rect(W * (0.05 + k * 0.33) - 8, H * 0.24 - 8, W * (0.05 + k * 0.33) + W * 0.26 + 8, H * 0.24, GOLD, rough=0) for k in range(3)]
    L.rect(0, H * 0.62, W, H, '#8A7A62', rough=0); L.tag('stone floor')


def stairs(L, W, y, H, rng):
    n = 10
    for k in range(n):
        yy = y + k * (H - y) / n; inset = (n - k) * W * 0.025
        L.rect(inset, yy, W - inset, yy + (H - y) / n, mix('#C8BCA8', '#A89A82', k / n), rough=0); L.stroke([(inset, yy), (W - inset, yy)], '#8A7A62', 3, smooth=False)
    L.tag('wide stone stair')
    for side in (0, 1):
        for k in range(14): bx = (W * 0.02 + k * 30) if side == 0 else (W * 0.98 - k * 30); by = y + k * (H - y) / 14; L.rect(bx - 6, by - 60, bx + 6, by, '#E8DCC0', rough=0)
        L.stroke([(W * 0.02 if side == 0 else W * 0.98, y - 60), (W * 0.02 + 420 if side == 0 else W * 0.98 - 420, H - 60)], MAHOG, 14)
    L.tag('carved balusters'); L.tag('mahogany handrail')


def gallery(L, W, H, rng):
    """A Montagu House room of Sloane's collection: green wainscot, a coved ceiling, a chandelier, tall windows."""
    L.rect(0, 0, W, H * 0.62, WAIN, grad=0.25, light=LT, rough=0); [L.rect(x + 10, H * 0.44, x + 140, H * 0.6, WAIN_D, alpha=0.5, rough=0) for x in range(0, W, 160)]; L.tag('green wainscot panelling')
    L.rect(0, 0, W, H * 0.06, '#E8DCC0', rough=0); L.tag('coved ceiling')
    L.stroke([(W * 0.5, 0), (W * 0.5, H * 0.1)], GOLD, 4); L.poly(ell_pts(W * 0.5, H * 0.12, 90, 26, 0, 16), GOLD, alpha=0.9); [L.ellipse(W * 0.5 + k * 30, H * 0.1, 6, 10, CANDLE) for k in range(-3, 4)]; L.poly(ell_pts(W * 0.5, H * 0.12, 200, 120, 0, 16), CANDLE, alpha=0.15); L.tag('candle chandelier')
    L.rect(W * 0.8, H * 0.08, W * 0.95, H * 0.42, '#C8D0D8', rough=0); [L.stroke([(W * 0.8, H * (0.08 + k * 0.085)), (W * 0.95, H * (0.08 + k * 0.085))], '#F4F0E8', 4, smooth=False) for k in range(1, 4)]; L.tag('tall window, winter light')
    L.rect(0, H * 0.62, W, H, '#8A6A4A', rough=0); [L.stroke([(0, H * 0.62 + k * 36), (W, H * 0.62 + k * 36)], '#6A4A30', 2, alpha=0.5, smooth=False) for k in range(int(H * 0.38 / 36))]; L.tag('oak floorboards')


def cabinet(L, x, base, w, h, rng, kind='jars'):
    L.rect(x, base - h, x + w, base, MAHOG, grad=0.35, light=LT, rough=0); L.rect(x - 8, base - h - 20, x + w + 8, base - h, MAHOG_D, rough=0)
    n = 4; sh = (h - 40) / n
    for j in range(n):
        sy = base - h + 20 + j * sh; L.rect(x + 10, sy, x + w - 10, sy + sh - 10, '#2A1A12', rough=0)
        for i in range(int((w - 30) / 34)):
            ix = x + 24 + i * 34; c = rng.choice(['#C8D8C0', '#E8D8A8', '#B8C8D0', '#D8B888'])
            if kind == 'jars': L.rect(ix - 10, sy + sh * 0.3, ix + 10, sy + sh - 12, c, alpha=0.8, rough=0); L.rect(ix - 11, sy + sh * 0.25, ix + 11, sy + sh * 0.32, '#3A2A1E', rough=0)
            elif kind == 'shells': L.poly(ell_pts(ix, sy + sh - 22, 14, 10, rng.uniform(0, 3), 10), rng.choice(['#F4E8D8', '#E8A890', '#D8C8A8']), grad=0.3, light=LT)
            elif kind == 'books': L.rect(ix - 12, sy + 8, ix + 12, sy + sh - 12, rng.choice(['#6A2A1A', '#3A4A2A', '#5A3A1A', '#2A3A5A']), rough=0); L.stroke([(ix - 12, sy + 20), (ix + 12, sy + 20)], GOLD, 2, smooth=False)
            else: L.poly(ell_pts(ix, sy + sh - 22, 13, 11, 0, 10), rng.choice(['#8A8478', '#A89A82', '#6A645A']), grad=0.3, light=LT)
        L.rect(x + 10, sy, x + w - 10, sy + sh - 10, '#C8E0E8', alpha=0.15, rough=0)
    L.tag({'jars': 'jars of specimens in spirit', 'shells': 'cabinets of shells', 'books': 'shelves of books and manuscripts', 'fossils': 'fossils and minerals'}[kind]); L.tag('glass-fronted cabinets')


def crocodile(L, x, y, s):
    L.poly([(x - s, y), (x - s * 0.6, y - s * 0.12), (x + s * 0.4, y - s * 0.14), (x + s, y - s * 0.04), (x + s * 0.4, y + s * 0.08), (x - s * 0.6, y + s * 0.08)], '#5A6A3A', grad=0.4, light=LT, smooth=True)
    for k in range(10): L.ellipse(x - s * 0.6 + k * s * 0.12, y - s * 0.1, s * 0.03, s * 0.02, '#3A4A2A')
    for lx in (-0.3, 0.2): L.stroke([(x + lx * s, y + s * 0.06), (x + lx * s - s * 0.05, y + s * 0.18)], '#5A6A3A', s * 0.04)
    L.stroke([(x - s * 0.3, y - s * 0.12), (x - s * 0.3, y - s * 0.6)], '#3A3A40', 2); L.stroke([(x + s * 0.3, y - s * 0.14), (x + s * 0.3, y - s * 0.6)], '#3A3A40', 2); L.tag('a stuffed crocodile hanging from the ceiling')


def drawer(L, x, y, w, h, rng, fill=1.0):
    L.rect(x, y, x + w, y + h, MAHOG, grad=0.3, light=LT, rough=0); L.rect(x + 14, y + 14, x + w - 14, y + h - 14, '#E8DCC0', rough=0)
    cols, rows = 7, 4
    for i in range(cols):
        for j in range(rows):
            if rng.random() > fill: continue
            cx, cy = x + 30 + i * (w - 60) / (cols - 1), y + 40 + j * (h - 80) / (rows - 1)
            k = rng.integers(0, 4)
            if k == 0: L.poly(ell_pts(cx, cy, 20, 14, rng.uniform(0, 3), 10), rng.choice(['#F4E8D8', '#E8A890']), grad=0.3, light=LT)
            elif k == 1: L.ellipse(cx, cy, 14, 14, GOLD); L.ellipse(cx, cy, 9, 9, '#C8982A')
            elif k == 2: L.poly(ell_pts(cx, cy, 10, 18, 0, 10), rng.choice(['#2A5A3A', '#3A2A5A', '#5A2A1A'])); L.stroke([(cx - 14, cy - 6), (cx + 14, cy - 6)], '#1A1A1A', 2)
            else: L.poly(ell_pts(cx, cy, 18, 16, 0, 12), '#8A8478', grad=0.3, light=LT); L.stroke([(cx - 10, cy), (cx + 10, cy - 4)], '#5A544A', 2)
            L.rect(cx - 10, cy + 20, cx + 10, cy + 26, '#F8F4E8', rough=0)
    L.tag('a drawer of shells, coins, beetles and fossils'); L.tag('handwritten labels')


def office(L, W, H, rng):
    L.rect(0, 0, W, H * 0.62, '#6A5A44', grad=0.25, light=LT, rough=0); [L.rect(x + 10, H * 0.1, x + 140, H * 0.56, '#5A4A36', alpha=0.5, rough=0) for x in range(0, W, 160)]; L.tag('panelled office')
    L.rect(W * 0.08, H * 0.1, W * 0.3, H * 0.4, '#C8D0D8', rough=0); [L.stroke([(W * 0.08, H * (0.1 + k * 0.075)), (W * 0.3, H * (0.1 + k * 0.075))], '#F4F0E8', 4, smooth=False) for k in range(1, 4)]; L.tag('window onto Bloomsbury')
    L.rect(W * 0.6, H * 0.12, W * 0.85, H * 0.36, '#3A2A1E', rough=0); L.rect(W * 0.61, H * 0.13, W * 0.84, H * 0.35, '#8A6A4A', rough=0); L.tag('a portrait of the King')
    L.rect(0, H * 0.62, W, H, '#5A3A22', rough=0); L.tag('Turkey carpet'); L.rect(W * 0.2, H * 0.7, W * 0.8, H * 0.9, '#7A2A2A', alpha=0.6, rough=0)


def strongbox(L, x, base, s, rng, open_=1.0):
    L.rect(x - s, base - s * 0.6, x + s, base, '#5A3A22', grad=0.4, light=LT, rough=0); [L.stroke([(x - s, base - s * 0.6 + k * s * 0.2), (x + s, base - s * 0.6 + k * s * 0.2)], '#2A2A30', max(3, s * 0.03), smooth=False) for k in range(4)]
    L.rect(x - s * 0.1, base - s * 0.45, x + s * 0.1, base - s * 0.3, GOLD, rough=0)
    if open_ > 0:
        for _ in range(int(40 * open_)): L.ellipse(x + rng.uniform(-s * 0.9, s * 0.9), base - s * 0.6 - rng.uniform(0, s * 0.2 * open_), s * 0.07, s * 0.04, rng.choice([GOLD, '#F4D070', '#C8982A']))
    L.poly([(x - s, base - s * 0.6), (x + s, base - s * 0.6), (x + s * 0.95, base - s * (0.6 + 0.5 * open_)), (x - s * 0.95, base - s * (0.6 + 0.5 * open_))], '#6A4428', grad=0.3, light=LT, smooth=False)
    L.tag('a strongbox of gold guineas')


def portico(L, x0, x1, base, h, rng):
    """The Greek Revival British Museum (Smirke, 1823-52): a long colonnade of Ionic columns, a sculpted pediment."""
    W = x1 - x0; cx = (x0 + x1) / 2
    L.rect(x0, base - h, x1, base, '#ECE6D8', grad=0.3, light=LT, rough=0); L.tag('Portland stone front')
    for k in range(int(W / 70)):
        px = x0 + 30 + k * 70; L.rect(px - 14, base - h * 0.82, px + 14, base - 40, '#F4F0E6', grad=0.5, light=LT, rough=0); [L.stroke([(px - 8 + j * 5, base - h * 0.8), (px - 8 + j * 5, base - 44)], '#D8D0C0', 1, alpha=0.6, smooth=False) for j in range(4)]
        L.rect(px - 20, base - h * 0.85, px + 20, base - h * 0.82, '#E8E0D0', rough=0); L.ellipse(px - 16, base - h * 0.835, 6, 6, '#D8D0C0'); L.ellipse(px + 16, base - h * 0.835, 6, 6, '#D8D0C0')
    L.tag('Ionic columns'); L.tag('volute capitals')
    L.rect(x0 - 10, base - h * 0.95, x1 + 10, base - h * 0.85, '#E8E0D0', rough=0); L.tag('entablature')
    L.poly([(cx - W * 0.32, base - h * 0.95), (cx, base - h * 1.25), (cx + W * 0.32, base - h * 0.95)], '#E8E0D0', grad=0.3, light=LT, smooth=False)
    [L.poly(ell_pts(cx + k * 40, base - h * 1.02 - (W * 0.25 - abs(k) * 40) * 0.12, 14, 26, 0, 10), '#D8D0C0') for k in range(-6, 7)]; L.tag('sculpted pediment')
    for k in range(6): L.rect(x0 - 20 + k * 30, base - 40 + k * 7, x1 + 20 - k * 30, base - 33 + k * 7, '#D8D0C0', rough=0)
    L.tag('front steps')
    for bx in (x0 + W * 0.12, x1 - W * 0.12): L.rect(bx - 30, base - h * 0.75, bx + 30, base - h * 0.35, '#C9302C', rough=0); L.rect(bx - 22, base - h * 0.7, bx + 22, base - h * 0.6, '#F4F0E8', rough=0)
    L.tag('exhibition banners')


def forecourt(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#C8C4BC', rough=0, grad=0.2); [L.stroke([(-20, y + k * 50), (W + 20, y + k * 50)], '#B0ACA4', 2, alpha=0.5, smooth=False) for k in range(int((H - y) / 50))]; L.tag('stone forecourt')
    for k in range(int(W / 40)): L.stroke([(k * 40, y - 10), (k * 40, y - 80)], '#1A1A1E', 4, smooth=False)
    L.stroke([(0, y - 80), (W, y - 80)], '#1A1A1E', 5, smooth=False); L.tag('black railings'); [L.ellipse(x, y - 86, 6, 10, GOLD) for x in range(0, W, 120)]; L.tag('gilded railing tips')
    for _ in range(8): px, py = rng.uniform(0, W), rng.uniform(y + 40, H); L.poly(ell_pts(px, py, 14, 9, 0, 10), '#7A7A84'); L.ellipse(px + 10, py - 6, 5, 5, '#5A5A64')
    L.tag('pigeons')


def great_court(L, W, H, rng):
    """The Great Court (2000): a white stone drum under a glass and steel triangular-lattice roof."""
    L.rect(0, 0, W, H, '#E8EEF4', rough=0)
    for k in range(-20, 40): L.stroke([(k * 60, 0), (k * 60 + 400, H * 0.4)], '#A8B4C0', 2, alpha=0.6); L.stroke([(k * 60, 0), (k * 60 - 400, H * 0.4)], '#A8B4C0', 2, alpha=0.6)
    L.tag('glass lattice roof')
    L.rect(W * 0.2, H * 0.3, W * 0.8, H * 0.65, '#F4F0E6', grad=0.3, light=LT, rough=0); L.tag('the round Reading Room drum'); [L.rect(W * 0.25 + k * 80, H * 0.4, W * 0.25 + k * 80 + 14, H * 0.6, '#E0D8C8', rough=0) for k in range(int(W * 0.5 / 80))]
    L.rect(0, H * 0.65, W, H, '#E8E4DA', rough=0); L.tag('pale stone floor')
