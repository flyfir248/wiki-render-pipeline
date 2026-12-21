"""Lake Natron environment library (Level-2): blood-red soda lake, trona crust, Ol Doinyo Lengai, calcified birds,
lesser flamingos (standing, feeding, flying, landing, chicks, nest mounds), jackal, fish eagle.
Palette: hazy apricot sky, crimson / orange / pink water, chalk-white trona, grey soda mud, flamingo pinks."""
import numpy as np
from illus import *
from figure2 import tube

LT = (0.6, -0.8)
TRONA, TRONA_S = '#F2ECE0', '#C8BCAA'
MUD, MUD_S = '#8A7E72', '#5E544A'
LAKE = ['#B8282A', '#D84A2A', '#E87A3A', '#E8A0A0']
PINK, PINK_D, PINK_L = '#F08AA0', '#D04A6A', '#FFC8D0'
STONE, STONE_S = '#E8E2D6', '#B8AEA0'


def sky(L, W, y1, rng, mode='haze'):
    top, bot = {'haze': ('#8AA8C8', '#F4DCC4'), 'hot': ('#C8D8E8', '#FFF4E4'), 'gold': ('#7A8AB8', '#F8C890'), 'grey': ('#9AA0A8', '#E4DCD4')}[mode]
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(100, y1 * 0.6), rng.uniform(260, 520)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy + rng.uniform(-w * 0.03, w * 0.03), w * 0.3, w * 0.05, 0, 16, 0.2, rng), '#FFF4EA' if mode != 'grey' else '#C8C8CC', grad=0.3, light=LT, alpha=0.55)
    if mode == 'hot': L.glow(W * 0.7, 60, 560, '#FFFFFF', 0.7); L.tag('white-hot sky')
    if mode == 'gold': L.glow(W * 0.3, y1 * 0.9, 500, '#FFC870', 0.6); L.tag('golden light')
    L.tag('hazy sky')


def volcano(L, x, base, w, h, rng, col='#7A6A72', snow=True):
    pts = [(x - w, base), (x - w * 0.25, base - h * 0.92), (x - w * 0.08, base - h), (x + w * 0.1, base - h), (x + w * 0.28, base - h * 0.9), (x + w, base)]
    L.poly(pts, col, grad=0.35, light=LT, mottle=0.08)
    for k in range(12): t = rng.uniform(-0.8, 0.8); L.stroke([(x + t * w * 0.12, base - h * 0.97), (x + t * w * 0.9, base)], shade(col, 0.15) if k % 2 else light(col, 0.12), 3, 8, alpha=0.45)   # radial gullies
    if snow:   # white natrocarbonatite ash streaks near the summit (the 'snow' of Ol Doinyo Lengai)
        for k in range(9): t = rng.uniform(-0.6, 0.6); L.stroke([(x + t * w * 0.12, base - h * 0.98), (x + t * w * 0.4, base - h * (0.62 + rng.uniform(0, 0.15)))], '#ECE6DC', 6, 2, alpha=0.8)
    L.poly(ell_pts(x, base - h - 30, w * 0.1, 26, 0, 12), '#D8D0C8', alpha=0.5)   # summit steam
    L.tag('Ol Doinyo Lengai volcano')


def escarpment(L, W, y, h, rng, col='#8A7A70'):
    pts = [(-20, y + h)] + [(x, y + rng.uniform(0, h * 0.4) + (x / W) * h * 0.3) for x in np.linspace(0, W, 18)] + [(W + 20, y + h)]
    L.poly(pts, col, grad=0.25, light=LT, mottle=0.1); L.tag('Rift Valley escarpment')


def lake(L, W, y0, y1, rng, swirl=1.0, pal=LAKE, reflect=None):
    for k in range(16): L.rect(0, y0 + (y1 - y0) * k / 16, W, y0 + (y1 - y0) * (k + 1) / 16 + 3, mix(pal[3], pal[0], (k / 15) ** 0.8), rough=0, grad=0.0, mottle=0.1)
    for _ in range(int(90 * swirl)):   # algal swirls and soda slicks, flattened by perspective
        y = rng.uniform(y0, y1); s = 0.2 + (y - y0) / (y1 - y0); x = rng.uniform(-100, W + 100)
        L.poly(ell_pts(x, y, rng.uniform(60, 220) * s, rng.uniform(4, 16) * s, rng.uniform(-0.1, 0.1), 16, 0.3, rng), rng.choice(pal + ['#F4C8B0']), alpha=0.55)
    for _ in range(50): y = rng.uniform(y0, y1); x = rng.uniform(0, W); L.stroke([(x, y), (x + rng.uniform(30, 120), y)], '#FFE8E0', 1.2, alpha=0.4)   # ripple glints
    if reflect: L.poly(ell_pts(*reflect, 30, 0, 14), '#FFF0E0', alpha=0.3)
    L.tag('red lake'); L.tag('soda swirls')


