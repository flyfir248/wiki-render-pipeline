"""Samoa (30 Dec) environment library, Level-2. Apia and an Upolu village in 2011, the Pacific with the date line,
Apia port, and Apia harbour in 1892. Palette: deep lagoon turquoise, reef white, emerald ridges, coral-orange
sunsets, painted Samoan buses, sennit-brown fale thatch."""
import numpy as np
from illus import *
from env_tilly import tropic_sky, palm

LT = (0.6, -0.8)
LAGOON, LAGOON_D, REEF = '#3AB8C0', '#1E6A8A', '#E8F4F0'
RIDGE, RIDGE_D = '#3A8A4A', '#1E5A3A'
THATCH, THATCH_S = '#B8945A', '#7A5A34'


def sky(L, W, y1, rng, mode='day'):
    if mode == 'day': tropic_sky(L, W, y1, rng); L.tag('tropical sky'); return
    top, bot = {'dawn': ('#5A6AA8', '#FFC890'), 'sunset': ('#4A3A7A', '#FF9A5A'), 'night': ('#0E1430', '#2A3A6A')}[mode]
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    if mode == 'night':
        for _ in range(140): L.ellipse(rng.uniform(0, W), rng.uniform(0, y1 * 0.85), rng.uniform(0.8, 2.0), rng.uniform(0.8, 2.0), '#FFFFFF', alpha=rng.uniform(0.3, 1.0))
        L.poly(ell_pts(W * 0.78, y1 * 0.18, 40, 40, 0, 20), '#F4F0DC', grad=0.3, light=LT); L.glow(W * 0.78, y1 * 0.18, 160, '#C8D8FF', 0.35)
        L.tag('stars'); L.tag('moon'); return
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(80, y1 * 0.55), rng.uniform(220, 400)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy + rng.uniform(-10, 10), w * 0.26, w * 0.06, 0, 16, 0.15, rng), '#FFB890' if mode == 'sunset' else '#FFD8C0', grad=0.35, light=LT, alpha=0.85)
    L.poly(ell_pts(W * 0.3, y1 - 20, 90, 90, 0, 24), '#FFE6A0'); L.glow(W * 0.3, y1 - 20, 420, '#FFB060', 0.6); L.tag('tropical sun on the horizon'); L.tag('streaked clouds')


def ridge(L, W, y, rng, mode='day'):
    """Upolu's volcanic spine: layered green ridges with rainforest texture, a waterfall thread."""
    for k, (h, c) in enumerate(((260, mix(RIDGE, '#8AA8C8', 0.5)), (190, mix(RIDGE, '#6A98A8', 0.25)), (120, RIDGE))):
        pts = [(x, y - h * (0.55 + 0.45 * np.sin(x / (180 + k * 60) + k * 1.3) ** 2) + rng.uniform(-6, 6)) for x in np.linspace(-20, W + 20, 40)]
        if mode == 'night': c = mix(c, '#0E1A30', 0.7)
        elif mode in ('sunset', 'dawn'): c = mix(c, '#6A4A6A', 0.35)
        L.poly(pts + [(W + 20, y), (-20, y)], c, grad=0.3, light=LT, mottle=0.15)
        for _ in range(int(W / 25)): x = rng.uniform(0, W); yy = y - rng.uniform(0, h * 0.5); L.poly(ell_pts(x, yy, rng.uniform(14, 30), rng.uniform(10, 18), 0, 10, 0.25, rng), shade(c, 0.12) if rng.uniform() < 0.5 else light(c, 0.08), alpha=0.7)
    if mode == 'day': L.stroke([(W * 0.62, y - 150), (W * 0.62 + 6, y - 60)], '#F4FAFF', 4, 8, alpha=0.8); L.tag('waterfall')
    L.tag('volcanic ridges'); L.tag('rainforest')


