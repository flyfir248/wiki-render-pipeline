"""First public radio broadcast (13 Jan 1910) environment library, Level-2. New York in January 1910: the yellow-brick
Metropolitan Opera House on Broadway at night, electric lamps, carriages and early motor cars, opera-goers in evening
dress; the opera roof with de Forest's two antenna masts strung with wire over the lit city; the gilded stage with
footlights, painted scenery and a crude microphone at the footlights; a wireless operator's cabin with a crystal set and
headphones; and a modern cinema screening the Met live. Palette: gold leaf, crimson velvet, night indigo, electric
amber, wireless brass, modern cinema blue."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
YBRICK, YBRICK_D = '#D8B878', '#9A7A4A'
GOLD, GOLD_D = '#E0B048', '#9A7020'
VELVET, VELVET_D = '#A8202A', '#5A0E16'
NIGHT = '#1E2440'
AMBER = '#FFD890'
BRASS = '#C8A048'


def nsky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#0E1230', '#3A3A5A', (k / 79) ** 1.3), rough=0)
    for _ in range(60): L.ellipse(rng.uniform(0, W), rng.uniform(0, y1 * 0.6), 2, 2, '#F4F0E8', alpha=rng.uniform(0.3, 0.9))
    for _ in range(4):
        cx, cy, w = rng.uniform(0, W), rng.uniform(100, y1 * 0.5), rng.uniform(200, 340)
        L.poly(ell_pts(cx, cy, w * 0.5, w * 0.08, 0, 14, 0.15, rng), '#4A4A6A', alpha=0.5)
    L.tag('January night sky'); L.tag('stars'); L.tag('city glow clouds')


def skyline(L, W, base, rng, lit=0.5):
    for x in range(-40, W, 110):
        h = rng.uniform(200, 520); L.rect(x, base - h, x + 100, base, mix('#1A1C2E', '#2E3048', rng.random()), rough=0)
        for j in range(int(h / 34)):
            for i in range(4):
                if rng.random() < lit: L.rect(x + 10 + i * 22, base - h + 14 + j * 34, x + 22 + i * 22, base - h + 30 + j * 34, AMBER, alpha=0.85, rough=0)
    L.tag('Manhattan buildings'); L.tag('lit windows')
    L.rect(W * 0.7, base - 700, W * 0.74, base, '#2A2C40', rough=0); L.poly([(W * 0.7, base - 700), (W * 0.72, base - 800), (W * 0.74, base - 700)], '#2A2C40', smooth=False); L.tag('a tower')


def met_house(L, x0, x1, base, h, rng):
    """The 1883 Metropolitan Opera House: yellow brick, arched windows, a cornice, a glass marquee, lit entrance doors."""
    W = x1 - x0
    L.rect(x0, base - h, x1, base, YBRICK, grad=0.3, light=LT, rough=0)
    for k in range(int(h / 14)): L.stroke([(x0, base - k * 14), (x1, base - k * 14)], YBRICK_D, 1, alpha=0.25, smooth=False)
    L.tag('yellow-brick opera house')
    for j in range(3):
        for i in range(int(W / 90)):
            wx = x0 + 30 + i * 90; wy = base - h + 50 + j * h * 0.24
            L.rect(wx, wy + 20, wx + 44, wy + h * 0.16, AMBER if rng.random() < 0.7 else '#3A3A50', rough=0); L.poly(ell_pts(wx + 22, wy + 20, 22, 20, 3.14, 10), AMBER, alpha=0.9)
            L.stroke([(wx - 4, wy + h * 0.16 + 4), (wx + 48, wy + h * 0.16 + 4)], '#F4E8C8', 4, smooth=False)
    L.tag('arched windows, lit'); L.tag('stone sills')
    L.rect(x0 - 20, base - h - 30, x1 + 20, base - h, '#E8D8B0', rough=0); [L.rect(x0 + k * 30, base - h - 40, x0 + k * 30 + 14, base - h - 30, '#E8D8B0', rough=0) for k in range(int(W / 30))]; L.tag('cornice')
    L.rect(x0 + W * 0.2, base - h * 0.3, x1 - W * 0.2, base - h * 0.26, '#2A2A30', rough=0); L.rect(x0 + W * 0.2, base - h * 0.26, x1 - W * 0.2, base - h * 0.24, AMBER, alpha=0.8, rough=0); L.tag('glass marquee')
    for k in range(4): dx = x0 + W * 0.25 + k * W * 0.14; L.rect(dx, base - h * 0.22, dx + W * 0.08, base, '#FFE8B0', rough=0); L.stroke([(dx + W * 0.04, base - h * 0.22), (dx + W * 0.04, base)], '#8A6A30', 3, smooth=False)
    L.tag('lit entrance doors')
    L.rect(x0 + W * 0.35, base - h - 110, x1 - W * 0.35, base - h - 40, '#1A1A22', rough=0); [L.ellipse(x0 + W * 0.37 + k * 28, base - h - 75, 9, 9, AMBER) for k in range(int(W * 0.26 / 28))]; L.tag('electric sign')


def lamp(L, x, base, h):
    L.stroke([(x, base), (x, base - h)], '#1A1A22', max(4, h * 0.03)); L.ellipse(x, base - h, h * 0.06, h * 0.06, AMBER)
    L.poly(ell_pts(x, base - h, h * 0.25, h * 0.25, 0, 18), AMBER, alpha=0.18); L.tag('electric arc lamps')


def brougham(L, x, base, s, f=1):
    L.rect(x - s * 0.5, base - s * 0.8, x + s * 0.4, base - s * 0.25, '#1A1A22', grad=0.3, light=LT, rough=0); L.rect(x - s * 0.35, base - s * 0.7, x + s * 0.1, base - s * 0.45, '#4A4A60', rough=0)
    L.ellipse(x - s * 0.3, base - s * 0.2, s * 0.22, s * 0.22, '#2A2A30'); L.ellipse(x + s * 0.3, base - s * 0.15, s * 0.15, s * 0.15, '#2A2A30')
    hx = x + f * s * 0.9; L.poly(ell_pts(hx, base - s * 0.55, s * 0.4, s * 0.17, 0, 14), '#3A2A22', grad=0.3, light=LT)
    for lx in (hx - s * 0.25, hx + s * 0.25): L.stroke([(lx, base - s * 0.45), (lx, base)], '#3A2A22', s * 0.06)
    L.stroke([(hx + f * s * 0.35, base - s * 0.6), (hx + f * s * 0.52, base - s * 0.85)], '#3A2A22', s * 0.12); L.tag('horse-drawn brougham')
    L.ellipse(x + s * 0.45, base - s * 0.75, s * 0.05, s * 0.05, AMBER)


def motorcar(L, x, base, s, col='#8A2A2A'):
    L.rect(x - s * 0.6, base - s * 0.55, x + s * 0.5, base - s * 0.25, col, grad=0.35, light=LT, rough=0); L.rect(x - s * 0.5, base - s * 0.9, x + s * 0.0, base - s * 0.55, '#1A1A1E', rough=0)
    L.rect(x + s * 0.5, base - s * 0.5, x + s * 0.7, base - s * 0.3, BRASS, rough=0); L.ellipse(x + s * 0.68, base - s * 0.52, s * 0.06, s * 0.06, AMBER)
    for wx in (x - s * 0.35, x + s * 0.4): L.stroke([(wx + np.cos(a) * s * 0.18, base - s * 0.18 + np.sin(a) * s * 0.18) for a in np.linspace(0, 6.3, 20)], '#1A1A1E', s * 0.05)
    L.tag('a brass-era motor car')


def broadway(L, W, y, H, rng):
    L.rect(-20, y, W + 20, y + 40, '#8A8478', rough=0); L.tag('sidewalk')
    L.rect(-20, y + 40, W + 20, H, '#3A3836', rough=0, grad=0.2)
    for _ in range(140): L.ellipse(rng.uniform(0, W), rng.uniform(y + 50, H), rng.uniform(8, 30), rng.uniform(3, 7), rng.choice(['#E8E8EC', '#5A5A60', AMBER]), alpha=0.5)
    L.stroke([(-20, y + 160), (W + 20, y + 150)], '#7A7470', 5); L.stroke([(-20, y + 190), (W + 20, y + 180)], '#7A7470', 5)
    L.tag('slushy Broadway'); L.tag('streetcar tracks'); L.tag('lamp reflections')


def roof(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#4A4440', rough=0, grad=0.25); [L.stroke([(-20, y + k * 40), (W + 20, y + k * 40)], '#3A3430', 2, alpha=0.5, smooth=False) for k in range(int((H - y) / 40))]
    L.tag('tar roof'); L.rect(W * 0.1, y - 140, W * 0.22, y, '#6A5040', rough=0); L.rect(W * 0.82, y - 100, W * 0.9, y, '#6A5040', rough=0); L.tag('chimney stacks')
    L.rect(-20, y - 30, W + 20, y, '#C8A870', rough=0); L.tag('parapet')


def mast(L, x, base, h, rng):
    L.stroke([(x, base), (x, base - h)], '#6A5A40', max(6, h * 0.012))
    for k in range(3): L.stroke([(x, base - h * (0.3 + k * 0.3)), (x - h * 0.25, base)], '#8A8A90', 2, alpha=0.7); L.stroke([(x, base - h * (0.3 + k * 0.3)), (x + h * 0.25, base)], '#8A8A90', 2, alpha=0.7)
    L.tag('antenna mast'); L.tag('guy wires')


def aerial(L, x0, x1, y, rng):
    for k in range(4): L.stroke([(x0, y + k * 8), ((x0 + x1) / 2, y + 30 + k * 8), (x1, y + k * 8)], '#C8C8D0', 2)
    L.stroke([((x0 + x1) / 2, y + 30), ((x0 + x1) / 2 + 20, y + 600)], '#C8C8D0', 2); L.tag('aerial wire strung between masts')


def waves(L, x, y, r0, n, col='#9AD8F4', alpha=0.6):
    for k in range(n):
        r = r0 * (1 + k * 0.55); L.stroke([(x + np.cos(a) * r, y + np.sin(a) * r * 0.6) for a in np.linspace(-2.6, -0.5, 24)], col, 6, alpha=alpha * (1 - k / (n + 1)))
    L.tag('radio waves')


def stage(L, W, H, rng):
    """The Met stage: gilded proscenium, crimson curtains, painted scenery, footlights."""
    L.rect(0, 0, W, H, '#2A1A14', rough=0)
    L.rect(W * 0.08, H * 0.12, W * 0.92, H * 0.7, '#6A7A9A', grad=0.4, light=LT, rough=0)
    for k in range(5): bx = W * (0.1 + k * 0.18); L.rect(bx, H * 0.3, bx + W * 0.1, H * 0.7, '#C8B898', grad=0.3, light=LT, rough=0); L.poly(ell_pts(bx + W * 0.05, H * 0.3, W * 0.05, H * 0.03, 3.14, 10), '#C8B898')
    L.tag('painted scenery, a church interior'); L.tag('painted columns')
    L.rect(0, 0, W * 0.1, H * 0.8, VELVET, grad=0.5, light=LT, rough=0); L.rect(W * 0.9, 0, W, H * 0.8, VELVET, grad=0.5, light=LT, rough=0)
    for k in range(8): L.stroke([(k * W * 0.012, 0), (k * W * 0.012 + 6, H * 0.8)], VELVET_D, 4, alpha=0.6); L.stroke([(W - k * W * 0.012, 0), (W - k * W * 0.012 - 6, H * 0.8)], VELVET_D, 4, alpha=0.6)
    L.tag('crimson curtains')
    L.rect(0, 0, W, H * 0.1, GOLD, grad=0.4, light=LT, rough=0); [L.ellipse(W * k / 12, H * 0.08, 14, 14, GOLD_D) for k in range(13)]; L.tag('gilded proscenium arch')
    L.rect(0, H * 0.7, W, H, '#5A3A24', rough=0); [L.stroke([(0, H * 0.7 + k * 30), (W, H * 0.7 + k * 30)], '#3A2414', 2, alpha=0.5, smooth=False) for k in range(int(H * 0.3 / 30))]; L.tag('stage boards')
    for x in np.arange(30, W, 60): L.ellipse(x, H * 0.72, 12, 6, AMBER); L.poly(ell_pts(x, H * 0.7, 30, 30, 0, 12), AMBER, alpha=0.12)
    L.tag('footlights')


def microphone(L, x, base, s):
    L.stroke([(x, base), (x, base - s)], '#2A2A30', max(3, s * 0.03)); L.ellipse(x, base - s, s * 0.12, s * 0.12, '#3A3A44'); L.ellipse(x, base - s, s * 0.08, s * 0.08, '#8A8A90')
    L.stroke([(x, base), (x + s * 0.6, base + s * 0.05), (x + s * 1.4, base)], '#1A1A1E', 3); L.tag('a crude microphone at the footlights'); L.tag('microphone cable')


def boxes(L, W, y, rng):
    for k in range(10):
        bx = k * W / 10; L.rect(bx + 4, y, bx + W / 10 - 4, y + 140, '#3A1A14', rough=0); L.rect(bx + 4, y + 110, bx + W / 10 - 4, y + 140, GOLD, rough=0)
        L.poly(ell_pts(bx + W / 20, y + 70, 14, 18, 0, 10), '#F2CDB4', alpha=0.8)
    L.tag('the Diamond Horseshoe boxes'); L.tag('gilded box fronts'); L.tag('audience in the boxes')


def cabin(L, W, H, rng):
    """A ship's wireless cabin, 1910: wood panelling, a porthole, a chart, a shelf of logbooks, a desk lamp."""
    L.rect(0, 0, W, H * 0.62, '#8A5A34', grad=0.25, light=LT, rough=0); [L.stroke([(x, 0), (x, H * 0.62)], '#6A4224', 4, alpha=0.6, smooth=False) for x in range(0, W, 90)]; L.tag('wood-panelled cabin')
    L.ellipse(W * 0.75, H * 0.2, 110, 110, BRASS); L.ellipse(W * 0.75, H * 0.2, 90, 90, '#1E2440'); [L.ellipse(W * 0.75 + np.cos(a) * 100, H * 0.2 + np.sin(a) * 100, 8, 8, '#8A7020') for a in np.linspace(0, 6.28, 9)]; L.tag('brass porthole, night sea')
    L.rect(W * 0.1, H * 0.08, W * 0.45, H * 0.3, '#E8D8B0', rough=0); [L.stroke([(W * 0.12, H * (0.1 + k * 0.03)), (W * 0.43, H * (0.11 + k * 0.03))], '#7A9AB0', 2) for k in range(6)]; L.tag('a sea chart')
    L.rect(W * 0.05, H * 0.36, W * 0.5, H * 0.38, '#5A3A1E', rough=0); [L.rect(W * 0.06 + k * 40, H * 0.3, W * 0.06 + k * 40 + 30, H * 0.36, rng.choice(['#6A2A2A', '#2A4A6A', '#3A5A3A']), rough=0) for k in range(10)]; L.tag('shelf of logbooks')
    L.rect(0, H * 0.62, W, H, '#5A3A1E', rough=0); L.tag('deck boards')