def crust(L, W, y0, y1, rng, col=TRONA, cells=True):
    L.rect(0, y0, W, y1, col, grad=0.2, light=LT, rough=0, mottle=0.12)
    if cells:   # polygonal trona plates with raised ridges, perspective-scaled
        for _ in range(int(W * (y1 - y0) / 4000)):
            y = rng.uniform(y0, y1); s = 6 + (y - y0) / max(1, (y1 - y0)) * 70; x = rng.uniform(0, W)
            pts = ell_pts(x, y, s, s * 0.35, 0, 6, 0.3, rng); L.stroke(pts + [pts[0]], TRONA_S, max(1, s * 0.05), alpha=0.6)
            L.stroke(pts[:3], '#FFFFFF', max(1, s * 0.04), alpha=0.6)
    for _ in range(int(W / 60)): y = rng.uniform(y0, y1); L.poly(ell_pts(rng.uniform(0, W), y, rng.uniform(20, 80) * (0.3 + (y - y0) / (y1 - y0 + 1)), rng.uniform(4, 10), 0, 12, 0.3, rng), rng.choice(['#E86A4A', '#D84A4A', '#F0A080']), alpha=0.55)   # red brine pools in the crust
    L.tag('salt crust'); L.tag('white trona crust')


def soda_mud(L, x0, y0, x1, y1, rng):
    top = [(x, y0 + 18 * np.sin(x / 90) + rng.uniform(-8, 8)) for x in np.linspace(x0, x1, 22)]
    bot = [(x, y1 - 14 * np.sin(x / 70 + 1) + rng.uniform(-6, 6)) for x in np.linspace(x1, x0, 22)]
    L.poly(top + bot, MUD, grad=0.3, light=LT, mottle=0.14)
    for _ in range(int((x1 - x0) * (y1 - y0) / 3000)):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); s = rng.uniform(20, 50)
        pts = ell_pts(x, y, s, s * 0.45, 0, 6, 0.35, rng); L.stroke(pts + [pts[0]], MUD_S, 2, alpha=0.7)   # desiccation cracks
    for _ in range(30): L.ellipse(rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(3, 8), rng.uniform(2, 4), '#F2ECE0', alpha=0.7)   # soda efflorescence
    L.tag('cracked soda mud')


def reeds(L, x, base, h, rng, n=9, col='#B8A882'):
    for _ in range(n):
        a = rng.uniform(-0.35, 0.35); hh = h * rng.uniform(0.6, 1.0); tip = (x + np.sin(a) * hh + rng.uniform(-6, 6), base - np.cos(a) * hh)
        L.stroke([(x + rng.uniform(-10, 10), base), ((x + tip[0]) / 2, (base + tip[1]) / 2 + 4), tip], col, max(1.5, h * 0.02), 1)
        if rng.random() < 0.4: L.stroke([tip, (tip[0] + rng.uniform(-14, 14), tip[1] + rng.uniform(4, 20))], shade(col, 0.2), max(1, h * 0.012))
    L.tag('dead reeds')


def salt_pillar(L, x, base, h, rng):
    pts = [(x - h * 0.22, base), (x - h * 0.16, base - h * 0.6), (x - h * 0.06, base - h), (x + h * 0.08, base - h * 0.95), (x + h * 0.18, base - h * 0.5), (x + h * 0.25, base)]
    L.poly(pts, TRONA, grad=0.45, light=LT, mottle=0.15); L.poly(pts[3:] + [(x, base)], TRONA_S, alpha=0.5)
    for k in range(4): L.stroke([(x - h * 0.18, base - h * (0.2 + k * 0.2)), (x + h * 0.2, base - h * (0.22 + k * 0.2))], TRONA_S, max(1, h * 0.03), alpha=0.6)
    L.tag('salt pillars')


