"""Insulin (11 Jan 1922) environment library, Level-2. Toronto in January 1922: the red-brick and stone Toronto General
Hospital on College Street in snow, a red streetcar, Model T taxis; the children's diabetes ward (iron beds, white
counterpanes, tall windows, radiators, charts, a nurse's trolley); the University of Toronto lab (soapstone benches,
glass flasks, retort stands, a centrifuge, the cloudy brown first extract and the clear refined one); a Nobel medal;
and a modern insulin pen and glucose meter. Palette: hospital creams and greens, enamel white, brick red, snow blue,
lab glass teals, extract brown, gold."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
BRICK, BRICK_D = '#A84A34', '#6A2C20'
STONE = '#D8CCB4'
CREAM, WGREEN = '#F2EAD4', '#A8C4A8'
ENAMEL = '#F4F4F0'
GLASS = '#BCE0E0'


def sky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#8A9AB0', '#E8ECEE', (k / 79) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(200, 340)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.24, w * 0.09, 0, 14, 0.15, rng), '#E8ECEE', alpha=0.7)
    L.tag('snowy January sky'); L.tag('clouds')


def hospital(L, x0, x1, base, h, rng):
    """Toronto General (1913): red brick with stone dressings, a columned stone entrance block, many tall windows."""
    W = x1 - x0; cx = (x0 + x1) / 2
    L.rect(x0, base - h, x1, base, BRICK, grad=0.25, light=LT, rough=0)
    for k in range(int(h / 12)): L.stroke([(x0, base - k * 12), (x1, base - k * 12)], BRICK_D, 1, alpha=0.2, smooth=False)
    for j in range(4):
        for i in range(int(W / 60)):
            wx = x0 + 18 + i * 60; wy = base - h + 40 + j * h * 0.22
            if abs(wx - cx) < W * 0.12: continue
            L.rect(wx, wy, wx + 30, wy + h * 0.14, '#4A5260' if rng.random() < 0.6 else '#FFE8B0', rough=0); L.rect(wx - 3, wy - 6, wx + 33, wy, STONE, rough=0)
    L.tag('red-brick wards'); L.tag('stone window heads')
    L.rect(cx - W * 0.14, base - h - 40, cx + W * 0.14, base, STONE, grad=0.3, light=LT, rough=0)
    for k in range(4): px = cx - W * 0.1 + k * W * 0.066; L.rect(px - 10, base - h * 0.8, px + 10, base - h * 0.1, '#F0E8D8', grad=0.4, light=LT, rough=0)
    L.poly([(cx - W * 0.15, base - h - 40), (cx, base - h - 120), (cx + W * 0.15, base - h - 40)], STONE, grad=0.3, light=LT, smooth=False)
    L.rect(cx - 40, base - h * 0.35, cx + 40, base, '#3A2A22', rough=0); L.rect(cx - 34, base - h * 0.32, cx + 34, base - h * 0.05, '#FFE0A0', alpha=0.6, rough=0)
    L.tag('stone entrance block'); L.tag('columns'); L.tag('lit doorway')
    for x in np.linspace(x0, x1, 40): L.ellipse(x + rng.uniform(-10, 10), base - h - 4, rng.uniform(10, 20), 5, '#FFFFFF', alpha=0.9)
    L.tag('snow on the parapet')


def streetcar(L, x, base, s, rng):
    L.rect(x - s, base - s * 0.75, x + s, base - s * 0.1, '#B8302C', grad=0.3, light=LT, rough=0); L.rect(x - s, base - s * 0.75, x + s, base - s * 0.6, '#E8DCC0', rough=0)
    for k in range(7): L.rect(x - s * 0.9 + k * s * 0.26, base - s * 0.58, x - s * 0.72 + k * s * 0.26, base - s * 0.35, '#C8D8E0', rough=0)
    L.stroke([(x + s * 0.3, base - s * 0.75), (x + s * 0.8, base - s * 1.4)], '#2A2A2E', 3); L.stroke([(-200, base - s * 1.4), (3000, base - s * 1.42)], '#2A2A2E', 2)
    for wx in (x - s * 0.6, x + s * 0.6): L.ellipse(wx, base - s * 0.08, s * 0.1, s * 0.1, '#2A2A2E')
    L.tag('red streetcar'); L.tag('trolley wire')


def model_t(L, x, base, s, rng, col='#1A1A1E'):
    L.rect(x - s * 0.6, base - s * 0.75, x + s * 0.2, base - s * 0.3, col, grad=0.4, light=LT, rough=0); L.rect(x + s * 0.2, base - s * 0.5, x + s * 0.7, base - s * 0.3, col, rough=0)
    L.rect(x - s * 0.5, base - s * 0.7, x + s * 0.1, base - s * 0.5, '#8A9AAA', alpha=0.7, rough=0); L.rect(x + s * 0.68, base - s * 0.5, x + s * 0.74, base - s * 0.32, '#C8A048', rough=0)
    for wx in (x - s * 0.4, x + s * 0.5): L.stroke([(wx + np.cos(a) * s * 0.18, base - s * 0.18 + np.sin(a) * s * 0.18) for a in np.linspace(0, 6.3, 20)], '#1A1A1E', s * 0.05)
    L.tag('Model T taxi')


def snow_street(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#C8D0D8', rough=0, grad=0.25)
    for _ in range(160): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(10, 40), rng.uniform(3, 9), rng.choice(['#E8EEF4', '#8A8A94', '#FFFFFF']), alpha=0.6)
    L.stroke([(-20, y + 120), (W + 20, y + 100)], '#6A6A74', 5); L.stroke([(-20, y + 150), (W + 20, y + 130)], '#6A6A74', 5)
    L.tag('snowy College Street'); L.tag('streetcar rails'); L.tag('slush')


def ward(L, W, H, rng):
    """The children's diabetes ward: cream and green walls, tall windows with blinds, iron beds, radiators."""
    L.rect(0, 0, W, H * 0.55, CREAM, grad=0.2, light=LT, rough=0); L.rect(0, H * 0.4, W, H * 0.62, WGREEN, rough=0); L.rect(0, H * 0.62, W, H, '#B8A88A', rough=0)
    L.tag('cream and green walls'); L.tag('linoleum floor')
    for k in range(3):
        wx = W * (0.08 + k * 0.32); L.rect(wx, H * 0.06, wx + W * 0.18, H * 0.38, '#D8E4EC', rough=0); L.rect(wx, H * 0.06, wx + W * 0.18, H * 0.14, '#E8DCB0', rough=0)
        [L.stroke([(wx, H * (0.06 + j * 0.08)), (wx + W * 0.18, H * (0.06 + j * 0.08))], '#F4F0E8', 4, smooth=False) for j in range(1, 4)]
        L.poly([(wx, H * 0.38), (wx + W * 0.18, H * 0.38), (wx + W * 0.28, H * 0.62), (wx + W * 0.08, H * 0.62)], '#FFF8E0', alpha=0.25, smooth=False)
        L.rect(wx + W * 0.02, H * 0.45, wx + W * 0.16, H * 0.55, '#C8C8C4', rough=0); [L.stroke([(wx + W * 0.025 + j * 10, H * 0.45), (wx + W * 0.025 + j * 10, H * 0.55)], '#A8A8A4', 3, smooth=False) for j in range(int(W * 0.14 / 10))]
    L.tag('tall windows with blinds'); L.tag('radiators'); L.tag('winter light on the floor')
    L.ellipse(W * 0.9, H * 0.12, 30, 30, '#F4F0E8'); outline(L, ell_pts(W * 0.9, H * 0.12, 30, 30, 0, 18), 3, INK, 0.8); L.tag('ward clock')