def receiver(L, x, base, s, rng, crackle=0.0):
    L.rect(x - s, base - s * 0.6, x + s, base, '#4A2A16', grad=0.3, light=LT, rough=0); L.rect(x - s * 0.9, base - s * 0.55, x + s * 0.9, base - s * 0.1, '#1A1A1E', rough=0)
    for k in range(3): L.ellipse(x - s * 0.5 + k * s * 0.5, base - s * 0.35, s * 0.12, s * 0.12, '#1A1A1E'); L.ellipse(x - s * 0.5 + k * s * 0.5, base - s * 0.35, s * 0.1, s * 0.1, BRASS)
    L.stroke([(x - s * 0.8, base - s * 0.15), (x + s * 0.8, base - s * 0.15)], BRASS, 3, smooth=False); L.tag('crystal receiver set'); L.tag('brass tuning dials')
    L.stroke([(x + s * 0.7, base - s * 0.6), (x + s * 0.7, base - s * 1.2)], '#2A2A30', 6); L.poly(ell_pts(x + s * 0.7, base - s * 1.2, s * 0.08, s * 0.05, 0, 8), BRASS); L.tag('a cat\'s whisker detector')
    for _ in range(int(crackle * 30)):
        cx, cy = x + rng.uniform(-s * 1.2, s * 1.2), base - s * rng.uniform(0.8, 1.6)
        L.stroke([(cx, cy), (cx + rng.uniform(-30, 30), cy + rng.uniform(-30, 30)), (cx + rng.uniform(-30, 30), cy + rng.uniform(-30, 30))], '#F4F0C8', 3, alpha=0.8, smooth=False)
    if crackle: L.tag('crackling static')