def pebbles(L, x0, x1, y0, y1, rng, n=40, crusted=False):
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); s = rng.uniform(5, 16)
        c = rng.choice(['#6A6060', '#8A8078', '#A89A8A', '#4A4448'])
        L.poly(ell_pts(x, y, s, s * 0.6, 0, 8, 0.25, rng), c, grad=0.45, light=LT)
        if crusted: L.poly(ell_pts(x - s * 0.2, y - s * 0.2, s * 0.8, s * 0.4, 0, 8, 0.3, rng), TRONA, alpha=0.8)
    L.tag('crusted stones' if crusted else 'pale pebbles')


def branch(L, x, y, s, rng, ang=0.0, col='#D8D0C4'):
    c, sn = np.cos(ang), np.sin(ang); e = (x + c * s, y + sn * s)
    L.stroke([(x, y), e], col, s * 0.06, s * 0.03)
    for t in (0.3, 0.55, 0.8): p = (x + c * s * t, y + sn * s * t); a = ang + rng.choice([-0.7, 0.7]); L.stroke([p, (p[0] + np.cos(a) * s * 0.25, p[1] + np.sin(a) * s * 0.25)], col, s * 0.03, s * 0.012)
    L.stroke([(x, y - s * 0.02), e], '#FFFFFF', s * 0.015, alpha=0.5); L.tag('bleached branch')


def bone(L, x, y, s):
    L.stroke([(x - s, y), (x + s, y + s * 0.1)], STONE, s * 0.18, s * 0.14)
    for d in (-1, 1): L.ellipse(x + d * s * 1.02, y + s * 0.05 * (d + 1), s * 0.18, s * 0.22, STONE)
    L.tag('bleached bone')


def acacia(L, x, base, h, rng, col='#5A6A3A'):
    L.stroke([(x, base), (x + h * 0.05, base - h * 0.6)], '#3A2E26', h * 0.05, h * 0.03)
    for d in (-1, 1): L.stroke([(x + h * 0.05, base - h * 0.55), (x + d * h * 0.35, base - h * 0.85)], '#3A2E26', h * 0.025, h * 0.01)
    L.poly(ell_pts(x + h * 0.04, base - h * 0.9, h * 0.6, h * 0.12, 0, 20, 0.2, rng), col, grad=0.4, light=LT); L.poly(ell_pts(x + h * 0.04, base - h * 0.85, h * 0.55, h * 0.05, 0, 16), shade(col, 0.3), alpha=0.6)
    L.tag('thorn trees')


import cv2 as _cv2


def pitting(L, poly, n, size, rng, cols=None):
    """Mineral-crust pitting kept inside a silhouette."""
    pth = np.array(poly, np.float32).reshape(-1, 1, 2); xs = [p[0] for p in poly]; ys = [p[1] for p in poly]; cols = cols or [STONE_S, '#FFFFFF', '#D8C8B0', '#C8B8A0']
    for _ in range(n * 3):
        x, y = rng.uniform(min(xs), max(xs)), rng.uniform(min(ys), max(ys))
        if _cv2.pointPolygonTest(pth, (float(x), float(y)), False) > 0: L.ellipse(x, y, rng.uniform(0.4, 1.2) * size, rng.uniform(0.3, 0.8) * size, rng.choice(cols), alpha=0.55); n -= 1
        if n <= 0: break