def bed(L, x, base, s, rng, patient=None, occupied=True):
    L.rect(x - s, base - s * 0.45, x + s, base - s * 0.3, ENAMEL, rough=0)
    L.stroke([(x - s, base - s * 1.0), (x - s, base)], '#E8E8E4', s * 0.04); L.stroke([(x - s, base - s * 1.0), (x - s * 0.6, base - s * 1.0)], '#E8E8E4', s * 0.04)
    for k in range(3): L.stroke([(x - s * 0.95 + k * s * 0.13, base - s * 1.0), (x - s * 0.95 + k * s * 0.13, base - s * 0.45)], '#E8E8E4', s * 0.02)
    L.stroke([(x + s, base - s * 0.7), (x + s, base)], '#E8E8E4', s * 0.04)
    L.poly([(x - s * 0.95, base - s * 0.5), (x + s * 0.98, base - s * 0.5), (x + s * 1.02, base - s * 0.25), (x - s * 0.95, base - s * 0.25)], '#FFFFFF', grad=0.3, light=LT, smooth=False)
    L.poly(ell_pts(x - s * 0.75, base - s * 0.58, s * 0.2, s * 0.1, 0, 12), '#FFFFFF', grad=0.3, light=LT)
    if occupied:
        L.ellipse(x - s * 0.72, base - s * 0.66, s * 0.1, s * 0.1, '#E8C0A0'); L.poly(ell_pts(x - s * 0.1, base - s * 0.56, s * 0.6, s * 0.12, 0, 16), '#F4F0E8', grad=0.3, light=LT)
    L.rect(x + s * 0.95, base - s * 0.75, x + s * 1.1, base - s * 0.55, '#F4ECD8', rough=0)
    L.tag('iron hospital bed'); L.tag('bed chart')


