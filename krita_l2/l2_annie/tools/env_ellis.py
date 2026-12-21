"""Annie Moore (1 Jan) environment library, Level-2. New York Harbor on New Year's Day 1892 (cold pewter sky, light
snow), the first wooden Ellis Island station (Georgia-pine with slate turrets), the steamship Nevada in the Atlantic,
the registry room, a Texas graveyard, a 2006 archive, and the Lower East Side tenements."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
PINE, PINE_S, SLATE = '#C8A070', '#8A6A48', '#4A5664'
HARBOR, HARBOR_D = '#5A7A8A', '#2E4A5A'
BRICK, BRICK_S = '#A85A44', '#7A3E30'


def sky(L, W, y1, rng, mode='winter'):
    top, bot = {'winter': ('#7A8AA0', '#D8DCE0'), 'dawn': ('#6A7AA0', '#F4C8A8'), 'storm': ('#3A4458', '#8A94A0'), 'texas': ('#6AA0D0', '#F0E4C8'), 'city': ('#8AA0B8', '#E8E0D0')}[mode]
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    cc = {'winter': '#E8ECF0', 'dawn': '#F8D8C0', 'storm': '#5A6470', 'texas': '#FFFFFF', 'city': '#F2F0EA'}[mode]
    for _ in range(6 if mode != 'storm' else 10):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.6), rng.uniform(220, 420)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy + rng.uniform(-w * 0.08, w * 0.05), w * 0.25, w * (0.09 if mode != 'storm' else 0.14), 0, 16, 0.15, rng), cc, grad=0.35, light=LT, alpha=0.9)
    L.tag({'winter': 'pewter winter sky', 'dawn': 'cold dawn sky', 'storm': 'storm clouds', 'texas': 'big Texas sky', 'city': 'city sky'}[mode])
    if mode == 'dawn': L.glow(W * 0.2, y1 * 0.95, 380, '#FFD0A0', 0.5); L.tag('low winter sun')


def harbor(L, W, y0, y1, rng, mode='winter', chop=1.0):
    c0, c1 = (HARBOR_D, HARBOR) if mode != 'storm' else ('#1E2A36', '#3A4A58')
    for k in range(24): L.rect(0, y0 + (y1 - y0) * k / 24, W, y0 + (y1 - y0) * (k + 1) / 24 + 2, mix(c1, c0, k / 24), rough=0, grad=0.0, mottle=0.05)
    for _ in range(int(120 * chop)):
        t = rng.uniform(0, 1) ** 0.7; y = y0 + (y1 - y0) * t; x = rng.uniform(0, W); w_ = 10 + 60 * t
        L.stroke([(x, y), (x + w_ * 0.5, y - 3 - 6 * t * chop), (x + w_, y)], light(c1, 0.35), 1.5 + 2 * t, alpha=0.6)
        if mode == 'storm' and rng.uniform() < 0.3: L.stroke([(x + w_ * 0.3, y - 4), (x + w_ * 0.6, y - 10 * t)], '#F4F8FA', 2 + 3 * t, alpha=0.8)
    L.tag('choppy harbor water' if mode != 'storm' else 'Atlantic swell with whitecaps')


def liberty(L, x, base, h):
    """Distant Statue of Liberty on her star-fort pedestal (1892: still copper-brown turning green)."""
    L.poly([(x - h * 0.2, base), (x + h * 0.2, base), (x + h * 0.14, base - h * 0.12), (x - h * 0.14, base - h * 0.12)], '#9A9A92', grad=0.3, light=LT, smooth=False)
    L.rect(x - h * 0.08, base - h * 0.45, x + h * 0.08, base - h * 0.12, '#B8B0A0', grad=0.35, light=LT, rough=0)
    c = '#7A8A6A'
    L.poly([(x - h * 0.06, base - h * 0.45), (x + h * 0.06, base - h * 0.45), (x + h * 0.04, base - h * 0.85), (x - h * 0.045, base - h * 0.85)], c, grad=0.35, light=LT, smooth=False)
    L.ellipse(x, base - h * 0.88, h * 0.03, h * 0.035, c); [L.stroke([(x, base - h * 0.9), (x + np.cos(a) * h * 0.05, base - h * 0.9 + np.sin(a) * h * 0.05)], c, 1.5) for a in np.linspace(-2.8, -0.3, 5)]
    L.stroke([(x + h * 0.03, base - h * 0.8), (x + h * 0.06, base - h * 1.02)], c, max(2, h * 0.025)); L.ellipse(x + h * 0.065, base - h * 1.04, h * 0.018, h * 0.022, '#E8C870'); L.glow(x + h * 0.065, base - h * 1.04, h * 0.08, '#FFE6A0', 0.4)
    L.tag('Statue of Liberty in the distance')


def station1892(L, x, base, w, h, rng, flags=True, snow=True):
    """The first Ellis Island station (1890-97): a long Georgia-pine hall with a slate roof, four corner turrets with
    conical caps and flagpoles, rows of arched windows, a central gabled entrance pavilion."""
    L.rect(x, base - h * 0.55, x + w, base, PINE, grad=0.35, light=LT, rough=0, mottle=0.08)
    for k in range(int(h * 0.55 / 8)): L.stroke([(x, base - k * 8), (x + w, base - k * 8)], PINE_S, 1, alpha=0.4)   # clapboard
    for f in range(2):
        for k in range(int(w / 38)):
            wx = x + 18 + k * 38; yb = base - h * (0.08 + f * 0.24)
            L.poly([(wx, yb), (wx, yb - h * 0.14), (wx + 9, yb - h * 0.17), (wx + 18, yb - h * 0.14), (wx + 18, yb)], '#3A4658', smooth=False)
            L.stroke([(wx, yb - h * 0.14), (wx + 9, yb - h * 0.17), (wx + 18, yb - h * 0.14)], '#F2EEE4', 2)
    L.tag('arched windows')
    L.poly([(x - 10, base - h * 0.55), (x + w * 0.08, base - h * 0.8), (x + w * 0.92, base - h * 0.8), (x + w + 10, base - h * 0.55)], SLATE, grad=0.35, light=LT, smooth=False, mottle=0.1)
    for k in range(int(w / 16)): L.stroke([(x + k * 16, base - h * 0.55), (x + w * 0.08 + k * 16 * 0.84, base - h * 0.8)], shade(SLATE, 0.2), 1, alpha=0.4)
    if snow: L.poly([(x - 10, base - h * 0.55), (x + w * 0.08, base - h * 0.8), (x + w * 0.92, base - h * 0.8), (x + w + 10, base - h * 0.55), (x + w * 0.9, base - h * 0.74), (x + w * 0.1, base - h * 0.74)], '#F4F6F8', alpha=0.8); L.tag('snow on the roof')
    L.tag('slate roof')
    for tx in (x, x + w * 0.34, x + w * 0.66, x + w):   # turrets
        tw = w * 0.07; L.rect(tx - tw, base - h * 0.95, tx + tw, base, light(PINE, 0.05), grad=0.35, light=LT, rough=0)
        for f in range(3): L.rect(tx - tw * 0.4, base - h * (0.2 + f * 0.25), tx + tw * 0.4, base - h * (0.08 + f * 0.25), '#3A4658', rough=0)
        L.poly([(tx - tw * 1.2, base - h * 0.95), (tx, base - h * 1.25), (tx + tw * 1.2, base - h * 0.95)], SLATE, grad=0.35, light=LT, smooth=False)
        if snow: L.poly([(tx - tw * 1.2, base - h * 0.95), (tx, base - h * 1.25), (tx - tw * 0.2, base - h * 1.0)], '#F4F6F8', alpha=0.75)
        if flags:
            L.stroke([(tx, base - h * 1.25), (tx, base - h * 1.45)], '#3A3A40', 2)
            fx, fy = tx, base - h * 1.45
            for j in range(7): L.rect(fx, fy + j * h * 0.012, fx + h * 0.12, fy + (j + 1) * h * 0.012, '#C9302C' if j % 2 == 0 else '#F2EEE4', rough=0)
            L.rect(fx, fy, fx + h * 0.05, fy + h * 0.045, '#2E3A7A', rough=0)
    L.tag('corner turrets'); L.tag('flags on the turrets')
    cx = x + w * 0.5; L.rect(cx - w * 0.09, base - h * 0.75, cx + w * 0.09, base, light(PINE, 0.08), grad=0.35, light=LT, rough=0)
    L.poly([(cx - w * 0.11, base - h * 0.75), (cx, base - h * 0.95), (cx + w * 0.11, base - h * 0.75)], SLATE, grad=0.3, light=LT, smooth=False)
    L.ellipse(cx, base - h * 0.62, w * 0.025, w * 0.025, '#F4F0E4'); L.stroke([(cx, base - h * 0.62), (cx, base - h * 0.64)], '#1A1A1A', 2); L.tag('clock in the gable')
    L.rect(cx - w * 0.04, base - h * 0.3, cx + w * 0.04, base, '#3A2A20', rough=0); L.tag('main entrance pavilion')
    L.tag('wooden Ellis Island station, 1892')


def pier(L, x0, x1, y, rng, snow=True):
    L.rect(x0, y - 18, x1, y, '#7A6A58', grad=0.3, light=LT, rough=0)
    for x in np.arange(x0, x1, 40): L.rect(x - 5, y, x + 5, y + 60, '#4A3E34', rough=0)
    for x in np.arange(x0, x1, 120): L.rect(x - 8, y - 46, x + 8, y - 18, '#5A4A3A', rough=0); L.ellipse(x, y - 46, 10, 5, '#5A4A3A')
    if snow: L.stroke([(x0, y - 18), (x1, y - 18)], '#F4F6F8', 5, alpha=0.8)
    L.tag('timber pier and bollards')


def steamship(L, x, base, s, rng, smoke=True, facing=1, name=True):
    """1890s transatlantic steamer (the Nevada): black hull with a red waterline, white deckhouse, one tall black-topped
    funnel, two masts with rigging, rows of portholes, a lifeboat line."""
    f = facing; k = s / 100; X = lambda a: x + a * k * f
    L.poly([(X(-320), base - 60 * k), (X(300), base - 66 * k), (X(340), base - 90 * k), (X(310), base - 5 * k), (X(-300), base)], '#1E1E22', grad=0.35, light=LT, smooth=False)
    L.stroke([(X(-305), base - 6 * k), (X(310), base - 10 * k)], '#8A2A20', 6 * k)
    for j in range(22): L.ellipse(X(-280 + j * 26), base - 40 * k, 3 * k, 3 * k, '#E8E0C8')
    L.rect(min(X(-150), X(150)), base - 96 * k, max(X(-150), X(150)), base - 62 * k, '#F2EEE4', grad=0.3, light=LT, rough=0)
    for j in range(12): L.rect(min(X(-140 + j * 24), X(-128 + j * 24)), base - 88 * k, max(X(-140 + j * 24), X(-128 + j * 24)), base - 76 * k, '#3A4658', rough=0)
    for j in range(5): L.poly(ell_pts(X(-120 + j * 60), base - 102 * k, 18 * k, 6 * k, 0, 10), '#F2EEE4', grad=0.3, light=LT)
    L.tag('lifeboats')
    L.rect(min(X(-10), X(30)), base - 210 * k, max(X(-10), X(30)), base - 96 * k, '#E8C890', grad=0.35, light=LT, rough=0); L.rect(min(X(-10), X(30)), base - 210 * k, max(X(-10), X(30)), base - 184 * k, '#1A1A1A', rough=0); L.tag('funnel')
    for mx in (-220, 200):
        L.stroke([(X(mx), base - 62 * k), (X(mx), base - 260 * k)], '#3A2E24', 4 * k); L.stroke([(X(mx) - 40 * k, base - 210 * k), (X(mx) + 40 * k, base - 210 * k)], '#3A2E24', 3 * k)
        for d in (-1, 1): L.stroke([(X(mx), base - 255 * k), (X(mx + d * 120), base - 64 * k)], '#3A2E24', 1, alpha=0.7)
    L.stroke([(X(-220), base - 255 * k), (X(200), base - 255 * k)], '#3A2E24', 1, alpha=0.6); L.tag('masts and rigging')
    if smoke:
        for j in range(9): L.poly(ell_pts(X(10) - j * 34 * k * f, base - 230 * k - j * 18 * k, (24 + j * 8) * k, (16 + j * 5) * k, 0, 14, 0.25, rng), mix('#3A3A40', '#B8B8C0', j / 9), grad=0.3, light=LT, alpha=0.85)
        L.tag('coal smoke')
    L.tag('steamship Nevada')


def barge(L, x, base, s, rng):
    k = s / 100
    L.poly([(x - 260 * k, base - 30 * k), (x + 260 * k, base - 30 * k), (x + 240 * k, base), (x - 240 * k, base)], '#3A3E44', grad=0.35, light=LT, smooth=False)
    L.rect(x - 200 * k, base - 90 * k, x + 200 * k, base - 30 * k, '#C8C0B0', grad=0.3, light=LT, rough=0); L.poly([(x - 210 * k, base - 90 * k), (x + 210 * k, base - 90 * k), (x + 200 * k, base - 100 * k), (x - 200 * k, base - 100 * k)], '#6A5A4A', smooth=False)
    for j in range(10): L.rect(x - 180 * k + j * 38 * k, base - 80 * k, x - 160 * k + j * 38 * k, base - 56 * k, '#3A4658', rough=0)
    L.tag('ferry barge')


def snowfall(L, W, H, rng, n=300):
    for _ in range(n): r = rng.uniform(1, 3.5); L.ellipse(rng.uniform(0, W), rng.uniform(0, H), r, r, '#FFFFFF', alpha=rng.uniform(0.4, 0.9))
    L.tag('falling snow')


def registry_room(L, W, H, rng):
    """Inside the 1892 wooden station: a lofty timber hall with exposed trusses, high clerestory windows, iron
    railings dividing the lines, benches, flags, a big wall clock."""
    L.rect(0, 0, W, H * 0.7, '#D8C098', grad=0.35, light=LT, rough=0, mottle=0.08)
    for k in range(int(W / 14)): L.stroke([(k * 14, H * 0.25), (k * 14, H * 0.7)], '#B89A70', 1.2, alpha=0.5)
    L.tag('pine-boarded walls')
    for j in range(6):
        tx = j * W / 5; L.stroke([(tx - W * 0.12, H * 0.22), (tx, 0), (tx + W * 0.12, H * 0.22)], '#7A5A3A', 14); L.stroke([(tx - W * 0.12, H * 0.22), (tx + W * 0.12, H * 0.22)], '#7A5A3A', 12); L.stroke([(tx, 0), (tx, H * 0.22)], '#7A5A3A', 8)
    L.tag('exposed roof trusses')
    for j in range(8): wx = 40 + j * W / 8; L.poly([(wx, H * 0.36), (wx, H * 0.26), (wx + 40, H * 0.22), (wx + 80, H * 0.26), (wx + 80, H * 0.36)], '#C8D8E8', smooth=False); L.stroke([(wx + 40, H * 0.22), (wx + 40, H * 0.36)], '#F2EEE4', 3)
    L.tag('high arched windows')
    L.poly(ell_pts(W * 0.5, H * 0.42, 70, 70, 0, 30), '#F4F0E4', grad=0.3, light=LT); L.stroke([(W * 0.5 + np.cos(a) * 70, H * 0.42 + np.sin(a) * 70) for a in np.linspace(0, 6.3, 40)], '#5A3A22', 10)
    L.stroke([(W * 0.5, H * 0.42), (W * 0.5, H * 0.42 - 50)], '#1A1A1A', 5); L.stroke([(W * 0.5, H * 0.42), (W * 0.5 + 36, H * 0.42)], '#1A1A1A', 6); L.tag('big wall clock')
    for d in (0.18, 0.82):
        fx = W * d; L.stroke([(fx, H * 0.36), (fx + 20, H * 0.48)], '#5A4A3A', 4)
        for j in range(7): L.poly([(fx + 20, H * 0.48 + j * 8), (fx + 160, H * 0.5 + j * 8), (fx + 160, H * 0.5 + (j + 1) * 8), (fx + 20, H * 0.48 + (j + 1) * 8)], '#C9302C' if j % 2 == 0 else '#F2EEE4', smooth=False)
        L.rect(fx + 20, H * 0.48, fx + 80, H * 0.48 + 30, '#2E3A7A', rough=0)
    L.tag('hanging flags')
    L.rect(0, H * 0.7, W, H, '#9A7A54', rough=0)
    for k in range(40): y = H * 0.7 + (k / 40) ** 1.4 * H * 0.3; L.stroke([(0, y), (W, y)], '#7A5A3A', 1.2, alpha=0.6)
    L.tag('worn floorboards')
    for j in range(5):
        y = H * (0.72 + j * 0.055); L.stroke([(W * 0.02, y), (W * 0.98, y - 10)], '#5A5A60', 5)
        for x in np.arange(W * 0.02, W * 0.98, 60): L.stroke([(x, y), (x, y + 40)], '#5A5A60', 3)
    L.tag('iron railings dividing the lines')


def inspector_desk(L, x, base, s, rng):
    L.rect(x - s * 0.6, base - s * 0.45, x + s * 0.6, base, '#6A4A2E', grad=0.35, light=LT, rough=0); L.rect(x - s * 0.65, base - s * 0.5, x + s * 0.65, base - s * 0.45, '#8A6A48', rough=0)
    L.rect(x - s * 0.4, base - s * 0.62, x + s * 0.1, base - s * 0.5, '#E8DCC0', grad=0.2, light=LT, rough=0); [L.stroke([(x - s * 0.38, base - s * (0.6 - j * 0.02)), (x + s * 0.08, base - s * (0.6 - j * 0.02))], '#5A5A6A', 1.5) for j in range(5)]; L.tag('open ship manifest ledger')
    L.rect(x + s * 0.2, base - s * 0.58, x + s * 0.3, base - s * 0.5, '#1A1A1A', rough=0); L.stroke([(x + s * 0.25, base - s * 0.58), (x + s * 0.32, base - s * 0.7)], '#1A1A1A', 2); L.tag('inkwell and pen')
    L.poly(ell_pts(x + s * 0.45, base - s * 0.52, s * 0.08, s * 0.03, 0, 12), '#B8A060', grad=0.3, light=LT); L.tag('brass bell'); L.tag("inspector's desk")


def gold_coin(L, cx, cy, r, rng):
    """1890s $10 gold eagle: rim with reeding, Liberty head in profile, stars, the eagle hinted as a second disc."""
    L.poly(ell_pts(cx + r * 0.08, cy + r * 0.1, r, r * 0.96, 0, 40), '#5A4020', alpha=0.4)
    L.poly(ell_pts(cx, cy, r, r, 0, 48), '#E8B840', grad=0.5, light=LT)
    for a in np.linspace(0, 6.28, 90, endpoint=False): L.stroke([(cx + np.cos(a) * r * 0.94, cy + np.sin(a) * r * 0.94), (cx + np.cos(a) * r, cy + np.sin(a) * r)], '#B8882A', 1.2)
    L.stroke([(cx + np.cos(a) * r * 0.86, cy + np.sin(a) * r * 0.86) for a in np.linspace(0, 6.3, 50)], '#C89A30', r * 0.03)
    for a in np.linspace(-2.6, -0.5, 7): L.poly(ell_pts(cx + np.cos(a) * r * 0.75, cy + np.sin(a) * r * 0.75, r * 0.035, r * 0.035, 0, 5), '#F8E090')   # stars
    prof = [(cx - r * 0.1, cy - r * 0.5), (cx + r * 0.2, cy - r * 0.45), (cx + r * 0.32, cy - r * 0.2), (cx + r * 0.4, cy - r * 0.05), (cx + r * 0.3, cy + r * 0.05), (cx + r * 0.34, cy + r * 0.15), (cx + r * 0.25, cy + r * 0.3), (cx + r * 0.1, cy + r * 0.45), (cx - r * 0.35, cy + r * 0.45), (cx - r * 0.4, cy - r * 0.1)]
    L.poly(prof, '#D8A830', grad=0.5, light=LT); L.stroke(prof, '#F8E090', r * 0.02, alpha=0.8)
    L.poly([(cx - r * 0.3, cy - r * 0.42), (cx + r * 0.1, cy - r * 0.62), (cx + r * 0.25, cy - r * 0.45), (cx - r * 0.1, cy - r * 0.38)], '#C89A30', grad=0.4, light=LT); L.tag('coronet')
    for k in range(5): L.rect(cx - r * 0.4 + k * r * 0.17, cy + r * 0.62, cx - r * 0.3 + k * r * 0.17, cy + r * 0.72, '#B8882A', rough=0)   # date digits (abstract)
    L.poly([(cx - r * 0.5, cy - r * 0.7), (cx - r * 0.2, cy - r * 0.85), (cx - r * 0.3, cy - r * 0.6)], '#FFF8D0', alpha=0.7); L.glow(cx - r * 0.3, cy - r * 0.6, r * 0.6, '#FFF0B0', 0.4)
    L.tag('$10 gold coin')


def texas_plain(L, W, y0, y1, rng):
    L.rect(0, y0, W, y1, '#C8A870', grad=0.3, light=LT, rough=0, mottle=0.15)
    for _ in range(160): x, y = rng.uniform(0, W), rng.uniform(y0, y1); L.stroke([(x, y), (x + rng.uniform(-3, 3), y - rng.uniform(4, 14))], rng.choice(['#A89050', '#8A7A40', '#C8B070']), 1.5, alpha=0.7)
    for _ in range(8): x = rng.uniform(0, W); L.poly(ell_pts(x, y0 + rng.uniform(10, 60), rng.uniform(30, 60), rng.uniform(16, 26), 0, 12, 0.3, rng), '#7A8A4A', grad=0.35, light=LT)
    L.tag('dry Texas grassland'); L.tag('mesquite scrub')


def windpump(L, x, base, h):
    for d in (-1, 1): L.stroke([(x + d * h * 0.1, base), (x + d * h * 0.015, base - h)], '#6A6A70', 2)
    for k in range(4): y = base - h * (0.2 + k * 0.2); L.stroke([(x - h * 0.1 * (1 - k * 0.2), y), (x + h * 0.1 * (1 - k * 0.2), y)], '#6A6A70', 1.5)
    for k in range(12): a = k * np.pi / 6; L.stroke([(x, base - h), (x + np.cos(a) * h * 0.18, base - h + np.sin(a) * h * 0.18)], '#8A8A90', 2.5)
    L.poly([(x, base - h), (x - h * 0.25, base - h * 1.02), (x - h * 0.25, base - h * 0.95)], '#C9302C'); L.tag('windpump')


def headstone(L, x, base, s, rng, flowers=True):
    L.poly([(x - s * 0.3, base), (x - s * 0.3, base - s * 0.75), (x - s * 0.2, base - s * 0.92), (x, base - s), (x + s * 0.2, base - s * 0.92), (x + s * 0.3, base - s * 0.75), (x + s * 0.3, base)], '#B8B4AC', grad=0.4, light=LT, mottle=0.2)
    L.stroke([(x - s * 0.05, base - s * 0.85), (x + s * 0.05, base - s * 0.85)], '#8A8680', s * 0.02); L.stroke([(x, base - s * 0.9), (x, base - s * 0.72)], '#8A8680', s * 0.02)
    for k in range(5): L.rect(x - s * 0.2, base - s * (0.6 - k * 0.08), x + s * (0.2 - (k % 2) * 0.08), base - s * (0.57 - k * 0.08), '#7A7670', rough=0)   # inscription lines (no legible text)
    for _ in range(14): L.ellipse(x + rng.uniform(-s * 0.28, s * 0.28), base - rng.uniform(0, s * 0.8), s * 0.02, s * 0.015, '#8A9A5A', alpha=0.5)   # lichen
    L.poly([(x - s * 0.36, base), (x + s * 0.36, base), (x + s * 0.34, base + s * 0.05), (x - s * 0.34, base + s * 0.05)], '#9A968E', smooth=False)
    if flowers:
        for j in range(5): fx = x - s * 0.15 + j * s * 0.08; L.stroke([(fx, base + s * 0.02), (fx + s * 0.02, base - s * 0.12)], '#4A7A3A', 2); L.ellipse(fx + s * 0.02, base - s * 0.13, s * 0.025, s * 0.025, rng.choice(['#E8C04A', '#C9302C', '#8A4AA0']))
        L.tag('wildflowers at the grave')
    L.tag('weathered headstone')


def archive(L, W, H, rng):
    """2006 records room: grey steel shelving of ledgers and boxes, fluorescent strip lights, a microfilm reader glow."""
    L.rect(0, 0, W, H, '#D8D8D0', grad=0.35, light=LT, rough=0)
    for j in range(3): L.rect(W * (0.1 + j * 0.3), 30, W * (0.28 + j * 0.3), 46, '#F8FAF8', rough=0); L.glow(W * (0.19 + j * 0.3), 50, 160, '#F0F8FF', 0.3)
    L.tag('fluorescent strip lights')
    for col in range(5):
        x0 = 40 + col * W / 5
        for r in range(6):
            y = 140 + r * (H * 0.55 / 6); L.rect(x0, y + H * 0.08, x0 + W / 5 - 40, y + H * 0.085, '#8A8E94', rough=0)
            xx = x0 + 6
            while xx < x0 + W / 5 - 50:
                bw = rng.uniform(16, 30); c = rng.choice(['#5A3A2A', '#7A2A2A', '#2A3A5A', '#3A5A3A', '#C8B898', '#8A6A48'])
                L.rect(xx, y + H * 0.08 - rng.uniform(H * 0.05, H * 0.075), xx + bw, y + H * 0.08, c, grad=0.3, light=LT, rough=0); xx += bw + 2
        L.stroke([(x0, 130), (x0, H * 0.72)], '#7A7E84', 6); L.stroke([(x0 + W / 5 - 40, 130), (x0 + W / 5 - 40, H * 0.72)], '#7A7E84', 6)
    L.tag('steel shelving of old ledgers'); L.tag('archive boxes')
    L.rect(0, H * 0.72, W, H, '#8A8A86', grad=0.3, light=LT, rough=0); [L.stroke([(0, y), (W, y)], '#7A7A76', 1.2, alpha=0.5) for y in np.arange(H * 0.72, H, 40)]; L.tag('linoleum floor')


def microfilm(L, x, base, s, rng):
    L.rect(x - s * 0.5, base - s * 0.2, x + s * 0.5, base, '#C8C8C0', grad=0.3, light=LT, rough=0)
    L.poly([(x - s * 0.42, base - s * 0.2), (x - s * 0.36, base - s * 0.95), (x + s * 0.36, base - s * 0.95), (x + s * 0.42, base - s * 0.2)], '#D8D8D0', grad=0.35, light=LT, smooth=False)
    L.rect(x - s * 0.3, base - s * 0.86, x + s * 0.3, base - s * 0.3, '#2A3A30', rough=0)
    L.rect(x - s * 0.26, base - s * 0.82, x + s * 0.26, base - s * 0.34, '#E8F0D8', rough=0)
    for j in range(10): L.stroke([(x - s * 0.24, base - s * (0.78 - j * 0.04)), (x + s * (0.22 - (j % 3) * 0.05), base - s * (0.78 - j * 0.04))], '#5A6A5A', 2)
    L.rect(x - s * 0.1, base - s * 0.62, x + s * 0.1, base - s * 0.56, '#E8C04A', rough=0, alpha=0.6); L.glow(x, base - s * 0.58, s * 0.5, '#E8F8D0', 0.35)
    for d in (-1, 1): L.ellipse(x + d * s * 0.3, base - s * 0.1, s * 0.06, s * 0.06, '#3A3A40'); L.ellipse(x + d * s * 0.3, base - s * 0.1, s * 0.02, s * 0.02, '#B8B8B0')
    L.tag('microfilm reader showing the 1892 manifest')


def tenements(L, x0, x1, base, h, rng, laundry=True):
    """Lower East Side walk-ups: brick fronts, iron fire escapes zig-zagging down, shop awnings at street level,
    painted signs, washing lines strung across."""
    n = max(2, int((x1 - x0) / 260)); w = (x1 - x0) / n
    for k in range(n):
        x = x0 + k * w; hh = h * rng.uniform(0.85, 1.0); c = rng.choice([BRICK, '#9A4A3A', '#B8684A', '#8A4A3A'])
        L.rect(x, base - hh, x + w - 4, base, c, grad=0.3, light=LT, rough=0, mottle=0.12)
        for r in range(int(hh / 12)): L.stroke([(x, base - r * 12), (x + w - 4, base - r * 12)], BRICK_S, 1, alpha=0.35)
        L.rect(x - 4, base - hh - 14, x + w, base - hh, '#5A4A3A', rough=0)
        floors = 5; fh = hh * 0.82 / floors
        for f in range(floors):
            yb = base - hh * 0.18 - f * fh
            for c_ in range(3):
                wx = x + w * (0.12 + c_ * 0.28); L.rect(wx, yb - fh * 0.75, wx + w * 0.16, yb - fh * 0.15, '#2A3240' if rng.uniform() > 0.2 else '#E8D8A0', rough=0); L.rect(wx - 4, yb - fh * 0.8, wx + w * 0.16 + 4, yb - fh * 0.74, '#D8C8B0', rough=0)
            ex = x + w * 0.38; L.rect(ex - 10, yb - fh * 0.15, ex + w * 0.3, yb - fh * 0.1, '#2A2A2E', rough=0)
            for b in np.arange(ex - 10, ex + w * 0.3, 8): L.stroke([(b, yb - fh * 0.1), (b, yb - fh * 0.32)], '#2A2A2E', 1.5)
            L.stroke([(ex - 10, yb - fh * 0.32), (ex + w * 0.3, yb - fh * 0.32)], '#2A2A2E', 2)
            if f > 0: L.stroke([(ex + w * 0.25, yb - fh * 0.1), (ex, yb + fh * 0.88)], '#2A2A2E', 3)
        L.rect(x + 8, base - hh * 0.18, x + w - 12, base, '#3A3A40', rough=0)
        aw = rng.choice(['#2E6A4A', '#8A2A2A', '#2E4A7A']); [L.poly([(x + 8 + j * (w - 20) / 6, base - hh * 0.18), (x + 8 + (j + 1) * (w - 20) / 6, base - hh * 0.18), (x + 14 + (j + 1) * (w - 20) / 6, base - hh * 0.11), (x + 14 + j * (w - 20) / 6, base - hh * 0.11)], aw if j % 2 else '#F2EEE4', smooth=False) for j in range(6)]
        L.rect(x + 20, base - hh * 0.24, x + w - 24, base - hh * 0.19, '#E8DCC0', rough=0); [L.rect(x + 30 + j * (w - 60) / 7, base - hh * 0.235, x + 30 + j * (w - 60) / 7 + (w - 60) / 10, base - hh * 0.2, '#3A2A2A', rough=0) for j in range(7)]
    L.tag('brick tenements'); L.tag('iron fire escapes'); L.tag('shop awnings and painted signs')
    if laundry:
        for j in range(3):
            y = base - h * (0.45 + j * 0.15); pts = [(x0 + (x1 - x0) * t, y + 30 * 4 * t * (1 - t)) for t in np.linspace(0, 1, 30)]
            L.stroke(pts, '#3A3A3A', 1.5)
            for t in np.linspace(0.05, 0.95, 12): px, py = x0 + (x1 - x0) * t, y + 30 * 4 * t * (1 - t); L.rect(px - 10, py, px + 10, py + rng.uniform(20, 40), rng.choice(['#F2EEE4', '#C8D8E8', '#E8C0B0', '#D8D0B8']), rough=0)
        L.tag('washing lines across the street')


def pushcart(L, x, base, s, rng, goods='fruit'):
    L.rect(x - s * 0.5, base - s * 0.45, x + s * 0.5, base - s * 0.3, '#8A6A48', grad=0.3, light=LT, rough=0)
    for d in (-0.4, 0.4): L.ellipse(x + d * s, base - s * 0.15, s * 0.15, s * 0.15, '#3A2A1E'); L.ellipse(x + d * s, base - s * 0.15, s * 0.05, s * 0.05, '#8A6A48')
    L.stroke([(x + s * 0.5, base - s * 0.38), (x + s * 0.9, base - s * 0.55)], '#6A5038', s * 0.03)
    for _ in range(14): L.poly(ell_pts(x + rng.uniform(-s * 0.42, s * 0.42), base - s * 0.48 - rng.uniform(0, s * 0.1), s * 0.06, s * 0.055, 0, 10), rng.choice(['#C9302C', '#E8C04A', '#5A9A3A', '#E88A3A'] if goods == 'fruit' else ['#E8DCC0', '#C8B898', '#8A6A48']), grad=0.4, light=LT)
    L.tag('pushcart of ' + ('apples and pears' if goods == 'fruit' else 'bread and pretzels'))
