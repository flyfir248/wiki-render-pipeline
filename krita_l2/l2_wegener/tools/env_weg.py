"""Continental drift (6 Jan) environment library, Level-2. Frankfurt in January 1912 (the Senckenberg Museum's
sandstone front, gas lamps, a horse cab, an electric tram, slush), the museum's lecture hall (the Diplodocus skeleton,
tiered benches, a wall map, slate board, gas chandeliers), Wegener's study (globe, atlases, paper cut-out continents),
the two Atlantic coasts with matching rock bands and fossils (Glossopteris leaves, Mesosaurus), the supercontinent on
parchment, the Greenland ice sheet (dog sled, tent, flags, sastrugi) and a 1960s survey ship over the mid-Atlantic
ridge. Palette: sandstone pinks, winter blue dusk, gaslight amber, map parchment, ocean teals, ice whites."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
SAND, SAND_L, SAND_D = '#C8907A', '#E8B8A0', '#8A5A4A'
SLATE = '#2E3440'
PARCH, PARCH_D = '#EADBB4', '#B89C6A'
GAS = '#FFD88A'
ICE, ICE_D = '#EEF4F8', '#A8C0D4'
OCEAN, OCEAN_D, OCEAN_L = '#2E7A98', '#16405A', '#7AC0D0'

# rough continent outlines (normalised 0..1, y down)
SAM = [(0.30, 0.00), (0.45, 0.02), (0.60, 0.08), (0.75, 0.15), (0.95, 0.25), (1.00, 0.31), (0.92, 0.42), (0.82, 0.55), (0.70, 0.62),
       (0.62, 0.72), (0.50, 0.80), (0.42, 0.90), (0.38, 1.00), (0.32, 0.95), (0.30, 0.80), (0.32, 0.65), (0.25, 0.50), (0.10, 0.38),
       (0.00, 0.25), (0.05, 0.15), (0.18, 0.05)]
AFR = [(0.20, 0.00), (0.45, 0.00), (0.65, 0.05), (0.75, 0.12), (0.85, 0.30), (1.00, 0.32), (0.90, 0.48), (0.80, 0.60), (0.75, 0.75),
       (0.62, 0.90), (0.52, 1.00), (0.45, 0.95), (0.40, 0.75), (0.42, 0.55), (0.35, 0.45), (0.20, 0.42), (0.05, 0.35), (0.00, 0.22), (0.08, 0.08)]
EUR = [(0.0, 0.6), (0.1, 0.3), (0.3, 0.2), (0.4, 0.0), (0.6, 0.1), (0.8, 0.0), (1.0, 0.2), (0.9, 0.6), (0.7, 0.8), (0.5, 0.7), (0.3, 1.0), (0.15, 0.85)]
NAM = [(0.1, 0.0), (0.5, 0.05), (0.9, 0.1), (1.0, 0.3), (0.8, 0.45), (0.7, 0.6), (0.55, 0.75), (0.45, 1.0), (0.35, 0.8), (0.2, 0.6), (0.0, 0.4), (0.05, 0.15)]


def continent(L, shape, x, y, w, h, rng, col='#8AA85A', rot=0.0, line=True, relief=True):
    """A painted continent: land colour, coast outline, inland mountain stipple, a river and a darker shelf rim."""
    c, s = np.cos(rot), np.sin(rot)
    pts = [(x + (px - 0.5) * w * c - (py - 0.5) * h * s, y + (px - 0.5) * w * s + (py - 0.5) * h * c) for px, py in shape]
    L.poly([(px + (px - x) * 0.04, py + (py - y) * 0.04) for px, py in pts], light(OCEAN_L, 0.2), alpha=0.6)   # shallow shelf
    L.poly(pts, col, grad=0.35, light=LT)
    if relief:
        for _ in range(int(w * h / 900)):
            k = rng.integers(len(pts)); t = rng.uniform(0.1, 0.8); px, py = x + (pts[k][0] - x) * t, y + (pts[k][1] - y) * t
            L.ellipse(px, py, rng.uniform(2, 5), rng.uniform(2, 4), rng.choice([shade(col, 0.25), light(col, 0.3), '#C8A860']), alpha=0.7)
        L.stroke([(x, y - h * 0.1), (x + w * 0.15, y + h * 0.05), (x + w * 0.3, y + h * 0.02)], '#4A8AB0', max(1.5, w * 0.012), alpha=0.8)
    if line: outline(L, pts, max(1.5, w * 0.012), INK, 0.7)
    return pts


def sky(L, W, y1, rng, mode='dusk'):
    top, bot = {'dusk': ('#3A4A7A', '#E8B89A'), 'day': ('#8AB8E0', '#EEF2F4'), 'polar': ('#5A7AA8', '#F4E8E0'), 'sea': ('#6AA8D8', '#E8F0F4')}[mode]
    n = max(80, int(y1 / 4))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.1), rough=0, grad=0.0, mottle=0.0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(80, y1 * 0.55), rng.uniform(160, 340)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy - rng.uniform(0, w * 0.1), w * 0.22, w * 0.08, 0, 14, 0.15, rng), '#F8D8C8' if mode == 'dusk' else '#FFFFFF', grad=0.35, light=LT, alpha=0.75)
    L.tag('winter dusk sky' if mode == 'dusk' else 'sky'); L.tag('clouds')


def museum_front(L, x0, x1, base, h, rng, lit=True):
    """The Senckenberg Museum (1907): pink sandstone, rusticated ground floor, tall arched windows, a columned centre
    bay with pediment, balustrade and roof statues, warm gaslit windows."""
    W = x1 - x0; cx = (x0 + x1) / 2
    L.rect(x0, base - h, x1, base, SAND, grad=0.3, light=LT, rough=0)
    for k in range(int(h * 0.35 / 26)): L.stroke([(x0, base - k * 26), (x1, base - k * 26)], SAND_D, 2, alpha=0.5, smooth=False)   # rustication
    L.tag('rusticated sandstone base')
    n = 9
    for i in range(n):
        wx = x0 + W * (i + 0.5) / n
        if abs(wx - cx) < W * 0.12: continue
        for fy, fh in ((base - h * 0.32, h * 0.2), (base - h * 0.72, h * 0.26)):
            ww = W / n * 0.42
            L.rect(wx - ww / 2 - 8, fy - fh - 8, wx + ww / 2 + 8, fy + 8, SAND_L, rough=0)
            L.rect(wx - ww / 2, fy - fh, wx + ww / 2, fy, GAS if lit else '#4A5A6A', rough=0, grad=0.3)
            L.poly(ell_pts(wx, fy - fh, ww / 2, ww / 2.2, 0, 16), GAS if lit else '#4A5A6A')
            L.stroke([(wx, fy - fh - ww / 2.2), (wx, fy)], SAND_D, 3, smooth=False); L.stroke([(wx - ww / 2, fy - fh * 0.5), (wx + ww / 2, fy - fh * 0.5)], SAND_D, 3, smooth=False)
            if lit: L.glow(wx, fy - fh * 0.5, ww * 1.2, GAS, 0.18)
    L.tag('arched gaslit windows')
    L.rect(x0 - 10, base - h - 30, x1 + 10, base - h, SAND_D, rough=0); L.tag('cornice')
    for k in range(40): L.rect(x0 + W * k / 40, base - h - 70, x0 + W * k / 40 + W / 120, base - h - 30, SAND_L, rough=0)
    L.rect(x0 - 10, base - h - 80, x1 + 10, base - h - 64, SAND, rough=0); L.tag('roof balustrade')
    # centre bay: columns and pediment
    bw = W * 0.24
    L.rect(cx - bw / 2, base - h - 40, cx + bw / 2, base, SAND_L, grad=0.3, light=LT, rough=0)
    for k in range(4):
        px = cx - bw / 2 + bw * (k + 0.5) / 4
        L.rect(px - 12, base - h * 0.85, px + 12, base - h * 0.08, '#F0D0BC', grad=0.4, light=LT, rough=0); L.rect(px - 18, base - h * 0.88, px + 18, base - h * 0.85, SAND_D, rough=0)
    L.poly([(cx - bw / 2 - 20, base - h - 40), (cx, base - h - 40 - bw * 0.3), (cx + bw / 2 + 20, base - h - 40)], SAND_L, grad=0.3, light=LT, smooth=False)
    L.poly([(cx - bw / 2 + 20, base - h - 50), (cx, base - h - 40 - bw * 0.24), (cx + bw / 2 - 20, base - h - 50)], SAND_D, alpha=0.5, smooth=False)
    L.tag('columned centre bay'); L.tag('pediment')
    L.rect(cx - bw * 0.18, base - h * 0.42, cx + bw * 0.18, base - h * 0.08, '#3A2A22', rough=0); L.poly(ell_pts(cx, base - h * 0.42, bw * 0.18, bw * 0.14, 0, 16), '#3A2A22')
    L.rect(cx - bw * 0.15, base - h * 0.38, cx + bw * 0.15, base - h * 0.1, GAS, alpha=0.8, rough=0); L.glow(cx, base - h * 0.25, bw * 0.5, GAS, 0.3); L.tag('open doorway, lit')
    for k in range(5): L.rect(cx - bw * 0.3 - k * 14, base - h * 0.08 + k * (h * 0.08 / 5), cx + bw * 0.3 + k * 14, base - h * 0.08 + (k + 1) * (h * 0.08 / 5), mix(SAND_L, '#FFFFFF', 0.2 + 0.1 * (k % 2)), rough=0)
    L.tag('entrance steps')
    for sx in (x0 + W * 0.1, x0 + W * 0.3, x1 - W * 0.3, x1 - W * 0.1):   # roof statues
        L.poly(ell_pts(sx, base - h - 110, 10, 30, 0, 12), '#B8A898', grad=0.4, light=LT); L.ellipse(sx, base - h - 146, 8, 8, '#B8A898')
    L.tag('roof statues'); L.rect(cx - 160, base - h * 0.52, cx + 160, base - h * 0.46, '#E8D8C0', rough=0); L.tag('carved name band')
    for x in np.linspace(x0, x1, 30): L.ellipse(x + rng.uniform(-10, 10), base - h - 82, rng.uniform(10, 20), 5, '#FFFFFF', alpha=0.9)
    L.tag('snow on the ledges')


def gas_lamp(L, x, base, h, lit=True):
    L.rect(x - 6, base - h, x + 6, base, '#2A3030', rough=0); L.rect(x - 14, base - 30, x + 14, base, '#2A3030', rough=0)
    L.stroke([(x - 30, base - h + 6), (x + 30, base - h + 6)], '#2A3030', 4, smooth=False)
    L.poly([(x - 22, base - h), (x + 22, base - h), (x + 16, base - h - 50), (x - 16, base - h - 50)], GAS if lit else '#8A9AA0', smooth=False)
    L.poly([(x - 26, base - h - 50), (x + 26, base - h - 50), (x, base - h - 72)], '#2A3030', smooth=False)
    if lit: L.glow(x, base - h - 25, h * 0.45, GAS, 0.45)


def horse_cab(L, x, base, s, rng, facing=1):
    f = facing
    L.ellipse(x - f * s * 0.9, base - s * 0.75, s * 0.5, s * 0.25, '#5A3A2A', grad=0.4, light=LT); L.tag('horse')
    for k in (-0.3, -0.1, 0.15, 0.35): L.stroke([(x - f * s * (0.9 + k), base - s * 0.6), (x - f * s * (0.9 + k), base)], '#4A2E20', s * 0.07)
    L.poly([(x - f * s * 1.35, base - s * 0.85), (x - f * s * 1.55, base - s * 1.15), (x - f * s * 1.6, base - s * 0.95)], '#5A3A2A', smooth=False)
    L.rect(x - s * 0.45, base - s * 1.1, x + s * 0.55, base - s * 0.35, '#1E2430', grad=0.3, light=LT, rough=0); L.rect(x - s * 0.3, base - s * 0.95, x + s * 0.1, base - s * 0.6, GAS, alpha=0.8, rough=0)
    L.rect(x - s * 0.5, base - s * 1.18, x + s * 0.6, base - s * 1.1, '#121418', rough=0)
    for wx in (x - s * 0.3, x + s * 0.4): L.poly(ell_pts(wx, base - s * 0.3, s * 0.3, s * 0.3, 0, 20), '#2A1E18', alpha=0.0); L.stroke([(wx + np.cos(a) * s * 0.3, base - s * 0.3 + np.sin(a) * s * 0.3) for a in np.linspace(0, 6.3, 24)], '#2A1E18', s * 0.04)
    L.ellipse(x - f * s * 0.3, base - s * 1.3, s * 0.12, s * 0.16, '#2A2A30'); L.rect(x - f * s * 0.3 - s * 0.1, base - s * 1.5, x - f * s * 0.3 + s * 0.1, base - s * 1.42, '#1A1A1E', rough=0)
    L.tag('horse cab'); L.tag('cab driver in top hat')


def tram(L, x, base, s, rng):
    """A Frankfurt electric tram of 1912: cream and red, clerestory roof, trolley pole."""
    L.rect(x - s, base - s * 0.75, x + s, base - s * 0.1, '#E8DCC0', grad=0.3, light=LT, rough=0); L.rect(x - s, base - s * 0.3, x + s, base - s * 0.1, '#A8302C', rough=0)
    for k in range(6): L.rect(x - s * 0.88 + k * s * 0.3, base - s * 0.66, x - s * 0.66 + k * s * 0.3, base - s * 0.4, GAS, rough=0)
    L.rect(x - s * 1.05, base - s * 0.82, x + s * 1.05, base - s * 0.75, '#5A4A3A', rough=0); L.rect(x - s * 0.6, base - s * 0.9, x + s * 0.6, base - s * 0.82, '#E8DCC0', rough=0)
    L.stroke([(x, base - s * 0.9), (x + s * 0.7, base - s * 1.6)], '#2A2A2E', 3, smooth=False); L.stroke([(-200, base - s * 1.6), (3000, base - s * 1.62)], '#2A2A2E', 2, smooth=False)
    for wx in (x - s * 0.6, x + s * 0.6): L.ellipse(wx, base - s * 0.08, s * 0.1, s * 0.1, '#2A2A2E')
    L.tag('electric tram'); L.tag('overhead tram wire')


def street(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#5A5A64', rough=0, grad=0.25)
    for k in range(60):
        yy = y + (H - y) * (k / 60) ** 1.3
        L.stroke([(0, yy), (W, yy)], '#4A4A54', 1.5, alpha=0.4, smooth=False)
    for _ in range(260): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(6, 30), rng.uniform(2, 8), rng.choice(['#E8EEF4', '#C8D0DA', '#8A8A94']), alpha=0.6)
    L.tag('cobbles and slush'); L.stroke([(-20, y + 120), (W + 20, y + 100)], '#8A8A94', 6, alpha=0.6); L.stroke([(-20, y + 150), (W + 20, y + 130)], '#8A8A94', 6, alpha=0.6); L.tag('tram rails')
    for _ in range(14): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y + 40, H), rng.uniform(40, 120), rng.uniform(8, 20), 0, 14), GAS, alpha=0.22)
    L.tag('gaslight reflections')


def bare_tree(L, x, base, h, rng, col='#3A2E2A'):
    L.stroke([(x, base), (x + rng.uniform(-10, 10), base - h * 0.5), (x, base - h * 0.7)], col, h * 0.05)
    def br(px, py, a, l, w, d):
        if d == 0 or l < 6: return
        ex, ey = px + np.cos(a) * l, py + np.sin(a) * l; L.stroke([(px, py), (ex, ey)], col, w)
        for da in (-0.45, 0.35): br(ex, ey, a + da + rng.uniform(-0.2, 0.2), l * 0.7, w * 0.65, d - 1)
    for a in (-2.2, -1.6, -1.0): br(x, base - h * 0.6, a, h * 0.25, h * 0.025, 5)
    L.tag('bare plane tree')


# ---------------- the lecture hall
def lecture_hall(L, W, H, rng, crowd=False):
    """Senckenberg's lecture hall: panelled walls, a wall map of the world, slate board, gas chandeliers, the
    Diplodocus skeleton glimpsed through the arch, tiered benches."""
    L.rect(0, 0, W, H, '#6A4A3A', grad=0.3, light=LT, rough=0)
    for k in range(int(W / 120) + 1): L.rect(k * 120 + 8, H * 0.55, k * 120 + 112, H * 0.85, '#5A3E30', grad=0.3, light=LT, rough=0)
    L.tag('oak wall panels'); L.rect(0, 0, W, H * 0.08, '#E8D8C0', rough=0); L.tag('plaster frieze')
    ax = W * 0.78; L.rect(ax - 160, H * 0.12, ax + 160, H * 0.55, '#D8C8B0', rough=0); L.poly(ell_pts(ax, H * 0.12, 160, 90, 0, 20), '#D8C8B0')
    L.rect(ax - 130, H * 0.14, ax + 130, H * 0.55, '#8AA0B0', rough=0); L.poly(ell_pts(ax, H * 0.14, 130, 72, 0, 20), '#8AA0B0'); L.tag('arch to the dinosaur hall')
    diplodocus(L, ax - 40, H * 0.5, 240, rng)
    mx0, my0 = W * 0.08, H * 0.12; mw, mh = W * 0.5, H * 0.32
    L.rect(mx0 - 10, my0 - 10, mx0 + mw + 10, my0 + mh + 10, '#4A3424', rough=0); L.rect(mx0, my0, mx0 + mw, my0 + mh, '#9AC4D4', grad=0.2, rough=0)
    for (sh, px, py, w, h) in ((NAM, 0.18, 0.3, 0.26, 0.36), (SAM, 0.3, 0.72, 0.16, 0.42), (EUR, 0.52, 0.22, 0.16, 0.2), (AFR, 0.54, 0.6, 0.22, 0.42)):
        continent(L, sh, mx0 + mw * px, my0 + mh * py, mw * w, mh * h, rng, '#C8B870', relief=False, line=True)
    for k in range(1, 6): L.stroke([(mx0, my0 + mh * k / 6), (mx0 + mw, my0 + mh * k / 6)], '#5A7A8A', 1, alpha=0.4, smooth=False)
    L.tag('wall map of the world'); L.stroke([(mx0 + mw / 2, my0 - 10), (mx0 + mw / 2, my0 - 60)], '#2A2A2E', 3); L.tag('map roller cord')
    L.rect(W * 0.08, H * 0.47, W * 0.58, H * 0.53, '#2A3030', rough=0); [L.stroke([(W * 0.1 + k * 40, H * 0.49), (W * 0.12 + k * 40, H * 0.51)], '#E8E8E0', 2, alpha=0.7) for k in range(8)]
    L.tag('slate board with chalk')
    for cx in (W * 0.3, W * 0.62):
        L.stroke([(cx, 0), (cx, H * 0.08)], '#3A3028', 3); L.ellipse(cx, H * 0.09, 40, 10, '#A8884A', grad=0.4, light=LT)
        for k in range(5): a = k / 4 * np.pi; L.stroke([(cx, H * 0.09), (cx + np.cos(a) * 60, H * 0.1 + 10)], '#A8884A', 3); L.poly(ell_pts(cx + np.cos(a) * 60, H * 0.1, 8, 12, 0, 10), GAS); L.glow(cx + np.cos(a) * 60, H * 0.1, 50, GAS, 0.35)
    L.tag('gas chandeliers')
    L.rect(0, H * 0.85, W, H, '#4A3428', rough=0); L.tag('parquet floor')
    for k in range(4):
        y = H * (0.88 + k * 0.03); L.rect(-20, y, W + 20, y + 16, '#7A5236', grad=0.3, light=LT, rough=0)
    L.tag('tiered benches')
    if crowd:
        from crowd2 import crowd2
        crowd2(L, rng, 0, W, H * 0.84, 2, 90, 130, key='#FFE2A0', haze='#4A3428', hats=['none', 'none', 'bowler'], props=False); L.tag('audience of scientists')


def diplodocus(L, x, base, s, rng, col='#E8DCC4'):
    """The Senckenberg Diplodocus (mounted 1907): a long-necked skeleton in side view."""
    sp = [(x - s * 1.4, base - s * 0.55), (x - s * 0.9, base - s * 0.8), (x - s * 0.3, base - s * 0.75), (x + s * 0.2, base - s * 0.85), (x + s * 0.6, base - s * 1.3), (x + s * 0.8, base - s * 1.55)]
    L.stroke(sp, col, s * 0.03)
    for k in range(40):
        t = k / 39; i = min(len(sp) - 2, int(t * (len(sp) - 1))); u = t * (len(sp) - 1) - i
        px, py = sp[i][0] + (sp[i + 1][0] - sp[i][0]) * u, sp[i][1] + (sp[i + 1][1] - sp[i][1]) * u
        L.stroke([(px, py), (px, py - s * 0.05)], col, s * 0.015)
    for k in range(10): px = x - s * 0.7 + k * s * 0.08; L.stroke([(px, base - s * 0.8), (px + s * 0.02, base - s * 0.55)], col, s * 0.012)
    L.poly(ell_pts(x + s * 0.86, base - s * 1.57, s * 0.08, s * 0.035, -0.3, 10), col)
    for lx in (x - s * 0.55, x - s * 0.4, x + s * 0.0, x + s * 0.15): L.stroke([(lx, base - s * 0.62), (lx + s * 0.03, base - s * 0.3), (lx, base)], col, s * 0.03)
    L.tag('Diplodocus skeleton')


def lectern(L, x, base, s):
    L.poly([(x - s * 0.5, base - s), (x + s * 0.5, base - s), (x + s * 0.35, base), (x - s * 0.35, base)], '#5A3A26', grad=0.35, light=LT, smooth=False)
    L.poly([(x - s * 0.6, base - s * 1.05), (x + s * 0.6, base - s * 1.05), (x + s * 0.5, base - s * 0.95), (x - s * 0.5, base - s * 0.95)], '#7A5236', smooth=False)
    L.rect(x - s * 0.3, base - s * 1.12, x + s * 0.25, base - s * 1.05, '#F4ECD8', rough=0); L.tag('lectern'); L.tag('lecture notes')


# ---------------- study, maps and globe
def study_wall(L, W, H, rng):
    L.rect(0, 0, W, H, '#4A5A5A', grad=0.3, light=LT, rough=0)
    for k in range(int(W / 40)): L.stroke([(k * 40, 0), (k * 40, H)], '#425050', 6, alpha=0.4, smooth=False)
    L.tag('striped wallpaper')
    bx = W * 0.62; L.rect(bx, H * 0.08, bx + W * 0.34, H * 0.8, '#4A3020', rough=0)
    for r in range(5):
        y = H * (0.12 + r * 0.14); L.rect(bx, y + H * 0.11, bx + W * 0.34, y + H * 0.12, '#6A4A30', rough=0); x = bx + 8
        while x < bx + W * 0.33:
            w = rng.uniform(14, 30); hh = H * rng.uniform(0.07, 0.105); L.rect(x, y + H * 0.11 - hh, x + w, y + H * 0.11, rng.choice(['#7A2E2A', '#2E4A3A', '#3A3A5A', '#8A6A3A', '#5A3A2A']), grad=0.2, rough=0)
            L.stroke([(x + 3, y + H * 0.11 - hh * 0.7), (x + w - 3, y + H * 0.11 - hh * 0.7)], '#C8A84A', 2); x += w + 2
    L.tag('bookshelf of atlases'); L.tag('gilt book spines')
    for k, (sh, mx) in enumerate(((SAM, 0.12), (AFR, 0.34))):
        x0, y0 = W * mx, H * 0.14; L.rect(x0, y0, x0 + W * 0.18, y0 + H * 0.2, PARCH, grad=0.2, rough=0); outline(L, [(x0, y0), (x0 + W * 0.18, y0), (x0 + W * 0.18, y0 + H * 0.2), (x0, y0 + H * 0.2)], 3, '#6A4A30', 0.8)
        continent(L, sh, x0 + W * 0.09, y0 + H * 0.1, W * 0.1, H * 0.15, rng, '#A8B870', relief=False)
    L.tag('framed coast maps'); L.rect(W * 0.1, H * 0.42, W * 0.5, H * 0.46, '#5A3A26', rough=0); L.tag('picture rail')
    L.poly([(W * 0.04, H * 0.5), (W * 0.2, H * 0.5), (W * 0.18, H * 0.75), (W * 0.06, H * 0.75)], '#8AA8C0', alpha=0.4, smooth=False); L.tag('window light on the wall')
    L.ellipse(W * 0.45, H * 0.55, 30, 30, '#E8DCC0'); L.stroke([(W * 0.45, H * 0.55), (W * 0.45, H * 0.53)], '#2A2A2E', 2); L.stroke([(W * 0.45, H * 0.55), (W * 0.46, H * 0.55)], '#2A2A2E', 2); L.tag('wall clock')
    L.stroke([(W * 0.3, H * 0.6), (W * 0.32, H * 0.75)], '#6A4A30', 6); L.poly(ell_pts(W * 0.31, H * 0.58, 40, 20, 0, 14), '#E8C88A', grad=0.4, light=LT); L.tag('barometer')


def globe(L, x, y, r, rng, stage=0.0, stand=True):
    """A desk globe. stage 0 shows the continents joined (Atlantic closed); 1 shows them in today's places."""
    if stand:
        L.stroke([(x, y + r), (x, y + r * 1.6)], '#6A4A30', r * 0.08); L.poly(ell_pts(x, y + r * 1.65, r * 0.6, r * 0.12, 0, 18), '#5A3A26', grad=0.4, light=LT)
        L.stroke([(x + np.cos(a) * r * 1.1, y + np.sin(a) * r * 1.1) for a in np.linspace(-1.9, 1.9, 30)], '#C8A84A', r * 0.05)
    L.poly(ell_pts(x, y, r, r, 0, 40), OCEAN, grad=0.5, light=LT)
    gap = stage * r * 0.55
    continent(L, NAM, x - r * 0.45 - gap * 0.6, y - r * 0.4, r * 0.6, r * 0.6, rng, '#8AB060', rot=0.1)
    continent(L, SAM, x - r * 0.15 - gap * 0.5, y + r * 0.35, r * 0.42, r * 0.7, rng, '#8AB060', rot=0.15 + stage * 0.1)
    continent(L, EUR, x + r * 0.25 + gap * 0.3, y - r * 0.5, r * 0.45, r * 0.35, rng, '#A8B870')
    continent(L, AFR, x + r * 0.28 + gap * 0.4, y + r * 0.15, r * 0.6, r * 0.65, rng, '#C8B060', rot=-0.05)
    L.poly([(x - r * 0.3, y - r * 0.9), (x + r * 0.2, y - r * 0.95), (x - r * 0.1, y - r * 0.6)], '#FFFFFF', alpha=0.25)
    L.stroke([(x + np.cos(a) * r, y + np.sin(a) * r) for a in np.linspace(0, 6.3, 50)], INK, max(2, r * 0.02), alpha=0.7)
    L.glow(x - r * 0.35, y - r * 0.4, r * 0.4, '#FFFFFF', 0.25)


