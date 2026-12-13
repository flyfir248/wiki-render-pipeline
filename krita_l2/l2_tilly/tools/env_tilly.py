"""Tilly Smith (26 Dec) environment library, Level-2. Mai Khao beach, Phuket, 26 Dec 2004, and a Surrey classroom.
Palette: bright tropical morning (turquoise, white sand, palm green) turning uneasy as the sea withdraws;
classroom in cool English daylight. No harm is shown: the story is the warning and the evacuation.
Five-layer plan in TILLY_DRESSING.md."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
SAND, SAND_S, SAND_W = '#F0E2C0', '#D8C8A0', '#B8A888'
SEA1, SEA2, SEA3 = '#1E7AA8', '#2EA8C0', '#6AD0D0'
PALM_G, PALM_D, TRUNK = '#3E8A3A', '#2A5A2A', '#8A6A48'


def tropic_sky(L, W, y1, rng, uneasy=0.0):
    n = max(30, int(y1 / 5))
    top, bot = mix('#3A8AD8', '#6A7A9A', uneasy), mix('#CCE8F8', '#D8D4C8', uneasy)
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, k / (n - 1)), rough=0, grad=0.0, mottle=0.0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(120, y1 * 0.7), rng.uniform(160, 340)
        for j in range(6): L.poly(ell_pts(cx + rng.uniform(-w / 2, w / 2), cy + rng.uniform(-w * 0.15, 0), w * 0.24, w * 0.16, 0, 16, 0.12, rng), '#FFFFFF', grad=0.4, light=LT)
        L.poly(ell_pts(cx, cy + w * 0.05, w * 0.6, w * 0.06, 0, 14), mix('#C8D8E8', '#A8A8B0', uneasy), alpha=0.6)
    L.tag('tropical sky'); L.tag('cumulus')


def andaman(L, W, y0, y1, rng, withdrawn=0.0):
    """Sea from the horizon to the shore; withdrawn > 0 lowers the waterline and exposes wet sea floor with a froth line far out."""
    yw = y0 + (y1 - y0) * (1 - 0.75 * withdrawn)
    for k in range(30): t = k / 29; L.rect(0, y0 + (yw - y0) * k / 30, W, y0 + (yw - y0) * (k + 1) / 30 + 3, mix(SEA1, SEA2 if withdrawn < 0.5 else '#3A8098', t), rough=0, grad=0.0, mottle=0.0)
    for _ in range(int((yw - y0) / 2)): x, y = rng.uniform(0, W), rng.uniform(y0, yw); L.stroke([(x, y), (x + rng.uniform(10, 50), y)], '#E8F8FC', 1.5, alpha=0.4)
    L.rect(0, y0 - 2, W, y0 + 4, '#2A5A8A', alpha=0.5, rough=0)
    if withdrawn > 0:
        L.poly([(-20, yw)] + [(x, yw + 6 * np.sin(x / 60)) for x in np.linspace(0, W, 40)] + [(W + 20, y1), (-20, y1)], '#8A8470', grad=0.3, light=LT, mottle=0.15)   # wet sea floor
        for _ in range(30): x, y = rng.uniform(0, W), rng.uniform(yw + 10, y1); L.poly(ell_pts(x, y, rng.uniform(20, 70), rng.uniform(3, 8), 0, 12), '#A8C8D0', alpha=0.7)   # shining pools
        for _ in range(40): x, y = rng.uniform(0, W), rng.uniform(yw + 10, y1); L.poly(ell_pts(x, y, rng.uniform(4, 12), rng.uniform(3, 8), 0, 8, 0.3, rng), '#5A5A4A', alpha=0.8)   # exposed rocks and coral
        for k in range(3): L.stroke([(x, yw - 4 - k * 6 + 4 * np.sin(x / 40 + k)) for x in np.linspace(-20, W + 20, 60)], '#FFFFFF', 8 - k * 2, alpha=0.85 - k * 0.2)   # froth line on the horizon
        L.tag('exposed sea floor'); L.tag('froth line far out'); L.tag('rock pools')
    else:
        for k in range(3): L.stroke([(x, y1 - 10 - k * 14 + 5 * np.sin(x / 70 + k)) for x in np.linspace(-20, W + 20, 50)], '#FFFFFF', 6 - k * 1.5, alpha=0.8 - k * 0.2)
        L.poly([(-20, y1 - 8)] + [(x, y1 - 8 + 5 * np.sin(x / 70)) for x in np.linspace(0, W, 30)] + [(W + 20, y1 + 30), (-20, y1 + 30)], SEA3, alpha=0.6)
        L.tag('gentle surf')
    L.tag('Andaman Sea')


def beach(L, W, y0, y1, rng, footprints=True):
    L.poly([(-20, y0)] + [(x, y0 + 6 * np.sin(x / 90)) for x in np.linspace(0, W, 30)] + [(W + 20, y1), (-20, y1)], SAND, grad=0.3, light=LT, mottle=0.1)
    L.poly([(-20, y0)] + [(x, y0 + 6 * np.sin(x / 90)) for x in np.linspace(0, W, 30)] + [(W + 20, y0 + 40), (-20, y0 + 40)], SAND_W, alpha=0.5)   # wet band
    for _ in range(200): L.ellipse(rng.uniform(0, W), rng.uniform(y0, y1), 1.5, 1.5, '#FFFFFF', alpha=0.5)
    for _ in range(16): x, y = rng.uniform(0, W), rng.uniform(y0 + 40, y1); L.poly([(x, y), (x + 8, y - 4), (x + 12, y + 2)], '#F4ECE0'); L.stroke([(x + 2, y), (x + 10, y - 2)], '#D8B8A0', 1)
    L.tag('white sand beach'); L.tag('shells')
    if footprints:
        for k in range(30): t = k / 29; x = W * 0.3 + W * 0.3 * t + 10 * np.sin(t * 12); y = y1 - (y1 - y0) * 0.9 * t; L.poly(ell_pts(x + (k % 2) * 14, y, 6 + 6 * (1 - t), 3 + 3 * (1 - t), 0, 8), SAND_S, alpha=0.7)
        L.tag('footprints')


def palm(L, x, base, h, rng, lean=0.12):
    top = (x + h * lean, base - h)
    pts = [(x + h * lean * (t ** 1.5), base - h * t) for t in np.linspace(0, 1, 12)]
    L.stroke(pts, TRUNK, max(6, h * 0.05), max(4, h * 0.035))
    for k, (px, py) in enumerate(pts[:-1]): L.stroke([(px - h * 0.022, py), (px + h * 0.022, py)], shade(TRUNK, 0.3), 2, alpha=0.7)   # ring scars
    for k in range(11):
        a = -np.pi / 2 + (k - 5) * 0.32 + rng.uniform(-0.1, 0.1); ln = h * rng.uniform(0.34, 0.46)
        mid = (top[0] + np.cos(a) * ln * 0.5, top[1] + np.sin(a) * ln * 0.3 - h * 0.04); tip = (top[0] + np.cos(a) * ln, top[1] + np.sin(a) * ln * 0.2 + h * 0.12)
        L.stroke([top, mid, tip], PALM_G if k % 2 else PALM_D, max(2, h * 0.012))
        for j in range(10):   # leaflets
            t = (j + 1) / 11; px = top[0] + (tip[0] - top[0]) * t; py = top[1] + (mid[1] - top[1]) * 2 * t * (1 - t) * 2 + (tip[1] - top[1]) * t * t
            L.stroke([(px, py), (px + h * 0.02, py + h * 0.07 * (1 - t * 0.5))], PALM_G if (k + j) % 2 else light(PALM_G, 0.2), max(1.5, h * 0.008), 0.5)
    for d in (-1, 1): L.ellipse(top[0] + d * h * 0.02, top[1] + h * 0.03, h * 0.022, h * 0.022, '#6A5A2A')   # coconuts
    L.tag('coconut palm')


def umbrella(L, x, base, s, col='#E8503A', col2='#FFFFFF'):
    L.stroke([(x, base), (x + s * 0.05, base - s * 1.1)], '#D8D0C0', max(2, s * 0.03))
    top = (x + s * 0.05, base - s * 1.15)
    for k in range(6):
        a0, a1 = np.pi + k * np.pi / 6, np.pi + (k + 1) * np.pi / 6
        L.poly([top, (top[0] + np.cos(a0) * s * 0.7, top[1] + np.sin(a0) * s * 0.15 + s * 0.2), (top[0] + np.cos(a1) * s * 0.7, top[1] + np.sin(a1) * s * 0.15 + s * 0.2)], col if k % 2 else col2, grad=0.3, light=LT, smooth=False)
    L.poly(ell_pts(x + s * 0.1, base + 2, s * 0.6, s * 0.1, 0, 14), SAND_S, alpha=0.6)


def sunbed(L, x, base, s, towel='#3AA0C8'):
    L.poly([(x - s * 0.6, base - s * 0.18), (x + s * 0.3, base - s * 0.18), (x + s * 0.55, base - s * 0.45), (x + s * 0.48, base - s * 0.48), (x + s * 0.26, base - s * 0.24), (x - s * 0.6, base - s * 0.24)], '#F4F4F0', grad=0.3, light=LT, smooth=False)
    for d in (-0.5, 0.2): L.stroke([(x + s * d, base - s * 0.2), (x + s * d, base)], '#B8B8B8', max(1.5, s * 0.03))
    L.poly([(x - s * 0.4, base - s * 0.25), (x + s * 0.2, base - s * 0.25), (x + s * 0.18, base - s * 0.2), (x - s * 0.42, base - s * 0.2)], towel)


def longtail(L, x, base, s, col='#3A8AB0', tilt=0.0, stranded=False):
    """Thai longtail boat: high curved prow with garlands, long-shaft engine at the stern."""
    hull = [(x - s * 0.5, base - s * 0.1 + tilt * s), (x + s * 0.35, base - s * 0.1 - tilt * s), (x + s * 0.55, base - s * 0.42 - tilt * s), (x + s * 0.45, base - s * 0.08 - tilt * s), (x + s * 0.3, base + s * 0.02 - tilt * s), (x - s * 0.45, base + s * 0.02 + tilt * s)]
    L.poly(hull, col, grad=0.35, light=LT); L.stroke([hull[0], hull[1], hull[2]], light(col, 0.4), max(2, s * 0.02))
    L.stroke([(x - s * 0.45, base - s * 0.05), (x + s * 0.3, base - s * 0.05)], '#F4F0E0', max(2, s * 0.02))   # gunwale stripe
    for k in range(3): L.ellipse(x + s * 0.53, base - s * (0.38 - k * 0.04) - tilt * s, s * 0.03, s * 0.03, ['#E8503A', '#F4C83A', '#E86A9A'][k])   # prow garlands
    L.stroke([(x - s * 0.5, base - s * 0.15), (x - s * 0.95, base + s * 0.08)], '#4A4A4A', max(2, s * 0.02)); L.rect(x - s * 0.6, base - s * 0.24, x - s * 0.42, base - s * 0.1, '#5A5A5A', rough=0)   # engine + long shaft
    if stranded: L.poly(ell_pts(x, base + s * 0.05, s * 0.6, s * 0.05, 0, 14), '#5A5A48', alpha=0.5)
    L.tag('longtail boat')


def fish(L, x, y, s, rng, col=None):
    col = col or rng.choice(['#C8C8D0', '#E8C04A', '#6AA0C8'])
    L.poly([(x - s, y), (x - s * 0.2, y - s * 0.35), (x + s * 0.6, y - s * 0.1), (x + s, y - s * 0.3), (x + s * 0.9, y), (x + s, y + s * 0.3), (x + s * 0.6, y + s * 0.1), (x - s * 0.2, y + s * 0.3)], col, grad=0.4, light=LT)
    L.ellipse(x - s * 0.6, y - s * 0.05, s * 0.08, s * 0.08, '#1A1A1A'); L.stroke([(x - s * 0.8, y - s * 0.25), (x, y - s * 0.3)], '#FFFFFF', max(1, s * 0.06), alpha=0.6)


def hotel(L, x0, base, w, h, rng):
    """Low-rise Thai resort: two storeys, white walls, dark teak balconies, layered tiled roofs with gable finials."""
    L.rect(x0, base - h, x0 + w, base, '#F4F0E6', grad=0.3, light=LT, mottle=0.06)
    for fl in range(2):
        yb = base - h * (0.5 * fl) - 4
        for k in range(int(w / 90)):
            wx = x0 + 30 + k * 90; L.rect(wx, yb - h * 0.36, wx + 50, yb - h * 0.08, '#4A6A7A', rough=0); L.rect(wx + 2, yb - h * 0.34, wx + 24, yb - h * 0.1, '#8AB8C8', alpha=0.6, rough=0)
        L.rect(x0, yb - h * 0.08, x0 + w, yb - h * 0.05, '#5A3A26', rough=0); [L.rect(x0 + k * 16, yb - h * 0.16, x0 + k * 16 + 5, yb - h * 0.06, '#5A3A26', rough=0) for k in range(int(w / 16))]   # teak balcony rails
    for tier in range(2):   # layered Thai roof
        ry = base - h - tier * h * 0.22; rw = w * (1.08 - tier * 0.25); rx = x0 + w / 2
        L.poly([(rx - rw / 2, ry + 6), (rx - rw * 0.36, ry - h * 0.24), (rx + rw * 0.36, ry - h * 0.24), (rx + rw / 2, ry + 6)], '#B8503A', grad=0.35, light=LT, smooth=False)
        for k in range(6): L.stroke([(rx - rw * 0.46 + k * 4, ry - k * h * 0.04), (rx + rw * 0.46 - k * 4, ry - k * h * 0.04)], '#8A3A2A', 1.5, alpha=0.5)
        for d in (-1, 1): L.stroke([(rx + d * rw * 0.36, ry - h * 0.24), (rx + d * rw * 0.42, ry - h * 0.34)], '#E8C04A', 4)   # chofa finials
    L.tag('beach resort'); L.tag('Thai tiled roofs'); L.tag('teak balconies')


def wave_far(L, W, y, rng, h=60):
    """Distant swell, seen from safety: a long darker line with white crest far out at sea."""
    L.poly([(-20, y)] + [(x, y - h * (0.6 + 0.4 * np.sin(x / 140))) for x in np.linspace(0, W, 40)] + [(W + 20, y)], '#2A5A7A', grad=0.4, light=LT)
    for x in np.linspace(0, W, 60): L.ellipse(x + rng.uniform(-8, 8), y - h * (0.6 + 0.4 * np.sin(x / 140)) + 2, rng.uniform(8, 18), rng.uniform(3, 6), '#FFFFFF', alpha=0.85)
    L.tag('a long white line far out at sea')


def classroom(L, W, H, rng, board_y=380):
    """Year 6 classroom, Surrey, Dec 2004: whiteboard with world map, displays, window with English drizzle, desks."""
    L.rect(0, 0, W, H, '#E8E0CC', grad=0.25, light=(1, -1), rough=0)
    L.rect(0, H * 0.62, W, H, '#7A8A9A', rough=0); [L.stroke([(0, H * 0.62 + k * 40), (W, H * 0.62 + k * 40)], '#6A7A8A', 2, alpha=0.5) for k in range(20)]   # carpet tiles
    L.rect(180, board_y, 1140, board_y + 520, '#F8F8F4', grad=0.2, light=LT, rough=0); L.rect(170, board_y - 10, 1150, board_y, '#A8A8A8', rough=0); L.rect(170, board_y + 520, 1150, board_y + 534, '#A8A8A8', rough=0)
    for (u, v, a, b) in [(0.25, 0.35, 0.12, 0.16), (0.42, 0.55, 0.08, 0.18), (0.55, 0.3, 0.14, 0.12), (0.62, 0.55, 0.08, 0.14), (0.78, 0.35, 0.12, 0.14), (0.85, 0.75, 0.06, 0.05)]:
        L.poly(ell_pts(180 + u * 960, board_y + v * 520, a * 960, b * 520, rng.uniform(-0.3, 0.3), 16, 0.3, rng), '#8AC07A', grad=0.2, light=LT)   # world map
    L.stroke([(180 + 0.66 * 960, board_y + 0.5 * 520), (180 + 0.72 * 960, board_y + 0.56 * 520)], '#C9302C', 5); L.ellipse(180 + 0.72 * 960, board_y + 0.56 * 520, 10, 10, '#C9302C')   # a red pin on the Indian Ocean
    L.tag('whiteboard world map'); L.tag('red pin')
    for k in range(5): L.rect(60 + k * 250, 120, 220 + k * 250, 300, rng.choice(['#F4D04A', '#6AB0E8', '#E86A6A', '#8AD08A', '#F49A4A']), grad=0.2, light=LT, rough=0); L.rect(80 + k * 250, 140, 200 + k * 250, 200, '#FFFFFF', alpha=0.7, rough=0)
    L.tag('wall displays'); L.tag('pupil artwork')
    L.rect(W - 120, 300, W + 20, 1000, '#A8B8C8', rough=0); [L.stroke([(W - 120 + rng.uniform(0, 140), y), (W - 120 + rng.uniform(0, 140) - 10, y + 30)], '#E8F0F8', 1.5, alpha=0.6) for y in rng.uniform(300, 980, 40)]; L.tag('window, English drizzle')
    L.rect(40, 1000, 160, 1180, '#5A7A9A', grad=0.3, light=LT, rough=0); L.ellipse(100, 980, 60, 60, '#3A7AB0', grad=0.4, light=LT); L.poly(ell_pts(90, 970, 26, 20, 0, 12), '#4A9A4A'); L.tag('globe on a cabinet')
    L.tag('classroom')


def chalk_diagram(L, W, H, rng):
    """The lesson: three panels on the board, in marker: 1 sea pulls back, 2 froth, 3 the wave. Arrows, no readable text."""
    for k in range(3):
        x0 = 60 + k * (W - 120) / 3; x1 = x0 + (W - 120) / 3 - 30; y0, y1 = 120, H - 120
        L.stroke([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], '#2A4A8A', 4, smooth=False)
        L.ellipse(x0 + 34, y0 + 34, 22, 22, '#2A4A8A'); L.stroke([(x0 + 34, y0 + 22), (x0 + 34, y0 + 46)], '#FFFFFF', 4)
        beach_y = y1 - 60
        L.stroke([(x0 + 10, beach_y), (x1 - 10, beach_y - 60)], '#C8A060', 6)   # shore slope
        if k == 0:
            L.stroke([(x0 + 20, beach_y - 140 + 4 * np.sin(x / 10)) for x in np.linspace(x0 + 20, x0 + (x1 - x0) * 0.4, 8)], '#2A6AC8', 5); L.stroke([(x0 + (x1 - x0) * 0.6, beach_y - 160), (x0 + (x1 - x0) * 0.25, beach_y - 160)], '#C9302C', 5); L.poly([(x0 + (x1 - x0) * 0.25, beach_y - 172), (x0 + (x1 - x0) * 0.18, beach_y - 160), (x0 + (x1 - x0) * 0.25, beach_y - 148)], '#C9302C')   # water drawn back, arrow out
        elif k == 1:
            L.stroke([(x, beach_y - 140 + 6 * np.sin(x / 8)) for x in np.linspace(x0 + 20, x0 + (x1 - x0) * 0.5, 12)], '#2A6AC8', 5)
            for _ in range(10): cx = x0 + rng.uniform(30, (x1 - x0) * 0.5); cy = beach_y - 160 + rng.uniform(-10, 10); L.stroke([(cx + np.cos(a) * 8, cy + np.sin(a) * 8) for a in np.linspace(0, 6.3, 10)], '#2A6AC8', 2)   # froth bubbles
        else:
            L.stroke([(x0 + 20, y0 + 240), (x0 + (x1 - x0) * 0.4, y0 + 160), (x0 + (x1 - x0) * 0.55, y0 + 200), (x0 + (x1 - x0) * 0.5, y0 + 250)], '#2A6AC8', 6)   # wave curl
            L.stroke([(x0 + 20, y0 + 240), (x0 + 20, beach_y - 30)], '#2A6AC8', 6); L.stroke([(x0 + (x1 - x0) * 0.6, beach_y - 120), (x1 - 20, beach_y - 120)], '#C9302C', 5); L.poly([(x1 - 20, beach_y - 132), (x1 - 8, beach_y - 120), (x1 - 20, beach_y - 108)], '#C9302C')   # arrow: run inland
            L.stroke([(x1 - 50, beach_y - 200), (x1 - 40, beach_y - 160), (x1 - 60, beach_y - 140)], '#1A1A1A', 4); L.ellipse(x1 - 48, beach_y - 210, 10, 10, '#1A1A1A')   # stick figure running uphill
    L.tag('three-step marker diagram: sea pulls back, froth, the wave')
