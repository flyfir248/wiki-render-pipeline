"""Silent Night (25 Dec) environment library, Level-2. Oberndorf bei Salzburg, Christmas Eve 1818.
Palette: deep winter-blue night, cool snow with lilac shadows, warm candle and window gold, baroque white and gilt inside.
Five-layer dressing plan lives in SILENTNIGHT_DRESSING.md."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
NIGHT, NIGHT2, NIGHT3 = '#0E1630', '#1E2E5A', '#3A4E84'
SNOW, SNOW_S, SNOW_L = '#DCE4F2', '#9AA8CC', '#F6F8FE'
WARM, WARM2, GOLD = '#FFD27A', '#FFB04A', '#D8A23A'
WOOD, WOOD_D = '#6A4A32', '#3E2A1E'
WALL = '#E8E0D0'


def night_sky(L, W, y1, rng, moon=(1020, 300), stars=320):
    n = max(30, int(y1 / 5))
    for k in range(n):
        t = k / (n - 1); c = mix(NIGHT, NIGHT2, t) if t < 0.7 else mix(NIGHT2, NIGHT3, (t - 0.7) / 0.3)
        L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, c, rough=0, grad=0.0, mottle=0.0)
    for _ in range(stars):
        x, y = rng.uniform(0, W), rng.uniform(0, y1 * 0.85); r = rng.uniform(0.7, 2.2)
        L.ellipse(x, y, r, r, '#FFFFFF', alpha=rng.uniform(0.35, 0.95))
    for _ in range(12):   # brighter stars with a soft cross glint
        x, y = rng.uniform(0, W), rng.uniform(0, y1 * 0.6)
        L.stroke([(x - 7, y), (x + 7, y)], '#FFFFFF', 1.2, alpha=0.6); L.stroke([(x, y - 7), (x, y + 7)], '#FFFFFF', 1.2, alpha=0.6); L.ellipse(x, y, 2.4, 2.4, '#FFFFFF')
    for _ in range(140):   # faint milky band
        t = rng.uniform(0, 1); L.ellipse(t * W, y1 * 0.05 + t * y1 * 0.4 + rng.normal(0, 40), rng.uniform(10, 40), rng.uniform(4, 12), '#8A9AD0', alpha=0.06)
    if moon:
        mx, my = moon; L.glow(mx, my, 260, '#C8D4F8', 0.35)
        L.ellipse(mx, my, 54, 54, '#F4F2E4', grad=0.3, light=LT)
        for _ in range(7): L.ellipse(mx + rng.uniform(-30, 30), my + rng.uniform(-30, 30), rng.uniform(5, 12), rng.uniform(4, 9), '#D8D4C4', alpha=0.6)   # maria
    L.tag('winter night sky'); L.tag('stars'); L.tag('moon')


def alps(L, W, base, rng, ranges=3):
    cols = [('#3A4A78', '#AAB8DA'), ('#2E3C66', '#C4CEEA'), ('#222E52', '#DCE4F6')]
    for r in range(ranges):
        y = base - 520 + r * 150; body, cap = cols[r]
        pts = [(-20, base)]; x = -20
        while x < W + 40:
            x += rng.uniform(70, 160); pts.append((x, y + rng.uniform(-170, 60) * (1 - r * 0.2)))
        pts += [(W + 20, base)]
        L.poly(pts, body, grad=0.35, light=LT, smooth=False)
        for q in range(1, len(pts) - 1):   # snow caps hugging each peak, ragged lower edge
            xp, yp = pts[q]; xl, yl = pts[q - 1]; xr, yr = pts[q + 1]
            if yp >= yl or yp >= yr: continue
            f = 0.32; cl = (xp + (xl - xp) * f, yp + (yl - yp) * f); cr = (xp + (xr - xp) * f, yp + (yr - yp) * f)
            rag = [(cl[0] + (cr[0] - cl[0]) * t, cl[1] + (cr[1] - cl[1]) * t + rng.uniform(0, 26) * np.sin(t * np.pi)) for t in np.linspace(0, 1, 7)]
            L.poly([(xp, yp)] + [cl] + rag[1:-1] + [cr], cap, alpha=0.92, smooth=False)
            L.poly([(xp, yp), cl, (xp + (cl[0] - xp) * 0.5, cl[1] + 10)], light(cap, 0.3), alpha=0.7, smooth=False)   # lit face
            L.stroke([(xp, yp), (xp + (xr - xp) * 0.6, yp + (yr - yp) * 0.6)], shade(body, 0.3), 2, alpha=0.5)   # shadowed ridge line
        L.poly([(-20, base - 60), (W + 20, base - 60), (W + 20, base), (-20, base)], body, alpha=0.6)
    L.tag('Alps foothills'); L.tag('snow-capped ridges')


def snow_ground(L, W, y0, y1, rng, path=None):
    L.poly([(-20, y0)] + [(x, y0 + 12 * np.sin(x / 140)) for x in np.linspace(0, W, 30)] + [(W + 20, y1), (-20, y1)], SNOW, grad=0.35, light=LT)
    for _ in range(40):   # drifts with lilac shadow sides
        x, y = rng.uniform(0, W), rng.uniform(y0 + 30, y1); w = rng.uniform(60, 200)
        L.poly(ell_pts(x, y, w, w * 0.12, 0, 16, 0.15, rng), SNOW_L, alpha=0.7); L.poly(ell_pts(x + w * 0.2, y + w * 0.06, w * 0.8, w * 0.05, 0, 14), SNOW_S, alpha=0.5)
    for _ in range(260): L.ellipse(rng.uniform(0, W), rng.uniform(y0, y1), 1.4, 1.4, '#FFFFFF', alpha=rng.uniform(0.4, 1.0))   # sparkle
    if path:
        for k in range(40):
            t = k / 39; x = path[0][0] + (path[1][0] - path[0][0]) * t + 20 * np.sin(t * 9); y = path[0][1] + (path[1][1] - path[0][1]) * t
            s = 4 + 10 * t; L.poly(ell_pts(x + (k % 2) * s * 1.6, y, s, s * 0.45, 0, 8), SNOW_S, alpha=0.7)
        L.tag('footprints in the snow')
    L.tag('snowfield'); L.tag('drifts')


def fir(L, x, base, h, rng, snow=True, dark=False):
    c1, c2 = ('#14202A', '#1E2E34') if dark else ('#1E3A2E', '#2E5240')
    L.rect(x - h * 0.025, base - h * 0.12, x + h * 0.025, base, WOOD_D, rough=0)
    tiers = 7
    for k in range(tiers):
        t = k / tiers; yb = base - h * 0.1 - h * 0.86 * t; w = h * 0.36 * (1 - t * 0.85)
        tier = [(x - w, yb), (x - w * 0.5, yb - h * 0.06), (x, yb - h * 0.2), (x + w * 0.5, yb - h * 0.06), (x + w, yb), (x, yb - h * 0.03)]
        L.poly(tier, c1 if k % 2 else c2, grad=0.4, light=LT, smooth=False)
        if snow:
            L.poly([(x - w * 0.9, yb - 2), (x - w * 0.4, yb - h * 0.07), (x, yb - h * 0.19), (x + w * 0.1, yb - h * 0.15), (x - w * 0.3, yb - h * 0.05), (x - w * 0.8, yb + 2)], SNOW, alpha=0.9, smooth=False)
            L.stroke([(x - w * 0.85, yb), (x - w * 0.3, yb - h * 0.05)], SNOW_L, max(1.5, h * 0.008), alpha=0.8)
    L.tag('snowy fir')


def cottage(L, x, base, w, h, rng, lit=True, wall=None, balcony=True):
    wall = wall or rng.choice([WALL, '#E4D4B8', '#D8D0C4', '#EADCC8'])
    L.rect(x - w / 2, base - h, x + w / 2, base, wall, grad=0.35, light=LT, mottle=0.08)
    L.rect(x - w / 2, base - h * 0.42, x + w / 2, base - h * 0.4, shade(wall, 0.25), rough=0)   # floor line
    L.rect(x - w / 2, base - h * 0.4, x + w / 2, base, shade(wall, 0.12), alpha=0.5, rough=0)   # plinth
    roof = [(x - w * 0.66, base - h + 6), (x, base - h - w * 0.32), (x + w * 0.66, base - h + 6)]
    L.poly(roof, '#4A3428', grad=0.3, light=LT, smooth=False)
    for k in range(5): L.stroke([(x - w * 0.6 + k * w * 0.02, base - h + 2 - k * 6), (x + w * 0.6 - k * w * 0.02, base - h + 2 - k * 6)], shade('#4A3428', 0.3), 1.5, alpha=0.4)   # shingles
    L.poly([(x - w * 0.68, base - h + 2), (x, base - h - w * 0.34), (x + w * 0.68, base - h + 2), (x + w * 0.6, base - h - 8), (x, base - h - w * 0.26), (x - w * 0.6, base - h - 8)], SNOW, smooth=False)   # snow cap
    L.stroke([(x - w * 0.66, base - h + 2), (x, base - h - w * 0.33)], SNOW_L, 3, alpha=0.9)
    for k in range(int(w / 14)): ix = x - w * 0.62 + k * 14 + rng.uniform(-3, 3); L.stroke([(ix, base - h + 6), (ix, base - h + 6 + rng.uniform(6, 20))], '#E8F2FF', 2, 0.5, alpha=0.8)   # icicles
    cx = x + w * 0.25; L.rect(cx - 8, base - h - w * 0.28, cx + 8, base - h - w * 0.12, '#8A7A6A', rough=0); L.rect(cx - 10, base - h - w * 0.3, cx + 10, base - h - w * 0.27, SNOW, rough=0)   # chimney
    for k in range(5): L.ellipse(cx + k * 9 + rng.uniform(-3, 3), base - h - w * 0.34 - k * 18, 9 + k * 4, 6 + k * 3, '#B8C0D8', alpha=0.35 - k * 0.05)   # smoke
    for k, fx in enumerate((-0.28, 0.0, 0.28)):
        for fy in (0.72, 0.28):
            wx, wy = x + fx * w, base - h * fy
            col = WARM if (lit and rng.uniform() < 0.8) else '#2A3048'
            L.rect(wx - w * 0.07, wy - h * 0.1, wx + w * 0.07, wy + h * 0.1, col, rough=0)
            L.stroke([(wx, wy - h * 0.1), (wx, wy + h * 0.1)], WOOD_D, 1.5); L.stroke([(wx - w * 0.07, wy), (wx + w * 0.07, wy)], WOOD_D, 1.5)
            L.rect(wx - w * 0.12, wy - h * 0.1, wx - w * 0.075, wy + h * 0.1, '#2E4A3A', rough=0); L.rect(wx + w * 0.075, wy - h * 0.1, wx + w * 0.12, wy + h * 0.1, '#2E4A3A', rough=0)   # shutters
            L.rect(wx - w * 0.08, wy + h * 0.1, wx + w * 0.08, wy + h * 0.115, SNOW, rough=0)   # snow on the sill
            if col == WARM: L.glow(wx, wy, w * 0.18, WARM, 0.35)
    if balcony:
        L.rect(x - w * 0.45, base - h * 0.5, x + w * 0.45, base - h * 0.46, WOOD, rough=0)
        for k in range(14): bx = x - w * 0.44 + k * w * 0.064; L.rect(bx, base - h * 0.58, bx + w * 0.03, base - h * 0.47, WOOD if k % 2 else shade(WOOD, 0.2), rough=0)   # carved balusters
        L.rect(x - w * 0.46, base - h * 0.6, x + w * 0.46, base - h * 0.57, SNOW, rough=0)
    L.rect(x - w * 0.08, base - h * 0.22, x + w * 0.08, base, WOOD_D, rough=0); L.stroke([(x - w * 0.06, base - h * 0.2), (x + w * 0.06, base - h * 0.2)], shade(WOOD_D, 0.3), 2)   # door
    L.poly(ell_pts(x, base + 4, w * 0.6, 8, 0, 16), SNOW_S, alpha=0.5)


def church_nicholas(L, x, base, s, rng, glow=1.0):
    """St Nicholas, Oberndorf (1818): white baroque nave, steep snowy roof, tower with onion dome and lantern."""
    nw, nh = s * 1.1, s * 0.5
    L.rect(x - nw * 0.3, base - nh, x + nw * 0.7, base, WALL, grad=0.35, light=LT, mottle=0.08)
    for k in range(4): L.rect(x - nw * 0.3 + k * nw * 0.33 - 6, base - nh, x - nw * 0.3 + k * nw * 0.33 + 6, base, shade(WALL, 0.15), rough=0)   # pilasters
    roof = [(x - nw * 0.34, base - nh + 4), (x - nw * 0.2, base - nh - s * 0.28), (x + nw * 0.62, base - nh - s * 0.28), (x + nw * 0.74, base - nh + 4)]
    L.poly(roof, '#5A3E30', grad=0.3, light=LT, smooth=False)
    L.poly([(x - nw * 0.35, base - nh), (x - nw * 0.2, base - nh - s * 0.29), (x + nw * 0.62, base - nh - s * 0.29), (x + nw * 0.5, base - nh - s * 0.2), (x - nw * 0.12, base - nh - s * 0.2)], SNOW, smooth=False)
    for k in range(3):   # tall arched windows, warm from the candles inside
        wx = x - nw * 0.12 + k * nw * 0.28; wy = base - nh * 0.55
        L.rect(wx - s * 0.04, wy - s * 0.1, wx + s * 0.04, wy + s * 0.12, WARM2, rough=0); L.ellipse(wx, wy - s * 0.1, s * 0.04, s * 0.04, WARM2)
        L.stroke([(wx, wy - s * 0.13), (wx, wy + s * 0.12)], '#7A4A2A', 1.5); L.glow(wx, wy, s * 0.12, WARM, 0.45 * glow)
        L.stroke([(wx - s * 0.045, wy + s * 0.125), (wx + s * 0.045, wy + s * 0.125)], SNOW, 3)
    tw = s * 0.26; tx = x - nw * 0.3 - tw * 0.1
    L.rect(tx - tw / 2, base - s * 1.1, tx + tw / 2, base, WALL, grad=0.35, light=LT, mottle=0.08)
    L.rect(tx - tw / 2, base - s * 1.1, tx - tw / 2 + 6, base, light(WALL, 0.2), rough=0)
    for yy in (0.45, 0.78): L.rect(tx - tw / 2 - 4, base - s * yy - 4, tx + tw / 2 + 4, base - s * yy + 4, shade(WALL, 0.2), rough=0)   # string courses
    L.ellipse(tx, base - s * 0.92, tw * 0.28, tw * 0.28, '#F4EEDC', grad=0.3, light=LT); L.stroke([(tx, base - s * 0.92), (tx, base - s * 0.92 - tw * 0.2)], '#2A2A2A', 2.5); L.stroke([(tx, base - s * 0.92), (tx + tw * 0.14, base - s * 0.92)], '#2A2A2A', 2.5)   # clock at midnight-ish
    L.rect(tx - tw * 0.18, base - s * 1.04, tx + tw * 0.18, base - s * 0.98, '#2A2A3A', rough=0)   # belfry louvre
    dome = [(tx - tw * 0.62, base - s * 1.1), (tx - tw * 0.7, base - s * 1.2), (tx - tw * 0.4, base - s * 1.32), (tx - tw * 0.12, base - s * 1.36), (tx, base - s * 1.46),
            (tx + tw * 0.12, base - s * 1.36), (tx + tw * 0.4, base - s * 1.32), (tx + tw * 0.7, base - s * 1.2), (tx + tw * 0.62, base - s * 1.1)]
    L.poly(dome, '#3A5A4E', grad=0.45, light=LT)   # verdigris onion dome
    L.poly([(tx - tw * 0.66, base - s * 1.18), (tx - tw * 0.4, base - s * 1.3), (tx - tw * 0.1, base - s * 1.34), (tx - tw * 0.2, base - s * 1.26), (tx - tw * 0.55, base - s * 1.16)], SNOW, alpha=0.9)
    L.rect(tx - tw * 0.1, base - s * 1.56, tx + tw * 0.1, base - s * 1.46, '#3A5A4E', rough=0); L.ellipse(tx, base - s * 1.6, tw * 0.12, tw * 0.1, '#3A5A4E')   # lantern + small onion
    L.stroke([(tx, base - s * 1.62), (tx, base - s * 1.76)], GOLD, 3); L.stroke([(tx - tw * 0.08, base - s * 1.71), (tx + tw * 0.08, base - s * 1.71)], GOLD, 3); L.ellipse(tx, base - s * 1.65, 4, 4, GOLD)   # gilt cross + ball
    L.rect(tx - tw * 0.16, base - s * 0.22, tx + tw * 0.16, base, '#4A2E20', rough=0); L.ellipse(tx, base - s * 0.22, tw * 0.16, tw * 0.12, '#4A2E20'); L.glow(tx, base - s * 0.1, s * 0.14, WARM, 0.5 * glow)   # open door, light spilling
    L.poly([(tx - tw * 0.16, base), (tx + tw * 0.16, base), (tx + tw * 0.5, base + s * 0.12), (tx - tw * 0.4, base + s * 0.12)], WARM, alpha=0.35 * glow)
    L.tag('St Nicholas church, Oberndorf'); L.tag('onion-dome tower'); L.tag('candlelit church windows')


def salzach(L, W, y0, y1, rng, flood=False, lights=()):
    n = 30
    for k in range(n):
        t = k / (n - 1); L.rect(0, y0 + (y1 - y0) * k / n, W, y0 + (y1 - y0) * (k + 1) / n + 3, mix('#1A2A4A', '#2E4470' if not flood else '#3A4A60', t), rough=0, grad=0.0, mottle=0.0)
    for _ in range(int((y1 - y0) / 3)):
        x, y = rng.uniform(0, W), rng.uniform(y0, y1); ln = rng.uniform(20, 90) * (0.4 + (y - y0) / (y1 - y0))
        L.stroke([(x, y), (x + ln, y + (6 if flood else 0))], '#7A90C0', 1.5, alpha=0.35)   # current lines
    for lx in lights:   # wobbling reflections of lit windows
        for k in range(14): yy = y0 + 10 + k * (y1 - y0) / 18; L.stroke([(lx - rng.uniform(4, 16), yy), (lx + rng.uniform(4, 16), yy)], WARM, 2.5, alpha=0.55 - k * 0.03)
    for _ in range(14 if flood else 8):   # ice floes with snow tops
        x, y = rng.uniform(0, W), rng.uniform(y0 + 20, y1 - 10); w = rng.uniform(30, 90) * (0.5 + (y - y0) / (y1 - y0))
        fl = ell_pts(x, y, w, w * 0.25, rng.uniform(-0.2, 0.2), 10, 0.3, rng); L.poly(fl, '#C8D4EC', grad=0.3, light=LT); L.poly(ell_pts(x - w * 0.1, y - w * 0.06, w * 0.7, w * 0.12, 0, 10), SNOW_L, alpha=0.8)
        L.stroke([(x - w, y + w * 0.2), (x + w, y + w * 0.2)], '#0E1A30', 2, alpha=0.5)
    L.tag('the Salzach river'); L.tag('ice floes')
    if flood: L.tag('river in flood')


def fence(L, x0, x1, y, rng, h=60):
    for x in np.arange(x0, x1, 46):
        yy = y + rng.uniform(-4, 4); L.rect(x - 4, yy - h, x + 4, yy, WOOD, grad=0.3, light=LT, rough=0); L.ellipse(x, yy - h, 7, 4, SNOW)
    for f in (0.35, 0.75): L.stroke([(x0, y - h * f), (x1, y - h * f)], WOOD, 5); L.stroke([(x0, y - h * f - 3), (x1, y - h * f - 3)], SNOW, 2.5, alpha=0.9)
    L.tag('wooden fence')


def lantern(L, x, y, s, lit=1.0):
    L.stroke([(x, y - s * 1.2), (x, y - s * 0.6)], '#2A2A2A', max(1.5, s * 0.06))
    L.poly([(x - s * 0.35, y - s * 0.6), (x + s * 0.35, y - s * 0.6), (x + s * 0.3, y + s * 0.4), (x - s * 0.3, y + s * 0.4)], WARM if lit else '#5A5A6A', grad=0.3, light=LT, smooth=False)
    L.poly([(x - s * 0.45, y - s * 0.6), (x, y - s * 0.95), (x + s * 0.45, y - s * 0.6)], '#2A2A2A', smooth=False); L.rect(x - s * 0.38, y + s * 0.4, x + s * 0.38, y + s * 0.5, '#2A2A2A', rough=0)
    L.stroke([(x, y - s * 0.6), (x, y + s * 0.4)], '#2A2A2A', max(1, s * 0.04)); L.ellipse(x, y, s * 0.1, s * 0.18, '#FFF4C8')
    if lit: L.glow(x, y, s * 2.2, WARM, 0.55 * lit)


def woodpile(L, x, base, w, rng):
    for r in range(4):
        for k in range(int(w / 26)):
            cx = x - w / 2 + 13 + k * 26 + (r % 2) * 13; cy = base - 13 - r * 24
            if cx > x + w / 2 - 10: continue
            L.ellipse(cx, cy, 13, 12, '#B8946A', grad=0.3, light=LT); L.ellipse(cx, cy, 6, 5, '#8A6A48'); L.ellipse(cx, cy, 2, 2, '#6A4A30')
    L.poly([(x - w / 2, base - 100), (x + w / 2, base - 100), (x + w / 2 - 10, base - 110), (x - w / 2 + 10, base - 112)], SNOW)
    L.tag('woodpile')


def sledge(L, x, base, s):
    L.stroke([(x - s, base), (x + s * 0.8, base), (x + s, base - s * 0.25)], WOOD_D, max(3, s * 0.06))
    L.rect(x - s * 0.9, base - s * 0.35, x + s * 0.7, base - s * 0.25, WOOD, grad=0.3, light=LT, rough=0)
    for k in range(4): L.stroke([(x - s * 0.8 + k * s * 0.48, base), (x - s * 0.8 + k * s * 0.48, base - s * 0.3)], WOOD_D, max(2, s * 0.04))
    L.rect(x - s * 0.9, base - s * 0.4, x + s * 0.7, base - s * 0.34, SNOW, rough=0)
    L.tag('wooden sledge')


def candle(L, x, base, h, w=None, lit=True, wax='#F2EAD8'):
    w = w or h * 0.16
    L.rect(x - w / 2, base - h, x + w / 2, base, wax, grad=0.4, light=LT, rough=0)
    L.stroke([(x - w * 0.3, base - h), (x - w * 0.35, base - h + h * 0.25)], light(wax, 0.4), max(1, w * 0.18), alpha=0.8)   # wax drip
    L.stroke([(x, base - h), (x, base - h - h * 0.06)], '#2A2A2A', max(1, w * 0.08))
    if lit:
        L.poly([(x, base - h - h * 0.34), (x + w * 0.38, base - h - h * 0.1), (x, base - h - h * 0.02), (x - w * 0.38, base - h - h * 0.1)], WARM2)
        L.poly([(x, base - h - h * 0.26), (x + w * 0.2, base - h - h * 0.1), (x, base - h - h * 0.05), (x - w * 0.2, base - h - h * 0.1)], '#FFF6D8')
        L.glow(x, base - h - h * 0.12, h * 0.9, WARM, 0.45)


def guitar(L, x, y, s, ang=-0.5):
    """Early-1800s Viennese guitar: small figure-eight body, rosette, bridge, six strings, slotted head."""
    ca, sa = np.cos(ang), np.sin(ang)
    def R(px, py): return (x + px * ca - py * sa, y + px * sa + py * ca)
    lower = [R(*p) for p in ell_pts(0, 0, s * 0.42, s * 0.36, 0, 28)]
    upper = [R(*p) for p in ell_pts(-s * 0.55, 0, s * 0.32, s * 0.28, 0, 24)]
    for poly in (lower, upper): L.poly(poly, '#C8904A', grad=0.45, light=LT)
    L.poly([R(-s * 0.4, -s * 0.22), R(-s * 0.1, -s * 0.26), R(-s * 0.1, s * 0.26), R(-s * 0.4, s * 0.22)], '#C8904A')
    for poly in (lower, upper): outline(L, poly, max(1.5, s * 0.012), alpha=0.7)
    L.ellipse(*R(-s * 0.32, 0), s * 0.11, s * 0.11, '#1E120A')
    for k in range(16): a = k / 16 * 2 * np.pi; L.ellipse(*R(-s * 0.32 + np.cos(a) * s * 0.13, np.sin(a) * s * 0.13), s * 0.012, s * 0.012, '#F2E2B0' if k % 2 else '#3A2414')   # mother-of-pearl rosette
    L.poly([R(s * 0.14, -s * 0.12), R(s * 0.2, -s * 0.12), R(s * 0.2, s * 0.12), R(s * 0.14, s * 0.12)], '#3A2414')   # bridge
    L.poly([R(-s * 0.82, -s * 0.06), R(-s * 1.55, -s * 0.045), R(-s * 1.55, s * 0.045), R(-s * 0.82, s * 0.06)], '#3A2414', grad=0.3, light=LT)   # ebony neck
    for k in range(9): fx = -s * (0.86 + k * 0.075); L.stroke([R(fx, -s * 0.05), R(fx, s * 0.05)], '#D8D0C0', max(1, s * 0.006))   # frets
    L.poly([R(-s * 1.55, -s * 0.08), R(-s * 1.85, -s * 0.09), R(-s * 1.88, s * 0.09), R(-s * 1.55, s * 0.08)], '#5A3A22', grad=0.3, light=LT)   # head
    for k in range(3):
        for d in (-1, 1): L.ellipse(*R(-s * (1.62 + k * 0.08), d * s * 0.11), s * 0.018, s * 0.012, '#E8D8B0')   # tuning pegs
    for k in range(6): o = (k - 2.5) * s * 0.015; L.stroke([R(s * 0.17, o * 1.6), R(-s * 1.6, o)], '#F4EEDC', max(0.8, s * 0.004), alpha=0.9)   # strings
    L.stroke([R(-s * 0.2, -s * 0.34), R(s * 0.3, -s * 0.28)], '#F2D8A0', max(1.5, s * 0.02), alpha=0.6)   # candle sheen on the varnish


def poem_sheet(L, x, y, w, h, rng, ang=-0.08):
    pts = [(x, y), (x + w, y + w * ang), (x + w - w * ang * 0.4, y + h + w * ang), (x - w * ang * 0.4, y + h)]
    L.poly(pts, '#F2E8CE', grad=0.3, light=LT, smooth=False)
    for k in range(int(h / 18)):   # handwritten lines, unreadable scribble
        yy = y + 22 + k * 18; xx = x + 16
        while xx < x + w - 30:
            ln = rng.uniform(14, 40); L.stroke([(xx, yy + (xx - x) * ang), (xx + ln * 0.5, yy - 3 + (xx - x) * ang), (xx + ln, yy + (xx - x) * ang)], '#3A2A20', 1.3, alpha=0.75); xx += ln + rng.uniform(6, 12)
    L.stroke([pts[1], pts[2]], shade('#F2E8CE', 0.2), 2, alpha=0.6)


def quill_inkwell(L, x, base, s):
    L.poly([(x - s * 0.3, base), (x - s * 0.24, base - s * 0.35), (x + s * 0.24, base - s * 0.35), (x + s * 0.3, base)], '#1E2A3A', grad=0.4, light=LT)
    L.ellipse(x, base - s * 0.35, s * 0.24, s * 0.06, '#0E1218'); L.stroke([(x - s * 0.2, base - s * 0.3), (x - s * 0.18, base - s * 0.05)], '#6A8AB0', max(1.5, s * 0.03), alpha=0.6)
    L.stroke([(x, base - s * 0.35), (x + s * 0.5, base - s * 1.4)], '#E8E0CC', max(1.5, s * 0.025))
    vane = [(x + s * 0.12, base - s * 0.6), (x + s * 0.55, base - s * 1.5), (x + s * 0.62, base - s * 1.3), (x + s * 0.3, base - s * 0.7)]
    L.poly(vane, '#F4EEE0', grad=0.4, light=LT); [L.stroke([(x + s * (0.2 + k * 0.04), base - s * (0.7 + k * 0.08)), (x + s * (0.32 + k * 0.04), base - s * (0.68 + k * 0.08))], '#C8BCA8', 1, alpha=0.7) for k in range(8)]


def nave_interior(L, W, H, rng, floor_y=1650, candles=True):
    """Baroque village nave by candlelight: barrel vault with ribs, pilasters, dark arched windows, gilt altar, stone floor."""
    L.rect(0, 0, W, floor_y, '#5A4E44', grad=0.4, light=(0, 1), rough=0)
    for k in range(12): t = k / 11; L.stroke([(-W * 0.1 + t * W * 1.2, 0), (W * 0.5, 420)], '#4A3E36', 6, alpha=0.4)
    for k in range(6):   # vault ribs converging toward the altar
        y = 80 + k * 70; L.poly([(0, y), (W, y), (W, y + 26), (0, y + 26)], '#6E6052', alpha=0.35)
    for x in (110, W - 110, 360, W - 360):
        L.rect(x - 34, 300, x + 34, floor_y, '#8A7A68', grad=0.4, light=LT, rough=0); L.rect(x - 44, 290, x + 44, 330, '#A89478', rough=0); L.rect(x - 44, floor_y - 60, x + 44, floor_y, '#6A5A4A', rough=0)   # pilasters with capitals
        L.stroke([(x - 30, 330), (x - 30, floor_y - 60)], light('#8A7A68', 0.3), 3, alpha=0.6)
    for x in (235, W - 235):
        L.rect(x - 60, 520, x + 60, 960, '#1E2A4E', rough=0); L.ellipse(x, 520, 60, 60, '#1E2A4E'); L.stroke([(x, 470), (x, 960)], '#3A3A4A', 3); L.stroke([(x - 60, 740), (x + 60, 740)], '#3A3A4A', 3)
        for _ in range(8): L.ellipse(x + rng.uniform(-50, 50), rng.uniform(520, 940), 2, 2, '#FFFFFF', alpha=0.6)   # snow-light stars through the glass
    ax = W * 0.5   # gilt altar retable
    L.rect(ax - 170, 640, ax + 170, 1260, '#4A2E24', grad=0.3, light=LT, rough=0)
    for k in range(22): a = np.pi + k / 21 * np.pi; L.stroke([(ax, 560), (ax + np.cos(a) * 260, 560 + np.sin(a) * 200)], '#F2D27A', 5, 1, alpha=0.45)   # gilt gloriole rays
    L.poly([(ax - 200, 650), (ax - 190, 590), (ax - 120, 560), (ax - 60, 600), (ax - 40, 520), (ax, 480), (ax + 40, 520), (ax + 60, 600), (ax + 120, 560), (ax + 190, 590), (ax + 200, 650)], GOLD, grad=0.4, light=LT)   # broken scrolled pediment
    L.ellipse(ax, 560, 34, 34, '#FFF0B8', alpha=0.9); L.glow(ax, 560, 90, '#FFE6A0', 0.4)   # dove of the Holy Spirit in a burst
    for d in (-1, 1): L.rect(ax + d * 150 - 18, 640, ax + d * 150 + 18, 1260, GOLD, grad=0.4, light=LT, rough=0); L.stroke([(ax + d * 150 - 10, 650), (ax + d * 150 - 10, 1250)], '#FFF0B8', 3, alpha=0.7)   # gilt columns
    L.rect(ax - 110, 700, ax + 110, 1040, '#7A3A2E', grad=0.3, light=LT, rough=0); L.ellipse(ax, 840, 46, 60, '#E8C8A0', alpha=0.8); L.poly([(ax - 60, 1000), (ax, 880), (ax + 60, 1000)], '#2E4A8A', alpha=0.8)   # altarpiece: blurred Madonna in blue
    L.rect(ax - 230, 1260, ax + 230, 1380, '#E8E0D0', grad=0.3, light=LT, rough=0); L.rect(ax - 230, 1260, ax + 230, 1280, GOLD, rough=0)   # altar table + frontal
    if candles:
        for d in (-170, -110, 110, 170): candle(L, ax + d, 1262, 90, 14)
        L.glow(ax, 1100, 420, WARM, 0.35)
    L.rect(0, floor_y, W, H, '#6A5E52', rough=0)
    for k in range(14): y = floor_y + (H - floor_y) * (k / 14) ** 1.6; L.stroke([(0, y), (W, y)], '#4E443A', 2, alpha=0.6)   # flagstone courses
    for k in range(-8, 9): L.stroke([(W * 0.5 + k * 30, floor_y), (W * 0.5 + k * 200, H)], '#4E443A', 2, alpha=0.4)
    L.tag('baroque nave'); L.tag('gilt altar'); L.tag('altar candles'); L.tag('arched windows'); L.tag('stone flags')


def pews(L, x0, x1, y0, rows, rng, h0=50, h1=140):
    for r in range(rows):
        t = r / max(1, rows - 1); y = y0 + t * t * 520 + t * 120; hh = h0 + (h1 - h0) * t
        L.rect(x0 - t * 120, y - hh, x1 + t * 120, y - hh * 0.75, '#5A3A26', grad=0.3, light=LT, rough=0)   # back rail
        L.rect(x0 - t * 120, y - hh * 0.75, x1 + t * 120, y, '#4A2E1E', rough=0); L.stroke([(x0 - t * 120, y - hh), (x1 + t * 120, y - hh)], '#C8905A', 2 + t * 2, alpha=0.7)   # candle sheen on the rail
        for e in (x0 - t * 120, x1 + t * 120): L.poly([(e - 10 - t * 8, y), (e - 10 - t * 8, y - hh * 1.1), (e + 10 + t * 8, y - hh * 1.2), (e + 10 + t * 8, y)], '#3E2618', grad=0.3, light=LT, smooth=False)   # carved pew ends
    L.tag('wooden pews')


def organ(L, x, base, w, h, rng, damp=True):
    L.rect(x - w / 2, base - h * 0.4, x + w / 2, base, '#5A3A26', grad=0.35, light=LT, rough=0)   # case
    for k in range(13):
        px = x - w * 0.42 + k * w * 0.07; ph = h * (0.45 + 0.3 * np.sin(k / 12 * np.pi))
        L.rect(px - w * 0.025, base - h * 0.4 - ph, px + w * 0.025, base - h * 0.4, '#C8C4B8', grad=0.45, light=LT, rough=0)   # tin pipes
        L.poly([(px - w * 0.025, base - h * 0.4 - ph * 0.12), (px, base - h * 0.4 - ph * 0.08), (px + w * 0.025, base - h * 0.4 - ph * 0.12)], '#2A2A2A', alpha=0.7)   # mouths
        L.stroke([(px - w * 0.015, base - h * 0.4 - ph), (px - w * 0.015, base - h * 0.42)], '#F4F2E8', 2, alpha=0.6)
    L.poly([(x - w / 2 - 10, base - h * 0.4), (x, base - h * 1.05), (x + w / 2 + 10, base - h * 0.4)], GOLD, alpha=0.25, smooth=False)
    for d in (-1, 1): L.poly([(x + d * w * 0.5, base - h * 0.4), (x + d * w * 0.56, base - h * 0.9), (x + d * w * 0.46, base - h * 0.95), (x + d * w * 0.44, base - h * 0.4)], '#4A2E1E', grad=0.3, light=LT)   # carved wings
    L.rect(x - w * 0.3, base - h * 0.28, x + w * 0.3, base - h * 0.2, '#F2EEE4', rough=0); [L.rect(x - w * 0.3 + k * w * 0.05 + w * 0.03, base - h * 0.28, x - w * 0.3 + k * w * 0.05 + w * 0.05, base - h * 0.24, '#1A1A1A', rough=0) for k in range(11)]   # keyboard
    for k in range(4): L.ellipse(x + (k - 1.5) * w * 0.18, base - h * 0.34, w * 0.02, w * 0.02, '#E8E0D0')   # stop knobs
    if damp:
        for _ in range(5): sx = rng.uniform(x - w * 0.45, x + w * 0.45); L.poly([(sx - 14, base - h * 0.4), (sx + 14, base - h * 0.4), (sx + 8, base - h * 0.1), (sx - 6, base - h * 0.15)], '#3A2418', alpha=0.45)   # water stains
        L.tag('water-stained organ case')
    L.tag('the old organ'); L.tag('organ pipes'); L.tag('keyboard')


def globe_night(L, cx, cy, r, rng):
    L.glow(cx, cy, r * 1.4, '#4A6AC8', 0.35)
    L.poly(ell_pts(cx, cy, r, r, 0, 60), '#1E3A72', grad=0.5, light=LT)
    conts = [(-0.35, -0.35, 0.3, 0.22), (-0.2, 0.2, 0.18, 0.3), (0.25, -0.3, 0.32, 0.18), (0.35, 0.05, 0.18, 0.24), (0.05, -0.05, 0.12, 0.16), (0.55, 0.45, 0.15, 0.1)]
    for (u, v, a, b) in conts:
        L.poly(ell_pts(cx + u * r, cy + v * r, a * r, b * r, rng.uniform(-0.5, 0.5), 18, 0.35, rng), '#3E5A80', grad=0.3, light=LT)
        for _ in range(int(260 * a * b / 0.04)): L.ellipse(cx + (u + rng.normal(0, a * 0.45)) * r, cy + (v + rng.normal(0, b * 0.45)) * r, 2.2, 2.2, WARM, alpha=rng.uniform(0.5, 1))   # city lights
    for k in range(5): L.stroke([(cx - r * np.cos(np.arcsin((k - 2) / 2.6)), cy + (k - 2) / 2.6 * r), (cx + r * np.cos(np.arcsin((k - 2) / 2.6)), cy + (k - 2) / 2.6 * r)], '#4A6AA8', 1.5, alpha=0.35)   # latitude lines
    L.stroke([(cx - r * 0.6, cy - r * 0.78), (cx - r * 0.95, cy - r * 0.1)], '#C8D8FF', 6, 2, alpha=0.45)   # limb light
    L.tag('globe of lit windows'); L.tag('city lights')


def music_notes(L, pts, s, col='#FFE8A8'):
    for k, (x, y) in enumerate(pts):
        L.ellipse(x, y, s * 0.32, s * 0.24, col); L.stroke([(x + s * 0.28, y), (x + s * 0.28, y - s * 1.1)], col, max(1.5, s * 0.08))
        if k % 2: L.stroke([(x + s * 0.28, y - s * 1.1), (x + s * 0.8, y - s * 0.9)], col, max(2, s * 0.14))
    L.tag('music notes drifting')