# ---------------- birds ----------------
def flamingo(L, x, base, h, rng, pose='stand', stone=False, facing=1, col=PINK):
    """Lesser flamingo. pose: stand, feed (head down, filter-feeding), walk, fly, land (wings up, legs down)."""
    f = facing; u = h / 10
    body_c = STONE if stone else col; dark = STONE_S if stone else PINK_D; lite = '#FFFFFF' if stone else PINK_L
    P = lambda a, b: (x + a * u * f, base - b * u)
    if pose in ('fly', 'land'):
        by = 6.0; ang_up, ang_dn = (-1.2, 0.35) if pose == 'fly' else (-1.9, -1.5)
        def wing(sc, ang, col_):
            root = np.array(P(0.3, by + 0.2)); d = np.array([np.cos(ang) * f, np.sin(ang)]); n = np.array([-d[1], d[0]])
            ln = 5.2 * u * sc; tip = root + d * ln
            w = [tuple(root - n * u * 0.7), tuple(root + d * ln * 0.45 - n * u * 0.9), tuple(tip - n * u * 0.3), tuple(tip + n * u * 0.25), tuple(root + d * ln * 0.5 + n * u * 0.7), tuple(root + n * u * 0.6)]
            L.poly(w, col_, grad=0.35, light=LT)
            L.poly([tuple(root + d * ln * 0.5 - n * u * 0.85), w[2], w[3], tuple(root + d * ln * 0.55 + n * u * 0.65)], '#1E1A20' if not stone else STONE_S, alpha=0.95)   # black flight feathers
            L.poly([tuple(root - n * u * 0.5), tuple(root + d * ln * 0.4 - n * u * 0.6), tuple(root + d * ln * 0.42 + n * u * 0.4), tuple(root + n * u * 0.4)], '#E83A5A' if not stone else STONE, alpha=0.85)   # crimson coverts
            for k in range(5): p = root + d * ln * (0.55 + k * 0.09); L.stroke([tuple(p - n * u * 0.6), tuple(p + n * u * 0.5)], '#3A3238', max(1, u * 0.04), alpha=0.6)
        wing(0.85, ang_dn if pose == 'fly' else ang_up + 0.3, shade(body_c, 0.12))
        L.poly(ell_pts(*P(0, by), 1.8 * u, 0.7 * u, 0, 18), body_c, grad=0.4, light=LT)
        neck = [P(1.5, by + 0.2), P(3.6, by + 0.4 if pose == 'fly' else by + 1.8), P(5.2, by + 0.5 if pose == 'fly' else by + 2.8)]
        L.stroke(neck, body_c, u * 0.38, u * 0.28)
        hx, hy = neck[-1]; L.poly(ell_pts(hx, hy, u * 0.45, u * 0.35, 0, 12), body_c, grad=0.4, light=LT)
        L.poly([(hx + u * 0.3 * f, hy - u * 0.1), (hx + u * 1.0 * f, hy + u * 0.35), (hx + u * 0.75 * f, hy + u * 0.6), (hx + u * 0.25 * f, hy + u * 0.25)], '#2A1A1E' if not stone else STONE_S)
        L.ellipse(hx + u * 0.1 * f, hy - u * 0.05, u * 0.08, u * 0.08, '#E8C040')
        legs = [P(-1.4, by - 0.1), P(-5.0, by - 0.2)] if pose == 'fly' else [P(-0.2, by - 0.6), P(0.6, by - 4.2)]
        L.stroke(legs, '#E86A7A', u * 0.14); L.poly([(legs[1][0], legs[1][1] - u * 0.2), (legs[1][0] + u * 0.7 * f * (-1 if pose == 'fly' else 1), legs[1][1]), (legs[1][0], legs[1][1] + u * 0.25)], '#D85A6A')
        wing(1.0, ang_up, body_c)
        return
    # standing / feeding / walking
    hip = P(0, 6.2)
    for k, (kx, fx) in enumerate(((0.1, 0.0), (-0.2, -0.4 if pose != 'walk' else 1.2))):
        knee = P(kx + (0.5 if (pose == 'walk' and k) else 0), 3.2 if not (pose == 'stand' and k) else 4.4); ft = P(fx, 0)
        if pose == 'stand' and k: ft = P(-0.6, 4.0)   # one leg tucked up
        L.stroke([hip, knee, ft], '#E86A7A' if not stone else STONE_S, u * 0.13); L.ellipse(*knee, u * 0.13, u * 0.13, '#D85A6A' if not stone else STONE_S)
        if not (pose == 'stand' and k): L.poly([(ft[0] - u * 0.5, ft[1]), (ft[0] + u * 0.7, ft[1]), (ft[0] + u * 0.2, ft[1] - u * 0.2)], '#D85A6A' if not stone else STONE_S)
    body = ell_pts(*P(0, 6.9), 1.9 * u, 1.05 * u, -0.12 * f, 20)
    L.poly(body, body_c, grad=0.45, light=LT, mottle=0.1 if not stone else 0.2)
    L.poly([P(-0.6, 7.4), P(-2.2, 6.6), P(-1.7, 6.0), P(-0.5, 6.3)], '#1E1A20' if not stone else STONE_S, alpha=0.85)   # black tail tips
    L.poly([P(0.2, 7.6), P(-1.6, 7.0), P(-1.2, 6.4), P(0.4, 6.6)], '#E83A5A' if not stone else lite, alpha=0.7)   # crimson wing coverts
    if pose == 'feed':
        neck = [P(1.5, 7.3), P(2.8, 8.4), P(3.4, 6.0), P(3.1, 2.0)]; hx, hy = neck[-1]
    else:
        neck = [P(1.5, 7.3), P(2.2, 9.2), P(1.5, 11.0), P(2.2, 12.6)]; hx, hy = neck[-1]
    L.stroke(neck, body_c, u * 0.42, u * 0.3); L.stroke([(p[0] + u * 0.08 * f, p[1] - u * 0.05) for p in neck], lite, u * 0.1, u * 0.05, alpha=0.6)
    L.poly(ell_pts(hx, hy, u * 0.5, u * 0.38, 0, 12), body_c, grad=0.4, light=LT)
    if pose == 'feed': bill = [(hx + u * 0.1 * f, hy + u * 0.2), (hx - u * 0.6 * f, hy + u * 0.9), (hx - u * 0.2 * f, hy + u * 1.0), (hx + u * 0.35 * f, hy + u * 0.3)]
    else: bill = [(hx + u * 0.3 * f, hy - u * 0.1), (hx + u * 1.05 * f, hy + u * 0.3), (hx + u * 0.85 * f, hy + u * 0.7), (hx + u * 0.3 * f, hy + u * 0.3)]
    L.poly(bill, '#2A1A1E' if not stone else STONE_S); L.poly(bill[:2] + [((bill[0][0] + bill[1][0]) / 2, (bill[0][1] + bill[1][1]) / 2 + u * 0.12)], '#C83A5A' if not stone else STONE, alpha=0.8)
    L.ellipse(hx + u * 0.12 * f, hy - u * 0.08, u * 0.09, u * 0.09, '#E8C040' if not stone else STONE_S); L.ellipse(hx + u * 0.14 * f, hy - u * 0.08, u * 0.04, u * 0.04, '#1A1A1A')
    outline(L, body, max(1, u * 0.05), alpha=0.45)
    if stone:
        pitting(L, body, int(h / 3), u * 0.1, rng); L.stroke(neck, STONE_S, u * 0.08, u * 0.05, alpha=0.4)


