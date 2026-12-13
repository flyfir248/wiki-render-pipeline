"""Victor Lustig (29 Dec) environment library, Level-2. Paris 1925 (Eiffel Tower, Haussmann streets, cafe, Hotel de Crillon
salon, Gare de l'Est platform), the scrap yard, and Alcatraz. Palette: pearl Paris sky, warm limestone, puddled-iron brown tower,
zinc-blue mansard roofs, gilt and crimson hotel interior, steel-blue bay for Alcatraz."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
IRON, IRON_S, IRON_H = '#7A5A44', '#4E3A2E', '#A88A6A'
STONE, STONE_S = '#E2D4B8', '#B8A888'
ZINC, ZINC_S = '#6E7E92', '#4A5668'
GILT, CRIMSON = '#D8B050', '#8A2430'


def sky(L, W, y1, rng, mode='day'):
    top, bot = {'day': ('#7AA4C8', '#EEE6DC'), 'gold': ('#6A7AA8', '#F4C890'), 'dusk': ('#2E3A6A', '#E8906A'), 'night': ('#141A34', '#3A4A72')}[mode]
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    if mode != 'night':
        for _ in range(5):
            cx, cy, w = rng.uniform(0, W), rng.uniform(100, y1 * 0.6), rng.uniform(200, 380)
            for j in range(6): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy - rng.uniform(0, w * 0.12), w * 0.24, w * 0.1, 0, 16, 0.15, rng), '#FFFFFF' if mode == 'day' else '#FFD8B8', grad=0.35, light=LT, alpha=0.85)
        L.tag('pearl Paris sky'); L.tag('soft clouds')
    else:
        for _ in range(80): L.ellipse(rng.uniform(0, W), rng.uniform(0, y1 * 0.8), 1.5, 1.5, '#FFFFFF', alpha=rng.uniform(0.3, 0.9))
        L.tag('night sky with stars')
    if mode in ('gold', 'dusk'): L.glow(W * 0.2, y1 * 0.9, 420, '#FFD090', 0.55); L.tag('low sun')


def eiffel(L, cx, base, h, rng, col=IRON, scaffold=False, notice=False):
    """Eiffel Tower: four splayed legs under the great arches, first platform, the tapering lattice shaft (with the slim
    gap between the leg pairs up to the second platform), third platform, campanile and antenna. Everything carries
    cross-braced lattice and rivet-line highlights."""
    P = lambda a, b: (cx + a * h, base - b * h)
    hw = lambda t: 0.2 * (1 - t) ** 2.3 + 0.012          # half-width profile, t = 0 base .. 1 top
    gap = lambda t: max(0.0, 0.13 * (1 - t / 0.2)) if t < 0.2 else max(0.0, 0.03 * (1 - (t - 0.2) / 0.2))
    T = np.linspace(0, 0.93, 40)
    for sgn in (-1, 1):
        outer = [P(sgn * hw(t), t) for t in T]; inner = [P(sgn * max(gap(t), 0.0005), t) for t in T]
        L.poly(outer + inner[::-1], col if sgn < 0 else shade(col, 0.12), grad=0.35, light=LT, smooth=False)
        for k in range(36):   # X lattice between the outer edge and the inner edge
            t0, t1 = T[k], T[min(39, k + 1)] + 0.012
            L.stroke([P(sgn * hw(t0), t0), P(sgn * max(gap(t1), 0.004), t1)], IRON_H, max(1, h * 0.0022), alpha=0.65, smooth=False)
            L.stroke([P(sgn * max(gap(t0), 0.004), t0), P(sgn * hw(t1), t1)], IRON_S, max(1, h * 0.0022), alpha=0.65, smooth=False)
        L.stroke([P(sgn * hw(t), t) for t in T], light(col, 0.25) if sgn > 0 else IRON_S, max(1, h * 0.003), alpha=0.8, smooth=False)   # rivet-line edge
    arch = [P(np.cos(a) * 0.13, 0.115 * np.sin(a) ** 0.7) for a in np.linspace(0.08, np.pi - 0.08, 24)]
    L.stroke(arch, shade(col, 0.1), max(2, h * 0.012)); L.stroke(arch, IRON_H, max(1, h * 0.003), alpha=0.7)   # the great arch
    for (t, th) in ((0.2, 0.03), (0.39, 0.02), (0.88, 0.013)):   # platforms with railings and pavilions
        ww = hw(t) + 0.02
        L.poly([P(-ww, t + th), P(ww, t + th), P(ww * 0.95, t), P(-ww * 0.95, t)], shade(col, 0.15), grad=0.3, light=LT, smooth=False)
        n = max(6, int(ww * 140))
        for k in range(n + 1): x0 = -ww + k * 2 * ww / n; L.stroke([P(x0, t + th), P(x0, t + th + 0.008)], IRON_H, 1, alpha=0.7, smooth=False)
        L.stroke([P(-ww, t + th + 0.008), P(ww, t + th + 0.008)], IRON_H, max(1, h * 0.002), smooth=False)
        if t < 0.3: [L.rect(*P(-ww * 0.8 + j * ww * 0.42, t + th + 0.022), *P(-ww * 0.8 + j * ww * 0.42 + ww * 0.2, t + th), '#E8DCC0', rough=0) for j in range(4)]   # pavilions
    L.poly([P(-0.016, 0.9), P(0.016, 0.9), P(0.01, 0.96), P(-0.01, 0.96)], col, smooth=False); L.ellipse(*P(0, 0.97), h * 0.007, h * 0.009, '#FFE6A0'); L.stroke([P(0, 0.975), P(0, 1.04)], IRON_S, max(1, h * 0.004), smooth=False)
    for sgn in (-1, 1): L.stroke([P(sgn * 0.17, 0.02), P(sgn * 0.05, 0.36)], '#3A3A40', max(1, h * 0.003), alpha=0.6, smooth=False)   # lift tracks
    L.poly(ell_pts(*P(0, -0.005), h * 0.26, h * 0.02, 0, 20), '#2A1E1A', alpha=0.2)
    L.tag('Eiffel Tower'); L.tag('puddled-iron lattice')
    if scaffold:
        for x in (-0.19, 0.19):
            L.stroke([P(x, 0), P(x * 0.55, 0.3)], '#C8A060', max(1, h * 0.004), smooth=False)
            for k in range(7): yy = k * 0.04; L.stroke([P(x - 0.03, yy), P(x * (1 - yy) + 0.03 * np.sign(-x), yy)], '#C8A060', 1.5, smooth=False)
        L.tag('repair scaffolding'); L.stroke([P(0.3, 0), P(0.3, 0.55)], '#E8B83A', max(2, h * 0.007), smooth=False); L.stroke([P(0.34, 0.55), P(-0.02, 0.53)], '#E8B83A', max(2, h * 0.005), smooth=False)
        for k in range(10): L.stroke([P(0.29, k * 0.055), P(0.31, k * 0.055 + 0.05)], '#E8B83A', 1.2, smooth=False)
        L.stroke([P(0.05, 0.535), P(0.05, 0.42)], '#3A3A40', 1.5); L.tag('crane')
    if notice:
        L.rect(*P(-0.11, 0.06), *P(0.11, 0.0), '#F2EEE4', rough=0); L.rect(*P(-0.1, 0.055), *P(0.1, 0.045), CRIMSON, rough=0)
        for k in range(3): L.rect(*P(-0.09, 0.035 - k * 0.01), *P(0.09 - k * 0.025, 0.031 - k * 0.01), '#3A3A40', rough=0)
        L.tag('demolition notice board')


def rooftops(L, x0, x1, base, h, rng, n=10, lit=False):
    """Haussmann skyline: limestone blocks with zinc mansards, dormers, chimney pots."""
    w = (x1 - x0) / n
    for k in range(n):
        x = x0 + k * w; hh = h * rng.uniform(0.8, 1.05); c = mix(STONE, '#9AA8C0', 0.35)
        L.rect(x, base - hh, x + w - 2, base, c, rough=0, grad=0.2, light=LT)
        L.poly([(x - 2, base - hh), (x + w * 0.1, base - hh - h * 0.22), (x + w * 0.9, base - hh - h * 0.22), (x + w, base - hh)], mix(ZINC, '#9AA8C0', 0.3), smooth=False)
        for j in range(2): L.rect(x + w * (0.25 + j * 0.35), base - hh - h * 0.17, x + w * (0.38 + j * 0.35), base - hh - h * 0.05, c, rough=0)
        for j in range(3): L.rect(x + w * (0.2 + j * 0.25), base - hh - h * 0.3, x + w * (0.24 + j * 0.25), base - hh - h * 0.2, '#B87A5A', rough=0)
        if lit: [L.rect(x + w * (0.15 + c_ * 0.25), base - hh * (0.8 - r * 0.25), x + w * (0.25 + c_ * 0.25), base - hh * (0.7 - r * 0.25), '#FFD890', rough=0) for r in range(3) for c_ in range(3) if rng.uniform() < 0.4]
    L.tag('Paris rooftops'); L.tag('chimney pots')


def facade(L, x, base, w, h, rng, shop=None, lit=False):
    """One Haussmann building close: rusticated ground floor, balconies with wrought-iron railings on floors 2 and 5,
    tall shuttered windows, cornice, zinc mansard with dormers."""
    L.rect(x, base - h, x + w, base, STONE, grad=0.3, light=LT, rough=0, mottle=0.08)
    for y in np.arange(base - h * 0.18, base, 14): L.stroke([(x, y), (x + w, y)], STONE_S, 1.2, alpha=0.5)   # rustication
    floors = 5; fh = h * 0.78 / floors; cols = max(2, int(w / 110)); cw = w / cols
    for f in range(floors):
        yb = base - h * 0.2 - f * fh
        for c in range(cols):
            wx = x + c * cw + cw * 0.26; ww = cw * 0.48
            L.rect(wx, yb - fh * 0.82, wx + ww, yb - fh * 0.12, '#FFD890' if lit and rng.uniform() < 0.35 else '#3A4658', rough=0)
            L.stroke([(wx + ww / 2, yb - fh * 0.82), (wx + ww / 2, yb - fh * 0.12)], '#E8E0D0', 2); L.stroke([(wx, yb - fh * 0.5), (wx + ww, yb - fh * 0.5)], '#E8E0D0', 2)
            for d in (-1, 1): L.rect(wx + (ww if d > 0 else -ww * 0.3), yb - fh * 0.82, wx + (ww * 1.3 if d > 0 else 0), yb - fh * 0.12, '#8AA0A0', rough=0, alpha=0.85)
            L.poly([(wx - 6, yb - fh * 0.86), (wx + ww + 6, yb - fh * 0.86), (wx + ww + 2, yb - fh * 0.92), (wx - 2, yb - fh * 0.92)], light(STONE, 0.1))   # pediment
        if f in (0, 3):
            L.rect(x, yb - fh * 0.14, x + w, yb - fh * 0.08, STONE_S, rough=0)
            for bx in np.arange(x + 4, x + w, 9): L.stroke([(bx, yb - fh * 0.14), (bx, yb - fh * 0.32)], '#2A2A2E', 1.5, alpha=0.9)
            L.stroke([(x, yb - fh * 0.32), (x + w, yb - fh * 0.32)], '#2A2A2E', 3)
    L.rect(x - 6, base - h - 10, x + w + 6, base - h + 4, light(STONE, 0.1), rough=0)
    L.poly([(x - 4, base - h - 10), (x + w * 0.06, base - h - 80), (x + w * 0.94, base - h - 80), (x + w + 4, base - h - 10)], ZINC, grad=0.3, light=LT, smooth=False)
    for c in range(cols): L.rect(x + c * cw + cw * 0.3, base - h - 70, x + c * cw + cw * 0.7, base - h - 20, STONE, rough=0); L.rect(x + c * cw + cw * 0.38, base - h - 62, x + c * cw + cw * 0.62, base - h - 26, '#3A4658', rough=0)
    if shop:
        name, col = shop
        L.rect(x + 6, base - h * 0.18, x + w - 6, base, col, grad=0.3, light=LT, rough=0)
        L.rect(x + 20, base - h * 0.14, x + w - 20, base - 10, '#FFE0A0' if lit else '#4A5A6A', rough=0)
        L.rect(x + 6, base - h * 0.2, x + w - 6, base - h * 0.16, '#1E1E22', rough=0)
        for k in range(6): L.rect(x + 20 + k * (w - 40) / 6, base - h * 0.195, x + 30 + k * (w - 40) / 6 + (w - 40) / 9, base - h * 0.17, GILT, rough=0)   # gilt lettering blocks
        L.tag(name)
    L.tag('Haussmann building'); L.tag('wrought-iron balconies')


def awning(L, x, y, w, rng, c1='#C9302C', c2='#F2EEE6'):
    n = max(4, int(w / 40))
    for k in range(n): L.poly([(x + k * w / n, y), (x + (k + 1) * w / n, y), (x + (k + 1) * w / n + 8, y + 70), (x + k * w / n + 8, y + 70)], c1 if k % 2 else c2, grad=0.3, light=LT, smooth=False)
    for k in range(n): L.poly([(x + k * w / n + 8, y + 70), (x + (k + 1) * w / n + 8, y + 70), (x + (k + 0.5) * w / n + 8, y + 86)], c1 if k % 2 else c2)
    L.tag('striped cafe awning')


def bistro_set(L, x, base, s, rng, glass=True):
    L.poly(ell_pts(x, base - s * 0.72, s * 0.32, s * 0.07, 0, 16), '#C8CCD0', grad=0.35, light=LT); L.stroke([(x, base - s * 0.72), (x, base)], '#2A2A2E', s * 0.03); L.stroke([(x - s * 0.15, base), (x + s * 0.15, base)], '#2A2A2E', s * 0.03)
    for d in (-1, 1):
        cx = x + d * s * 0.5; L.stroke([(cx, base), (cx, base - s * 0.45)], '#8A5A3A', s * 0.025); L.stroke([(cx + d * s * 0.12, base), (cx + d * s * 0.12, base - s * 0.9)], '#8A5A3A', s * 0.025)
        L.poly(ell_pts(cx + d * s * 0.04, base - s * 0.45, s * 0.14, s * 0.04, 0, 12), '#C8A070', grad=0.3, light=LT)
        for k in range(4): L.stroke([(cx + d * s * 0.12, base - s * (0.55 + k * 0.1)), (cx - d * s * 0.02, base - s * (0.55 + k * 0.1))], '#8A5A3A', s * 0.012)
    if glass: L.rect(x - s * 0.1, base - s * 0.86, x - s * 0.04, base - s * 0.74, '#E8C878', rough=0); L.ellipse(x + s * 0.08, base - s * 0.76, s * 0.06, s * 0.015, '#F4F0E8')
    L.tag('bistro table and chairs')


def lamp_post(L, x, base, h, lit=False):
    L.stroke([(x, base), (x, base - h)], '#2A3A34', max(3, h * 0.025)); L.poly([(x - h * 0.04, base), (x + h * 0.04, base), (x + h * 0.025, base - h * 0.1), (x - h * 0.025, base - h * 0.1)], '#2A3A34', smooth=False)
    L.stroke([(x, base - h), (x + h * 0.08, base - h * 1.04)], '#2A3A34', max(2, h * 0.012))
    L.poly([(x - h * 0.05, base - h * 1.0), (x + h * 0.05, base - h * 1.0), (x + h * 0.035, base - h * 1.12), (x - h * 0.035, base - h * 1.12)], '#FFE6A0' if lit else '#D8D8C8', smooth=False)
    if lit: L.glow(x, base - h * 1.06, h * 0.3, '#FFD890', 0.6)
    L.tag('Paris street lamp')


def kiosk(L, x, base, s, rng):
    """Morris column with posters."""
    L.rect(x - s * 0.18, base - s, x + s * 0.18, base, '#3A5A4A', grad=0.4, light=LT, rough=0)
    for k in range(4): L.rect(x - s * 0.16 + (k % 2) * s * 0.17, base - s * (0.9 - (k // 2) * 0.38), x - s * 0.01 + (k % 2) * s * 0.17, base - s * (0.55 - (k // 2) * 0.38), rng.choice(['#E8C04A', '#C9302C', '#F2EEE4', '#2E6AC8']), rough=0)
    for k in range(12): yy = base - s * (0.88 - k * 0.06); L.stroke([(x - s * 0.13, yy), (x + s * 0.1 - (k % 3) * s * 0.04, yy)], '#2A2A2E', max(1, s * 0.012), alpha=0.6)   # poster lettering
    L.poly([(x - s * 0.22, base - s), (x, base - s * 1.2), (x + s * 0.22, base - s)], '#3A5A4A', grad=0.3, light=LT, smooth=False); L.tag('Morris column with posters')


def car1925(L, x, base, s, rng, col='#1E1E22', facing=1):
    f = facing; k = s / 100; X = lambda a: x + a * k * f
    L.poly([(X(-110), base - 30 * k), (X(-110), base - 58 * k), (X(-60), base - 62 * k), (X(-50), base - 105 * k), (X(30), base - 105 * k), (X(40), base - 62 * k), (X(110), base - 55 * k), (X(115), base - 30 * k)], col, grad=0.35, light=LT, smooth=False)
    L.rect(min(X(-45), X(25)), base - 98 * k, max(X(-45), X(25)), base - 68 * k, '#5A6A7A', rough=0); L.stroke([(X(-10), base - 98 * k), (X(-10), base - 68 * k)], col, 3)
    L.rect(min(X(104), X(114)), base - 60 * k, max(X(104), X(114)), base - 32 * k, '#C8C8C0', rough=0); [L.stroke([(X(104), base - (56 - j * 5) * k), (X(114), base - (56 - j * 5) * k)], '#6A6A66', 1) for j in range(6)]   # radiator grille
    for wx in (-75, 75): L.ellipse(X(wx), base - 18 * k, 20 * k, 20 * k, '#1A1A1A'); L.ellipse(X(wx), base - 18 * k, 10 * k, 10 * k, '#C8B890'); [L.stroke([(X(wx), base - 18 * k), (X(wx) + np.cos(a) * 9 * k, base - 18 * k + np.sin(a) * 9 * k)], '#8A7A5A', 1.5) for a in np.linspace(0, 6.28, 10)]
    L.stroke([(X(-100), base - 30 * k), (X(-45), base - 10 * k), (X(45), base - 10 * k), (X(105), base - 30 * k)], shade(col, 0.2), 4 * k)   # running board and wings
    L.ellipse(X(112), base - 52 * k, 7 * k, 7 * k, '#F4F0C8'); L.tag('1920s motor car')


def obelisk(L, x, base, h):
    L.poly([(x - h * 0.05, base), (x + h * 0.05, base), (x + h * 0.03, base - h * 0.92), (x, base - h), (x - h * 0.03, base - h * 0.92)], '#D8B890', grad=0.35, light=LT, smooth=False)
    for k in range(8): L.stroke([(x - h * 0.01, base - h * (0.1 + k * 0.1)), (x + h * 0.01, base - h * (0.1 + k * 0.1))], '#A8885A', 1.5, alpha=0.7)
    L.rect(x - h * 0.08, base - h * 0.04, x + h * 0.08, base + h * 0.02, '#B8B0A0', rough=0); L.tag('Luxor obelisk, Place de la Concorde')


def fountain(L, x, base, s):
    L.poly(ell_pts(x, base, s * 0.6, s * 0.12, 0, 20), '#B8B0A0', grad=0.3, light=LT); L.poly(ell_pts(x, base - s * 0.02, s * 0.52, s * 0.09, 0, 20), '#7A9AB0')
    L.stroke([(x, base), (x, base - s * 0.5)], '#B8B0A0', s * 0.06); L.poly(ell_pts(x, base - s * 0.5, s * 0.22, s * 0.05, 0, 16), '#B8B0A0', grad=0.3, light=LT)
    for a in np.linspace(-1, 1, 7): L.stroke([(x, base - s * 0.55), (x + a * s * 0.18, base - s * 0.7), (x + a * s * 0.3, base - s * 0.5)], '#E8F4FF', s * 0.012, alpha=0.7)
    L.tag('Concorde fountain')


def salon(L, W, H, rng, lit=True):
    """Hotel de Crillon salon: boiserie panels, gilt mouldings, tall mirror, marble fireplace, crystal chandelier, parquet."""
    L.rect(0, 0, W, H * 0.68, '#E8DCC4', grad=0.3, light=LT, rough=0)
    for k in range(6):
        x = 40 + k * (W - 80) / 6; pw = (W - 80) / 6 - 30
        L.rect(x, 200, x + pw, H * 0.6, '#EFE6D2', grad=0.3, light=LT, rough=0); L.stroke([(x, 200), (x + pw, 200), (x + pw, H * 0.6), (x, H * 0.6), (x, 200)], GILT, 4, smooth=False)
        L.stroke([(x + 16, 220), (x + pw - 16, 220), (x + pw - 16, H * 0.58), (x + 16, H * 0.58), (x + 16, 220)], GILT, 2, alpha=0.7, smooth=False)
        L.poly(ell_pts(x + pw / 2, 240, 20, 10, 0, 10), GILT, grad=0.4, light=LT)
    L.tag('boiserie panels with gilt mouldings')
    L.rect(0, 0, W, 90, '#F4ECDA', rough=0); [L.stroke([(0, y), (W, y)], GILT, 3) for y in (90, 110)]; [L.poly(ell_pts(x, 100, 12, 8, 0, 8), GILT) for x in range(20, W, 50)]; L.tag('ornate cornice')
    mx = W * 0.5; L.rect(mx - 170, 160, mx + 170, H * 0.4, '#B8C8D0', grad=0.4, light=LT, rough=0); L.stroke([(mx - 170, 160), (mx + 170, 160), (mx + 170, H * 0.4), (mx - 170, H * 0.4), (mx - 170, 160)], GILT, 12, smooth=False)
    L.stroke([(mx - 120, 200), (mx - 40, 420)], '#FFFFFF', 10, alpha=0.3); L.poly([(mx - 80, 160), (mx, 110), (mx + 80, 160)], GILT, grad=0.3, light=LT); L.tag('gilt mirror')
    L.rect(mx - 220, H * 0.4, mx + 220, H * 0.43, '#F0EAE4', grad=0.3, light=LT, rough=0); L.rect(mx - 200, H * 0.43, mx + 200, H * 0.62, '#E8E0DA', grad=0.3, light=LT, rough=0); L.rect(mx - 120, H * 0.48, mx + 120, H * 0.62, '#2A1E1A', rough=0)
    for k in range(5): L.poly(ell_pts(mx - 90 + k * 45, H * 0.615, 40, 9, 0.1 * k, 10), '#5A3A24', grad=0.3, light=LT)   # logs
    for k in range(9): fx = mx - 90 + k * 22; fh = rng.uniform(40, 80); L.poly([(fx - 14, H * 0.61), (fx - 4, H * 0.61 - fh * 0.6), (fx + 2, H * 0.61 - fh), (fx + 8, H * 0.61 - fh * 0.5), (fx + 14, H * 0.61)], rng.choice(['#FF9030', '#FFB040', '#FF7020']), alpha=0.9)
    for k in range(7): fx = mx - 70 + k * 22; L.poly([(fx - 7, H * 0.61), (fx, H * 0.61 - 34), (fx + 7, H * 0.61)], '#FFE6A0', alpha=0.9)
    L.glow(mx, H * 0.58, 160, '#FF9A40', 0.5); L.tag('marble fireplace with a fire')
    for d in (-1, 1): L.rect(mx + d * 150 - 12, H * 0.36, mx + d * 150 + 12, H * 0.4, GILT, rough=0); L.ellipse(mx + d * 150, H * 0.35, 6, 12, '#FFE6A0'); L.tag('candlesticks')
    for x in (160, W - 160):   # tall windows with crimson drapes
        L.rect(x - 90, 160, x + 90, H * 0.66, '#9AB0C8', grad=0.3, light=LT, rough=0); [L.stroke([(x + d * 45, 160), (x + d * 45, H * 0.66)], '#F2EEE6', 4) for d in (-1, 0, 1)]
        for d in (-1, 1): L.poly([(x + d * 90, 140), (x + d * 130, 140), (x + d * 140, H * 0.68), (x + d * 70, H * 0.68), (x + d * 100, H * 0.4)], CRIMSON, grad=0.35, light=LT); L.stroke([(x + d * 100, H * 0.4), (x + d * 125, H * 0.42)], GILT, 6)
    L.tag('tall windows with crimson drapes')
    L.rect(0, H * 0.68, W, H, '#8A5A34', rough=0)
    for r in range(24):
        y = H * 0.68 + r * (H * 0.32) / 24
        for c in range(16): x = c * W / 16 + (r % 2) * W / 32; L.poly([(x, y), (x + W / 32, y + (H * 0.32) / 48), (x, y + (H * 0.32) / 24), (x - W / 32, y + (H * 0.32) / 48)], '#9A6A40' if (r + c) % 2 else '#7A4E2C', smooth=False)
    L.tag('herringbone parquet')
    L.rect(W * 0.08, H * 0.76, W * 0.92, H * 0.98, CRIMSON, rough=0, alpha=0.85); L.poly([(W * 0.06, H * 0.98), (W * 0.18, H * 0.74), (W * 0.82, H * 0.74), (W * 0.94, H * 0.98)], '#7A2A30', grad=0.3, light=LT, mottle=0.1)
    L.stroke([(W * 0.06, H * 0.98), (W * 0.18, H * 0.74), (W * 0.82, H * 0.74), (W * 0.94, H * 0.98)], GILT, 6); L.tag('Savonnerie carpet')


def chandelier(L, x, y, s, rng):
    L.stroke([(x, 0), (x, y - s * 0.3)], GILT, s * 0.02)
    for r, ny in ((0.5, 0.0), (0.35, -0.18), (0.2, -0.32)):
        L.stroke([(x + np.cos(a) * s * r, y + ny * s + np.sin(a) * s * r * 0.2) for a in np.linspace(0, 2 * np.pi, 30)], GILT, s * 0.02)
        for a in np.linspace(0, 2 * np.pi, int(r * 30), endpoint=False):
            px, py = x + np.cos(a) * s * r, y + ny * s + np.sin(a) * s * r * 0.2
            L.stroke([(px, py), (px, py + s * 0.12)], '#E8F0F8', s * 0.012, alpha=0.8); L.poly(ell_pts(px, py + s * 0.14, s * 0.02, s * 0.03, 0, 8), '#F4FAFF', alpha=0.9)
            L.ellipse(px, py - s * 0.03, s * 0.012, s * 0.025, '#FFE6A0')
    L.glow(x, y, s * 0.8, '#FFE6B0', 0.45); L.tag('crystal chandelier')


def meeting_table(L, x, base, w, rng):
    L.poly([(x, base - 60), (x + w, base - 60), (x + w + 40, base), (x - 40, base)], '#5A3424', grad=0.3, light=LT, smooth=False)
    L.poly([(x + 20, base - 70), (x + w - 20, base - 70), (x + w, base - 60), (x, base - 60)], '#F2EEE4', grad=0.2, light=LT, smooth=False)   # green baize / cloth edge
    L.rect(x - 40, base, x + w + 40, base + 20, '#3A2418', rough=0)
    for k in range(5): L.rect(x + 60 + k * (w - 120) / 5, base - 50, x + 120 + k * (w - 120) / 5, base - 30, '#F4F0E4', rough=0); L.stroke([(x + 70 + k * (w - 120) / 5, base - 44), (x + 110 + k * (w - 120) / 5, base - 44)], '#5A5A6A', 1.5)
    L.tag('papers on the table'); L.rect(x + w * 0.45, base - 54, x + w * 0.55, base - 36, '#F2EEE4', rough=0); L.rect(x + w * 0.47, base - 52, x + w * 0.53, base - 46, CRIMSON, rough=0); L.tag('official letterhead with seal')
    L.poly(ell_pts(x + w * 0.2, base - 50, 16, 5, 0, 10), '#E8E8F0'); L.rect(x + w * 0.2 - 4, base - 70, x + w * 0.2 + 4, base - 50, '#C8E0F0', rough=0, alpha=0.85); L.tag('cognac glasses')
    L.poly(ell_pts(x + w * 0.8, base - 50, 26, 8, 0, 12), '#C8C0B0', grad=0.3, light=LT); L.stroke([(x + w * 0.8, base - 52), (x + w * 0.8 + 30, base - 90)], '#E8E8E8', 3, alpha=0.4); L.tag('ashtray with a cigar')
    L.tag('meeting table')


def scrap_yard(L, x0, x1, base, rng):
    for k in range(8):
        x = rng.uniform(x0, x1); s = rng.uniform(80, 180)
        L.poly([(x - s, base), (x - s * 0.5, base - s * 0.6), (x + s * 0.2, base - s * 0.7), (x + s, base)], rng.choice(['#6A5A50', '#7A6050', '#5A5A5A']), grad=0.35, light=LT, mottle=0.2)
        for j in range(10): a = rng.uniform(3.4, 6.0); L.stroke([(x + rng.uniform(-s, s) * 0.6, base - rng.uniform(0, s * 0.5)), (x + np.cos(a) * s * 0.4, base + np.sin(a) * s * 0.4)], rng.choice(['#8A6A50', '#B87A4A', '#4A4A4A']), rng.uniform(3, 8))
    L.tag('scrap metal piles'); L.tag('rusted girders')


def train(L, x, base, s, rng, facing=1, steam=True):
    """1920s steam locomotive and a carriage at the platform."""
    f = facing; k = s / 100; X = lambda a: x + a * k * f
    L.poly([(X(-160), base - 30 * k), (X(-160), base - 120 * k), (X(-90), base - 120 * k), (X(-90), base - 150 * k), (X(-40), base - 150 * k), (X(-40), base - 100 * k), (X(120), base - 100 * k), (X(140), base - 30 * k)], '#1E2A24', grad=0.35, light=LT, smooth=False)
    L.poly([(X(-40), base - 100 * k), (X(120), base - 100 * k), (X(120), base - 60 * k), (X(-40), base - 60 * k)], '#2A3A30', grad=0.4, light=LT, smooth=False)
    L.rect(min(X(70), X(90)), base - 140 * k, max(X(70), X(90)), base - 100 * k, '#1A1A1A', rough=0); L.rect(min(X(20), X(40)), base - 120 * k, max(X(20), X(40)), base - 100 * k, GILT, rough=0)
    for wx in (-120, -60, 0, 60): L.ellipse(X(wx), base - 22 * k, 24 * k, 24 * k, '#2A1A14'); L.ellipse(X(wx), base - 22 * k, 16 * k, 16 * k, '#8A2A20'); L.stroke([(X(-120), base - 22 * k), (X(60), base - 22 * k)], '#B8B8B0', 4 * k)
    for bx in (-20, 20, 60, 100): L.stroke([(X(bx), base - 100 * k), (X(bx), base - 60 * k)], '#1A221E', 3 * k, alpha=0.8)   # boiler bands
    L.poly(ell_pts(X(122), base - 80 * k, 8 * k, 22 * k, 0, 14), '#141A16', grad=0.3, light=LT)   # smokebox door
    L.poly(ell_pts(X(20), base - 106 * k, 14 * k, 10 * k, 0, 12), GILT, grad=0.4, light=LT); L.tag('brass steam dome')
    L.rect(min(X(-80), X(-50)), base - 140 * k, max(X(-80), X(-50)), base - 118 * k, '#FFE6A0', rough=0); L.tag('cab window')
    L.poly([(X(140), base - 30 * k), (X(165), base - 6 * k), (X(130), base - 6 * k)], '#8A2A20', smooth=False); L.rect(min(X(130), X(150)), base - 40 * k, max(X(130), X(150)), base - 30 * k, '#C9302C', rough=0); L.tag('buffer beam')
    L.stroke([(X(-130), base - 40 * k), (X(140), base - 40 * k)], '#C8C0A8', 2 * k, alpha=0.8)
    L.ellipse(X(130), base - 80 * k, 10 * k, 10 * k, '#FFE6A0')
    if steam:
        for j in range(8): L.poly(ell_pts(X(80) - j * 40 * k * f, base - 160 * k - j * 25 * k, (30 + j * 10) * k, (20 + j * 6) * k, 0, 14, 0.2, rng), '#F4F2EE', grad=0.3, light=LT, alpha=0.85)
        L.tag('steam')
    L.rect(min(X(-180), X(-480)), base - 130 * k, max(X(-180), X(-480)), base - 30 * k, '#4A2A2A', grad=0.3, light=LT, rough=0)
    for j in range(5): L.rect(min(X(-200 - j * 56), X(-240 - j * 56)), base - 115 * k, max(X(-200 - j * 56), X(-240 - j * 56)), base - 75 * k, '#FFE6A0', rough=0)
    L.stroke([(X(-480), base - 125 * k), (X(-180), base - 125 * k)], GILT, 2); L.tag('steam locomotive'); L.tag('wagon-lits carriage')


def station(L, W, H, y, rng):
    """Gare de l'Est train shed: iron arch roof with glazing, clock, lamps, platform edge."""
    L.rect(0, 0, W, y, '#D8D4C8', grad=0.3, light=LT, rough=0)
    for k in range(9): a = k / 8; L.stroke([(W * a, y * 0.1), (W * a, y)], '#5A5A60', 6)
    for r in range(6): L.stroke([(0, y * (0.15 + r * 0.14)), (W / 2, y * (0.05 + r * 0.14)), (W, y * (0.15 + r * 0.14))], '#5A5A60', 3)
    for r in range(5):
        for c in range(16): gx = c * W / 16 + 6; gy = y * (0.08 + r * 0.14) + 6; L.rect(gx, gy, gx + W / 16 - 12, gy + y * 0.14 - 14, '#F4F8FA' if (r + c) % 3 else '#DCE6EC', rough=0, alpha=0.6)   # glazing panes
    for _ in range(4): sx = rng.uniform(0, W); L.poly([(sx, 0), (sx + 80, 0), (sx + 260, y), (sx + 120, y)], '#FFFFFF', alpha=0.12)   # light through the glass
    for k in range(5): lx = W * (0.1 + k * 0.2); L.stroke([(lx, y * 0.4), (lx, y * 0.55)], '#2A2A2E', 3); L.poly(ell_pts(lx, y * 0.57, 16, 20, 0, 10), '#FFE6A0'); L.glow(lx, y * 0.57, 60, '#FFE6A0', 0.4)
    L.tag('hanging station lamps')
    L.tag('iron and glass train shed')
    L.ellipse(W * 0.5, y * 0.3, 60, 60, '#F4F0E4'); L.stroke([(W * 0.5, y * 0.3), (W * 0.5, y * 0.3 - 40)], '#1A1A1A', 4); L.stroke([(W * 0.5, y * 0.3), (W * 0.5 + 30, y * 0.3)], '#1A1A1A', 4); L.stroke([(W * 0.5 + np.cos(a) * 60, y * 0.3 + np.sin(a) * 60) for a in np.linspace(0, 6.3, 30)], GILT, 6); L.tag('station clock')
    L.rect(0, y, W, H, '#A8A090', grad=0.3, light=LT, rough=0); L.rect(0, y, W, y + 14, '#E8E0C8', rough=0); L.tag('platform')