def trolley(L, x, base, s, rng):
    L.rect(x - s, base - s * 0.9, x + s, base - s * 0.82, '#E8E8E4', rough=0); L.rect(x - s, base - s * 0.4, x + s, base - s * 0.34, '#E8E8E4', rough=0)
    for dx in (-0.95, 0.95): L.stroke([(x + dx * s, base - s * 0.9), (x + dx * s, base)], '#C8C8C4', s * 0.04)
    L.poly(ell_pts(x - s * 0.4, base - s * 0.95, s * 0.3, s * 0.08, 0, 12), ENAMEL); L.stroke([(x + s * 0.2, base - s * 0.95), (x + s * 0.6, base - s * 0.98)], '#C8D8E0', s * 0.05)
    for k in range(3): L.rect(x - s * 0.2 + k * s * 0.25, base - s * 1.1, x - s * 0.1 + k * s * 0.25, base - s * 0.86, GLASS, alpha=0.8, rough=0)
    L.tag('nurse\'s trolley'); L.tag('enamel kidney dish'); L.tag('glass bottles')


def syringe(L, x, y, s, rng, fill=0.0, rot=-0.3):
    c, sn = np.cos(rot), np.sin(rot); P = lambda u, v: (x + u * c - v * sn, y + u * sn + v * c)
    L.poly([P(-s * 0.5, -s * 0.07), P(s * 0.3, -s * 0.07), P(s * 0.3, s * 0.07), P(-s * 0.5, s * 0.07)], GLASS, alpha=0.6, smooth=False)
    L.poly([P(-s * 0.5 + s * 0.8 * (1 - fill), -s * 0.06), P(s * 0.3, -s * 0.06), P(s * 0.3, s * 0.06), P(-s * 0.5 + s * 0.8 * (1 - fill), s * 0.06)], '#C8A878', alpha=0.8, smooth=False) if fill > 0 else None
    for k in range(8): L.stroke([P(-s * 0.4 + k * s * 0.09, -s * 0.07), P(-s * 0.4 + k * s * 0.09, -s * 0.02)], '#3A3A40', 1.5)
    L.stroke([P(-s * 0.5, 0), P(-s * 0.9, 0)], '#C8C8D0', s * 0.04); L.poly([P(-s * 0.95, -s * 0.1), P(-s * 0.88, -s * 0.1), P(-s * 0.88, s * 0.1), P(-s * 0.95, s * 0.1)], '#C8C8D0', smooth=False)
    L.poly([P(s * 0.3, -s * 0.04), P(s * 0.36, -s * 0.02), P(s * 0.36, s * 0.02), P(s * 0.3, s * 0.04)], '#C8C8D0', smooth=False); L.stroke([P(s * 0.36, 0), P(s * 0.7, 0)], '#A8A8B0', max(1.5, s * 0.01))
    outline(L, [P(-s * 0.5, -s * 0.07), P(s * 0.3, -s * 0.07), P(s * 0.3, s * 0.07), P(-s * 0.5, s * 0.07)], 2, INK, 0.6); L.tag('glass syringe')