def chick(L, x, base, h, rng, col='#9A9894'):
    u = h / 4
    for d in (-0.2, 0.25): L.stroke([(x + d * u, base - u * 1.4), (x + d * u * 1.2, base)], '#5A5458', u * 0.12)
    L.poly(ell_pts(x, base - u * 2.0, u * 1.0, u * 0.75, 0, 18, 0.15, rng), col, grad=0.45, light=LT, mottle=0.2)
    for _ in range(int(h)): L.stroke([(x + rng.uniform(-0.9, 0.9) * u, base - rng.uniform(1.4, 2.7) * u), (x + rng.uniform(-0.9, 0.9) * u, base - rng.uniform(1.4, 2.7) * u - u * 0.06)], light(col, 0.3), max(1, u * 0.03), alpha=0.4)   # down fluff
    L.poly(ell_pts(x + u * 0.8, base - u * 3.0, u * 0.45, u * 0.4, 0, 12), col, grad=0.4, light=LT); L.stroke([(x + u * 0.4, base - u * 2.5), (x + u * 0.75, base - u * 2.9)], col, u * 0.35)
    L.poly([(x + u * 1.1, base - u * 3.1), (x + u * 1.6, base - u * 2.9), (x + u * 1.15, base - u * 2.8)], '#3A3A40'); L.ellipse(x + u * 0.9, base - u * 3.1, u * 0.08, u * 0.08, '#1A1A1A')
    L.ellipse(x + u * 0.92, base - u * 3.12, u * 0.03, u * 0.03, '#FFFFFF')


def nest_mound(L, x, base, s, rng, egg=False):
    L.poly([(x - s, base), (x - s * 0.6, base - s * 0.45), (x + s * 0.6, base - s * 0.45), (x + s, base)], MUD, grad=0.45, light=LT, mottle=0.15)
    L.poly(ell_pts(x, base - s * 0.45, s * 0.55, s * 0.12, 0, 14), MUD_S); [L.stroke([(x - s * 0.8 + k * s * 0.3, base - s * 0.05), (x - s * 0.6 + k * s * 0.25, base - s * 0.35)], MUD_S, max(1, s * 0.03), alpha=0.5) for k in range(6)]
    if egg: L.poly(ell_pts(x, base - s * 0.5, s * 0.2, s * 0.13, 0, 12), '#F4F0E8', grad=0.4, light=LT)
    L.tag('mud nest mounds')