def desk(L, W, y, H, rng, lamp=True):
    L.rect(-20, y, W + 20, H, '#6A4228', grad=0.25, light=LT, rough=0)
    for k in range(12): L.stroke([(0, y + 20 + k * (H - y) / 12), (W, y + 30 + k * (H - y) / 12)], '#5A3620', 2, alpha=0.4)
    L.tag('walnut desk')
    L.rect(W * 0.05, y + 30, W * 0.35, y + 200, '#2E4A3A', grad=0.2, rough=0); L.rect(W * 0.07, y + 40, W * 0.33, y + 190, '#E8DCC0', rough=0); L.stroke([(W * 0.2, y + 40), (W * 0.2, y + 190)], '#8A7A5A', 3); L.tag('open atlas')
    L.poly(ell_pts(W * 0.82, y + 60, 26, 12, 0, 12), '#1A1A22'); L.rect(W * 0.8, y + 20, W * 0.84, y + 60, '#2A2A3A', rough=0); L.stroke([(W * 0.86, y + 40), (W * 0.95, y - 60)], '#E8E0D0', 4); L.tag('inkwell and quill')
    L.stroke([(W * 0.6, y + 160), (W * 0.72, y + 120)], '#8A8A94', 6); L.stroke([(W * 0.6, y + 120), (W * 0.72, y + 160)], '#8A8A94', 6); L.tag('scissors')
    for _ in range(8): L.poly(ell_pts(rng.uniform(W * 0.4, W * 0.95), rng.uniform(y + 80, H - 20), rng.uniform(10, 30), rng.uniform(6, 14), rng.uniform(0, 3), 8, 0.3, rng), PARCH, alpha=0.9)
    L.tag('paper offcuts')
    if lamp:
        lx = W * 0.92; L.poly(ell_pts(lx, y + 10, 40, 10, 0, 12), '#C8A84A'); L.stroke([(lx, y + 10), (lx - 40, y - 220)], '#C8A84A', 8)
        L.poly([(lx - 100, y - 200), (lx + 10, y - 260), (lx + 30, y - 200), (lx - 60, y - 160)], '#2E6A4A', grad=0.4, light=LT, smooth=False); L.glow(lx - 40, y - 100, 260, GAS, 0.35); L.tag('green desk lamp')