def lagoon(L, W, y0, y1, rng, mode='day', reef_y=None):
    c0, c1 = (LAGOON_D, LAGOON) if mode == 'day' else ((mix(LAGOON_D, '#4A3A6A', 0.4), mix(LAGOON, '#FF9A6A', 0.3)) if mode in ('sunset', 'dawn') else ('#0E1A3A', '#1E3A5A'))
    n = 24
    for k in range(n): L.rect(0, y0 + (y1 - y0) * k / n, W, y0 + (y1 - y0) * (k + 1) / n + 2, mix(c0, c1, k / n), rough=0, grad=0.0, mottle=0.04)
    reef_y = reef_y or y0 + (y1 - y0) * 0.22
    L.stroke([(x, reef_y + 6 * np.sin(x / 50)) for x in np.linspace(-20, W + 20, 40)], REEF, 6, 3, alpha=0.8); L.tag('reef surf line')
    for _ in range(80): x, y = rng.uniform(0, W), rng.uniform(y0, y1); L.stroke([(x, y), (x + rng.uniform(20, 70), y)], light(c1, 0.4) if mode != 'night' else '#8AA8D8', 2, alpha=0.5)
    for _ in range(14): x, y = rng.uniform(0, W), rng.uniform(reef_y + 30, y1); L.poly(ell_pts(x, y, rng.uniform(30, 80), rng.uniform(8, 16), 0, 12, 0.3, rng), shade(c1, 0.2), alpha=0.35)
    if mode in ('sunset', 'dawn'): L.poly([(W * 0.3 - 30, y0), (W * 0.3 + 30, y0), (W * 0.3 + 140, y1), (W * 0.3 - 140, y1)], '#FFD090', alpha=0.25); L.tag('sun glitter path')
    L.tag('lagoon'); L.tag('coral heads')


def sand(L, W, y0, y1, rng):
    L.rect(0, y0, W, y1, '#EEDCB0', grad=0.3, light=LT, rough=0, mottle=0.12)
    L.stroke([(x, y0 + 4 * np.sin(x / 40)) for x in np.linspace(-20, W + 20, 40)], '#FFFFFF', 4, alpha=0.7)
    for _ in range(40): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y0, y1), rng.uniform(3, 8), rng.uniform(2, 4), 0, 8), rng.choice(['#F4E8D8', '#E8C8B0', '#D8D0C8']), alpha=0.85)
    L.tag('white sand'); L.tag('shells')


def fale(L, x, base, w, h, rng, lit=False, mode='day'):
    """Samoan fale: oval domed thatch roof on a ring of carved posts over a raised stone platform, open sides,
    woven blinds (pola) half rolled, mats on the floor."""
    pl = [(x - w * 0.55, base), (x - w * 0.5, base - h * 0.12), (x + w * 0.5, base - h * 0.12), (x + w * 0.55, base)]
    L.poly(pl, '#8A8478', grad=0.35, light=LT, smooth=False, mottle=0.2); [L.poly(ell_pts(x + rng.uniform(-w * 0.5, w * 0.5), base - rng.uniform(0, h * 0.1), 10, 6, 0, 8), '#6A645A', alpha=0.6) for _ in range(14)]
    L.rect(x - w * 0.48, base - h * 0.14, x + w * 0.48, base - h * 0.12, '#C8A870', rough=0)
    if lit: L.rect(x - w * 0.46, base - h * 0.5, x + w * 0.46, base - h * 0.14, '#FFD890', rough=0, alpha=0.6); L.glow(x, base - h * 0.32, w * 0.45, '#FFC870', 0.55)
    else: L.rect(x - w * 0.46, base - h * 0.5, x + w * 0.46, base - h * 0.14, '#3A2E24', rough=0, alpha=0.55)
    L.poly([(x - w * 0.3, base - h * 0.14), (x + w * 0.3, base - h * 0.14), (x + w * 0.26, base - h * 0.17), (x - w * 0.26, base - h * 0.17)], '#E8D0A0', smooth=False); L.tag('fine mats')
    for k in range(7): px = x - w * 0.45 + k * w * 0.15; L.rect(px - w * 0.015, base - h * 0.52, px + w * 0.015, base - h * 0.13, '#6A4A2E', grad=0.3, light=LT, rough=0)
    L.tag('carved fale posts')
    roof = [(x - w * 0.58, base - h * 0.5)] + [(x + np.cos(a) * w * 0.58, base - h * 0.5 - np.sin(a) * h * 0.5) for a in np.linspace(np.pi, 0, 24)] + [(x + w * 0.58, base - h * 0.5)]
    c = THATCH if mode == 'day' else (mix(THATCH, '#3A3A6A', 0.5) if mode == 'night' else mix(THATCH, '#C86A4A', 0.2))
    L.poly(roof, c, grad=0.4, light=LT, mottle=0.18)
    for k in range(int(w / 9)): a = np.pi - k * np.pi / int(w / 9); L.stroke([(x + np.cos(a) * w * 0.12, base - h * 0.95), (x + np.cos(a) * w * 0.58, base - h * 0.5)], THATCH_S, 1.4, alpha=0.5)
    for k in range(int(w / 7)): ex = x - w * 0.58 + k * 7; L.stroke([(ex, base - h * 0.5), (ex + rng.uniform(-2, 2), base - h * 0.47)], THATCH_S, 2, alpha=0.8)   # ragged thatch eave
    for d in (-1, 1): L.poly([(x + d * w * 0.5, base - h * 0.5), (x + d * w * 0.38, base - h * 0.5), (x + d * w * 0.38, base - h * 0.38), (x + d * w * 0.5, base - h * 0.4)], '#C8A870', grad=0.3, light=LT); L.stroke([(x + d * w * 0.5, base - h * 0.4), (x + d * w * 0.38, base - h * 0.38)], '#8A6A40', 4)
    L.tag('Samoan fale'); L.tag('rolled woven blinds')