def flock_far(L, x0, x1, y0, y1, rng, n=300, col=PINK):
    for _ in range(n):
        y = rng.uniform(y0, y1); s = 3 + (y - y0) / max(1, (y1 - y0)) * 12; x = rng.uniform(x0, x1)
        L.poly(ell_pts(x, y - s, s, s * 0.55, 0, 8), mix(col, '#FFFFFF', rng.uniform(0, 0.3)), grad=0.4, light=LT); L.stroke([(x + s * 0.6, y - s * 1.2), (x + s * 0.8, y - s * 2.6)], col, max(1, s * 0.25))
        L.stroke([(x, y - s * 0.6), (x, y + s * 0.8)], '#D85A6A', max(1, s * 0.12), alpha=0.7)
    L.tag('flamingo multitudes')


def flyers_far(L, W, H, rng, n=14, col=PINK):
    for _ in range(n):
        x, y, s = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(10, 24)
        L.stroke([(x - s * 2.5, y), (x + s * 2.5, y)], col, s * 0.35, s * 0.2); L.stroke([(x - s, y - s * 0.1), (x - s * 0.2, y - s * 1.0), (x + s * 0.3, y - s * 0.2)], col, s * 0.3)
        L.stroke([(x - s * 0.2, y - s * 1.0), (x + s * 0.1, y - s * 1.3)], '#1E1A20', s * 0.25); L.stroke([(x - s * 3.8, y + s * 0.05), (x - s * 2.5, y)], '#E86A7A', s * 0.1)
    L.tag('flamingos flying')


def stone_animal(L, kind, x, base, s, rng):
    """Calcified carcass posed on a ledge, chalky white with mineral crust, like the photographer's 'statues'."""
    if kind == 'bat':
        L.poly([(x, base - s * 0.9), (x - s * 0.7, base - s * 0.5), (x - s * 0.9, base - s * 0.1), (x - s * 0.4, base - s * 0.25), (x - s * 0.1, base), (x + s * 0.1, base), (x + s * 0.4, base - s * 0.25), (x + s * 0.9, base - s * 0.1), (x + s * 0.7, base - s * 0.5)], STONE, grad=0.45, light=LT, mottle=0.25)
        for d in (-1, 1): L.poly([(x + d * s * 0.08, base - s * 0.9), (x + d * s * 0.18, base - s * 1.1), (x + d * s * 0.2, base - s * 0.85)], STONE_S)
        L.tag('calcified bat')
    elif kind == 'swallow':
        L.poly(ell_pts(x, base - s * 0.35, s * 0.5, s * 0.28, -0.3, 14), STONE, grad=0.45, light=LT, mottle=0.25); L.poly(ell_pts(x + s * 0.45, base - s * 0.62, s * 0.2, s * 0.18, 0, 10), STONE, grad=0.4, light=LT)
        L.poly([(x - s * 0.4, base - s * 0.3), (x - s * 1.0, base - s * 0.1), (x - s * 0.9, base - s * 0.3)], STONE_S); L.poly([(x + s * 0.62, base - s * 0.66), (x + s * 0.8, base - s * 0.6), (x + s * 0.62, base - s * 0.58)], STONE_S)
        L.tag('calcified swallow')
    elif kind == 'dove':
        L.poly(ell_pts(x, base - s * 0.4, s * 0.6, s * 0.38, 0, 16), STONE, grad=0.45, light=LT, mottle=0.25); L.poly(ell_pts(x + s * 0.55, base - s * 0.78, s * 0.24, s * 0.22, 0, 12), STONE, grad=0.4, light=LT)
        L.poly([(x - s * 0.5, base - s * 0.4), (x - s * 1.0, base - s * 0.5), (x - s * 0.95, base - s * 0.25)], STONE_S); L.tag('crusted dove')
    pitting(L, ell_pts(x, base - s * 0.4, s * 0.6, s * 0.35, 0, 16), int(s / 3), s * 0.03, rng)
    L.poly(ell_pts(x, base + 2, s * 0.7, s * 0.06, 0, 12), '#2A1E3A', alpha=0.3)