# ---------------- coasts and fossils
def coast_pair(L, W, H, sea_y, rng, gap=1.0):
    """Two Atlantic coasts facing each other, the same rock bands running through both cliffs."""
    bands = ['#B85A3A', '#D8B080', '#6A5A5A', '#C89A6A', '#8A4A3A']
    for side in (-1, 1):
        x_edge = W * (0.5 - 0.16 * gap) if side < 0 else W * (0.5 + 0.16 * gap)
        xs = (0, x_edge) if side < 0 else (x_edge, W)
        top = sea_y - 420
        pts = [(xs[0], top + 40), (xs[1], top)] if side < 0 else [(xs[0], top), (xs[1], top + 40)]
        L.poly(pts + [(xs[1] if side < 0 else xs[1], sea_y + 20), (xs[0], sea_y + 20)], bands[0])
        for i, c in enumerate(bands):
            y0 = top + 60 + i * 72
            L.poly([(xs[0], y0), (xs[1], y0 - 10 * side), (xs[1], y0 + 64 - 10 * side), (xs[0], y0 + 64)], c, grad=0.3, light=LT, smooth=False)
            for _ in range(25): L.ellipse(rng.uniform(*xs), rng.uniform(y0 + 6, y0 + 58), rng.uniform(3, 9), rng.uniform(2, 5), shade(c, 0.3), alpha=0.6)
        jag = [(x_edge + side * rng.uniform(-30, 30), top + k * 30) for k in range(16)]
        L.stroke(jag, INK, 4, alpha=0.6)
        L.poly([(xs[0], top + 40 * (side < 0)), (xs[1], top + 40 * (side > 0)), (xs[1], top - 40), (xs[0], top - 30)], '#6A9A4A', grad=0.3, light=LT, smooth=False)
        for _ in range(10): t = rng.uniform(*xs); L.poly(ell_pts(t, top - 40, rng.uniform(20, 40), rng.uniform(26, 50), 0, 12, 0.2, rng), rng.choice(['#3A6A3A', '#4A7A3A']))
    L.tag('matching rock bands'); L.tag('Brazilian cliff'); L.tag('West African cliff'); L.tag('coastal forest')