def breadfruit(L, x, base, h, rng):
    L.stroke([(x, base), (x - 6, base - h * 0.5), (x + 4, base - h * 0.7)], '#6A5A48', h * 0.06, h * 0.035)
    for _ in range(22):
        cx, cy = x + rng.uniform(-h * 0.4, h * 0.4), base - h * rng.uniform(0.55, 1.0); a = rng.uniform(0, 6.28)
        pts = [(cx + np.cos(t + a) * h * 0.2 * (0.6 + 0.4 * np.cos(5 * t)), cy + np.sin(t + a) * h * 0.13 * (0.6 + 0.4 * np.cos(5 * t))) for t in np.linspace(0, 6.28, 30)]
        L.poly(pts, rng.choice(['#2E6A2E', '#3A8A3A', '#4A9A3A']), grad=0.35, light=LT)   # deeply lobed leaves
    for _ in range(4): L.poly(ell_pts(x + rng.uniform(-h * 0.2, h * 0.2), base - h * rng.uniform(0.55, 0.8), h * 0.045, h * 0.05, 0, 12), '#9AC84A', grad=0.4, light=LT)
    L.tag('breadfruit tree')


def banana(L, x, base, h, rng):
    L.stroke([(x, base), (x + 4, base - h * 0.55)], '#8AA85A', h * 0.07, h * 0.05)
    for k in range(7):
        a = -np.pi / 2 + (k - 3) * 0.45 + rng.uniform(-0.1, 0.1); tip = (x + np.cos(a) * h * 0.55, base - h * 0.55 + np.sin(a) * h * 0.4 + h * 0.15 * abs(np.cos(a)))
        L.stroke([(x + 4, base - h * 0.55), ((x + tip[0]) / 2, (base - h * 0.55 + tip[1]) / 2 - h * 0.08), tip], '#5AA83A' if k % 2 else '#4A8A2E', h * 0.09, h * 0.02)
        L.stroke([(x + 4, base - h * 0.55), tip], '#B8D88A', 1.5, alpha=0.6)
        if k in (1, 5): L.stroke([(tip[0] - 6, tip[1]), (tip[0] + 6, tip[1] + 14)], '#C8B06A', 3)   # torn leaf edge
    L.tag('banana plants')


def hibiscus_bush(L, x, base, s, rng, col='#E83A4A'):
    for _ in range(16): L.poly(ell_pts(x + rng.uniform(-s * 0.5, s * 0.5), base - rng.uniform(0, s * 0.7), s * 0.14, s * 0.1, rng.uniform(0, 3), 10), rng.choice(['#2E6A2E', '#3A7A3A']), grad=0.35, light=LT)
    for _ in range(7):
        fx, fy = x + rng.uniform(-s * 0.45, s * 0.45), base - rng.uniform(s * 0.1, s * 0.65)
        for j in range(5): a = j * 1.2566; L.poly(ell_pts(fx + np.cos(a) * s * 0.04, fy + np.sin(a) * s * 0.04, s * 0.05, s * 0.035, a, 8), col, grad=0.3, light=LT)
        L.ellipse(fx, fy, s * 0.015, s * 0.015, '#F2D060')
    L.tag('hibiscus bushes')