def eagle_stone(L, x, base, h, rng):
    """Calcified African fish eagle, upright, wings folded, hooked beak: the hero statue."""
    u = h / 10
    P = lambda a, b: (x + a * u, base - b * u)
    L.poly([P(-0.8, 0), P(0.9, 0), P(1.1, 0.5), P(-1.0, 0.5)], '#6A6058', grad=0.4, light=LT)   # the rock it died on
    body = [P(-1.2, 1.2), P(-2.2, 3.6), P(-2.3, 6.4), P(-1.4, 7.6), P(0.2, 7.5), P(1.5, 6.4), P(1.7, 3.6), P(0.8, 1.0)]
    L.poly(body, STONE, grad=0.45, light=LT, mottle=0.22)
    L.poly([P(-1.6, 6.2), P(-2.4, 2.0), P(-2.0, 0.6), P(-1.2, 1.4), P(-1.0, 5.6)], STONE_S, grad=0.3, light=LT)   # folded wing edge
    for k in range(6): L.stroke([P(-1.8 + k * 0.08, 5.4 - k * 0.7), P(-0.6 + k * 0.1, 5.0 - k * 0.7)], shade(STONE, 0.18), u * 0.08, alpha=0.6)   # feather rows
    L.poly([P(-1.2, 0.9), P(-1.6, -0.4), P(-0.6, 0.6)], STONE_S)   # tail
    hd = ell_pts(*P(0.5, 8.3), 0.95 * u, 0.85 * u, 0.1, 18); L.poly(hd, STONE, grad=0.45, light=LT, mottle=0.2)
    L.poly([P(1.2, 8.75), P(2.3, 8.7), P(2.9, 8.1), P(2.8, 7.4), P(2.5, 7.6), P(2.3, 8.0), P(1.3, 7.9)], '#D4CCBE', grad=0.35, light=LT); outline(L, [P(1.2, 8.75), P(2.3, 8.7), P(2.9, 8.1), P(2.8, 7.4)], max(1.5, u * 0.05), closed=False, alpha=0.5)   # heavy hooked beak
    L.stroke([P(0.6, 9.0), P(1.4, 8.8)], STONE_S, u * 0.18, alpha=0.7)   # brow ridge
    L.ellipse(*P(0.9, 8.6), u * 0.22, u * 0.18, '#CFC6B8'); L.ellipse(*P(0.95, 8.6), u * 0.1, u * 0.08, '#8A8478')   # sealed eye
    for d in (-0.3, 0.4): L.stroke([P(d, 1.2), P(d + 0.1, 0.4)], STONE_S, u * 0.22); [L.stroke([P(d + 0.1, 0.45), P(d + 0.1 + t, 0.1)], STONE_S, u * 0.1) for t in (-0.4, 0.0, 0.4)]   # talons gripping
    pitting(L, body, int(h * 0.8), u * 0.09, rng); pitting(L, hd, int(h * 0.15), u * 0.07, rng)   # trona crust pitting
    outline(L, body, max(1.5, u * 0.06), alpha=0.5); outline(L, hd, max(1.5, u * 0.06), alpha=0.5)
    L.tag('calcified fish eagle')


def jackal(L, x, base, h, rng, facing=1):
    u = h / 6; f = facing; P = lambda a, b: (x + a * u * f, base - b * u); col = '#B8885A'; back = '#4A3E36'
    for lx, sh in ((-2.0, 0.3), (-1.6, 0), (1.6, 0.3), (2.0, 0)):
        c_ = shade(col, 0.2) if sh else col; up_ = P(lx, 3.4); kn = P(lx + (0.35 if lx < 0 else 0.1), 1.6); ft = P(lx + 0.1 + sh, 0.05)
        tube(L, up_, kn, u * (0.9 if lx < 0 else 0.6), u * 0.3, c_, bulge=0.1); tube(L, kn, ft, u * 0.3, u * 0.2, c_, bulge=0.02); L.poly(ell_pts(ft[0] + u * 0.15 * f, ft[1], u * 0.22, u * 0.1, 0, 8), shade(c_, 0.2))
    body = [P(-2.7, 3.4), P(-2.3, 4.4), P(0, 4.5), P(1.8, 4.6), P(2.7, 4.0), P(2.5, 2.6), P(1.4, 2.7), P(0, 3.0), P(-2.2, 2.9)]
    L.poly(body, col, grad=0.45, light=LT, mottle=0.12); [L.stroke([P(-2.2 + k * 0.3, 3.0), P(-2.1 + k * 0.3, 3.6)], shade(col, 0.2), u * 0.04, alpha=0.4) for k in range(14)]; L.poly([P(-2.4, 4.3), P(1.6, 4.6), P(2.0, 3.9), P(-2.0, 3.9)], back, alpha=0.85)   # black saddle
    L.poly([P(-2.5, 3.9), P(-3.8, 2.6), P(-4.0, 1.8), P(-3.4, 2.2), P(-2.5, 3.2)], col, grad=0.4, light=LT); L.poly(ell_pts(*P(-3.8, 1.9), 0.2 * u, 0.25 * u, 0, 8), '#1A1A1A')   # bushy tail
    neck = [P(2.2, 4.2), P(3.0, 4.6), P(3.4, 3.4), P(2.4, 3.0)]; L.poly(neck, col, grad=0.4, light=LT)
    hd = [P(2.9, 4.6), P(3.6, 4.4), P(4.6, 3.7), P(4.6, 3.5), P(3.4, 3.3)]; L.poly(hd, col, grad=0.4, light=LT)   # head lowered, sniffing
    for d in (0, 0.35): L.poly([P(2.9 + d, 4.5), P(3.0 + d, 5.4), P(3.3 + d, 4.5)], col, grad=0.3, light=LT); L.poly([P(3.0 + d, 4.6), P(3.05 + d, 5.1), P(3.2 + d, 4.6)], '#E8C8A8')
    L.ellipse(*P(4.6, 3.6), u * 0.1, u * 0.08, '#1A1A1A'); L.ellipse(*P(3.7, 4.1), u * 0.09, u * 0.07, '#2A1A10'); L.ellipse(*P(3.72, 4.12), u * 0.03, u * 0.03, '#FFFFFF')
    L.poly([P(3.2, 3.4), P(4.5, 3.45), P(3.6, 3.25)], '#F0E4D0', alpha=0.8)   # pale throat
    outline(L, body, max(1.5, u * 0.05), alpha=0.5); L.tag('black-backed jackal')