def glossopteris(L, x, y, s, rot, rng, col='#5A6A3A', fossil=False):
    """A Glossopteris leaf: a long tongue with a midrib and fine netted veins."""
    c, sn = np.cos(rot), np.sin(rot)
    P = lambda u, v: (x + u * c - v * sn, y + u * sn + v * c)
    pts = [P(t * s, np.sin(t * np.pi) ** 0.8 * s * 0.18) for t in np.linspace(0, 1, 14)] + [P(t * s, -np.sin(t * np.pi) ** 0.8 * s * 0.18) for t in np.linspace(1, 0, 14)]
    L.poly(pts, col, grad=0.3, light=LT, alpha=0.9 if fossil else 1.0)
    L.stroke([P(0, 0), P(s, 0)], shade(col, 0.4), max(1, s * 0.02))
    for t in np.linspace(0.1, 0.9, 9):
        for sg in (-1, 1): L.stroke([P(t * s, 0), P(t * s + s * 0.08, sg * np.sin(t * np.pi) ** 0.8 * s * 0.16)], shade(col, 0.3), max(1, s * 0.008), alpha=0.7)


def mesosaurus(L, x, y, s, rng, col='#5A4A3A'):
    """Mesosaurus skeleton: long thin jaw, slender body, long tail, paddle feet."""
    sp = [(x - s * 0.5, y), (x - s * 0.3, y - s * 0.03), (x, y), (x + s * 0.3, y + s * 0.04), (x + s * 0.6, y + s * 0.02), (x + s * 0.8, y - s * 0.05)]
    L.stroke(sp, col, s * 0.025)
    L.poly([(x - s * 0.5, y - s * 0.02), (x - s * 0.75, y - s * 0.005), (x - s * 0.5, y + s * 0.02)], col, smooth=False)
    for k in range(18): t = -0.3 + k * 0.035; L.stroke([(x + s * t, y - s * 0.01), (x + s * t + s * 0.01, y + s * 0.05)], col, s * 0.008)
    for lx in (-0.25, 0.15): L.stroke([(x + s * lx, y + s * 0.02), (x + s * (lx - 0.05), y + s * 0.12)], col, s * 0.015); L.poly(ell_pts(x + s * (lx - 0.06), y + s * 0.13, s * 0.04, s * 0.02, 0.4, 8), col)