def alcatraz(L, W, y, rng, mode='dusk'):
    """Alcatraz island in the bay: rock, cellhouse block, water tower, lighthouse, the Golden Gate in the haze."""
    sea = '#3A5A7A' if mode == 'dusk' else '#4A7A9A'
    L.rect(0, y, W, y + 900, sea, grad=0.3, light=LT, rough=0)
    for _ in range(60): x, yy = rng.uniform(0, W), rng.uniform(y, y + 900); L.stroke([(x, yy), (x + rng.uniform(20, 60), yy)], light(sea, 0.3), 2, alpha=0.5)
    L.tag('San Francisco Bay')
    L.stroke([(W * 0.75, y - 20), (W * 1.1, y - 60)], '#B85A3A', 4, alpha=0.5); [L.stroke([(W * x, y), (W * x, y - 140)], '#B85A3A', 6, alpha=0.5) for x in (0.8, 0.98)]; L.tag('Golden Gate in the haze')
    cx = W * 0.45
    L.poly([(cx - 420, y + 30), (cx - 360, y - 60), (cx - 200, y - 120), (cx + 200, y - 130), (cx + 360, y - 70), (cx + 440, y + 30)], '#5A5048', grad=0.4, light=LT, mottle=0.15)
    for _ in range(20): L.poly(ell_pts(cx + rng.uniform(-380, 380), y + rng.uniform(-80, 20), rng.uniform(20, 50), rng.uniform(10, 20), 0, 10, 0.3, rng), '#4A6A3A', alpha=0.85)
    L.rect(cx - 220, y - 230, cx + 180, y - 120, '#D8D0C0', grad=0.35, light=LT, rough=0); [L.rect(cx - 200 + j * 26, y - 210, cx - 190 + j * 26, y - 140, '#3A4048', rough=0) for j in range(15)]; L.tag('cellhouse')
    L.stroke([(cx + 260, y - 120), (cx + 260, y - 290)], '#8A8A86', 8); L.poly(ell_pts(cx + 260, y - 300, 40, 26, 0, 14), '#C8C0B0', grad=0.3, light=LT); L.tag('water tower')
    L.rect(cx - 300, y - 240, cx - 280, y - 120, '#E8E4DA', rough=0); L.ellipse(cx - 290, y - 248, 14, 14, '#FFE6A0'); L.glow(cx - 290, y - 248, 70, '#FFE6A0', 0.6); L.tag('lighthouse')
    L.tag('Alcatraz island')
