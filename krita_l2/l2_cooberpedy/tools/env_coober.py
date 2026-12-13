"""Coober Pedy environment library (Level-2): red gibber desert, pale mullock heaps, dugout homes cut into sandstone hills,
opal-field machinery, outback main street, carved underground rooms and church, night golf.
Palette: hot ultramarine sky to pale cream horizon, ochre-red earth, chalk-white mullock, sun-bleached corrugated iron."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
RED, RED_S, RED_L = '#B8582E', '#8A3E22', '#D88A58'
OCHRE = '#C8783E'
MULL, MULL_S = '#EADFCB', '#C8B8A0'
SAND_ST, SAND_ST_S = '#D8A878', '#B07A50'
IRON, IRON_S = '#B8BCC0', '#8A9096'
SALT, SALT_S = '#8A9A6A', '#5E6E48'
WARM = '#FFC870'


def sky(L, W, y1, rng, mode='day'):
    top, bot = {'day': ('#3A78C0', '#F4E6CC'), 'dusk': ('#4A5A9A', '#F8B878'), 'noon': ('#8AB8E0', '#FFF6E4'), 'night': ('#0A1230', '#2A3A6A'), '1915': ('#5A8AC0', '#F8D8A0')}[mode]
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.3), rough=0, grad=0.0, mottle=0.0)
    if mode == 'night':
        for _ in range(420): x, y = rng.uniform(0, W), rng.uniform(0, y1 * 0.95); r = rng.uniform(0.8, 2.6) if rng.random() < 0.9 else rng.uniform(3, 4.5); L.ellipse(x, y, r, r, '#FFFFFF' if rng.random() < 0.8 else '#FFE8B0', alpha=rng.uniform(0.4, 1))
        for k in range(5):   # Milky Way band
            L.poly(ell_pts(W * 0.55, y1 * 0.4, W * 0.75, 90 - k * 14, -0.6, 30, 0.15, rng), '#8A9AD0', alpha=0.06)
        for _ in range(260): t = rng.uniform(-1, 1); x = W * 0.55 + t * W * 0.7 * np.cos(-0.6) + rng.normal(0, 40); y = y1 * 0.4 + t * W * 0.7 * np.sin(-0.6) + rng.normal(0, 40); L.ellipse(x, y, 1.2, 1.2, '#E8ECFF', alpha=0.7)
        L.ellipse(W * 0.82, y1 * 0.16, 46, 46, '#F4F0E0', grad=0.3, light=LT); L.glow(W * 0.82, y1 * 0.16, 220, '#C8D4FF', 0.35)
        L.tag('starry outback sky'); L.tag('Milky Way'); L.tag('moon'); return
    if mode == 'noon': L.glow(W * 0.7, 80, 520, '#FFFFFF', 0.7); L.tag('white-hot sun')
    else:
        for _ in range(5):   # high fair-weather cumulus, flat bases
            cx, cy, w = rng.uniform(0, W), rng.uniform(140, y1 * 0.6), rng.uniform(160, 340)
            for j in range(6): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy - rng.uniform(0, w * 0.15), w * 0.22, w * 0.12, 0, 16, 0.15, rng), '#FFFFFF' if mode != 'dusk' else '#FFD8B0', grad=0.35, light=LT, alpha=0.9)
            L.poly(ell_pts(cx, cy + w * 0.05, w * 0.5, w * 0.04, 0, 14), '#C8D0E0' if mode != 'dusk' else '#C88A78', alpha=0.5)
        L.tag('big outback sky'); L.tag('fair-weather cumulus')
    if mode in ('dusk', '1915'): L.glow(W * 0.2, y1 * 0.95, 420, '#FFD080', 0.6); L.tag('low golden sun')


def ground(L, W, y0, H, rng, col=RED, stones=260, cracks=True):
    for k in range(14): L.rect(0, y0 + (H - y0) * k / 14, W, y0 + (H - y0) * (k + 1) / 14 + 3, mix(mix(col, MULL, 0.35), col, (k / 13) ** 0.7), rough=0, grad=0.0, mottle=0.12)
    for _ in range(stones):   # gibber: wind-polished stones, dark varnish, perspective-scaled
        y = rng.uniform(y0 + 10, H); s = 2 + (y - y0) / (H - y0) * 16; x = rng.uniform(0, W)
        c = rng.choice(['#6A3A26', '#8A4A2E', '#5A3428', '#A85A36'])
        L.poly(ell_pts(x, y, s, s * 0.55, rng.uniform(-0.3, 0.3), 8, 0.2, rng), c, grad=0.4, light=LT); L.ellipse(x - s * 0.3, y - s * 0.2, s * 0.25, s * 0.12, light(c, 0.5), alpha=0.6)
    if cracks:
        for _ in range(40): x, y = rng.uniform(0, W), rng.uniform(y0 + 60, H); L.stroke([(x, y), (x + rng.uniform(-60, 60), y + rng.uniform(-10, 10)), (x + rng.uniform(-90, 90), y + rng.uniform(-6, 16))], shade(col, 0.35), 1.5, alpha=0.5)
    L.tag('red gibber plain'); L.tag('wind-polished gibber stones')


def ridge(L, W, y, h, rng, col='#C89A7A', n=8):
    pts = [(-20, y + h)] + [(x, y + h * 0.5 * (1 + np.sin(x / 170 + 2)) * rng.uniform(0.6, 1)) for x in np.linspace(0, W, n * 3)] + [(W + 20, y + h)]
    L.poly(pts + [(W + 20, y + h + 40), (-20, y + h + 40)], col, grad=0.25, light=LT, mottle=0.08)
    for x in np.linspace(0, W, n * 3)[::2]: L.stroke([(x, y + h * 0.6), (x + 8, y + h)], shade(col, 0.2), 2, alpha=0.5)   # erosion gullies
    L.tag('Breakaways ridge, mesa line')


def mullock(L, x, base, w, rng, col=MULL, shaft=True):
    h = w * rng.uniform(0.45, 0.62)
    pts = [(x - w / 2, base), (x - w * 0.12, base - h * 0.96), (x + w * 0.06, base - h), (x + w / 2, base)]
    L.poly(pts, col, grad=0.45, light=LT, mottle=0.12, smooth=True)
    L.poly([(x + w * 0.06, base - h), (x + w / 2, base), (x + w * 0.1, base)], shade(col, 0.22), alpha=0.6)   # shadow flank
    for k in range(int(w / 12)): t = rng.uniform(0.1, 0.9); L.stroke([(x - w / 2 + w * t, base), (x - w * 0.05 + w * t * 0.2, base - h * rng.uniform(0.6, 0.95))], shade(col, 0.15), 1.2, alpha=0.35)   # tipped-dirt runnels
    if shaft and w > 40: L.poly(ell_pts(x + w * 0.62, base - 2, w * 0.08, w * 0.03, 0, 10), '#1A1210'); L.stroke([(x + w * 0.62 - w * 0.06, base - 2), (x + w * 0.62 - w * 0.04, base - w * 0.12)], '#C9302C', max(1, w * 0.012))   # open shaft and marker
    L.poly(ell_pts(x, base + 2, w * 0.55, w * 0.06, 0, 14), shade(RED, 0.3), alpha=0.35)


def mullock_field(L, W, y0, y1, rng, n=140, col=MULL):
    for k in range(n):
        y = y0 + (y1 - y0) * (k / n) ** 1.6; w = 10 + (y - y0) / (y1 - y0) * 160
        mullock(L, rng.uniform(-40, W + 40), y, w * rng.uniform(0.7, 1.2), rng, col=mix(col, '#E8C8B0', rng.uniform(0, 0.3)), shaft=w > 50)
    L.tag('mullock heaps to the horizon'); L.tag('open mine shafts')


def dugout_hill(L, x, base, w, rng, night=False, door=True):
    """Sandstone hill with a dugout home: rendered white arched door, two windows, vent shafts, solar panel, satellite dish, TV aerial."""
    h = w * 0.42; col = SAND_ST if not night else '#5A4A5A'
    pts = [(x - w * 0.6, base), (x - w * 0.45, base - h * 0.7), (x - w * 0.25, base - h * 0.95), (x + w * 0.15, base - h), (x + w * 0.42, base - h * 0.8), (x + w * 0.6, base)]
    L.poly(pts, col, grad=0.4, light=LT, mottle=0.14)
    for k in range(6): yy = base - h * (0.15 + k * 0.13); L.stroke([(x - w * 0.5 + k * 8, yy), (x + w * 0.5 - k * 10, yy + rng.uniform(-6, 6))], shade(col, 0.15), 2.5, alpha=0.4)   # bedding planes
    L.poly([(x + w * 0.15, base - h), (x + w * 0.42, base - h * 0.8), (x + w * 0.6, base), (x + w * 0.25, base)], shade(col, 0.2), alpha=0.5)
    # cut face (vertical wall of the dugout front)
    fx0, fx1, fy = x - w * 0.32, x + w * 0.22, base - h * 0.55
    L.rect(fx0, fy, fx1, base, shade(col, 0.08) if not night else '#4A3A48', grad=0.3, light=LT, rough=1.5)
    for k in range(12): L.stroke([(fx0 + k * (fx1 - fx0) / 12, fy + 4), (fx0 + k * (fx1 - fx0) / 12 + 6, base - 4)], shade(col, 0.2), 1.5, alpha=0.4)   # pick and tunnelling-machine marks
    dw, dh = w * 0.09, h * 0.42; dx = x - w * 0.06
    wall = '#F4EEE2' if not night else '#B8A8A8'
    L.rect(dx - dw * 1.5, base - dh * 1.25, dx + dw * 1.5, base, wall, grad=0.25, light=LT, rough=0.6)   # rendered white entrance
    L.ellipse(dx, base - dh * 1.25, dw * 1.5, dw * 0.9, wall)
    door_col = '#4A6A8A' if not night else WARM
    L.rect(dx - dw, base - dh, dx + dw, base, door_col, grad=0.3, light=LT, rough=0); L.ellipse(dx, base - dh, dw, dw * 0.6, door_col)   # arched door
    if not night:
        for k in range(3): L.stroke([(dx - dw * 0.7 + k * dw * 0.7, base - dh * 0.95), (dx - dw * 0.7 + k * dw * 0.7, base - 6)], shade(door_col, 0.3), 2)
        L.ellipse(dx + dw * 0.7, base - dh * 0.45, 3, 3, '#D8B048')
    else: L.glow(dx, base - dh * 0.5, dw * 2.4, WARM, 0.5)
    for wx in (x - w * 0.24, x + w * 0.12):
        L.rect(wx - dw * 0.6, base - dh * 0.95, wx + dw * 0.6, base - dh * 0.35, wall, rough=0.5)
        L.rect(wx - dw * 0.45, base - dh * 0.85, wx + dw * 0.45, base - dh * 0.45, '#2A3A4A' if not night else '#FFD890', grad=0.3, light=LT, rough=0)
        L.stroke([(wx, base - dh * 0.85), (wx, base - dh * 0.45)], wall, 2)
        if night: L.glow(wx, base - dh * 0.65, dw * 1.4, WARM, 0.4)
        else: L.stroke([(wx - dw * 0.4, base - dh * 0.8), (wx - dw * 0.1, base - dh * 0.55)], '#8AB0D0', 2, alpha=0.6)
    for vx in (x - w * 0.3, x - w * 0.05, x + w * 0.25):   # ventilation shafts on the hilltop
        vy = base - h * (0.9 if abs(vx - x) < w * 0.2 else 0.78)
        L.rect(vx - 7, vy - 60, vx + 7, vy + 6, IRON if not night else '#6A6E7A', grad=0.4, light=LT, rough=0); L.rect(vx - 12, vy - 68, vx + 12, vy - 58, IRON_S, rough=0)
    sx, sy = x + w * 0.32, base - h * 0.82
    L.poly([(sx - 40, sy), (sx + 30, sy - 8), (sx + 44, sy - 40), (sx - 26, sy - 32)], '#2A3A6A' if not night else '#1A2030', grad=0.4, light=LT, smooth=False)
    for k in range(4): L.stroke([(sx - 36 + k * 18, sy - 2), (sx - 22 + k * 18, sy - 36)], '#8A9AC0', 1, alpha=0.6)
    L.tag('solar panel')
    tx, ty = x - w * 0.42, base - h * 0.72
    L.ellipse(tx, ty - 20, 18, 22, '#E8E8E8' if not night else '#8A8A96', grad=0.4, light=LT); L.stroke([(tx, ty - 20), (tx + 10, ty + 4)], IRON_S, 3); L.tag('satellite dish')
    L.stroke([(x + w * 0.05, base - h - 2), (x + w * 0.05, base - h - 70)], IRON_S, 2); [L.stroke([(x + w * 0.05 - 22 + k * 3, base - h - 50 - k * 6), (x + w * 0.05 + 22 - k * 3, base - h - 50 - k * 6)], IRON_S, 1.5) for k in range(4)]; L.tag('TV aerial')
    L.tag('sandstone hillside home'); L.tag('arched front door'); L.tag('windows cut in rock'); L.tag('ventilation shafts')
    return dx, base - dh * 0.5


def saltbush(L, x, base, s, rng, col=SALT, dry=False):
    c = col if not dry else '#9A9A72'
    for k in range(int(30 * s / 40) + 8):
        a = rng.uniform(-2.6, -0.5); r = s * rng.uniform(0.4, 1.0)
        L.poly(ell_pts(x + np.cos(a) * r, base + np.sin(a) * r * 0.8, s * 0.22, s * 0.16, a, 8, 0.3, rng), mix(c, '#C8D0B0', rng.uniform(0, 0.4)), grad=0.4, light=LT)
    for k in range(5): L.stroke([(x, base), (x + rng.uniform(-s, s), base - rng.uniform(0.2, 0.7) * s)], '#6A5A44', max(1, s * 0.04), alpha=0.6)
    L.poly(ell_pts(x + s * 0.2, base + 2, s * 1.0, s * 0.15, 0, 12), shade(RED, 0.4), alpha=0.35)


def mulga(L, x, base, h, rng):
    for k in range(4): a = -np.pi / 2 + rng.uniform(-0.5, 0.5); L.stroke([(x, base), (x + np.cos(a) * h * 0.5, base + np.sin(a) * h * 0.6)], '#4A3A2E', h * 0.03, h * 0.012)
    for _ in range(12): L.poly(ell_pts(x + rng.uniform(-h * 0.4, h * 0.4), base - h * rng.uniform(0.5, 0.85), h * 0.18, h * 0.08, 0, 12, 0.3, rng), mix('#6A7A4A', '#9AA070', rng.uniform(0, 0.5)), grad=0.4, light=LT)
    L.poly(ell_pts(x + h * 0.2, base + 3, h * 0.45, h * 0.05, 0, 12), shade(RED, 0.4), alpha=0.4); L.tag('lone mulga tree')


def ute(L, x, base, s, col='#F0EEE8', rng=None, night=False):
    k = s / 100
    body = [(x - 110 * k, base - 22 * k), (x - 110 * k, base - 58 * k), (x - 10 * k, base - 58 * k), (x + 10 * k, base - 92 * k), (x + 70 * k, base - 92 * k), (x + 96 * k, base - 58 * k), (x + 120 * k, base - 52 * k), (x + 122 * k, base - 22 * k)]
    L.poly(body, col, grad=0.35, light=LT, smooth=False); outline(L, body, max(1, 2 * k), alpha=0.6)
    L.poly([(x + 18 * k, base - 86 * k), (x + 66 * k, base - 86 * k), (x + 86 * k, base - 60 * k), (x + 18 * k, base - 60 * k)], '#3A4A5A' if not night else '#1A2030', grad=0.4, light=LT, smooth=False)   # cab glass
    L.rect(x - 108 * k, base - 62 * k, x - 12 * k, base - 56 * k, shade(col, 0.3), rough=0)   # tray rail
    L.rect(x - 112 * k, base - 30 * k, x + 124 * k, base - 22 * k, '#3A3A3A', rough=0); L.rect(x + 100 * k, base - 80 * k, x + 128 * k, base - 22 * k, '#2A2A2A', alpha=0.0 if True else 1, rough=0)
    L.stroke([(x + 98 * k, base - 76 * k), (x + 128 * k, base - 50 * k)], '#2A2A2A', 4 * k); L.tag('roo bar')
    for wx in (x - 70 * k, x + 80 * k): L.ellipse(wx, base - 12 * k, 20 * k, 20 * k, '#1E1E1E'); L.ellipse(wx, base - 12 * k, 9 * k, 9 * k, '#8A8A8A')
    L.poly([(x - 110 * k, base - 22 * k), (x + 120 * k, base - 22 * k), (x + 110 * k, base - 40 * k), (x - 100 * k, base - 40 * k)], '#C8784A', alpha=0.4)   # red dust up the doors
    L.poly(ell_pts(x, base + 2, 140 * k, 10 * k, 0, 12), '#2A1A14', alpha=0.35); L.tag('dusty white ute')


def tank(L, x, base, r, h, rng, rusty=0.2):
    L.rect(x - r, base - h, x + r, base, IRON, grad=0.45, light=LT, rough=0)
    for k in range(int(h / 9)): L.stroke([(x - r, base - h + k * 9), (x + r, base - h + k * 9)], IRON_S, 1.5, alpha=0.6)   # corrugations
    L.ellipse(x, base - h, r, r * 0.22, light(IRON, 0.2), grad=0.3, light=LT); L.poly(ell_pts(x, base - h - r * 0.12, r * 0.6, r * 0.18, 0, 12), IRON_S)
    for _ in range(int(20 * rusty)): L.ellipse(x + rng.uniform(-r, r), base - rng.uniform(0, h * 0.4), rng.uniform(2, 8), rng.uniform(2, 6), '#9A5A30', alpha=0.6)
    L.rect(x + r * 0.3, base - 14, x + r * 0.5, base - 8, '#3A3A3A', rough=0); L.tag('corrugated rainwater tank')


def letterbox(L, x, base, h):
    L.stroke([(x, base), (x, base - h * 0.7)], '#5A4A3A', h * 0.08); L.rect(x - h * 0.22, base - h, x + h * 0.22, base - h * 0.66, '#C9302C', grad=0.35, light=LT, rough=0); L.ellipse(x, base - h, h * 0.22, h * 0.08, '#C9302C')
    L.rect(x - h * 0.15, base - h * 0.88, x + h * 0.15, base - h * 0.84, '#2A1A14', rough=0); L.tag('red letterbox')


def wheelbarrow(L, x, base, s):
    L.poly([(x - s, base - s * 0.55), (x + s * 0.5, base - s * 0.6), (x + s * 0.35, base - s * 0.25), (x - s * 0.75, base - s * 0.22)], '#3A6A4A', grad=0.4, light=LT, smooth=False)
    L.ellipse(x + s * 0.55, base - s * 0.15, s * 0.16, s * 0.16, '#1E1E1E'); L.stroke([(x - s * 0.8, base - s * 0.3), (x - s * 1.4, base - s * 0.5)], '#6A5038', s * 0.06); L.stroke([(x - s * 0.5, base - s * 0.22), (x - s * 0.6, base)], '#3A3A3A', s * 0.05)
    L.tag('wheelbarrow')


def clothesline(L, x0, x1, base, h, rng, night=False):
    for x in (x0, x1): L.stroke([(x, base), (x, base - h)], IRON_S, 4); L.stroke([(x - 30, base - h), (x + 30, base - h)], IRON_S, 4)
    L.stroke([(x0, base - h + 4), ((x0 + x1) / 2, base - h + 18), (x1, base - h + 4)], '#E8E8E8', 1.2)
    for k, c in enumerate(['#C9302C', '#3A6A9A', '#F2E8D0', '#E8C04A']):
        cx = x0 + (x1 - x0) * (0.2 + k * 0.2); cy = base - h + 12
        L.poly([(cx - 18, cy), (cx + 18, cy), (cx + 16 + rng.uniform(4, 10), cy + 44), (cx - 16 + rng.uniform(4, 10), cy + 40)], c if not night else shade(c, 0.5), grad=0.3, light=LT)
    L.tag('clothesline')


def star_picket(L, x, base, h):
    L.stroke([(x, base), (x + 3, base - h)], '#7A4A2E', max(2, h * 0.05)); L.poly([(x - 4, base - h), (x + 8, base - h), (x + 6, base - h + 10)], '#C9302C'); L.tag('rusty steel star picket')


def warning_sign(L, x, base, h, text_rows=3):
    L.stroke([(x, base), (x, base - h * 0.6)], '#5A5A5A', h * 0.05)
    pts = [(x - h * 0.3, base - h * 0.6), (x + h * 0.3, base - h * 0.6), (x + h * 0.3, base - h), (x - h * 0.3, base - h)]
    L.poly(pts, '#F2C820', grad=0.3, light=LT, smooth=False); outline(L, pts, max(1, h * 0.02))
    L.poly([(x, base - h * 0.95), (x + h * 0.12, base - h * 0.75), (x - h * 0.12, base - h * 0.75)], '#1A1A1A', smooth=False)
    for k in range(text_rows): L.rect(x - h * 0.22, base - h * (0.71 - k * 0.04), x + h * 0.22, base - h * (0.69 - k * 0.04), '#1A1A1A', rough=0)
    L.tag('yellow warning signs')


def winch_frame(L, x, base, h, rng):
    for d in (-1, 1): L.stroke([(x + d * h * 0.35, base), (x + d * h * 0.06, base - h)], '#5A4A3A', h * 0.04)
    L.stroke([(x - h * 0.2, base - h * 0.45), (x + h * 0.2, base - h * 0.45)], '#5A4A3A', h * 0.03)
    L.ellipse(x, base - h, h * 0.09, h * 0.09, '#3A3A3A'); L.stroke([(x, base - h), (x + h * 0.02, base - h * 0.1)], '#8A8A8A', 1.5)
    L.rect(x - h * 0.3, base - h * 0.12, x - h * 0.1, base, '#C8702E', grad=0.3, light=LT, rough=0); L.tag('mine shaft winch frame')


def blower_truck(L, x, base, s, rng):
    k = s / 100
    L.rect(x - 150 * k, base - 50 * k, x + 120 * k, base - 30 * k, '#3A3A3A', rough=0)
    L.poly([(x + 60 * k, base - 30 * k), (x + 60 * k, base - 110 * k), (x + 110 * k, base - 110 * k), (x + 130 * k, base - 70 * k), (x + 130 * k, base - 30 * k)], '#D8A830', grad=0.4, light=LT, smooth=False)   # faded yellow cab
    L.rect(x + 70 * k, base - 102 * k, x + 108 * k, base - 72 * k, '#3A4A5A', rough=0)
    L.rect(x - 140 * k, base - 140 * k, x + 50 * k, base - 50 * k, '#9A5A34', grad=0.45, light=LT, rough=1.2); L.ellipse(x - 140 * k, base - 95 * k, 14 * k, 45 * k, '#7A4428')   # rusty vacuum tank
    for j in range(5): L.stroke([(x - 120 * k + j * 36 * k, base - 140 * k), (x - 120 * k + j * 36 * k, base - 50 * k)], '#7A4428', 2 * k, alpha=0.6)
    for _ in range(25): L.ellipse(x + rng.uniform(-140, 50) * k, base - rng.uniform(55, 135) * k, rng.uniform(2, 6) * k, rng.uniform(2, 5) * k, '#C8783E', alpha=0.6)
    L.rect(x + 40 * k, base - 230 * k, x + 50 * k, base - 140 * k, '#5A5A5A', rough=0); L.stroke([(x + 45 * k, base - 230 * k), (x + 70 * k, base - 250 * k)], '#5A5A5A', 8 * k)   # tall exhaust/blower pipe
    L.stroke([(x - 60 * k, base - 140 * k), (x - 20 * k, base - 260 * k), (x + 30 * k, base - 300 * k)], '#3A3A3A', 10 * k); L.tag('blower pipe')
    for wx in (x - 110 * k, x - 60 * k, x + 100 * k): L.ellipse(wx, base - 18 * k, 18 * k, 18 * k, '#1E1E1E'); L.ellipse(wx, base - 18 * k, 7 * k, 7 * k, '#8A8A8A')
    L.poly(ell_pts(x, base + 2, 170 * k, 10 * k, 0, 12), '#2A1A14', alpha=0.35); L.tag('opal blower truck')


def drums(L, x, base, s, rng, n=3):
    for j in range(n):
        cx = x + j * s * 0.9; c = rng.choice(['#9A4A2A', '#3A5A7A', '#7A6A4A'])
        L.rect(cx - s * 0.4, base - s * 1.1, cx + s * 0.4, base, c, grad=0.45, light=LT, rough=0.8); L.ellipse(cx, base - s * 1.1, s * 0.4, s * 0.1, light(c, 0.2))
        for yy in (0.35, 0.75): L.stroke([(cx - s * 0.4, base - s * yy), (cx + s * 0.4, base - s * yy)], shade(c, 0.3), 2)
    L.tag('rusty drums')


def caravan(L, x, base, s, night=False):
    k = s / 100
    pts = [(x - 100 * k, base - 20 * k), (x - 100 * k, base - 90 * k), (x - 80 * k, base - 110 * k), (x + 90 * k, base - 110 * k), (x + 100 * k, base - 90 * k), (x + 100 * k, base - 20 * k)]
    L.poly(pts, '#EEE6D4', grad=0.35, light=LT); L.rect(x - 100 * k, base - 60 * k, x + 100 * k, base - 50 * k, '#4A7A9A', rough=0)
    L.rect(x - 60 * k, base - 95 * k, x - 10 * k, base - 70 * k, '#3A4A5A' if not night else '#FFD890', rough=0); L.rect(x + 30 * k, base - 95 * k, x + 60 * k, base - 25 * k, '#C8C0B0', rough=0)
    L.ellipse(x, base - 12 * k, 12 * k, 12 * k, '#1E1E1E'); L.stroke([(x + 100 * k, base - 25 * k), (x + 140 * k, base - 15 * k)], '#3A3A3A', 3 * k); L.tag('caravan')


def tin_shed(L, x, base, w, h, rng):
    L.rect(x, base - h, x + w, base, IRON, grad=0.4, light=LT, rough=0.5)
    for k in range(int(w / 7)): L.stroke([(x + k * 7, base - h), (x + k * 7, base)], IRON_S, 1.2, alpha=0.6)
    L.poly([(x - 8, base - h), (x + w + 8, base - h - 10), (x + w + 8, base - h - 2), (x - 8, base - h + 8)], light(IRON, 0.2), smooth=False)
    for _ in range(12): L.ellipse(x + rng.uniform(0, w), base - rng.uniform(0, h), rng.uniform(3, 9), rng.uniform(2, 6), '#9A5A30', alpha=0.6)
    L.rect(x + w * 0.3, base - h * 0.75, x + w * 0.65, base, '#2A2420', rough=0); L.tag('tin shed')


def generator(L, x, base, s):
    L.rect(x - s * 0.6, base - s * 0.6, x + s * 0.6, base, '#C9502C', grad=0.4, light=LT, rough=0); L.rect(x - s * 0.5, base - s * 0.5, x + s * 0.1, base - s * 0.1, '#3A3A3A', rough=0)
    L.stroke([(x - s * 0.6, base - s * 0.6), (x - s * 0.6, base - s * 0.8), (x + s * 0.6, base - s * 0.8), (x + s * 0.6, base - s * 0.6)], '#2A2A2A', 3); L.tag('generator')


def boulder(L, x, base, s, rng, col=SAND_ST, night=False):
    c = col if not night else '#4A3A48'
    pts = [(x - s, base), (x - s * 0.9, base - s * 0.5), (x - s * 0.4, base - s * 0.85), (x + s * 0.3, base - s * 0.9), (x + s * 0.85, base - s * 0.55), (x + s, base)]
    L.poly(pts, c, grad=0.45, light=LT, mottle=0.16); L.poly([(x + s * 0.3, base - s * 0.9), (x + s * 0.85, base - s * 0.55), (x + s, base), (x + s * 0.2, base)], shade(c, 0.3), alpha=0.55)
    for k in range(5): L.stroke([(x - s * 0.8 + k * s * 0.3, base - s * (0.3 + 0.1 * k % 3)), (x - s * 0.5 + k * s * 0.35, base - s * (0.25 + 0.1 * (k % 2)))], shade(c, 0.25), max(1, s * 0.02), alpha=0.5)   # bedding cracks
    for _ in range(int(s / 3)): L.ellipse(x + rng.uniform(-s * 0.8, s * 0.8), base - rng.uniform(0.05, 0.8) * s, s * 0.02, s * 0.015, light(c, 0.3) if rng.random() < 0.5 else shade(c, 0.3), alpha=0.5)   # pitting
    outline(L, pts, max(1.5, s * 0.015), alpha=0.5); L.tag('weathered sandstone boulder')


def tent_camp(L, x, base, s, rng):
    k = s / 100
    L.poly([(x - 80 * k, base), (x, base - 90 * k), (x + 80 * k, base)], '#E8DCC0', grad=0.4, light=LT, smooth=False); L.poly([(x, base - 90 * k), (x + 80 * k, base), (x + 10 * k, base)], '#C8B898', smooth=False)
    L.poly([(x - 14 * k, base), (x, base - 50 * k), (x + 14 * k, base)], '#4A3A2A', smooth=False); L.stroke([(x, base - 90 * k), (x, base - 104 * k)], '#6A5038', 3 * k)
    for d in (-1, 1): L.stroke([(x + d * 80 * k, base), (x + d * 110 * k, base + 4 * k)], '#C8B898', 1.2); L.tag('canvas tent')


def campfire(L, x, base, s, rng, lit=True):
    for k in range(5): a = k / 5 * np.pi; L.stroke([(x - np.cos(a) * s, base), (x + np.cos(a) * s * 0.3, base - s * 0.15)], '#4A3022', s * 0.12)
    for _ in range(8): L.ellipse(x + rng.uniform(-s, s), base + 2, s * 0.12, s * 0.08, '#6A6A6A')
    if lit:
        L.poly([(x - s * 0.4, base), (x - s * 0.1, base - s * 0.9), (x + s * 0.05, base - s * 0.5), (x + s * 0.2, base - s * 1.1), (x + s * 0.4, base)], '#F08A2A', grad=0.4, light=(0, -1)); L.poly([(x - s * 0.2, base), (x, base - s * 0.5), (x + s * 0.2, base)], '#FFE070')
        L.glow(x, base - s * 0.3, s * 4, '#FFA040', 0.5)
    L.stroke([(x - s * 1.2, base - s * 1.4), (x + s * 1.2, base - s * 1.4)], '#3A3A3A', 2); L.rect(x - s * 0.25, base - s * 1.3, x + s * 0.25, base - s * 0.85, '#6A6A72', grad=0.4, light=LT, rough=0)   # billy can on a bar
    for d in (-1, 1): L.stroke([(x + d * s * 1.2, base), (x + d * s * 1.2, base - s * 1.45)], '#4A3022', 2)
    L.tag('campfire and billy')


def camel(L, x, base, s, rng):
    k = s / 100; c = '#C89A6A'
    L.poly(ell_pts(x, base - 40 * k, 70 * k, 26 * k, 0, 16), c, grad=0.4, light=LT); L.poly(ell_pts(x - 5 * k, base - 64 * k, 30 * k, 18 * k, 0, 12), light(c, 0.1), grad=0.4, light=LT)   # resting body + hump
    L.stroke([(x + 55 * k, base - 45 * k), (x + 85 * k, base - 80 * k), (x + 100 * k, base - 78 * k)], c, 14 * k, 9 * k); L.poly(ell_pts(x + 106 * k, base - 76 * k, 14 * k, 8 * k, 0.2, 10), c, grad=0.3, light=LT)
    L.ellipse(x + 108 * k, base - 80 * k, 2 * k, 2 * k, '#1A1A1A'); L.poly([(x - 60 * k, base - 20 * k), (x + 60 * k, base - 20 * k), (x + 70 * k, base - 4 * k), (x - 70 * k, base - 4 * k)], shade(c, 0.25), alpha=0.8)   # folded legs
    L.poly([(x - 25 * k, base - 80 * k), (x + 15 * k, base - 80 * k), (x + 20 * k, base - 56 * k), (x - 30 * k, base - 56 * k)], '#8A3A2A', alpha=0.85); L.tag('camel')


def crates(L, x, base, s, rng):
    for j, (dx, dy) in enumerate(((0, 0), (s * 1.05, 0), (s * 0.5, -s * 0.9))):
        L.rect(x + dx, base + dy - s * 0.9, x + dx + s, base + dy, '#A8824E', grad=0.4, light=LT, rough=0.6)
        for kk in range(3): L.stroke([(x + dx, base + dy - s * (0.25 + kk * 0.3)), (x + dx + s, base + dy - s * (0.25 + kk * 0.3))], '#7A5A34', 1.5)
        L.stroke([(x + dx + 4, base + dy - 4), (x + dx + s - 4, base + dy - s * 0.86)], '#7A5A34', 2)
    L.tag('wooden crates')


def windlass(L, x, base, s):
    for d in (-1, 1): L.stroke([(x + d * s * 0.5, base), (x + d * s * 0.45, base - s * 0.8)], '#6A5038', s * 0.08)
    L.rect(x - s * 0.55, base - s * 0.86, x + s * 0.55, base - s * 0.74, '#8A6A48', grad=0.3, light=LT, rough=0); L.stroke([(x + s * 0.55, base - s * 0.8), (x + s * 0.75, base - s * 0.8), (x + s * 0.75, base - s * 0.6)], '#3A3A3A', s * 0.05)
    L.stroke([(x, base - s * 0.75), (x, base - s * 0.05)], '#C8B48A', 1.5); L.poly(ell_pts(x, base, s * 0.35, s * 0.08, 0, 10), '#1A1210'); L.tag('windlass')


def sieve(L, x, base, s):
    L.poly(ell_pts(x, base - s * 0.1, s, s * 0.3, 0, 16), '#8A8A8A', grad=0.4, light=LT); L.poly(ell_pts(x, base - s * 0.12, s * 0.85, s * 0.24, 0, 16), '#5A5A5A')
    for kk in range(7): L.stroke([(x - s * 0.8 + kk * s * 0.27, base - s * 0.3), (x - s * 0.8 + kk * s * 0.27, base + s * 0.05)], '#9A9A9A', 1, alpha=0.6)
    L.tag('sieve')


def barrel(L, x, base, s):
    L.poly([(x - s * 0.4, base), (x - s * 0.48, base - s * 0.5), (x - s * 0.4, base - s), (x + s * 0.4, base - s), (x + s * 0.48, base - s * 0.5), (x + s * 0.4, base)], '#8A6038', grad=0.45, light=LT)
    for yy in (0.15, 0.5, 0.85): L.stroke([(x - s * 0.46, base - s * yy), (x + s * 0.46, base - s * yy)], '#3A3A3A', s * 0.05)
    L.tag('water barrel')


def swag(L, x, base, s):
    L.poly(ell_pts(x, base - s * 0.2, s, s * 0.22, 0, 14), '#6A6A4A', grad=0.4, light=LT); [L.stroke([(x + d * s * 0.5, base - s * 0.42), (x + d * s * 0.5, base + s * 0.02)], '#4A3220', s * 0.08) for d in (-1, 1)]; L.tag('swag')


def pick(L, x, y, s, ang=0.3):
    c, sn = np.cos(ang), np.sin(ang)
    L.stroke([(x, y), (x + c * s, y + sn * s)], '#8A6A48', s * 0.06)
    hx, hy = x + c * s, y + sn * s; L.stroke([(hx - sn * s * 0.3, hy + c * s * 0.3), (hx + sn * s * 0.3, hy - c * s * 0.3)], '#5A5A60', s * 0.06, s * 0.02); L.tag('pick')


def water_bag(L, x, y, s):
    L.poly([(x - s * 0.5, y - s * 0.4), (x + s * 0.5, y - s * 0.4), (x + s * 0.55, y + s * 0.4), (x - s * 0.55, y + s * 0.4)], '#C8B48A', grad=0.4, light=LT); L.rect(x - s * 0.1, y - s * 0.6, x + s * 0.1, y - s * 0.4, '#5A5A5A', rough=0)
    L.poly([(x - s * 0.5, y + s * 0.1), (x + s * 0.55, y + s * 0.1), (x + s * 0.55, y + s * 0.4), (x - s * 0.55, y + s * 0.4)], shade('#C8B48A', 0.25), alpha=0.6); L.tag('canvas water bag')


def shopfront(L, x, base, w, h, rng, sign='OPALS', col='#E8D8B8', night=False):
    L.rect(x, base - h, x + w, base, col, grad=0.3, light=LT, rough=0.4)
    L.rect(x, base - h * 1.25, x + w, base - h + 2, IRON, rough=0)   # parapet
    L.rect(x + w * 0.1, base - h * 1.2, x + w * 0.9, base - h * 1.04, '#C9302C' if 'OPAL' in sign else '#2A5A8A', rough=0); L.rect(x + w * 0.16, base - h * 1.15, x + w * 0.84, base - h * 1.09, '#F4EEDC', rough=0)
    L.rect(x + w * 0.1, base - h * 0.75, x + w * 0.55, base - h * 0.2, '#3A4A5A', grad=0.3, light=LT, rough=0); L.rect(x + w * 0.65, base - h * 0.7, x + w * 0.88, base, '#5A3A28', rough=0)
    L.poly([(x - 10, base - h * 0.85), (x + w + 10, base - h * 0.85), (x + w + 25, base - h * 0.65), (x - 25, base - h * 0.65)], light(IRON, 0.1), grad=0.3, light=LT, smooth=False)   # verandah roof
    for kk in range(int(w / 10)): L.stroke([(x - 10 + kk * 10, base - h * 0.85), (x - 25 + kk * 10.5, base - h * 0.65)], IRON_S, 1, alpha=0.5)
    for px in (x - 15, x + w + 15): L.stroke([(px, base - h * 0.65), (px, base)], '#6A5038', 5)
    L.poly([(x - 25, base - h * 0.65), (x + w + 25, base - h * 0.65), (x + w + 25, base), (x - 25, base)], '#2A1E3A', alpha=0.18)   # verandah shade
    L.tag('corrugated iron shops'); L.tag('verandahs')


def thermometer(L, x, y, h, val=0.88):
    L.stroke([(x, y + h * 0.2), (x, y + h * 1.4)], '#8A6A48', h * 0.08)
    pts = [(x - h * 0.16, y), (x + h * 0.16, y), (x + h * 0.16, y + h), (x - h * 0.16, y + h)]
    L.poly(pts, '#F4F0E4', grad=0.3, light=LT); outline(L, pts, max(1.5, h * 0.01))
    L.rect(x - h * 0.03, y + h * 0.08, x + h * 0.03, y + h * 0.86, '#E8E8E8', rough=0); L.ellipse(x, y + h * 0.88, h * 0.06, h * 0.06, '#D8282A', grad=0.4, light=LT)
    L.rect(x - h * 0.025, y + h * 0.08 + h * 0.78 * (1 - val), x + h * 0.025, y + h * 0.86, '#D8282A', rough=0)
    for kk in range(16): yy = y + h * 0.1 + kk * h * 0.047; L.stroke([(x + h * 0.05, yy), (x + h * (0.1 if kk % 4 else 0.13), yy)], '#2A2A2A', 1.5)
    L.rect(x - h * 0.13, y + h * 0.02, x + h * 0.13, y + h * 0.06, '#C9302C', rough=0); L.tag('shade thermometer')


def bowser(L, x, base, s):
    L.rect(x - s * 0.2, base - s * 1.2, x + s * 0.2, base, '#C9302C', grad=0.4, light=LT, rough=0); L.ellipse(x, base - s * 1.3, s * 0.18, s * 0.16, '#F4EEDC', grad=0.3, light=LT)
    L.rect(x - s * 0.14, base - s * 1.0, x + s * 0.14, base - s * 0.7, '#F4EEDC', rough=0); L.stroke([(x + s * 0.2, base - s * 0.8), (x + s * 0.35, base - s * 0.5), (x + s * 0.3, base - s * 0.2)], '#1A1A1A', s * 0.04); L.tag('old fuel bowser')


def dog_sleeping(L, x, base, s):
    L.poly(ell_pts(x, base - s * 0.18, s * 0.5, s * 0.18, 0, 14), '#B8783E', grad=0.4, light=LT); L.poly(ell_pts(x + s * 0.45, base - s * 0.18, s * 0.17, s * 0.13, 0, 12), '#B8783E', grad=0.4, light=LT)
    L.poly([(x + s * 0.38, base - s * 0.28), (x + s * 0.44, base - s * 0.4), (x + s * 0.5, base - s * 0.28)], '#8A5428'); L.stroke([(x - s * 0.5, base - s * 0.15), (x - s * 0.7, base - s * 0.05)], '#B8783E', s * 0.06)
    L.tag('sleeping dog')


def bench(L, x, base, w):
    L.rect(x, base - w * 0.28, x + w, base - w * 0.22, '#8A6A48', rough=0); L.rect(x, base - w * 0.5, x + w, base - w * 0.42, '#8A6A48', rough=0)
    for d in (0.08, 0.92): L.stroke([(x + w * d, base - w * 0.5), (x + w * d, base)], '#4A3A2E', w * 0.03)
    L.tag('wooden bench')


def carved_room(L, W, H, rng, warm=True):
    """Dugout interior: scalloped sandstone walls with tunnelling-machine marks, arched niches, rendered floor."""
    base = '#E2B88A' if warm else '#C8A07A'
    L.rect(0, 0, W, H, base, grad=0.4, light=(0.3, -1), rough=0, mottle=0.14)
    for k in range(14):   # sweeping arcs from the tunnelling machine's cutter head
        cx, cy = rng.uniform(0, W), rng.uniform(0, H * 0.7)
        for j in range(4): L.stroke([(cx - 220 + j * 20, cy + 80 + j * 30), (cx, cy - 20 + j * 30), (cx + 220 - j * 20, cy + 80 + j * 30)], shade(base, 0.12), 3, alpha=0.35)
    for k in range(8): y = rng.uniform(0, H * 0.75); L.stroke([(0, y), (W, y + rng.uniform(-30, 30))], light(base, 0.15), 6, alpha=0.3)   # pale bedding bands
    L.poly([(0, 0), (W, 0), (W, 120), (W * 0.5, 200), (0, 120)], shade(base, 0.2), alpha=0.5)   # curved ceiling falling into shadow
    L.tag('carved sandstone walls'); L.tag('tunnelling-machine marks')


def arch_niche(L, x, y, w, h, col='#C8986A', shelves=3, rng=None):
    L.rect(x - w / 2, y - h, x + w / 2, y, shade(col, 0.35), rough=0.5); L.ellipse(x, y - h, w / 2, w * 0.35, shade(col, 0.35))
    for k in range(shelves):
        sy = y - h * (k + 1) / (shelves + 0.5)
        L.rect(x - w / 2, sy, x + w / 2, sy + 8, light(col, 0.1), rough=0)
        bx = x - w / 2 + 6
        while rng is not None and bx < x + w / 2 - 14:
            bw = rng.uniform(10, 22); bh = rng.uniform(0.6, 0.9) * h / (shelves + 0.8)
            L.rect(bx, sy - bh, bx + bw, sy, rng.choice(['#8A2E2A', '#2E4A6A', '#3A5A3A', '#C8A040', '#6A4A3A', '#E8DCC0']), grad=0.3, light=LT, rough=0); bx += bw + 2
    L.tag('bookshelves in rock')


def lamp(L, x, base, h, lit=True):
    L.stroke([(x, base), (x, base - h)], '#B8963A', max(2, h * 0.02)); L.poly(ell_pts(x, base, h * 0.12, h * 0.03, 0, 12), '#8A6A2A')
    L.poly([(x - h * 0.16, base - h * 0.9), (x + h * 0.16, base - h * 0.9), (x + h * 0.1, base - h * 1.1), (x - h * 0.1, base - h * 1.1)], '#F4D8A0', grad=0.3, light=(0, 1), smooth=False)
    if lit: L.glow(x, base - h * 0.95, h * 1.2, WARM, 0.55)
    L.tag('reading lamp')


def rug(L, x, y, w, h):
    L.poly(ell_pts(x, y, w, h, 0, 30), '#8A2E2A', grad=0.2, light=LT); L.poly(ell_pts(x, y, w * 0.8, h * 0.78, 0, 30), '#C8783E'); L.poly(ell_pts(x, y, w * 0.55, h * 0.5, 0, 24), '#2E4A6A')
    L.poly(ell_pts(x, y, w * 0.25, h * 0.24, 0, 16), '#E8C870'); L.tag('rug')


def armchair(L, x, base, s, col='#7A4A2E'):
    L.poly([(x - s * 0.55, base - s * 0.45), (x - s * 0.55, base - s * 1.25), (x - s * 0.35, base - s * 1.35), (x + s * 0.1, base - s * 1.3), (x + s * 0.15, base - s * 0.45)], col, grad=0.4, light=LT)
    L.poly([(x - s * 0.5, base - s * 0.5), (x + s * 0.65, base - s * 0.55), (x + s * 0.65, base - s * 0.25), (x - s * 0.5, base - s * 0.2)], light(col, 0.1), grad=0.35, light=LT)
    L.poly([(x + s * 0.5, base - s * 0.75), (x + s * 0.72, base - s * 0.75), (x + s * 0.7, base - s * 0.25), (x + s * 0.5, base - s * 0.25)], shade(col, 0.1), grad=0.3, light=LT)
    for d in (-0.45, 0.6): L.stroke([(x + s * d, base - s * 0.22), (x + s * d, base)], '#3A2418', s * 0.05)
    for kk in range(6): L.ellipse(x - s * 0.45 + kk * s * 0.1, base - s * 1.2, s * 0.02, s * 0.02, '#C8A040')
    L.tag('leather armchair')


def side_table(L, x, base, s, rng):
    L.rect(x - s * 0.4, base - s * 0.75, x + s * 0.4, base - s * 0.68, '#6A4A30', rough=0); [L.stroke([(x + d * s * 0.34, base - s * 0.68), (x + d * s * 0.36, base)], '#4A3220', s * 0.04) for d in (-1, 1)]
    L.rect(x - s * 0.3, base - s * 0.92, x - s * 0.12, base - s * 0.75, '#3A6A9A', grad=0.4, light=LT, rough=0); L.tag('side table and mug')
    for k in range(4): L.rect(x + s * 0.02, base - s * (0.76 + k * 0.05), x + s * 0.34, base - s * (0.72 + k * 0.05), rng.choice(['#8A2E2A', '#2E4A6A', '#E8DCC0']), rough=0)
    L.tag('stack of books')


def radio(L, x, base, s):
    L.rect(x - s * 0.5, base - s * 0.6, x + s * 0.5, base, '#8A5A30', grad=0.4, light=LT, rough=0); L.ellipse(x - s * 0.15, base - s * 0.3, s * 0.2, s * 0.2, '#3A2A1E')
    L.rect(x + s * 0.12, base - s * 0.5, x + s * 0.42, base - s * 0.3, '#E8D8A8', rough=0); L.ellipse(x + s * 0.27, base - s * 0.15, s * 0.06, s * 0.06, '#C8A040'); L.tag('old radio')


def cat_sleeping(L, x, base, s, col='#6A6A6A'):
    L.poly(ell_pts(x, base - s * 0.2, s * 0.45, s * 0.22, 0, 16), col, grad=0.4, light=LT); L.poly(ell_pts(x + s * 0.32, base - s * 0.28, s * 0.17, s * 0.14, 0, 12), col, grad=0.4, light=LT)
    for d in (0.24, 0.4): L.poly([(x + s * d, base - s * 0.36), (x + s * (d + 0.04), base - s * 0.5), (x + s * (d + 0.08), base - s * 0.36)], col)
    L.stroke([(x - s * 0.4, base - s * 0.1), (x - s * 0.1, base - s * 0.02), (x + s * 0.2, base - s * 0.06)], shade(col, 0.2), s * 0.08)
    for k in range(5): L.stroke([(x - s * 0.3 + k * s * 0.12, base - s * 0.38), (x - s * 0.26 + k * s * 0.12, base - s * 0.2)], shade(col, 0.4), s * 0.03, alpha=0.6)   # tabby stripes
    L.tag('sleeping cat')


def framed_photo(L, x, y, s):
    L.rect(x - s * 0.5, y - s * 0.4, x + s * 0.5, y + s * 0.4, '#8A6A2A', rough=0); L.rect(x - s * 0.4, y - s * 0.3, x + s * 0.4, y + s * 0.3, '#C8B090', rough=0)
    L.poly([(x - s * 0.4, y + s * 0.3), (x - s * 0.1, y - s * 0.05), (x + s * 0.1, y + s * 0.1), (x + s * 0.4, y - s * 0.1), (x + s * 0.4, y + s * 0.3)], '#8A6A4A'); L.tag('framed photo')


def pot_plant(L, x, base, s, rng):
    L.poly([(x - s * 0.3, base - s * 0.5), (x + s * 0.3, base - s * 0.5), (x + s * 0.22, base), (x - s * 0.22, base)], '#B8582E', grad=0.4, light=LT, smooth=False)
    for k in range(9): a = -np.pi / 2 + rng.uniform(-0.9, 0.9); L.stroke([(x, base - s * 0.5), (x + np.cos(a) * s * 0.8, base - s * 0.5 + np.sin(a) * s)], '#4A7A3A', s * 0.1, s * 0.03)
    L.tag('pot plant')


def cactus(L, x, base, s):
    L.poly([(x - s * 0.25, base - s * 0.4), (x + s * 0.25, base - s * 0.4), (x + s * 0.2, base), (x - s * 0.2, base)], '#B8582E', grad=0.4, light=LT, smooth=False)
    L.stroke([(x, base - s * 0.4), (x, base - s * 1.3)], '#5A8A4A', s * 0.24); L.stroke([(x, base - s * 0.8), (x + s * 0.3, base - s * 0.8), (x + s * 0.3, base - s * 1.1)], '#5A8A4A', s * 0.14)
    for k in range(6): L.stroke([(x - s * 0.05, base - s * (0.5 + k * 0.13)), (x - s * 0.18, base - s * (0.52 + k * 0.13))], '#E8E0C0', 1)
    L.tag('potted cactus')


def church_vault(L, W, H, rng):
    """Underground Serbian Orthodox church: barrel vault carved in sandstone, relief bands, coloured-glass skylight, red aisle carpet."""
    col = '#DCB088'
    L.rect(0, 0, W, H, shade(col, 0.15), rough=0)
    for k in range(40):   # barrel vault receding
        t = k / 39; cx = W / 2; r = W * (0.75 - t * 0.45); cy = H * (0.62 - t * 0.12)
        L.poly([(cx + np.cos(a) * r, cy - np.sin(a) * r * 0.95) for a in np.linspace(0, np.pi, 30)] + [(cx - r, H), (cx + r, H)], mix(shade(col, 0.15), light(col, 0.15), t), rough=0, grad=0.0)
    for k in range(5):   # relief carving bands on the vault
        t = 0.2 + k * 0.15; cx = W / 2; r = W * (0.75 - t * 0.45); cy = H * (0.62 - t * 0.12)
        L.stroke([(cx + np.cos(a) * r, cy - np.sin(a) * r * 0.95) for a in np.linspace(0.05, np.pi - 0.05, 40)], shade(col, 0.3), 6, alpha=0.6)
        for a in np.linspace(0.15, np.pi - 0.15, 14): L.ellipse(cx + np.cos(a) * r, cy - np.sin(a) * r * 0.95 + 14, 7, 7, light(col, 0.2), alpha=0.7)
    for k in range(6): a = np.linspace(0.3, np.pi - 0.3, 6)[k]; cx = W / 2; r = W * 0.6; L.stroke([(cx + np.cos(a) * r * 0.3, H * 0.2), (cx + np.cos(a) * r, H * 0.6 - np.sin(a) * 40)], shade(col, 0.22), 2, alpha=0.4)   # cutter marks
    sx, sy = W / 2, H * 0.12
    L.ellipse(sx, sy, 140, 90, '#2A2A3A'); cols = ['#2E6AC8', '#C9302C', '#E8C04A', '#3AA86A', '#8A4AC8']
    for k in range(10): a0 = k / 10 * 2 * np.pi; L.poly([(sx, sy)] + [(sx + np.cos(a) * 128, sy + np.sin(a) * 80) for a in np.linspace(a0, a0 + 2 * np.pi / 10, 4)], cols[k % 5], alpha=0.9)
    L.ellipse(sx, sy, 34, 22, '#FFF2C0'); L.glow(sx, sy + 60, 380, '#FFE8B8', 0.6); L.tag('coloured glass skylight')
    ay = H * 0.6
    L.rect(W * 0.42, ay - 120, W * 0.58, ay, '#C8A040', grad=0.3, light=LT, rough=0); [L.rect(W * 0.43 + k * W * 0.0375, ay - 110, W * 0.46 + k * W * 0.0375, ay - 10, rng.choice(['#8A2E2A', '#2E4A8A', '#C8A040']), rough=0) for k in range(4)]; L.tag('iconostasis')
    L.poly([(W * 0.46, ay), (W * 0.54, ay), (W * 0.7, H), (W * 0.3, H)], '#9A2A2A', grad=0.3, light=LT); L.tag('red carpet aisle')
    L.rect(0, ay, W * 0.46, H, light(col, 0.05), rough=0, mottle=0.1); L.rect(W * 0.54, ay, W, H, light(col, 0.05), rough=0, mottle=0.1)
    L.tag('carved barrel vault'); L.tag('relief carvings')


def pews(L, W, y0, y1, rng, n=6):
    for k in range(n):
        t = k / (n - 1); y = y0 + (y1 - y0) * t ** 1.2; s = 0.4 + t * 0.9
        for side in (-1, 1):
            xa = W / 2 + side * (70 + 60 * s); xb = W / 2 + side * (70 + 60 * s + 380 * s)
            L.rect(min(xa, xb), y - 60 * s, max(xa, xb), y - 48 * s, '#7A4A2A', grad=0.3, light=LT, rough=0); L.rect(min(xa, xb), y - 30 * s, max(xa, xb), y - 18 * s, '#6A3E22', rough=0)
            L.rect(min(xa, xb), y - 60 * s, min(xa, xb) + 10 * s, y, '#5A341C', rough=0)
    L.tag('wooden pews')


def icon_easel(L, x, base, s, rng):
    for d in (-1, 1): L.stroke([(x + d * s * 0.3, base), (x, base - s * 1.4)], '#6A4A2A', s * 0.04)
    L.rect(x - s * 0.35, base - s * 1.25, x + s * 0.35, base - s * 0.45, '#C8A040', rough=0); L.rect(x - s * 0.3, base - s * 1.2, x + s * 0.3, base - s * 0.5, '#8A2E2A', rough=0)
    L.ellipse(x, base - s * 1.0, s * 0.16, s * 0.16, '#E8C870'); L.ellipse(x, base - s * 1.0, s * 0.09, s * 0.1, '#D8A07A'); L.rect(x - s * 0.18, base - s * 0.88, x + s * 0.18, base - s * 0.55, '#2E4A8A', rough=0)
    L.tag('painted icons')


def candle_stand(L, x, base, s, rng):
    L.stroke([(x, base), (x, base - s * 0.6)], '#B8963A', s * 0.06); L.poly(ell_pts(x, base, s * 0.25, s * 0.05, 0, 12), '#8A6A2A')
    L.poly(ell_pts(x, base - s * 0.6, s * 0.7, s * 0.12, 0, 20), '#C8A040', grad=0.4, light=LT); L.poly(ell_pts(x, base - s * 0.62, s * 0.62, s * 0.09, 0, 20), '#2A1E14', alpha=0.8)
    for k in range(13):
        cx = x + rng.uniform(-s * 0.55, s * 0.55); h = s * rng.uniform(0.25, 0.6); cy = base - s * 0.62 - rng.uniform(-s * 0.05, s * 0.05)
        L.stroke([(cx, cy), (cx + rng.uniform(-3, 3), cy - h)], '#E8C870', max(2, s * 0.02)); L.poly([(cx - 3, cy - h), (cx, cy - h - s * 0.07), (cx + 3, cy - h)], '#FFE070'); L.glow(cx, cy - h - s * 0.03, s * 0.12, '#FFD070', 0.5)
    L.glow(x, base - s * 0.9, s * 1.2, '#FFC870', 0.45); L.tag('brass stand of beeswax candles')


def golf_green(L, x, y, w, rng):
    L.poly(ell_pts(x, y, w, w * 0.18, 0, 30), '#2A2420', grad=0.3, light=LT); L.poly(ell_pts(x, y - w * 0.02, w * 0.9, w * 0.14, 0, 30), '#3A3028', alpha=0.8)   # oiled-sand 'scrape'
    L.ellipse(x + w * 0.1, y, w * 0.03, w * 0.012, '#0A0A0A'); L.stroke([(x + w * 0.1, y), (x + w * 0.1, y - w * 0.5)], '#E8E8E8', max(1.5, w * 0.008)); L.poly([(x + w * 0.1, y - w * 0.5), (x + w * 0.24, y - w * 0.45), (x + w * 0.1, y - w * 0.4)], '#C9302C')
    L.tag('oiled-sand green'); L.tag('red flag')


def golf_buggy(L, x, base, s, night=True):
    k = s / 100
    L.poly([(x - 60 * k, base - 20 * k), (x - 60 * k, base - 50 * k), (x + 70 * k, base - 50 * k), (x + 80 * k, base - 20 * k)], '#E8E8E0' if not night else '#8A8E9A', grad=0.4, light=LT, smooth=False)
    L.rect(x - 60 * k, base - 120 * k, x + 50 * k, base - 112 * k, '#2E6A3A' if not night else '#2A3A3A', rough=0); [L.stroke([(x + d * k, base - 112 * k), (x + d * k, base - 50 * k)], '#3A3A3A', 3 * k) for d in (-50, 40)]
    for wx in (x - 40 * k, x + 55 * k): L.ellipse(wx, base - 12 * k, 13 * k, 13 * k, '#1A1A1A')
    if night: L.ellipse(x + 78 * k, base - 36 * k, 6 * k, 5 * k, '#FFF2C0'); L.glow(x + 100 * k, base - 30 * k, 80 * k, '#FFF2C0', 0.4)
    L.tag('golf buggy')


def glow_ball(L, x, y, r=7):
    L.ellipse(x, y, r, r, '#B8FF6A'); L.glow(x, y, r * 8, '#9AFF5A', 0.65); L.tag('glowing golf ball')


def cutaway(L, W, H, rng, surf=380):
    """Ant-farm cross-section: desert surface with a doorway and vent, sandstone strata, three carved rooms lit by lamps, tunnels."""
    sky(L, W, surf, rng, 'day')
    L.rect(0, surf, W, H, SAND_ST, grad=0.25, light=(0, -1), rough=0, mottle=0.14)
    for k in range(9):
        y = surf + 40 + k * (H - surf) / 9; c = [SAND_ST, '#E2BC90', '#C89068', '#E8D0B0', '#B87A50'][k % 5]
        L.poly([(-20, y)] + [(x, y + 18 * np.sin(x / 210 + k)) for x in np.linspace(0, W, 24)] + [(W + 20, y), (W + 20, y + (H - surf) / 9 + 20), (-20, y + (H - surf) / 9 + 20)], c, grad=0.15, light=LT, mottle=0.12)
    for _ in range(80): x, y = rng.uniform(0, W), rng.uniform(surf + 50, H); L.poly(ell_pts(x, y, rng.uniform(4, 14), rng.uniform(3, 8), rng.uniform(0, 3), 8, 0.3, rng), rng.choice(['#9A6A48', '#F0E0C8', '#7A4A30']), alpha=0.7)
    for _ in range(12): x, y = rng.uniform(0, W), rng.uniform(surf + 200, H); L.ellipse(x, y, 4, 3, rng.choice(['#3AC8E8', '#E84A8A', '#5AE8A0']), alpha=0.9)   # opal seams
    L.rect(0, surf - 20, W, surf + 30, RED, grad=0.3, light=LT, rough=1.5)
    ground(L, W, surf - 30, surf + 30, rng, stones=60, cracks=False)
    rooms = [(W * 0.28, surf + 640, 380, 260, 'living room'), (W * 0.72, surf + 640, 360, 260, 'kitchen'), (W * 0.5, surf + 1150, 520, 280, 'bedroom')]
    for (cx, cy, w, h, nm) in rooms:
        L.poly([(cx - w / 2, cy + h / 2), (cx - w / 2, cy - h * 0.2)] + [(cx + np.cos(a) * w / 2, cy - h * 0.2 - np.sin(a) * h * 0.3) for a in np.linspace(np.pi, 0, 16)] + [(cx + w / 2, cy + h / 2)], '#F0C890', grad=0.35, light=(0, -1))
        L.glow(cx, cy, w * 0.7, WARM, 0.55); L.rect(cx - w / 2, cy + h / 2 - 16, cx + w / 2, cy + h / 2, '#B87A50', rough=0); L.tag(nm)
    L.rect(W * 0.28 + 180, surf + 680, W * 0.72 - 170, surf + 770, '#E0B484', rough=0); L.tag('connecting tunnel')
    L.rect(W * 0.5 - 50, surf + 760, W * 0.5 + 50, surf + 1020, '#E0B484', rough=0); [L.stroke([(W * 0.5 - 40, surf + 790 + k * 28), (W * 0.5 + 40, surf + 790 + k * 28)], '#9A6A48', 4) for k in range(8)]; L.tag('carved stairs')
    L.rect(W * 0.28 - 40, surf - 10, W * 0.28 + 40, surf + 520, '#E0B484', rough=0); L.tag('entrance passage')
    for vx in (W * 0.72, W * 0.5 + 200): L.rect(vx - 10, surf - 70, vx + 10, surf + 530 if vx == W * 0.72 else surf + 1020, '#8A6A50', rough=0); L.rect(vx - 14, surf - 80, vx + 14, surf - 66, IRON_S, rough=0)
    L.tag('ventilation shafts')
    L.rect(W * 0.28 - 60, surf - 110, W * 0.28 + 60, surf, '#F4EEE2', rough=0); L.rect(W * 0.28 - 34, surf - 86, W * 0.28 + 34, surf, '#4A6A8A', rough=0); L.tag('doorway on the surface')
    return rooms
