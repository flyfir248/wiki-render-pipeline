"""Winchester house (4 Jan) environment library, Level-2. Santa Clara Valley orchards, a Queen Anne mansion that grows
wing by wing (clapboard, sash windows with trim, steep shingled gables, turrets, cupolas, finials, porches,
scaffolding), the door that opens onto air, the stair into the ceiling, tiny switchback steps, a candle-lit seance
room, and the seven-storey tower that fell in 1906. Palette: butter-yellow siding, oxblood and sage trim, slate-red
shingles, orchard greens, warm Californian light; dusk violets for the legend."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
SIDING, TRIM, TRIM2, ROOF, ROOF_D = '#E8D090', '#7A2E2A', '#6A8A6A', '#8A3A2E', '#5A2A22'


def sky(L, W, y1, rng, mode='day'):
    top, bot = {'day': ('#5A9AD0', '#F4ECD8'), 'dusk': ('#3A3A6A', '#F0A878'), 'storm': ('#6A6A70', '#C8B8A0'), 'night': ('#141A30', '#3A3A5A')}[mode]
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.3), rough=0, grad=0.0)
    if mode in ('day', 'dusk', 'storm'):
        for _ in range(5):
            cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(160, 320)
            for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy - rng.uniform(0, w * 0.12), w * 0.22, w * 0.1, 0, 14, 0.15, rng), {'day': '#FFFFFF', 'dusk': '#F8C0A0', 'storm': '#9A9A9C'}[mode], grad=0.35, light=LT, alpha=0.92)
        L.tag('clouds')
    if mode == 'night': [L.ellipse(rng.uniform(0, W), rng.uniform(0, y1 * 0.7), 2, 2, '#FFFFFF', alpha=0.8) for _ in range(80)]; L.poly(ell_pts(W * 0.8, y1 * 0.2, 40, 40, 0, 20), '#F4F0D8'); L.glow(W * 0.8, y1 * 0.2, 160, '#E8E8F8', 0.3); L.tag('moon')
    L.tag('California sky')


def hills(L, W, y, rng, mode='day'):
    for k, (h, c) in enumerate(((140, '#9AA88A'), (90, '#8AA070'))):
        c = c if mode == 'day' else mix(c, '#4A3A6A', 0.5)
        pts = [(x, y - h * (0.4 + 0.6 * np.sin(x / (260 + k * 90) + k * 2) ** 2)) for x in np.linspace(-20, W + 20, 30)]
        L.poly(pts + [(W + 20, y), (-20, y)], c, grad=0.3, light=LT, alpha=0.92)
    wx = W * 0.85; c = '#7A6A5A' if mode == 'day' else '#3A3048'
    L.rect(wx - 10, y - 150, wx + 10, y - 40, c, rough=0); [L.stroke([(wx + d * 30, y - 20), (wx + d * 8, y - 140)], c, 4) for d in (-1, 1)]; L.poly(ell_pts(wx, y - 160, 34, 20, 0, 12), c)
    L.tag('Santa Cruz foothills'); L.tag('distant water tower')


def orchard(L, W, y0, y1, rng, bloom=False, mode='day'):
    L.rect(0, y0, W, y1, '#9AB060' if mode == 'day' else '#4A5A4A', grad=0.3, light=LT, rough=0, mottle=0.12)
    rows = 6
    for j in range(rows):
        t = j / (rows - 1); y = y0 + (y1 - y0) * (0.05 + 0.9 * t ** 1.4); s = 14 + 60 * t ** 1.4
        for x in np.arange(-rng.uniform(0, s * 3), W + s * 3, s * 3.2):
            L.stroke([(x, y), (x, y - s * 0.8)], '#5A4A38', max(2, s * 0.12))
            c = rng.choice(['#4A7A3A', '#5A8A40', '#3A6A30']) if not bloom else rng.choice(['#F4E0E8', '#F8F0F0', '#E8C8D8'])
            if mode != 'day': c = mix(c, '#3A3A5A', 0.45)
            for _ in range(4): L.poly(ell_pts(x + rng.uniform(-s * 0.5, s * 0.5), y - s * rng.uniform(0.9, 1.4), s * 0.6, s * 0.4, 0, 10, 0.25, rng), c, grad=0.35, light=LT)
    L.tag('apricot orchards' if not bloom else 'orchards in blossom')


def _gable(L, x0, x1, top, peak, col, rng, shingles=True):
    roof = [(x0 - 14, top), ((x0 + x1) / 2, peak), (x1 + 14, top)]
    L.poly(roof, col, grad=0.45, light=LT, smooth=False)
    if shingles:
        for k in range(1, int((top - peak) / 14)):
            yy = peak + k * 14; t = (yy - peak) / (top - peak); a = (x0 + x1) / 2 - (x1 - x0 + 28) / 2 * t; b = (x0 + x1) / 2 + (x1 - x0 + 28) / 2 * t
            L.stroke([(a, yy), (b, yy)], shade(col, 0.3), 1.5, alpha=0.6)
            for xx in np.arange(a + (k % 2) * 9, b, 18): L.stroke([(xx, yy), (xx, yy - 12)], shade(col, 0.25), 1, alpha=0.4)
    L.stroke(roof, shade(col, 0.4), 4, smooth=False); L.stroke([((x0 + x1) / 2, peak), ((x0 + x1) / 2, peak - 30)], '#2A2A2E', 4); L.ellipse((x0 + x1) / 2, peak - 32, 5, 5, '#C8A040')   # finial


def window(L, x, y, w, h, lit=False, trim=TRIM, stained=False):
    L.rect(x - w / 2 - 6, y - h / 2 - 10, x + w / 2 + 6, y + h / 2 + 8, trim, grad=0.3, light=LT, rough=0)
    L.poly([(x - w / 2 - 10, y - h / 2 - 10), (x, y - h / 2 - 24), (x + w / 2 + 10, y - h / 2 - 10)], trim, smooth=False)   # pediment
    gl = '#FFD88A' if lit else '#3A4A5A'
    L.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, gl, grad=0.3, light=LT, rough=0)
    if stained:
        for k in range(6): L.poly(ell_pts(x + (k % 3 - 1) * w * 0.28, y - h * 0.25 + (k // 3) * h * 0.4, w * 0.14, h * 0.16, 0, 8), ['#C83A4A', '#3A8AC8', '#E8C040', '#4AA86A'][k % 4], alpha=0.85)
    else: L.stroke([(x - w / 2 + 4, y - h / 2 + 6), (x - w / 2 + 12, y + h / 2 - 10)], '#8AA8C8' if not lit else '#FFF4C8', 3, alpha=0.6)
    L.stroke([(x - w / 2, y), (x + w / 2, y)], '#F2EEE4', 3); L.stroke([(x, y - h / 2), (x, y + h / 2)], '#F2EEE4', 2)
    L.rect(x - w / 2 - 8, y + h / 2 + 4, x + w / 2 + 8, y + h / 2 + 10, '#F2EEE4', rough=0)
    if lit: L.glow(x, y, w * 1.2, '#FFD88A', 0.3)


def wing(L, x0, x1, base, floors, rng, fh=120, roof='gable', col=SIDING, lit=0.0, scaffold=False, unfinished=False, nwin=None):
    """One clapboard wing: siding with board lines, corner boards, windows per floor, belt course, steep gable or
    mansard roof. Returns the roof-line y."""
    top = base - floors * fh
    if unfinished:
        for xx in np.arange(x0, x1 + 1, 30): L.stroke([(xx, base), (xx, top)], '#C8A878', 5)
        for k in range(floors + 1): L.stroke([(x0, base - k * fh), (x1, base - k * fh)], '#B8986A', 7)
        L.tag('timber frame going up')
    else:
        L.rect(x0, top, x1, base, col, grad=0.4, light=LT, rough=0)
        for yy in np.arange(top + 8, base, 10): L.stroke([(x0, yy), (x1, yy)], shade(col, 0.25), 1.2, alpha=0.5)
        L.rect(x0 - 4, top, x0 + 8, base, '#F2EEE4', rough=0); L.rect(x1 - 8, top, x1 + 4, base, '#F2EEE4', rough=0)
        for k in range(1, floors): L.rect(x0, base - k * fh - 5, x1, base - k * fh + 5, TRIM2, rough=0)
        nw = nwin or max(1, int((x1 - x0) / 80))
        for k in range(floors):
            for j in range(nw): window(L, x0 + (x1 - x0) * (j + 0.5) / nw, base - k * fh - fh * 0.5, min(max(40, fh * 0.28), (x1 - x0) / nw * 0.45), fh * 0.5, lit=rng.uniform() < lit)
    if roof == 'gable': _gable(L, x0, x1, top, top - (x1 - x0) * 0.55, ROOF, rng)
    elif roof == 'mansard':
        L.poly([(x0 - 10, top), (x0 + 20, top - fh * 0.8), (x1 - 20, top - fh * 0.8), (x1 + 10, top)], ROOF_D, grad=0.4, light=LT, smooth=False)
        for xx in np.linspace(x0 + 40, x1 - 40, max(1, int((x1 - x0) / 100))): L.rect(xx - 14, top - fh * 0.6, xx + 14, top - fh * 0.15, '#3A4A5A', rough=0); L.poly([(xx - 20, top - fh * 0.6), (xx, top - fh * 0.78), (xx + 20, top - fh * 0.6)], TRIM)
        L.stroke([(x0 + 20, top - fh * 0.8), (x1 - 20, top - fh * 0.8)], '#2A2A2E', 4); [L.stroke([(xx, top - fh * 0.8), (xx, top - fh * 0.95)], '#2A2A2E', 2) for xx in np.arange(x0 + 20, x1 - 20, 14)]
    elif roof == 'flat': L.rect(x0 - 8, top - 12, x1 + 8, top, TRIM, rough=0)
    if scaffold:
        for xx in np.arange(x0 - 30, x1 + 40, 70): L.stroke([(xx, base), (xx, top - 60)], '#B8986A', 6)
        for yy in np.arange(base - fh * 0.5, top - 40, -fh * 0.9): L.stroke([(x0 - 40, yy), (x1 + 40, yy)], '#A88858', 8); L.stroke([(x0 - 30, yy), (x0 + 40, yy - fh * 0.9)], '#B8986A', 3)
        L.tag('scaffolding')
    return top


def turret(L, x, base, w, h, rng, lit=0.0, cupola=False):
    L.rect(x - w / 2, base - h, x + w / 2, base, SIDING, grad=0.45, light=LT, rough=0)
    for yy in np.arange(base - h + 8, base, 10): L.stroke([(x - w / 2, yy), (x + w / 2, yy)], shade(SIDING, 0.25), 1.2, alpha=0.5)
    L.rect(x - w / 2, base - h, x - w / 2 + w * 0.18, base, shade(SIDING, 0.25), rough=0, alpha=0.6); L.rect(x + w / 2 - w * 0.18, base - h, x + w / 2, base, light(SIDING, 0.2), rough=0, alpha=0.5)   # roundness
    for yy in np.arange(base - 80, base - h + 40, -120): window(L, x, yy, w * 0.35, 60, lit=rng.uniform() < lit)
    if cupola:
        L.rect(x - w * 0.3, base - h - 60, x + w * 0.3, base - h, '#F2EEE4', rough=0); [L.rect(xx - 6, base - h - 50, xx + 6, base - h - 10, '#3A4A5A', rough=0) for xx in (x - w * 0.15, x, x + w * 0.15)]
        L.poly([(x - w * 0.4, base - h - 60), (x, base - h - 60 - w * 0.6), (x + w * 0.4, base - h - 60)], ROOF_D, grad=0.4, light=LT, smooth=False)
    else: L.poly([(x - w / 2 - 12, base - h), (x, base - h - w * 1.6), (x + w / 2 + 12, base - h)], ROOF_D, grad=0.45, light=LT, smooth=False)
    tip = base - h - (w * 1.6 if not cupola else 60 + w * 0.6); L.stroke([(x, tip), (x, tip - 40)], '#2A2A2E', 4); L.ellipse(x, tip - 42, 6, 6, '#C8A040')
    L.tag('witch-hat turret' if not cupola else 'cupola')


def porch(L, x0, x1, base, h, rng):
    L.rect(x0, base - 16, x1, base, '#F2EEE4', rough=0); L.rect(x0 - 10, base - h - 18, x1 + 10, base - h, TRIM, grad=0.3, light=LT, rough=0)
    for xx in np.linspace(x0 + 8, x1 - 8, max(2, int((x1 - x0) / 60))): L.rect(xx - 5, base - h, xx + 5, base - 16, '#F2EEE4', rough=0); L.poly(ell_pts(xx, base - h + 4, 14, 6, 0, 8), '#F2EEE4')
    for xx in np.arange(x0, x1, 12): L.stroke([(xx, base - 16), (xx, base - 50)], '#F2EEE4', 2)
    L.stroke([(x0, base - 50), (x1, base - 50)], '#F2EEE4', 4); L.tag('gingerbread porch')


def farmhouse(L, cx, base, s, rng, lit=0.0):
    k = s / 100
    wing(L, cx - 160 * k, cx + 160 * k, base, 2, rng, fh=110 * k, roof='gable', lit=lit); porch(L, cx - 180 * k, cx + 180 * k, base, 90 * k, rng)
    L.rect(cx + 90 * k, base - 330 * k, cx + 120 * k, base - 260 * k, '#8A4A3A', rough=0); L.tag('brick chimney'); L.tag('eight-room farmhouse')


def mansion(L, cx, base, s, rng, stage=3, lit=0.15, tower7=True, scaffold=False):
    """Grows with stage: 0 farmhouse, 1 two new wings, 2 towers and porches, 3 the sprawl with the seven-storey tower."""
    k = s / 100; U = lambda a: cx + a * k
    if stage >= 3 and tower7:
        turret(L, U(-140), base - 260 * k, 70 * k, 640 * k, rng, lit, cupola=True); L.tag('seven-storey tower')
    if stage >= 2:
        wing(L, U(-460), U(-260), base - 40 * k, 3, rng, 100 * k, 'mansard', lit=lit)
        wing(L, U(260), U(480), base - 30 * k, 3, rng, 100 * k, 'gable', lit=lit, scaffold=scaffold)
        turret(L, U(-260), base - 40 * k, 60 * k, 380 * k, rng, lit); turret(L, U(280), base - 30 * k, 54 * k, 360 * k, rng, lit)
    if stage >= 1:
        wing(L, U(-320), U(-140), base, 2, rng, 110 * k, 'gable', lit=lit, scaffold=scaffold and stage == 1, unfinished=stage == 1)
        wing(L, U(140), U(330), base, 3 if stage >= 2 else 2, rng, 100 * k, 'gable', lit=lit, scaffold=scaffold and stage <= 2)
    wing(L, U(-160), U(160), base, 2, rng, 110 * k, 'gable', lit=lit); porch(L, U(-180), U(180), base, 90 * k, rng)
    if stage >= 3:
        wing(L, U(-560), U(-440), base, 2, rng, 100 * k, 'flat', lit=lit); wing(L, U(470), U(600), base, 2, rng, 100 * k, 'gable', lit=lit)
        porch(L, U(-560), U(-330), base, 80 * k, rng); L.rect(U(-520), base - 300 * k, U(-500), base - 200 * k, '#8A4A3A', rough=0); L.tag('chimneys, dozens of them')
    L.tag('Winchester house' + ['', ', growing', ', growing', ': 160 rooms'][stage])


def garden(L, W, y0, y1, rng):
    L.rect(0, y0, W, y1, '#7AA050', grad=0.3, light=LT, rough=0, mottle=0.12)
    for x in np.arange(0, W, 90): L.poly(ell_pts(x + rng.uniform(-10, 10), y0 + 30, 50, 26, 0, 12, 0.2, rng), '#3A6A30', grad=0.4, light=LT)
    L.tag('boxwood hedges')
    L.poly([(W * 0.4, y1), (W * 0.48, y0 + 40), (W * 0.52, y0 + 40), (W * 0.6, y1)], '#E8D8B0', grad=0.3, light=LT); L.tag('gravel drive')


def palm(L, x, base, h, rng):
    L.stroke([(x, base), (x + h * 0.04, base - h)], '#8A7258', h * 0.05, h * 0.035)
    top = (x + h * 0.04, base - h)
    for j in range(12): a = -np.pi + j * np.pi / 11; tip = (top[0] + np.cos(a) * h * 0.3, top[1] + np.sin(a) * h * 0.15 + h * 0.08); L.stroke([top, ((top[0] + tip[0]) / 2, top[1] - h * 0.04), tip], '#3A6A34' if j % 2 else '#4A7A3A', h * 0.03, 2)
    L.tag('Canary Island palm')


def door_to_nowhere(L, x, y, s, open_=0.0):
    """A second-storey door in the clapboard, swinging open onto a sheer drop."""
    L.rect(x - s * 0.3, y - s, x + s * 0.3, y, '#1A1A22', rough=0)
    if open_ > 0: w = s * 0.6 * (1 - open_ * 0.7); L.poly([(x - s * 0.3, y - s), (x - s * 0.3 + w, y - s * 1.05), (x - s * 0.3 + w, y + s * 0.05), (x - s * 0.3, y)], '#7A2E2A', grad=0.4, light=LT, smooth=False)
    else: L.rect(x - s * 0.3, y - s, x + s * 0.3, y, '#7A2E2A', grad=0.4, light=LT, rough=0); [L.rect(x - s * 0.22, y - s * (0.9 - k * 0.45), x + s * 0.22, y - s * (0.55 - k * 0.45), shade('#7A2E2A', 0.2), rough=0) for k in range(2)]
    L.rect(x - s * 0.36, y - s - 10, x + s * 0.36, y - s, '#F2EEE4', rough=0); L.rect(x - s * 0.36, y - 4, x + s * 0.36, y + 4, '#F2EEE4', rough=0)
    L.ellipse(x + s * 0.2, y - s * 0.5, 4, 4, '#C8A040'); L.tag('the door to nowhere')


def interior(L, W, H, rng, mode='day', floor=0.8):
    """Victorian room: damask wallpaper, picture rail, wainscot, parquet, a fireplace with mantel clock, stained glass,
    gasolier."""
    fy = H * floor
    wp = '#8A4A4A' if mode == 'day' else '#4A2A3A'
    L.rect(0, 0, W, fy, wp, grad=0.3, light=LT, rough=0, mottle=0.05)
    for j in range(int(H / 120)):
        for i in range(int(W / 100) + 1): x, y = i * 100 + (j % 2) * 50, j * 120 + 40; L.poly([(x, y - 30), (x + 18, y), (x, y + 30), (x - 18, y)], light(wp, 0.15), alpha=0.6); L.ellipse(x, y, 6, 6, light(wp, 0.3), alpha=0.6)
    L.tag('damask wallpaper')
    L.rect(0, H * 0.08, W, H * 0.09, '#5A3A22', rough=0); L.tag('picture rail')
    L.rect(0, fy - H * 0.16, W, fy, '#6A4A30', grad=0.35, light=LT, rough=0); [L.rect(x + 14, fy - H * 0.14, x + 110, fy - H * 0.02, '#5A3A22', rough=0) for x in np.arange(0, W, 130)]; L.tag('oak wainscot')
    L.rect(0, fy, W, H, '#7A5232', grad=0.35, light=LT, rough=0, mottle=0.1); [L.stroke([(x, fy), (x - 200, H)], '#5A3A22', 2, alpha=0.4) for x in np.arange(0, W + 200, 60)]; L.tag('parquet')
    window(L, W * 0.78, H * 0.35, 110, 220, lit=mode != 'day', stained=True); L.tag('Tiffany stained-glass window')
    gx = W * 0.4; L.stroke([(gx, 0), (gx, H * 0.06)], '#C8A040', 4)
    for d in (-1, 0, 1): L.stroke([(gx, H * 0.06), (gx + d * 80, H * 0.1)], '#C8A040', 4); L.poly(ell_pts(gx + d * 80, H * 0.115, 16, 22, 0, 10), '#FFF2C0'); L.glow(gx + d * 80, H * 0.115, 120, '#FFE8A0', 0.3 if mode == 'day' else 0.6)
    L.tag('gasolier')


def fireplace(L, x, base, s, rng, lit=True):
    L.rect(x - s * 0.6, base - s * 0.9, x + s * 0.6, base, '#3A2A2A', grad=0.4, light=LT, rough=0); L.rect(x - s * 0.7, base - s * 0.96, x + s * 0.7, base - s * 0.86, '#5A3A22', grad=0.3, light=LT, rough=0)
    L.rect(x - s * 0.35, base - s * 0.6, x + s * 0.35, base, '#1A1212', rough=0)
    for k in range(10): L.rect(x - s * 0.6 + (k % 2) * s * 1.05, base - s * 0.86 + (k // 2) * s * 0.17, x - s * 0.45 + (k % 2) * s * 1.05, base - s * 0.72 + (k // 2) * s * 0.17, ['#4A8A8A', '#C8A040'][k % 2], rough=0)
    if lit: [L.poly([(x - s * 0.2 + j * s * 0.1, base - 6), (x - s * 0.15 + j * s * 0.1, base - s * rng.uniform(0.25, 0.4)), (x - s * 0.1 + j * s * 0.1, base - 6)], rng.choice(['#F08A2A', '#F8C040']), alpha=0.9) for j in range(4)]; L.glow(x, base - s * 0.2, s * 0.8, '#F8A040', 0.4)
    L.rect(x - s * 0.08, base - s * 1.1, x + s * 0.08, base - s * 0.96, '#C8A040', rough=0); L.tag('tiled fireplace')


def stairs_to_ceiling(L, x0, base, n, rise, run, ceil_y, rng):
    for k in range(n):
        y = base - k * rise; x = x0 + k * run
        L.rect(x, y - rise, x + run + 6, y, '#8A5A34', grad=0.35, light=LT, rough=0); L.rect(x, y - rise, x + run + 6, y - rise + 6, light('#8A5A34', 0.3), rough=0)
    for k in range(0, n, 2): L.stroke([(x0 + k * run + 10, base - k * rise - rise), (x0 + k * run + 10, base - k * rise - rise - 90)], '#F2EEE4', 5)
    L.stroke([(x0 + 10, base - rise - 90), (x0 + (n - 1) * run + 10, base - (n - 1) * rise - rise - 90)], '#5A3A22', 10)
    L.rect(x0 + (n - 2) * run - 40, ceil_y - 30, x0 + n * run + 120, ceil_y, '#F2EEE4', grad=0.3, light=LT, rough=0); L.tag('the stair into the ceiling')


def tiny_stairs(L, x0, base, n, rng, rise=8, run=22):
    """Switchback 'easy riser' stairs: 2-inch steps zig-zagging up."""
    for f in range(3):
        d = 1 if f % 2 == 0 else -1; xs = x0 if d > 0 else x0 + run * n
        for k in range(n):
            x = xs + d * k * run; y = base - f * n * rise - k * rise
            L.rect(min(x, x + (run + 4) * d), y - rise, max(x, x + (run + 4) * d), base - f * n * rise if f == 0 else y, '#8A5A34', grad=0.3, light=LT, rough=0); L.stroke([(min(x, x + (run + 4) * d), y - rise), (max(x, x + (run + 4) * d), y - rise)], light('#8A5A34', 0.35), 3)
        for k in range(0, n, 2): L.stroke([(xs + d * k * run + d * 6, base - f * n * rise - k * rise - rise), (xs + d * k * run + d * 6, base - f * n * rise - k * rise - rise - rise * 9)], '#F2EEE4', 4)
        L.stroke([(xs, base - f * n * rise - rise * 9), (xs + d * run * n, base - (f + 1) * n * rise - rise * 9)], '#5A3A22', 8)
    L.tag('switchback stairs with two-inch steps')


def seance(L, x, base, s, rng):
    L.poly(ell_pts(x, base - s * 0.3, s, s * 0.22, 0, 24), '#3A2A3A', grad=0.4, light=LT); L.rect(x - s * 0.1, base - s * 0.3, x + s * 0.1, base, '#2A1A22', rough=0); L.tag('round seance table')
    for d in (-0.4, 0.4): L.rect(x + d * s - 8, base - s * 0.5, x + d * s + 8, base - s * 0.32, '#F4F0E4', rough=0); L.poly([(x + d * s - 6, base - s * 0.5), (x + d * s, base - s * 0.6), (x + d * s + 6, base - s * 0.5)], '#FFD060'); L.glow(x + d * s, base - s * 0.55, s * 0.5, '#FFC870', 0.5)
    L.tag('candles')


def ghost(L, x, y, s, rng, alpha=0.5, drift=1):
    """A wispy Victorian apparition: a veiled head and shoulders dissolving into a curling smoke tail (no face, no
    menace), with a faint inner glow."""
    tail = [(x + drift * s * 0.2 * np.sin(t * 3) + drift * s * 0.6 * t, y + s * 0.4 + s * 1.4 * t) for t in np.linspace(0, 1, 12)]
    for k, (px, py) in enumerate(tail): L.poly(ell_pts(px, py, s * 0.36 * (1 - k / 13), s * 0.2 * (1 - k / 13), 0.3 * drift, 12, 0.2, rng), '#E8F0FF', alpha=alpha * (1 - k / 14))
    L.poly(ell_pts(x, y + s * 0.25, s * 0.42, s * 0.3, 0, 16, 0.1, rng), '#EEF4FF', alpha=alpha)   # shoulders
    L.poly(ell_pts(x, y - s * 0.05, s * 0.2, s * 0.24, 0, 14), '#F4F8FF', alpha=alpha)   # veiled head
    L.poly([(x - s * 0.24, y - s * 0.12), (x, y - s * 0.32), (x + s * 0.24, y - s * 0.12), (x + s * 0.4, y + s * 0.5), (x - s * 0.4, y + s * 0.5)], '#DCE8FF', alpha=alpha * 0.6)   # veil
    L.glow(x, y + s * 0.3, s * 1.2, '#B8C8FF', 0.25)
    L.tag('legendary ghosts')


def rubble(L, x, base, s, rng):
    for _ in range(30): px, py = x + rng.uniform(-s, s), base - rng.uniform(0, s * 0.3); L.poly([(px, py), (px + rng.uniform(10, 40), py - rng.uniform(4, 20)), (px + rng.uniform(20, 60), py)], rng.choice([SIDING, '#B8986A', ROOF_D, '#F2EEE4']), grad=0.3, light=LT, smooth=False)
    for _ in range(8): L.stroke([(x + rng.uniform(-s, s), base), (x + rng.uniform(-s, s), base - rng.uniform(20, 80))], '#B8986A', 6)
    L.tag('earthquake rubble')