def bus(L, x, base, s, rng, col='#E8C04A', facing=1):
    """Painted wooden Samoan bus: boxy timber body on a truck chassis, bright stripes, open windows, a painted name board."""
    f = facing; k = s / 100; X = lambda a: x + a * k * f
    L.rect(min(X(-120), X(80)), base - 110 * k, max(X(-120), X(80)), base - 30 * k, col, grad=0.35, light=LT, rough=0)
    for j, c2 in enumerate(('#C9302C', '#2E6AC8', '#3A9A4A')): L.rect(min(X(-120), X(80)), base - (60 - j * 8) * k, max(X(-120), X(80)), base - (55 - j * 8) * k, c2, rough=0)
    for j in range(6): L.rect(min(X(-112 + j * 30), X(-90 + j * 30)), base - 102 * k, max(X(-112 + j * 30), X(-90 + j * 30)), base - 72 * k, '#2A3A4A', rough=0)
    L.poly([(X(80), base - 30 * k), (X(80), base - 90 * k), (X(105), base - 80 * k), (X(125), base - 60 * k), (X(125), base - 30 * k)], shade(col, 0.1), grad=0.3, light=LT, smooth=False)
    L.rect(min(X(-110), X(70)), base - 122 * k, max(X(-110), X(70)), base - 110 * k, '#F2EEE4', rough=0); [L.rect(min(X(-100 + j * 30), X(-86 + j * 30)), base - 120 * k, max(X(-100 + j * 30), X(-86 + j * 30)), base - 113 * k, '#C9302C', rough=0) for j in range(6)]
    for wx in (-80, 90): L.ellipse(X(wx), base - 18 * k, 18 * k, 18 * k, '#1A1A1A'); L.ellipse(X(wx), base - 18 * k, 8 * k, 8 * k, '#B8B8B0')
    L.ellipse(X(124), base - 44 * k, 6 * k, 6 * k, '#F4F0C8'); L.tag('painted wooden Samoan bus')


def canoe(L, x, base, s, rng):
    """Paopao outrigger canoe, side view: the float runs behind the hull, tied on by two curved booms."""
    L.poly([(x - s * 0.42, base - s * 0.13), (x + s * 0.3, base - s * 0.13), (x + s * 0.26, base - s * 0.1), (x - s * 0.38, base - s * 0.1)], '#8A6A48', grad=0.35, light=LT)   # float, behind
    for bx in (-0.2, 0.15): L.stroke([(x + bx * s, base - s * 0.06), (x + (bx - 0.03) * s, base - s * 0.15), (x + (bx - 0.06) * s, base - s * 0.12)], '#5A4028', s * 0.018)
    L.poly([(x - s * 0.6, base - s * 0.08), (x - s * 0.5, base - s * 0.05), (x + s * 0.5, base - s * 0.05), (x + s * 0.62, base - s * 0.09), (x + s * 0.5, base + s * 0.04), (x - s * 0.48, base + s * 0.04)], '#6A4A2E', grad=0.35, light=LT)
    L.stroke([(x - s * 0.5, base - s * 0.04), (x + s * 0.5, base - s * 0.04)], '#A8805A', s * 0.012, alpha=0.8)
    L.stroke([(x + s * 0.1, base - s * 0.02), (x + s * 0.45, base - s * 0.2)], '#8A6A48', s * 0.015); L.poly(ell_pts(x + s * 0.47, base - s * 0.21, s * 0.04, s * 0.015, -0.5, 8), '#8A6A48')   # paddle
    L.tag('outrigger canoe')


def shopfront(L, x, base, w, h, rng, lit=False, col='#F2EEE4', name_col='#2E6AC8'):
    """Apia general store: corrugated iron roof, verandah posts, painted sign, crates of produce, a Coke fridge glow."""
    L.rect(x, base - h, x + w, base, col, grad=0.3, light=LT, rough=0, mottle=0.08)
    L.poly([(x - 20, base - h), (x + w + 20, base - h), (x + w + 30, base - h * 0.78), (x - 30, base - h * 0.78)], '#B8BCC0', grad=0.35, light=LT, smooth=False)
    for k in range(int(w / 12)): L.stroke([(x - 20 + k * 12, base - h), (x - 30 + k * 12.5, base - h * 0.78)], '#8A8E94', 1.5, alpha=0.6)
    L.tag('corrugated iron roof')
    L.rect(x + 20, base - h * 1.25, x + w - 20, base - h * 1.0, name_col, rough=0); [L.rect(x + 40 + j * (w - 80) / 6, base - h * 1.18, x + 40 + j * (w - 80) / 6 + (w - 80) / 9, base - h * 1.07, '#F2EEE4', rough=0) for j in range(6)]; L.tag('painted shop sign')
    for d in (x - 25, x + w + 25): L.rect(d - 6, base - h * 0.78, d + 6, base, '#E8E4DA', rough=0)
    L.rect(x + w * 0.1, base - h * 0.62, x + w * 0.55, base, '#2A2A30' if not lit else '#FFE6B0', rough=0)
    if lit: L.glow(x + w * 0.32, base - h * 0.3, w * 0.4, '#FFE0A0', 0.5)
    L.rect(x + w * 0.62, base - h * 0.55, x + w * 0.88, base - h * 0.05, '#C9302C', grad=0.3, light=LT, rough=0); L.rect(x + w * 0.65, base - h * 0.5, x + w * 0.85, base - h * 0.1, '#E8F4FF' if lit else '#8AA0B8', rough=0); L.tag('drinks fridge')
    for j in range(3):
        cx = x + w * (0.15 + j * 0.16); L.rect(cx - 30, base - 40, cx + 30, base, '#A88A60', grad=0.3, light=LT, rough=0.4)
        for _ in range(6): L.poly(ell_pts(cx + rng.uniform(-22, 22), base - 42 + rng.uniform(-6, 4), 10, 9, 0, 10), rng.choice(['#E8C04A', '#5A9A3A', '#E88A3A', '#8A5A3A']), grad=0.4, light=LT)
    L.tag('crates of taro, papaya and coconuts')