def lab(L, W, H, rng):
    """University of Toronto lab: tiled walls, glass-fronted reagent cabinets, soapstone bench, gas taps, a window."""
    L.rect(0, 0, W, H, '#E8E4D8', rough=0); [L.stroke([(0, y), (W, y)], '#C8C4B8', 1.5, alpha=0.6, smooth=False) for y in np.arange(0, H * 0.6, 30)]; [L.stroke([(x, 0), (x, H * 0.6)], '#C8C4B8', 1.5, alpha=0.6, smooth=False) for x in np.arange(0, W, 30)]
    L.tag('white tiled walls')
    bx = W * 0.55
    L.rect(bx, H * 0.05, bx + W * 0.4, H * 0.5, '#6A4A30', rough=0)
    for r in range(4):
        y = H * (0.08 + r * 0.1); L.rect(bx + 10, y + H * 0.08, bx + W * 0.4 - 10, y + H * 0.085, '#4A3020', rough=0)
        for k in range(8): bx2 = bx + 20 + k * W * 0.045; L.rect(bx2, y + H * 0.08 - H * rng.uniform(0.04, 0.07), bx2 + W * 0.03, y + H * 0.08, rng.choice(['#8A5A2A', '#2A5A4A', GLASS, '#E8E0C8']), alpha=0.85, rough=0)
    L.rect(bx, H * 0.05, bx + W * 0.4, H * 0.5, '#C8E0E8', alpha=0.15, rough=0); L.tag('glass-fronted reagent cabinet'); L.tag('brown bottles')
    L.rect(W * 0.08, H * 0.1, W * 0.4, H * 0.45, '#D8E4EC', rough=0); [L.stroke([(W * 0.08 + W * 0.32 * k / 3, H * 0.1), (W * 0.08 + W * 0.32 * k / 3, H * 0.45)], '#E8E4D8', 6, smooth=False) for k in range(1, 3)]; L.tag('lab window, winter')
    L.rect(0, H * 0.6, W, H, '#5A4A3A', rough=0); L.tag('wood floor')


def bench(L, W, y, H, rng):
    L.rect(-20, y, W + 20, y + 40, '#2A2A2E', grad=0.3, light=LT, rough=0); L.rect(-20, y + 40, W + 20, H, '#6A4A30', rough=0)
    for k in range(int(W / 220)): L.rect(40 + k * 220, y + 80, 220 + k * 220, H - 20, '#5A3A24', rough=0); L.ellipse(130 + k * 220, y + 140, 8, 8, '#C8A048')
    L.tag('soapstone bench'); L.tag('drawers')
    for x in np.arange(80, W, 300): L.stroke([(x, y), (x, y - 50), (x + 30, y - 50)], '#C8A048', 6); L.tag('brass gas tap')