def sample_jar(L, x, base, h, rng):
    w = h * 0.4
    L.rect(x - w / 2, base - h, x + w / 2, base, '#E8F0F4', grad=0.4, light=LT, rough=0, alpha=0.55)
    L.rect(x - w / 2 + 4, base - h * 0.7, x + w / 2 - 4, base - 4, '#C83A3A', grad=0.3, light=LT, rough=0, alpha=0.85); L.stroke([(x - w / 2 + 6, base - h * 0.7), (x + w / 2 - 6, base - h * 0.7)], '#F4C8C0', 3)   # red lake water
    L.rect(x - w / 2 - 4, base - h * 1.1, x + w / 2 + 4, base - h * 0.98, '#2A5A8A', grad=0.3, light=LT, rough=0)
    L.stroke([(x - w / 2 + 8, base - h * 0.95), (x - w / 2 + 10, base - h * 0.1)], '#FFFFFF', 4, alpha=0.6)
    L.rect(x - w * 0.35, base - h * 0.55, x + w * 0.35, base - h * 0.3, '#F4F0E4', rough=0); [L.stroke([(x - w * 0.3, base - h * (0.5 - k * 0.06)), (x + w * 0.25, base - h * (0.5 - k * 0.06))], '#5A5A6A', 2) for k in range(3)]
    sx = x + w * 0.9; L.rect(sx, base - h * 1.2, sx + w * 0.22, base - h * 0.2, '#F4F0E4', rough=0)   # pH strip
    for k, c in enumerate(['#C8A040', '#5A9A4A', '#2A6A8A', '#3A2A7A']): L.rect(sx + 2, base - h * (0.6 - k * 0.09), sx + w * 0.22 - 2, base - h * (0.53 - k * 0.09), c, rough=0)
    L.tag('sample bottle'); L.tag('pH strip')


def field_thermo(L, x, base, h):
    L.stroke([(x, base), (x, base - h * 0.55)], '#B8BCC4', h * 0.03); L.ellipse(x, base - h * 0.6, h * 0.16, h * 0.16, '#E8E8E4', grad=0.4, light=LT); L.ellipse(x, base - h * 0.6, h * 0.13, h * 0.13, '#F8F6F0')
    for k in range(13): a = np.pi * 0.75 + k * np.pi * 1.5 / 12; L.stroke([(x + np.cos(a) * h * 0.11, base - h * 0.6 + np.sin(a) * h * 0.11), (x + np.cos(a) * h * 0.13, base - h * 0.6 + np.sin(a) * h * 0.13)], '#2A2A2A', 2)
    a = np.pi * 0.75 + 0.85 * np.pi * 1.5; L.stroke([(x, base - h * 0.6), (x + np.cos(a) * h * 0.1, base - h * 0.6 + np.sin(a) * h * 0.1)], '#C9302C', 4)
    L.rect(x - h * 0.05, base - h * 0.85, x + h * 0.05, base - h * 0.76, '#2A2A2A', rough=0); L.ellipse(x, base - h * 0.6, h * 0.02, h * 0.02, '#2A2A2A')
    L.tag('field thermometer')