def cathedral(L, x, base, s):
    """Apia's white Immaculate Conception cathedral on the waterfront: twin bell towers, rose window."""
    L.rect(x - s * 0.35, base - s * 0.6, x + s * 0.35, base, '#F4F2EC', grad=0.35, light=LT, rough=0)
    L.poly([(x - s * 0.35, base - s * 0.6), (x, base - s * 0.82), (x + s * 0.35, base - s * 0.6)], '#E8E4DA', grad=0.3, light=LT, smooth=False)
    for d in (-1, 1):
        tx = x + d * s * 0.45; L.rect(tx - s * 0.1, base - s * 1.05, tx + s * 0.1, base, '#F4F2EC', grad=0.35, light=LT, rough=0)
        L.rect(tx - s * 0.04, base - s * 0.9, tx + s * 0.04, base - s * 0.78, '#3A4A5A', rough=0); L.poly([(tx - s * 0.11, base - s * 1.05), (tx, base - s * 1.25), (tx + s * 0.11, base - s * 1.05)], '#4A7A9A', grad=0.3, light=LT, smooth=False)
        L.stroke([(tx, base - s * 1.25), (tx, base - s * 1.33)], '#C8A040', 2); L.stroke([(tx - s * 0.02, base - s * 1.3), (tx + s * 0.02, base - s * 1.3)], '#C8A040', 2)
    L.ellipse(x, base - s * 0.45, s * 0.08, s * 0.08, '#4A7AB0'); L.ellipse(x, base - s * 0.45, s * 0.05, s * 0.05, '#E8C04A')
    L.rect(x - s * 0.08, base - s * 0.25, x + s * 0.08, base, '#5A3A2A', rough=0); L.tag('white waterfront cathedral'); L.tag('twin bell towers')


def string_lights(L, x0, x1, y, rng, sag=40, n=20):
    pts = [(x0 + (x1 - x0) * t, y + sag * 4 * t * (1 - t)) for t in np.linspace(0, 1, n + 1)]
    L.stroke(pts, '#2A2A2E', 2)
    for p in pts[1:-1]: c = rng.choice(['#FFE6A0', '#FF9A6A', '#A0E0FF', '#FFB0D0']); L.ellipse(p[0], p[1] + 6, 5, 7, c); L.glow(p[0], p[1] + 6, 24, c, 0.4)
    L.tag('festive string lights')