def flask(L, x, base, s, col, rng, kind='erlen', alpha=0.85):
    if kind == 'erlen':
        L.poly([(x - s * 0.15, base - s), (x + s * 0.15, base - s), (x + s * 0.15, base - s * 0.7), (x + s * 0.5, base), (x - s * 0.5, base), (x - s * 0.15, base - s * 0.7)], GLASS, alpha=0.5, smooth=False)
        L.poly([(x - s * 0.33, base - s * 0.25), (x + s * 0.33, base - s * 0.25), (x + s * 0.5, base), (x - s * 0.5, base)], col, alpha=alpha, smooth=False)
    else:
        L.poly(ell_pts(x, base - s * 0.35, s * 0.35, s * 0.35, 0, 20), GLASS, alpha=0.5); L.rect(x - s * 0.08, base - s, x + s * 0.08, base - s * 0.65, GLASS, alpha=0.5, rough=0)
        L.poly([(x + np.cos(a) * s * 0.33, base - s * 0.35 + np.sin(a) * s * 0.33) for a in np.linspace(0.1, 3.04, 14)], col, alpha=alpha)
    L.stroke([(x - s * 0.1, base - s * 0.9), (x - s * 0.1, base - s * 0.3)], '#FFFFFF', 2, alpha=0.6)


def retort_stand(L, x, base, s, rng):
    L.rect(x - s * 0.3, base - s * 0.05, x + s * 0.3, base, '#2A2A2E', rough=0); L.stroke([(x, base), (x, base - s)], '#4A4A50', s * 0.03)
    L.stroke([(x, base - s * 0.7), (x + s * 0.3, base - s * 0.7)], '#4A4A50', s * 0.025); flask(L, x + s * 0.35, base - s * 0.45, s * 0.35, '#E8D8A0', rng, 'round')
    L.poly([(x + s * 0.25, base - s * 0.4), (x + s * 0.45, base - s * 0.4), (x + s * 0.4, base - s * 0.25)], '#3A6AE0', alpha=0.7, smooth=False); L.tag('retort stand and burner')


def centrifuge(L, x, base, s):
    L.rect(x - s * 0.5, base - s * 0.6, x + s * 0.5, base, '#5A6A5A', grad=0.4, light=LT, rough=0); L.poly(ell_pts(x, base - s * 0.6, s * 0.5, s * 0.15, 0, 16), '#7A8A7A')
    L.rect(x - s * 0.08, base - s * 0.85, x + s * 0.08, base - s * 0.6, '#3A3A40', rough=0); L.stroke([(x, base - s * 0.85), (x + s * 0.35, base - s * 1.0)], '#3A3A40', s * 0.04); L.tag('hand-cranked centrifuge')


def nobel_medal(L, x, y, r, rng):
    L.poly(ell_pts(x, y, r, r, 0, 40), '#E0B84A', grad=0.5, light=LT); L.poly(ell_pts(x, y, r * 0.85, r * 0.85, 0, 40), '#C8A040', grad=0.4, light=LT)
    L.poly(ell_pts(x - r * 0.05, y - r * 0.1, r * 0.35, r * 0.45, 0, 20), '#E8C860', grad=0.4, light=LT); L.ellipse(x - r * 0.05, y - r * 0.45, r * 0.22, r * 0.2, '#E8C860')
    for k in range(24): a = k / 24 * 6.28; L.ellipse(x + np.cos(a) * r * 0.92, y + np.sin(a) * r * 0.92, r * 0.02, r * 0.02, '#8A6A20')
    L.stroke([(x, y - r), (x, y - r * 2.2)], '#2A4A8A', r * 0.3); outline(L, ell_pts(x, y, r, r, 0, 40), max(2, r * 0.02), INK, 0.6); L.tag('Nobel medal')