def fossil_slab(L, x, y, w, h, rng, kind='both'):
    L.poly(ell_pts(x, y, w / 2, h / 2, 0.05, 20, 0.08, rng), '#C8B8A0', grad=0.45, light=LT)
    for _ in range(40): L.ellipse(x + rng.uniform(-w * 0.4, w * 0.4), y + rng.uniform(-h * 0.4, h * 0.4), rng.uniform(2, 6), rng.uniform(1, 3), '#A89A84', alpha=0.6)
    if kind in ('both', 'meso'): mesosaurus(L, x - w * 0.05, y - h * 0.1, w * 0.7, rng)
    if kind in ('both', 'leaf'):
        for k in range(3): glossopteris(L, x - w * 0.3 + k * w * 0.2, y + h * 0.2, w * 0.25, -0.4 + k * 0.3, rng, '#8A7A60', fossil=True)
    outline(L, ell_pts(x, y, w / 2, h / 2, 0.05, 20, 0.08, np.random.default_rng(int(x) % 97)), 3, INK, 0.6)


def ocean_between(L, x0, x1, y0, y1, rng):
    n = 40
    for k in range(n): L.rect(x0, y0 + (y1 - y0) * k / n, x1, y0 + (y1 - y0) * (k + 1) / n + 3, mix(OCEAN_L, OCEAN_D, k / (n - 1)), rough=0)
    for _ in range(80):
        t = rng.uniform(0, 1) ** 0.7; yy = y0 + (y1 - y0) * t; ww = 8 + 50 * t; xx = rng.uniform(x0, x1)
        L.stroke([(xx, yy), (xx + ww * 0.5, yy - ww * 0.06), (xx + ww, yy)], '#FFFFFF', max(1, ww * 0.05), alpha=0.6)
    L.tag('the South Atlantic'); L.tag('whitecaps')