def calendar(L, x, y, w, h, rng, missing=True, torn=0.0, year='2011'):
    """Wall calendar for December 2011: red header, 7-column grid of day cells; the Friday 30 cell blanked out or torn away."""
    L.rect(x + 8, y + 8, x + w + 8, y + h + 8, '#2A1E1A', rough=0, alpha=0.25)
    L.rect(x, y, x + w, y + h, '#FAF8F2', grad=0.2, light=LT, rough=0)
    L.rect(x, y, x + w, y + h * 0.2, '#C9302C', grad=0.3, light=LT, rough=0)
    for k in range(9): L.rect(x + w * (0.1 + k * 0.09), y + h * 0.06, x + w * (0.16 + k * 0.09), y + h * 0.14, '#FAF8F2', rough=0)   # header blocks (no legible text)
    for k in range(8): L.ellipse(x + w * (0.1 + k * 0.115), y - 4, 5, 9, '#8A8A90')   # spiral binding
    cw, ch = w / 7, h * 0.72 / 6; y0 = y + h * 0.26
    for c in range(7): L.rect(x + c * cw + 4, y0 - ch * 0.35, x + (c + 1) * cw - 4, y0 - ch * 0.1, '#5A5A6A' if c < 6 else '#C9302C', rough=0, alpha=0.7)
    day = 1
    for r in range(6):
        for c in range(7):
            idx = r * 7 + c - 4   # December 2011 starts on a Thursday
            if idx < 0 or idx >= 31: continue
            cx0, cy0 = x + c * cw, y0 + r * ch; d = idx + 1
            if d == 30 and missing:
                if torn > 0: L.poly([(cx0 + 2, cy0 + 2), (cx0 + cw - 2, cy0 + 2), (cx0 + cw - 6, cy0 + ch * 0.4), (cx0 + cw * 0.6, cy0 + ch * 0.55), (cx0 + cw * 0.3, cy0 + ch * 0.4), (cx0 + 4, cy0 + ch - 4)], '#D8D0C0', alpha=0.9)
                else: L.rect(cx0 + 3, cy0 + 3, cx0 + cw - 3, cy0 + ch - 3, '#2E6AC8', rough=0, alpha=0.35)
                L.stroke([(cx0 + 6, cy0 + 6), (cx0 + cw - 6, cy0 + ch - 6)], '#2E6AC8', 5); L.stroke([(cx0 + cw - 6, cy0 + 6), (cx0 + 6, cy0 + ch - 6)], '#2E6AC8', 5)
                continue
            L.stroke([(cx0, cy0), (cx0 + cw, cy0)], '#C8C4BC', 1.2)
            for j in range(1 if d < 10 else 2): L.rect(cx0 + 8 + j * cw * 0.18, cy0 + 8, cx0 + 8 + j * cw * 0.18 + cw * 0.13, cy0 + ch * 0.42, '#3A3A44' if c < 6 else '#C9302C', rough=0)
            if d in (25, 31): L.ellipse(cx0 + cw * 0.7, cy0 + ch * 0.7, cw * 0.12, cw * 0.12, '#3A9A4A' if d == 25 else '#E8C04A')
    L.tag('December 2011 wall calendar'); L.tag('Friday 30 missing')


def globe(L, cx, cy, r, rng, shift=0.0, night_side=True):
    """Pacific-facing globe: ocean, Australia, New Zealand, the Samoan islands, graticule, and the International Date
    Line drawn as a red dashed zigzag; shift 0 = old line east of Samoa, 1 = new line bulged to put Samoa west of it."""
    L.poly(ell_pts(cx, cy, r, r, 0, 60), '#2E6A9A', grad=0.45, light=LT)
    for k in range(-3, 4): lon = k * 0.4; L.stroke([(cx + r * np.sin(lon) * np.cos(lat), cy - r * np.sin(lat)) for lat in np.linspace(-1.5, 1.5, 30)], '#6A9AC8', 1.2, alpha=0.5)
    for k in range(-3, 4): yy = cy + k * r * 0.26; hw = np.sqrt(max(0, r ** 2 - (yy - cy) ** 2)); L.stroke([(cx - hw, yy), (cx + hw, yy)], '#6A9AC8', 1.2, alpha=0.5)
    L.tag('graticule')
    aus = [(cx - r * 0.85, cy + r * 0.05), (cx - r * 0.6, cy - r * 0.08), (cx - r * 0.45, cy + r * 0.05), (cx - r * 0.42, cy + r * 0.3), (cx - r * 0.55, cy + r * 0.45), (cx - r * 0.78, cy + r * 0.4), (cx - r * 0.9, cy + r * 0.25)]
    L.poly(aus, '#C8A060', grad=0.4, light=LT, mottle=0.15); L.tag('Australia')
    nz = [(cx - r * 0.15, cy + r * 0.42), (cx - r * 0.08, cy + r * 0.5), (cx - r * 0.18, cy + r * 0.66), (cx - r * 0.24, cy + r * 0.6)]
    L.poly(nz, '#6AA84A', grad=0.4, light=LT); L.tag('New Zealand')
    sx, sy = cx + r * 0.22, cy - r * 0.05
    for dx, rr in ((0, 0.035), (-0.06, 0.028)): L.poly(ell_pts(sx + dx * r, sy, r * rr, r * rr * 0.6, 0, 12), '#3A9A4A', grad=0.4, light=LT)
    L.poly(ell_pts(sx, sy, r * 0.09, r * 0.09, 0, 24), '#E8C04A', alpha=0.0); L.stroke([(sx + np.cos(a) * r * 0.1, sy + np.sin(a) * r * 0.1) for a in np.linspace(0, 6.3, 30)], '#E8C04A', 4); L.tag('Samoa ringed')
    for (ix, iy) in ((0.35, -0.3), (0.5, 0.1), (0.1, 0.2), (0.3, 0.32)): L.poly(ell_pts(cx + ix * r, cy + iy * r, r * 0.02, r * 0.014, 0, 8), '#6AA84A')
    L.tag('Pacific islands')
    bulge = 0.12 + 0.18 * shift   # the line kinks east around Samoa when shift = 1
    pts = []
    for t in np.linspace(-0.95, 0.95, 30):
        x0 = cx + r * 0.32 * (1 - shift * 0.0); dxk = (bulge * r if abs(t + 0.05) < 0.2 else 0) if shift > 0.5 else -0.0
        pts.append((x0 + dxk + r * 0.04 * np.sin(t * 9), cy + t * r))
    for j in range(0, len(pts) - 1, 2): L.stroke([pts[j], pts[j + 1]], '#E83A3A', 6)
    L.tag('International Date Line')
    if night_side: L.poly([(cx + np.cos(a) * r, cy + np.sin(a) * r) for a in np.linspace(-np.pi / 2, np.pi / 2, 30)] + [(cx + r * 0.45 * np.cos(a), cy + r * np.sin(a)) for a in np.linspace(np.pi / 2, -np.pi / 2, 30)], '#0E1A3A', alpha=0.4); L.tag('night side')
    L.stroke([(cx + np.cos(a) * r, cy + np.sin(a) * r) for a in np.linspace(0, 6.3, 60)], '#1A2A4A', 4)
    L.stroke([(cx + np.cos(a) * r * 0.95, cy + np.sin(a) * r * 0.95) for a in np.linspace(3.6, 4.6, 12)], '#FFFFFF', 8, 2, alpha=0.35)
    L.tag('globe')


