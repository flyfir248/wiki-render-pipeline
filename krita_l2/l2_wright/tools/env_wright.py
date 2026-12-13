"""Wright brothers (17 Dec) environment library, Level-2. Kill Devil Hills, North Carolina, 17 Dec 1903.
Palette: pale cold winter sky, grey-gold sand, weathered pine sheds, unbleached muslin wings with spruce ribs.
The 1903 Flyer is built from a small 3D wire model (wings, ribs, struts, canard, twin rudders, pusher props)
and projected, so it reads correctly from any angle. Five-layer plan in WRIGHT_DRESSING.md."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
SKY_T, SKY_B = '#8AA6C4', '#E4E8EA'
SAND, SAND_S, SAND_L = '#D8C8A2', '#B8A47E', '#EEE2C4'
PINE, PINE_D = '#9A8A70', '#6A5A46'
MUSLIN, MUSLIN_S = '#EEE6D2', '#C8BCA2'
SPRUCE = '#B88A58'


def winter_sky(L, W, y1, rng):
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(SKY_T, SKY_B, k / (n - 1)), rough=0, grad=0.0, mottle=0.0)
    for _ in range(7):   # thin wind-torn stratocumulus
        cx, cy, w = rng.uniform(-100, W + 100), rng.uniform(80, y1 * 0.7), rng.uniform(220, 480)
        for j in range(7): L.poly(ell_pts(cx + rng.uniform(-w / 2, w / 2), cy + rng.uniform(-w * 0.05, w * 0.05), w * 0.3, w * 0.06, 0, 16, 0.2, rng), '#F4F6F8', grad=0.3, light=LT, alpha=0.8)
        L.poly(ell_pts(cx, cy + w * 0.07, w * 0.55, w * 0.03, 0, 14), '#AEB8C8', alpha=0.4)
    L.tag('cold December sky'); L.tag('wind-torn clouds')


def sea_strip(L, W, y0, y1, rng):
    for k in range(10): L.rect(0, y0 + (y1 - y0) * k / 10, W, y0 + (y1 - y0) * (k + 1) / 10 + 2, mix('#5A7A90', '#8AA0B0', k / 9), rough=0, grad=0.0, mottle=0.0)
    for _ in range(60): x, y = rng.uniform(0, W), rng.uniform(y0, y1); L.stroke([(x, y), (x + rng.uniform(10, 40), y)], '#E8F0F4', 1.5, alpha=0.6)
    L.tag('Atlantic, grey'); L.tag('surf')


def dunes(L, W, y0, y1, rng, big_hill=None):
    for r in range(3):
        y = y0 + r * (y1 - y0) * 0.25; col = [mix(SAND, '#B8B4A8', 0.4), mix(SAND, '#C8BCA0', 0.2), SAND][r]
        pts = [(-20, y + 40)] + [(x, y + 30 * np.sin(x / (180 + r * 60) + r) + rng.uniform(-6, 6)) for x in np.linspace(0, W, 30)] + [(W + 20, y + 40), (W + 20, y1), (-20, y1)]
        L.poly(pts, col, grad=0.3, light=LT, mottle=0.1)
        for _ in range(30): x = rng.uniform(0, W); L.stroke([(x, y + rng.uniform(10, 60)), (x + rng.uniform(40, 120), y + rng.uniform(10, 60))], shade(col, 0.12), 2, alpha=0.4)   # wind ripples
    if big_hill:   # Kill Devil Hill: the big dune they glided from
        hx, hy, hw = big_hill
        L.poly([(hx - hw, hy + hw * 0.3), (hx - hw * 0.3, hy - hw * 0.12), (hx + hw * 0.2, hy - hw * 0.16), (hx + hw, hy + hw * 0.3)], mix(SAND, '#A8A498', 0.35), grad=0.4, light=LT)
        L.poly([(hx - hw * 0.3, hy - hw * 0.12), (hx + hw * 0.2, hy - hw * 0.16), (hx + hw, hy + hw * 0.3), (hx + hw * 0.3, hy + hw * 0.3)], shade(SAND, 0.2), alpha=0.5)
        L.tag('Kill Devil Hill')
    L.tag('sand dunes'); L.tag('wind ripples')


def sand_flat(L, W, y0, y1, rng, puddles=True):
    L.poly([(-20, y0)] + [(x, y0 + 8 * np.sin(x / 120)) for x in np.linspace(0, W, 20)] + [(W + 20, y1), (-20, y1)], SAND, grad=0.3, light=LT, mottle=0.12)
    for _ in range(80): x, y = rng.uniform(0, W), rng.uniform(y0, y1); L.stroke([(x, y), (x + rng.uniform(30, 120), y + rng.uniform(-3, 3))], SAND_S, 2, alpha=0.4)
    for _ in range(40): x, y = rng.uniform(0, W), rng.uniform(y0 + 20, y1); L.stroke([(x, y), (x + rng.uniform(-6, 6), y - rng.uniform(10, 30))], '#8A8A5A', 2, 0.5, alpha=0.7)   # beach grass tufts
    if puddles:
        for _ in range(6): x, y = rng.uniform(0, W), rng.uniform(y0 + 40, y1); L.poly(ell_pts(x, y, rng.uniform(40, 110), rng.uniform(6, 14), 0, 14), '#AEBCCC', alpha=0.7); L.stroke([(x - 30, y - 2), (x + 20, y - 2)], '#F4F6F8', 2, alpha=0.7)
        L.tag('frozen puddles')
    L.tag('flat sand'); L.tag('beach grass')


def shed(L, x, base, w, h, rng, door=True):
    """Camp building: weathered pine boards, tar-paper roof, prop-up awning doors."""
    L.rect(x - w / 2, base - h, x + w / 2, base, PINE, grad=0.35, light=LT, mottle=0.12)
    for k in range(int(w / 12)): bx = x - w / 2 + k * 12; L.stroke([(bx, base - h), (bx, base)], shade(PINE, 0.25 + 0.1 * (k % 2)), 1.5, alpha=0.6)   # boards
    L.poly([(x - w / 2 - 10, base - h + 4), (x - w / 2 + w * 0.1, base - h - h * 0.35), (x + w / 2 - w * 0.1, base - h - h * 0.35), (x + w / 2 + 10, base - h + 4)], '#3A3A3E', grad=0.3, light=LT, smooth=False)   # tar-paper gable roof
    for k in range(4): L.stroke([(x - w / 2, base - h - k * h * 0.08), (x + w / 2, base - h - k * h * 0.08)], '#5A5A60', 1.2, alpha=0.5)
    if door:
        L.rect(x - w * 0.3, base - h * 0.75, x + w * 0.3, base, '#2A241E', rough=0)   # open end
        L.poly([(x - w * 0.3, base - h * 0.75), (x + w * 0.3, base - h * 0.75), (x + w * 0.36, base - h * 1.05), (x - w * 0.36, base - h * 1.05)], PINE, grad=0.3, light=LT, smooth=False)   # awning door propped up
        L.stroke([(x - w * 0.28, base - h * 0.75), (x - w * 0.3, base - h * 1.02)], PINE_D, 2.5); L.stroke([(x + w * 0.28, base - h * 0.75), (x + w * 0.3, base - h * 1.02)], PINE_D, 2.5)
    L.poly(ell_pts(x + w * 0.1, base + 3, w * 0.62, 7, 0, 14), SAND_S, alpha=0.6)


def rail(L, x0, y0, x1, y1, w=6):
    """The 60-ft launching rail: 2x4 timbers capped with metal strip, on blocks."""
    L.stroke([(x0, y0), (x1, y1)], PINE_D, w); L.stroke([(x0, y0 - w * 0.4), (x1, y1 - w * 0.4)], '#A8A8B0', max(1.5, w * 0.35))
    for k in range(9): t = k / 8; bx, by = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; L.rect(bx - w * 0.9, by, bx + w * 0.9, by + w * 1.2, PINE, rough=0)
    L.tag('launching rail')


def _rot(p, yaw, pitch, roll=0.0):
    x, y, z = p
    cr, sr = np.cos(roll), np.sin(roll); x, y = x * cr - y * sr, x * sr + y * cr
    cy, sy = np.cos(yaw), np.sin(yaw); x, z = x * cy + z * sy, -x * sy + z * cy
    cp, sp = np.cos(pitch), np.sin(pitch); y, z = y * cp - z * sp, y * sp + z * cp
    return x, y, z


def flyer(L, cx, cy, s, rng, yaw=0.5, pitch=0.25, roll=0.0, prop_blur=True, pilot=True, pilot_col='#2A2A30'):
    """1903 Wright Flyer projected from a wire model. s = px per metre (span 12.3 m). x = span, y = up, z = forward.
    Draw order is back to front by depth, so wings, struts and props overlap correctly."""
    def Pj(p):
        x, y, z = _rot(p, yaw, pitch, roll); k = 1.0 / (1 + z * 0.012)
        return (cx + x * s * k, cy - y * s * k), z
    items = []   # (depth, kind, data)
    span, chord, gap = 6.15, 1.98, 1.83
    for wy in (0.0, gap):   # lower and upper wings with camber, ribs, trailing edge
        corners = [(-span, wy, chord / 2), (span, wy, chord / 2), (span, wy, -chord / 2), (-span, wy, -chord / 2)]
        pts = [Pj(c) for c in corners]; d = np.mean([p[1] for p in pts]) + (0.01 if wy else 0)
        items.append((d, 'wing', ([p[0] for p in pts], wy)))
        for k in range(38):   # spruce ribs every ~0.33 m
            x = -span + k * 2 * span / 37; a, da = Pj((x, wy + 0.02, chord / 2)); b, db = Pj((x, wy + 0.02, -chord / 2))
            items.append(((da + db) / 2 - 0.001, 'rib', (a, b)))
        le = [Pj((x, wy + 0.03, chord / 2))[0] for x in np.linspace(-span, span, 12)]; items.append((d - 0.002, 'edge', le))
    for x in np.linspace(-span * 0.94, span * 0.94, 9):   # uprights + cross wires
        for z in (chord * 0.42, -chord * 0.42):
            a, da = Pj((x, 0, z)); b, db = Pj((x, gap, z)); items.append(((da + db) / 2, 'strut', (a, b)))
        if x < span * 0.9: a, da = Pj((x, 0, chord * 0.42)); b, db = Pj((x + 2 * span / 8 * 0.94, gap, chord * 0.42)); items.append(((da + db) / 2 + 0.01, 'wire', (a, b)))
    for zf, sc in ((3.0, 1.0),):   # canard elevator out front on outriggers
        cz = [(-2.4, 0.45, zf + 0.4), (2.4, 0.45, zf + 0.4), (2.4, 0.45, zf - 0.4), (-2.4, 0.45, zf - 0.4)]; pts = [Pj(c) for c in cz]; items.append((np.mean([p[1] for p in pts]), 'canard', [p[0] for p in pts]))
        cz2 = [(-2.4, 1.15, zf + 0.4), (2.4, 1.15, zf + 0.4), (2.4, 1.15, zf - 0.4), (-2.4, 1.15, zf - 0.4)]; pts = [Pj(c) for c in cz2]; items.append((np.mean([p[1] for p in pts]), 'canard', [p[0] for p in pts]))
        for x in (-0.6, 0.6):
            for y in (0.0, gap):
                a, da = Pj((x, y, chord / 2)); b, db = Pj((x, 0.8, zf)); items.append(((da + db) / 2, 'strut', (a, b)))
    for x in (-0.5, 0.5):   # twin rudders at the back
        rz = [(x, 0.2, -3.6), (x, 1.7, -3.6), (x, 1.7, -4.1), (x, 0.2, -4.1)]; pts = [Pj(c) for c in rz]; items.append((np.mean([p[1] for p in pts]), 'rudder', [p[0] for p in pts]))
        for y in (0.0, gap):
            a, da = Pj((x, y, -chord / 2)); b, db = Pj((x, 0.9, -3.6)); items.append(((da + db) / 2, 'strut', (a, b)))
    for x in (-1.6, 1.6):   # twin pusher propellers behind the wings, chain-driven
        c, dc = Pj((x, 0.95, -1.35)); items.append((dc, 'prop', (c, x)))
    eng, de = Pj((0.45, 0.25, 0.1)); items.append((de - 0.02, 'engine', eng))
    if pilot: pp, dp = Pj((-0.35, 0.18, 0.1)); items.append((dp - 0.03, 'pilot', pp))
    for x in (-0.45, 0.45):   # skids
        a, da = Pj((x, -0.25, 2.6)); b, db = Pj((x, -0.25, -0.9)); items.append(((da + db) / 2, 'skid', (a, b)))
    items.sort(key=lambda t: -t[0])
    lw = max(1.2, s * 0.03)
    def ol(pts, w, alpha=0.6): L.stroke(list(pts) + [pts[0]], '#5A4A38', w, w, smooth=False, alpha=alpha)
    for d, kind, dat in items:
        if kind == 'wing':
            pts, wy = dat; L.poly(pts, MUSLIN if wy else mix(MUSLIN, MUSLIN_S, 0.4), grad=0.35, light=LT, smooth=False)
            L.poly([pts[2], pts[3], ((pts[3][0] + pts[0][0]) / 2, (pts[3][1] + pts[0][1]) / 2), ((pts[2][0] + pts[1][0]) / 2, (pts[2][1] + pts[1][1]) / 2)], MUSLIN_S, alpha=0.35, smooth=False)   # camber shading toward the trailing edge
            ol(pts, lw * 0.8)
        elif kind == 'rib': L.stroke(list(dat), shade(MUSLIN, 0.18), max(0.8, lw * 0.45), smooth=False, alpha=0.55)
        elif kind == 'edge': L.stroke(dat, SPRUCE, lw * 1.1, smooth=False, alpha=0.9)
        elif kind == 'strut': L.stroke(list(dat), SPRUCE, lw, smooth=False, alpha=0.95)
        elif kind == 'wire': L.stroke(list(dat), '#5A5A60', max(0.6, lw * 0.3), smooth=False, alpha=0.6)
        elif kind == 'canard': L.poly(dat, MUSLIN, grad=0.3, light=LT, smooth=False); ol(dat, lw * 0.7)
        elif kind == 'rudder': L.poly(dat, MUSLIN, grad=0.3, light=LT, smooth=False); ol(dat, lw * 0.7)
        elif kind == 'skid': L.stroke(list(dat), SPRUCE, lw * 1.3)
        elif kind == 'prop':
            (px, py), side = dat; r = 1.3 * s
            if prop_blur:
                L.poly(ell_pts(px, py, r * abs(np.cos(yaw)) + r * 0.12, r, 0, 28), '#E8E2D4', alpha=0.16); L.stroke([(px - r * 0.12, py - r), (px + r * 0.12, py + r)], SPRUCE, lw * 1.6, alpha=0.5)
            else: L.stroke([(px, py - r), (px, py + r)], SPRUCE, lw * 2.2, lw)
            L.ellipse(px, py, lw * 1.5, lw * 1.5, '#5A4A3A')
            ex, ey = Pj((0.45, 0.4, -0.1))[0]; L.stroke([(ex, ey), (px, py)], '#3A3A40', max(0.8, lw * 0.5), alpha=0.8)   # chain drive
        elif kind == 'engine':
            ex, ey = dat; L.rect(ex - s * 0.3, ey - s * 0.32, ex + s * 0.3, ey + s * 0.05, '#4A4A50', grad=0.4, light=LT, rough=0); [L.stroke([(ex - s * 0.28, ey - s * (0.28 - k * 0.06)), (ex + s * 0.28, ey - s * (0.28 - k * 0.06))], '#7A7A80', max(0.8, lw * 0.4)) for k in range(5)]
            L.ellipse(ex + s * 0.25, ey - s * 0.4, s * 0.12, s * 0.12, '#6A6A70')   # radiator/tank
        elif kind == 'pilot':
            px, py = dat; L.poly([(px - s * 0.9, py), (px + s * 0.3, py - s * 0.05), (px + s * 0.35, py - s * 0.25), (px - s * 0.85, py - s * 0.22)], pilot_col, grad=0.3, light=LT)   # prone body in a dark suit
            L.ellipse(px + s * 0.45, py - s * 0.22, s * 0.16, s * 0.15, '#E8B494'); L.poly([(px + s * 0.32, py - s * 0.36), (px + s * 0.58, py - s * 0.36), (px + s * 0.6, py - s * 0.28), (px + s * 0.3, py - s * 0.26)], '#2A2420')   # head + cap
    L.tag('the 1903 Wright Flyer')


def wind_streaks(L, W, H, rng, n=40, col='#FFFFFF'):
    for _ in range(n): x, y = rng.uniform(-200, W), rng.uniform(0, H); ln = rng.uniform(80, 260); L.stroke([(x, y), (x + ln, y - ln * 0.05)], col, 2, 0.5, alpha=0.35)
    L.tag('wind streaks')


def sand_drift(L, x0, x1, y, rng):
    for _ in range(50): xx = rng.uniform(x0, x1); L.stroke([(xx, y + rng.uniform(-20, 20)), (xx + rng.uniform(40, 140), y + rng.uniform(-30, 10))], SAND_L, 2.5, 0.5, alpha=0.35)
    L.tag('blowing sand')


def man_standing(L, x, base, h, rng, coat='#2A2A30', hat='derby', skin='#E8B494', run=0.0, arm=None):
    """Small full figure in 1903 clothes (suit or lifesaver's coat), optionally mid-stride."""
    u = h / 7.5
    for d, ph in ((-1, 0), (1, np.pi)):
        sw = np.sin(run * np.pi + ph) * 0.6 if run else 0
        hip = (x + d * u * 0.3, base - u * 3.4); ft = (x + d * u * 0.3 + sw * u * 1.6, base); kn = ((hip[0] + ft[0]) / 2 + sw * u * 0.3, base - u * 1.7)
        L.stroke([hip, kn, ft], shade(coat, 0.1), u * 0.55, u * 0.4); L.poly(ell_pts(ft[0] + u * 0.25, ft[1] - u * 0.1, u * 0.4, u * 0.15, 0, 10), '#1A1A1A')
    tor = [(x - u * 0.9, base - u * 3.2), (x - u * 0.85, base - u * 5.6), (x - u * 0.4, base - u * 6.0), (x + u * 0.4, base - u * 6.0), (x + u * 0.85, base - u * 5.6), (x + u * 0.9, base - u * 3.2)]
    L.poly(tor, coat, grad=0.35, light=LT); outline(L, tor, max(1, u * 0.08), alpha=0.5)
    L.rect(x - u * 0.12, base - u * 6.0, x + u * 0.12, base - u * 4.6, '#F2F0EA', rough=0); L.stroke([(x, base - u * 5.9), (x, base - u * 4.9)], '#1A1A1A', u * 0.14)   # collar + tie
    if arm == 'wave': L.stroke([(x + u * 0.8, base - u * 5.5), (x + u * 1.6, base - u * 6.6), (x + u * 1.9, base - u * 7.6)], coat, u * 0.4, u * 0.3)
    elif run: L.stroke([(x + u * 0.8, base - u * 5.5), (x + u * 1.8, base - u * 4.8), (x + u * 2.5, base - u * 5.2)], coat, u * 0.4, u * 0.3)   # arm out, steadying the wing
    else: L.stroke([(x + u * 0.8, base - u * 5.5), (x + u * 1.0, base - u * 3.6)], coat, u * 0.4, u * 0.3)
    L.stroke([(x - u * 0.8, base - u * 5.5), (x - u * 1.0 - run * u * 0.6, base - u * 3.6)], coat, u * 0.4, u * 0.3)
    L.ellipse(x, base - u * 6.7, u * 0.62, u * 0.7, skin, grad=0.35, light=LT); L.ellipse(x + u * 0.35, base - u * 6.7, u * 0.08, u * 0.08, '#2A1E16')
    if hat == 'derby': L.ellipse(x, base - u * 7.15, u * 0.6, u * 0.42, '#1E1E22', grad=0.3, light=LT); L.ellipse(x, base - u * 6.95, u * 0.9, u * 0.14, '#1E1E22')
    elif hat == 'cap': L.poly([(x - u * 0.62, base - u * 6.9), (x - u * 0.5, base - u * 7.3), (x + u * 0.4, base - u * 7.35), (x + u * 1.0, base - u * 7.0), (x + u * 0.6, base - u * 6.9)], '#3A3430', grad=0.3, light=LT)
    elif hat == 'lifesaver': L.ellipse(x, base - u * 7.1, u * 0.66, u * 0.4, '#1E2A3A'); L.rect(x - u * 0.7, base - u * 6.95, x + u * 0.9, base - u * 6.85, '#1E2A3A', rough=0)


def museum_hall(L, W, H, rng, floor_y=1600):
    """Smithsonian-style gallery: pale stone walls, coffered ceiling with skylight, balcony rail, polished floor."""
    L.rect(0, 0, W, floor_y, '#E8E4DA', grad=0.3, light=(0, 1), rough=0)
    for k in range(5):
        for j in range(8): x0, y0 = j * W / 8, k * 80; L.rect(x0 + 6, y0 + 6, x0 + W / 8 - 6, y0 + 74, '#D8D2C4', grad=0.3, light=LT, rough=0)   # coffers
    L.rect(W * 0.25, 30, W * 0.75, 330, '#F4F8FC', rough=0); [L.stroke([(W * 0.25 + k * W * 0.05, 30), (W * 0.25 + k * W * 0.05, 330)], '#B8BCC4', 3) for k in range(11)]; L.glow(W * 0.5, 200, 400, '#FFFFFF', 0.4)   # skylight
    L.rect(0, 860, W, 900, '#C8C0B0', rough=0); [L.rect(20 + k * 60, 900, 30 + k * 60, 1000, '#A8A090', rough=0) for k in range(int(W / 60))]; L.rect(0, 1000, W, 1016, '#A8A090', rough=0)   # balcony rail
    for x in (90, W - 90): L.rect(x - 50, 400, x + 50, floor_y, '#DCD6C8', grad=0.4, light=LT, rough=0); L.rect(x - 60, 390, x + 60, 420, '#C8C0B0', rough=0)   # pilasters
    for x in (W * 0.2, W * 0.8):
        L.rect(x - 90, 1100, x + 90, 1420, '#2A2A30', rough=0); L.rect(x - 80, 1110, x + 80, 1410, '#3A4A5A', rough=0); L.rect(x - 70, 1120, x - 10, 1260, '#C8C0A8', rough=0)   # exhibit cases with a print
    L.rect(0, floor_y, W, H, '#B8AC98', grad=0.3, light=LT, rough=0)
    for k in range(10): y = floor_y + (H - floor_y) * (k / 10) ** 1.5; L.stroke([(0, y), (W, y)], '#A0947E', 2, alpha=0.6)
    L.poly(ell_pts(W * 0.5, floor_y + 200, 400, 60, 0, 20), '#F4F0E8', alpha=0.25)   # skylight reflection
    L.tag('museum gallery'); L.tag('coffered ceiling'); L.tag('skylight'); L.tag('balcony rail'); L.tag('exhibit cases'); L.tag('polished floor')


def stopwatch(L, x, y, r, t=12):
    L.poly(ell_pts(x, y, r, r, 0, 40), '#C8C4B8', grad=0.45, light=LT); L.ellipse(x, y, r * 0.86, r * 0.86, '#F6F2E6', grad=0.2, light=LT)
    L.rect(x - r * 0.12, y - r * 1.25, x + r * 0.12, y - r * 1.02, '#A8A498', rough=0); L.ellipse(x, y - r * 1.3, r * 0.16, r * 0.1, '#A8A498')
    for k in range(60):
        a = k / 60 * 2 * np.pi - np.pi / 2; r0 = r * (0.7 if k % 5 == 0 else 0.76)
        L.stroke([(x + np.cos(a) * r0, y + np.sin(a) * r0), (x + np.cos(a) * r * 0.82, y + np.sin(a) * r * 0.82)], '#2A2A2A', max(1, r * (0.025 if k % 5 == 0 else 0.01)))
    a = t / 60 * 2 * np.pi - np.pi / 2; L.stroke([(x, y), (x + np.cos(a) * r * 0.78, y + np.sin(a) * r * 0.78)], '#C9302C', max(1.5, r * 0.03)); L.ellipse(x, y, r * 0.05, r * 0.05, '#2A2A2A')
    L.stroke([(x - r * 0.6, y - r * 0.6), (x - r * 0.2, y - r * 0.8)], '#FFFFFF', max(2, r * 0.05), alpha=0.6)
    L.tag('stopwatch at 12 seconds')