def headphones(L, x, y, s, col='#2A2A30'):
    L.stroke([(x - s, y), (x - s * 0.7, y - s * 0.9), (x, y - s * 1.1), (x + s * 0.7, y - s * 0.9), (x + s, y)], col, max(6, s * 0.08))
    for d in (-1, 1): L.ellipse(x + d * s, y, s * 0.22, s * 0.3, '#1A1A1E'); L.ellipse(x + d * s, y, s * 0.12, s * 0.18, BRASS)


def cinema_now(L, W, H, rng):
    L.rect(0, 0, W, H, '#0E1226', rough=0); L.tag('modern cinema')
    L.rect(W * 0.06, H * 0.08, W * 0.94, H * 0.42, '#2A2E4A', rough=0); L.tag('big screen frame')
    for k in range(int(W / 60)): L.rect(k * 60, H * 0.03, k * 60 + 30, H * 0.05, '#3A4A8A', alpha=0.8, rough=0)
    L.tag('ceiling lights'); [L.ellipse(x, H * 0.48, 10, 10, '#3A6AF4', alpha=0.8) for x in np.arange(40, W, 120)]; L.tag('aisle lights')
    L.rect(0, H * 0.42, W * 0.05, H, '#1A1E3A', rough=0); L.rect(W * 0.95, H * 0.42, W, H, '#1A1E3A', rough=0); L.tag('acoustic wall panels')


def screen_stage(L, x0, y0, x1, y1, rng):
    W, H = x1 - x0, y1 - y0
    L.rect(x0, y0, x1, y1, '#3A2A3A', rough=0); L.rect(x0, y0, x0 + W * 0.12, y1, VELVET, rough=0); L.rect(x1 - W * 0.12, y0, x1, y1, VELVET, rough=0)
    L.rect(x0 + W * 0.15, y0 + H * 0.2, x1 - W * 0.15, y1 - H * 0.25, '#6A7A9A', rough=0); L.rect(x0, y1 - H * 0.2, x1, y1, '#5A3A24', rough=0)
    for x in np.linspace(x0 + 20, x1 - 20, 14): L.ellipse(x, y1 - H * 0.2, 6, 4, AMBER)
    L.tag('opera on screen'); L.tag('singers on screen')