def globe_stand(L, cx, cy, r):
    L.stroke([(cx + np.cos(a) * r * 1.08, cy + np.sin(a) * r * 1.08) for a in np.linspace(-1.9, 1.9, 40)], '#C8A040', r * 0.05)
    L.stroke([(cx, cy + r * 1.08), (cx, cy + r * 1.4)], '#8A6A40', r * 0.07); L.poly(ell_pts(cx, cy + r * 1.42, r * 0.4, r * 0.08, 0, 18), '#6A4A2E', grad=0.35, light=LT)
    L.tag('brass globe stand')


def container_ship(L, x, base, s, rng):
    k = s / 100
    L.poly([(x - 300 * k, base - 50 * k), (x + 260 * k, base - 50 * k), (x + 300 * k, base - 90 * k), (x + 300 * k, base - 10 * k), (x - 280 * k, base)], '#2A3A5A', grad=0.35, light=LT, smooth=False)
    L.rect(x - 300 * k, base - 20 * k, x + 290 * k, base - 8 * k, '#C9302C', rough=0)
    for c in range(10):
        for r in range(3): L.rect(x - 240 * k + c * 42 * k, base - (88 + r * 24) * k, x - 202 * k + c * 42 * k, base - (66 + r * 24) * k, rng.choice(['#C9302C', '#2E6AC8', '#E8C04A', '#3A8A4A', '#E8E4DA', '#E88A3A']), grad=0.3, light=LT, rough=0)
    L.rect(x - 290 * k, base - 150 * k, x - 250 * k, base - 50 * k, '#F2EEE4', grad=0.3, light=LT, rough=0); [L.rect(x - 286 * k, base - (140 - j * 18) * k, x - 254 * k, base - (132 - j * 18) * k, '#3A4A5A', rough=0) for j in range(5)]
    L.stroke([(x - 270 * k, base - 150 * k), (x - 270 * k, base - 175 * k)], '#2A2A2E', 3); L.tag('container ship'); L.tag('stacked containers')