def parchment_map(L, x, y, w, h, rng):
    """The supercontinent painted on old parchment: all the land in one piece, with a compass rose and sea monsters."""
    L.poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2 + 10), (x + w / 2 - 6, y + h / 2), (x - w / 2 + 8, y + h / 2 - 8)], PARCH, grad=0.35, light=LT, smooth=False)
    for _ in range(30): L.ellipse(x + rng.uniform(-w / 2, w / 2), y + rng.uniform(-h / 2, h / 2), rng.uniform(10, 40), rng.uniform(6, 20), PARCH_D, alpha=0.15)
    L.poly([(x - w / 2 + 20, y - h / 2 + 20), (x + w / 2 - 20, y - h / 2 + 28), (x + w / 2 - 24, y + h / 2 - 20), (x - w / 2 + 26, y + h / 2 - 26)], '#9AC0C0', alpha=0.45, smooth=False)
    c = (x, y); s = min(w, h) * 0.9
    continent(L, NAM, c[0] - s * 0.22, c[1] - s * 0.22, s * 0.36, s * 0.32, rng, '#A8A060', rot=0.5)
    continent(L, EUR, c[0] + s * 0.08, c[1] - s * 0.26, s * 0.34, s * 0.24, rng, '#B8A868', rot=0.2)
    continent(L, SAM, c[0] - s * 0.12, c[1] + s * 0.12, s * 0.26, s * 0.38, rng, '#A8A060', rot=0.3)
    continent(L, AFR, c[0] + s * 0.1, c[1] + s * 0.04, s * 0.34, s * 0.38, rng, '#C8A860', rot=0.1)
    continent(L, EUR, c[0] + s * 0.05, c[1] + s * 0.32, s * 0.3, s * 0.14, rng, '#B8A868', rot=-0.2)
    L.tag('the supercontinent on parchment')
    rx, ry = x + w * 0.36, y + h * 0.36
    for k in range(8): a = k * np.pi / 4; rr = 40 if k % 2 == 0 else 22; L.poly([(rx, ry), (rx + np.cos(a - 0.2) * 10, ry + np.sin(a - 0.2) * 10), (rx + np.cos(a) * rr, ry + np.sin(a) * rr), (rx + np.cos(a + 0.2) * 10, ry + np.sin(a + 0.2) * 10)], '#7A2E2A' if k % 2 == 0 else '#2A3A5A', smooth=False)
    L.tag('compass rose')
    mx, my = x - w * 0.36, y + h * 0.34
    L.stroke([(mx - 40, my), (mx - 20, my - 20), (mx, my), (mx + 20, my - 20), (mx + 40, my)], '#2E5A6A', 6); L.ellipse(mx - 46, my - 4, 10, 8, '#2E5A6A'); L.tag('sea serpent doodle')
    L.stroke([(x - w / 2 + 40, y - h / 2 + 44), (x - w / 2 + 200, y - h / 2 + 50)], '#5A3A26', 4, alpha=0.7); L.tag('handwritten label')