def kitchen(L, W, H, rng):
    L.rect(0, 0, W, H, '#F4F0EA', rough=0); L.rect(0, H * 0.45, W, H * 0.6, '#E8E0D4', rough=0); [L.stroke([(x, H * 0.45), (x, H * 0.6)], '#D8D0C4', 2, smooth=False) for x in np.arange(0, W, 40)]
    L.tag('bright modern kitchen'); L.tag('tiled splashback')
    L.rect(W * 0.6, H * 0.08, W * 0.95, H * 0.4, '#D8E8F4', rough=0); L.poly(ell_pts(W * 0.78, H * 0.24, W * 0.1, H * 0.06, 0, 14), '#FFFFFF', alpha=0.6); L.tag('window with daylight')
    for k in range(3): L.poly(ell_pts(W * (0.15 + k * 0.12), H * 0.38, 30, 40, 0, 12), rng.choice(['#4A8A4A', '#E8A030', '#C8302C']), grad=0.4, light=LT)
    L.tag('fruit bowl'); L.rect(W * 0.05, H * 0.1, W * 0.45, H * 0.3, '#E8D8B8', rough=0); L.tag('shelf with jars'); L.rect(0, H * 0.6, W, H, '#C8B898', rough=0); L.tag('wooden worktop')


def insulin_pen(L, x, y, s, rot=-0.2, col='#3A7AC8'):
    c, sn = np.cos(rot), np.sin(rot); P = lambda u, v: (x + u * c - v * sn, y + u * sn + v * c)
    L.poly([P(-s * 0.5, -s * 0.06), P(s * 0.4, -s * 0.06), P(s * 0.42, s * 0.06), P(-s * 0.5, s * 0.06)], '#E8ECF0', grad=0.5, light=LT, smooth=False)
    L.poly([P(-s * 0.1, -s * 0.062), P(s * 0.2, -s * 0.062), P(s * 0.2, s * 0.062), P(-s * 0.1, s * 0.062)], col, smooth=False)
    L.poly([P(-s * 0.5, -s * 0.05), P(-s * 0.62, -s * 0.05), P(-s * 0.62, s * 0.05), P(-s * 0.5, s * 0.05)], '#5A5A64', smooth=False); L.rect(*P(s * 0.25, -s * 0.03), *P(s * 0.33, s * 0.03), '#2A2A30', rough=0)
    outline(L, [P(-s * 0.5, -s * 0.06), P(s * 0.42, -s * 0.06), P(s * 0.42, s * 0.06), P(-s * 0.5, s * 0.06)], 2, INK, 0.6); L.tag('insulin pen')


def vial(L, x, base, s):
    L.rect(x - s * 0.25, base - s, x + s * 0.25, base, GLASS, alpha=0.6, rough=0); L.rect(x - s * 0.22, base - s * 0.7, x + s * 0.22, base, '#F4F8F8', alpha=0.5, rough=0)
    L.rect(x - s * 0.27, base - s * 0.6, x + s * 0.27, base - s * 0.25, '#FFFFFF', rough=0); L.rect(x - s * 0.27, base - s * 0.5, x + s * 0.27, base - s * 0.42, '#C8302C', rough=0)
    L.rect(x - s * 0.18, base - s * 1.15, x + s * 0.18, base - s, '#C8C8D0', rough=0); L.rect(x - s * 0.16, base - s * 1.25, x + s * 0.16, base - s * 1.15, '#E8A030', rough=0); L.tag('insulin vial')


def glucose_meter(L, x, base, s):
    L.poly(ell_pts(x, base - s * 0.5, s * 0.35, s * 0.55, 0, 20), '#3A3A44', grad=0.4, light=LT); L.rect(x - s * 0.22, base - s * 0.85, x + s * 0.22, base - s * 0.45, '#A8C8A8', rough=0)
    for k in range(3): L.rect(x - s * 0.15 + k * s * 0.1, base - s * 0.75, x - s * 0.08 + k * s * 0.1, base - s * 0.55, '#2A3A2A', rough=0)
    L.ellipse(x, base - s * 0.25, s * 0.08, s * 0.08, '#6A6A74'); L.tag('glucose meter')