def gantry(L, x, base, h, rng):
    for d in (-1, 1): L.stroke([(x + d * h * 0.2, base), (x + d * h * 0.2, base - h)], '#E8B83A', h * 0.03)
    L.stroke([(x - h * 0.45, base - h), (x + h * 0.6, base - h)], '#E8B83A', h * 0.035)
    for j in range(8): L.stroke([(x - h * 0.2 + j * h * 0.1, base - h), (x - h * 0.15 + j * h * 0.1, base - h * 1.06)], '#E8B83A', 2)
    L.stroke([(x + h * 0.3, base - h), (x + h * 0.3, base - h * 0.55)], '#3A3A40', 2); L.rect(x + h * 0.24, base - h * 0.55, x + h * 0.36, base - h * 0.45, '#2E6AC8', rough=0); L.tag('container gantry crane')


def tallship(L, x, base, s, rng, flag='us'):
    """1890s three-masted sailing ship at anchor: dark hull with a gunport stripe, furled square sails, rigging."""
    k = s / 100
    L.poly([(x - 150 * k, base - 30 * k), (x + 170 * k, base - 34 * k), (x + 140 * k, base), (x - 130 * k, base)], '#2A2420', grad=0.35, light=LT, smooth=False)
    L.stroke([(x - 145 * k, base - 22 * k), (x + 160 * k, base - 26 * k)], '#E8E0C8', 4 * k)
    for j in range(8): L.rect(x - 120 * k + j * 34 * k, base - 25 * k, x - 112 * k + j * 34 * k, base - 19 * k, '#1A1A1A', rough=0)
    for mx, mh in ((-90, 210), (10, 240), (100, 190)):
        L.stroke([(x + mx * k, base - 30 * k), (x + mx * k, base - mh * k)], '#4A3A2A', 4 * k)
        for yy in (0.45, 0.65, 0.85): L.stroke([(x + (mx - 50 * (1.1 - yy)) * k, base - mh * yy * k), (x + (mx + 50 * (1.1 - yy)) * k, base - mh * yy * k)], '#4A3A2A', 2.5 * k); L.poly(ell_pts(x + mx * k, base - mh * yy * k + 4 * k, 46 * (1.1 - yy) * k, 5 * k, 0, 10), '#E8E0C8', grad=0.3, light=LT)
        L.stroke([(x + mx * k, base - mh * k), (x + (mx + 70) * k, base - 32 * k)], '#4A3A2A', 1, alpha=0.7); L.stroke([(x + mx * k, base - mh * k), (x + (mx - 70) * k, base - 30 * k)], '#4A3A2A', 1, alpha=0.7)
    L.stroke([(x + 170 * k, base - 34 * k), (x + 250 * k, base - 80 * k)], '#4A3A2A', 3 * k)
    fx, fy = x + 100 * k, base - 190 * k
    if flag == 'us':
        for j in range(7): L.rect(fx, fy + j * 4 * k, fx + 40 * k, fy + (j + 1) * 4 * k, '#C9302C' if j % 2 == 0 else '#F2EEE4', rough=0)
        L.rect(fx, fy, fx + 16 * k, fy + 14 * k, '#2E3A7A', rough=0)
    L.tag('three-masted sailing ship'); L.tag('furled sails and rigging')


def colonial_house(L, x, base, w, h, rng):
    """1890s Apia trading-house: white weatherboard, deep verandah, iron roof, shutters, flagpole."""
    L.rect(x, base - h * 0.6, x + w, base, '#F2EEE4', grad=0.3, light=LT, rough=0)
    for k in range(int(h * 0.6 / 9)): L.stroke([(x, base - k * 9), (x + w, base - k * 9)], '#C8C0B0', 1, alpha=0.5)
    L.poly([(x - 30, base - h * 0.6), (x + w * 0.5, base - h), (x + w + 30, base - h * 0.6)], '#8A4A3A', grad=0.35, light=LT, smooth=False)
    L.poly([(x - 40, base - h * 0.42), (x + w + 40, base - h * 0.42), (x + w + 50, base - h * 0.32), (x - 50, base - h * 0.32)], '#A8ACB0', grad=0.3, light=LT, smooth=False); L.tag('verandah')
    for k in range(7): px = x - 30 + k * (w + 60) / 6; L.rect(px - 4, base - h * 0.32, px + 4, base, '#E8E4DA', rough=0)
    for wx in (x + w * 0.15, x + w * 0.7): L.rect(wx, base - h * 0.28, wx + w * 0.14, base - h * 0.06, '#3A4A5A', rough=0); L.rect(wx - w * 0.06, base - h * 0.28, wx, base - h * 0.06, '#3A7A5A', rough=0); L.rect(wx + w * 0.14, base - h * 0.28, wx + w * 0.2, base - h * 0.06, '#3A7A5A', rough=0)
    L.tag('green shutters'); L.tag('1890s trading house')