# ---------------- Greenland
def ice_sheet(L, W, y, H, rng):
    n = 50
    for k in range(n): L.rect(-20, y + (H - y) * k / n, W + 20, y + (H - y) * (k + 1) / n + 3, mix('#DCE6F0', ICE, k / (n - 1)), rough=0)
    for _ in range(140):
        t = rng.uniform(0, 1) ** 0.8; yy = y + (H - y) * t; ww = 20 + 160 * t; xx = rng.uniform(-50, W)
        L.stroke([(xx, yy), (xx + ww * 0.4, yy - ww * 0.06), (xx + ww, yy - ww * 0.02)], rng.choice([ICE_D, '#FFFFFF']), max(1.5, ww * 0.03), alpha=0.6)
    L.tag('ice sheet'); L.tag('sastrugi ridges')
    L.poly([(-20, y + 6), (W * 0.3, y - 30), (W * 0.6, y - 10), (W + 20, y - 40), (W + 20, y + 10), (-20, y + 10)], '#C8D8E8', alpha=0.8); L.tag('far ice dome')


def dog_sled(L, x, base, s, rng, dogs=5):
    L.poly([(x - s, base - s * 0.25), (x + s * 0.4, base - s * 0.25), (x + s * 0.5, base - s * 0.1), (x - s, base - s * 0.1)], '#8A6A4A', smooth=False)
    L.stroke([(x - s * 1.1, base), (x + s * 0.55, base), (x + s * 0.7, base - s * 0.15)], '#5A3A26', s * 0.04)
    L.rect(x - s * 0.9, base - s * 0.55, x + s * 0.3, base - s * 0.25, '#5A6A4A', grad=0.3, light=LT, rough=0); L.stroke([(x - s * 0.9, base - s * 0.4), (x + s * 0.3, base - s * 0.4)], '#3A2A1A', 3); L.tag('dog sled with lashed crates')
    for k in range(dogs):
        dx = x + s * 0.9 + k * s * 0.38 + (k % 2) * s * 0.1; dy = base - s * 0.05 - (k % 2) * s * 0.08
        L.ellipse(dx, dy - s * 0.18, s * 0.17, s * 0.09, rng.choice(['#E8E0D0', '#8A7A6A', '#4A3E34']), grad=0.4, light=LT)
        L.ellipse(dx + s * 0.17, dy - s * 0.25, s * 0.06, s * 0.05, '#4A3E34'); L.poly([(dx + s * 0.15, dy - s * 0.3), (dx + s * 0.17, dy - s * 0.36), (dx + s * 0.2, dy - s * 0.3)], '#4A3E34', smooth=False)
        for lx in (-0.1, 0.1): L.stroke([(dx + s * lx, dy - s * 0.12), (dx + s * lx, dy)], '#3A2E28', s * 0.03)
        L.stroke([(dx - s * 0.15, dy - s * 0.2), (dx - s * 0.22, dy - s * 0.3)], '#4A3E34', s * 0.04)
    L.stroke([(x + s * 0.5, base - s * 0.15), (x + s * 0.9 + dogs * s * 0.38, base - s * 0.15)], '#2A2A2E', 2); L.tag('Greenland sled dogs'); L.tag('traces')


def tent(L, x, base, s, col='#C88A3A'):
    L.poly([(x - s, base), (x, base - s * 1.1), (x + s, base)], col, grad=0.4, light=LT, smooth=False)
    L.poly([(x - s * 0.2, base), (x, base - s * 0.5), (x + s * 0.2, base)], shade(col, 0.5), smooth=False)
    L.stroke([(x, base - s * 1.1), (x, base - s * 1.3)], '#3A2A1A', 3); L.stroke([(x - s, base), (x - s * 1.4, base + 4)], '#8A7A6A', 2); L.stroke([(x + s, base), (x + s * 1.4, base + 4)], '#8A7A6A', 2)
    L.poly([(x - s * 1.1, base - 4), (x + s * 1.1, base - 4), (x + s * 1.2, base + 6), (x - s * 1.2, base + 6)], '#FFFFFF', alpha=0.8, smooth=False); L.tag('expedition tent'); L.tag('guy ropes')


def flag_pole(L, x, base, h, col='#C9302C'):
    L.stroke([(x, base), (x, base - h)], '#3A2A1A', 4); L.poly([(x, base - h), (x + h * 0.25, base - h + h * 0.06), (x, base - h + h * 0.12)], col, smooth=False); L.tag('route flag')


# ---------------- 1960s ocean survey
def seafloor_section(L, W, y0, y1, rng):
    """A cut-away of the Atlantic floor: the mid-ocean ridge with its rift valley, magnetic stripes either side."""
    n = 40
    for k in range(n): L.rect(-20, y0 + (y1 - y0) * k / n * 0.5, W + 20, y0 + (y1 - y0) * (k + 1) / n * 0.5 + 3, mix(OCEAN, OCEAN_D, k / (n - 1)), rough=0)
    L.tag('deep Atlantic water')
    fy = y0 + (y1 - y0) * 0.5; cx = W / 2
    prof = [(x, fy + 120 - 200 * np.exp(-((x - cx) / (W * 0.18)) ** 2) + (60 if abs(x - cx) < 40 else 0) + 12 * np.sin(x / 31)) for x in np.linspace(-20, W + 20, 80)]
    L.poly(prof + [(W + 20, y1), (-20, y1)], '#5A4A44', grad=0.3, light=LT)
    cols = ['#C9302C', '#2E6AB0']
    for k in range(12):
        for sg in (-1, 1):
            xa = cx + sg * (30 + k * W * 0.04); xb = xa + sg * W * 0.04
            L.poly([(xa, fy + 160), (xb, fy + 160), (xb, y1), (xa, y1)], cols[k % 2], alpha=0.5, smooth=False)
    L.tag('mid-Atlantic ridge'); L.tag('rift valley'); L.tag('magnetic stripes, mirrored')
    L.stroke(prof, INK, 3, alpha=0.6)
    for _ in range(4): L.glow(cx + rng.uniform(-30, 30), fy + 140, 60, '#FF8A3A', 0.4)
    L.poly([(cx - 20, y1), (cx + 20, y1), (cx + 8, fy + 150), (cx - 8, fy + 150)], '#E86A2A', alpha=0.8, smooth=False); L.tag('magma rising')


def survey_ship(L, x, base, s, rng):
    """A 1960s oceanographic research ship: white hull, tall A-frame on the stern, radar mast."""
    L.poly([(x - s, base - s * 0.2), (x + s * 1.1, base - s * 0.25), (x + s * 0.9, base + s * 0.05), (x - s * 0.9, base + s * 0.05)], '#F4F0E8', grad=0.3, light=LT, smooth=False)
    L.rect(x - s, base - s * 0.05, x + s * 1.0, base + s * 0.05, '#2A3A5A', rough=0)
    L.rect(x - s * 0.1, base - s * 0.55, x + s * 0.5, base - s * 0.2, '#F4F0E8', grad=0.3, light=LT, rough=0)
    for k in range(5): L.rect(x - s * 0.05 + k * s * 0.1, base - s * 0.48, x + k * s * 0.1 + s * 0.02, base - s * 0.4, '#3A4A5A', rough=0)
    L.rect(x + s * 0.05, base - s * 0.72, x + s * 0.35, base - s * 0.55, '#F4F0E8', rough=0); L.stroke([(x + s * 0.2, base - s * 0.72), (x + s * 0.2, base - s * 1.1)], '#3A3A40', 4); L.stroke([(x + s * 0.1, base - s * 1.0), (x + s * 0.3, base - s * 1.0)], '#3A3A40', 4)
    L.rect(x + s * 0.12, base - s * 0.85, x + s * 0.28, base - s * 0.72, '#C9302C', rough=0)
    L.stroke([(x - s * 0.9, base - s * 0.2), (x - s * 0.8, base - s * 0.7), (x - s * 0.6, base - s * 0.2)], '#E8902A', 6, smooth=False); L.stroke([(x - s * 0.8, base - s * 0.7), (x - s * 0.8, base + s * 0.4)], '#2A2A2E', 2)
    L.tag('1960s research ship'); L.tag('stern A-frame'); L.tag('radar mast')
