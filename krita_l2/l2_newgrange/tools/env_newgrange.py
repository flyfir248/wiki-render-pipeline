"""Newgrange (Brú na Bóinne) environments, Level 2 stylised illustration.
Winter-solstice dawn palette: violet sky to peach to gold, frost on the grass, low sun from the south-east.
Five-layer dressing plan lives in NEWGRANGE_DRESSING.md."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
GRASS, GRASS_D, FROST = '#5E8444', '#3E6234', '#E8F0F4'
QUARTZ, GRANITE, KERB = '#ECEAE4', '#8A8A8E', '#8E8C86'
GOLD = '#FFC860'

def spiral(L, cx, cy, r, rng, turns=2.6, col='#3A3834', w=None, flip=1, alpha=0.85):
    """Pecked megalithic spiral: an Archimedean curve with a pale lit lip next to the groove."""
    w = w or max(1.5, r * 0.09); th = np.linspace(0, turns * 2 * np.pi, int(60 * turns))
    pts = [(cx + flip * np.cos(t) * r * t / th[-1], cy + np.sin(t) * r * t / th[-1]) for t in th]
    L.stroke([(x + w * 0.4, y + w * 0.4) for x, y in pts], '#EEE8DC', w * 0.6, alpha=alpha * 0.35)
    L.stroke(pts, col, w, alpha=alpha)

def triple_spiral(L, cx, cy, r, rng, col='#3A3834'):
    for a in (np.pi * 0.5, np.pi * 1.17, np.pi * 1.83):
        spiral(L, cx + np.cos(a) * r * 0.55, cy - np.sin(a) * r * 0.5, r * 0.48, rng, 2.2, col, flip=1 if a < np.pi else -1)

def lozenges(L, x0, y0, x1, y1, n, col='#3A3834', w=3):
    xs = np.linspace(x0, x1, n + 1)
    for a, b in zip(xs[:-1], xs[1:]):
        m = (a + b) / 2; L.stroke([(a, (y0 + y1) / 2), (m, y0), (b, (y0 + y1) / 2), (m, y1), (a, (y0 + y1) / 2)], col, w, alpha=0.8, smooth=False)

def dawn_sky(L, W, y1, rng, sun=None, night=0.0):
    """Cumulative dawn gradient (violet top, rose, peach, gold horizon), lit stratus bands, rooks."""
    keys = ['#3A3466', '#5A4A7E', '#8A6488', '#C08088', '#E8A080', '#F4C488']
    if night: keys = [mix(c, '#141A36', night) for c in keys]
    n = max(30, int(y1 / 5))
    for k in range(n):   # smooth gradient from many thin interpolated bands
        t = k / (n - 1) * (len(keys) - 1); i = min(int(t), len(keys) - 2); c = mix(keys[i], keys[i + 1], t - i)
        L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 8 if k < n - 1 else y1 + 40, c, rough=0, grad=0.0, mottle=0.0)
    if night:
        for _ in range(int(220 * night)): L.ellipse(rng.uniform(0, W), rng.uniform(0, y1 * 0.6), rng.uniform(0.8, 2), rng.uniform(0.8, 2), '#FFFFFF', alpha=rng.uniform(0.4, 0.9))
        L.tag('fading stars')
    for _ in range(9):   # stratus streaks, gold-lit undersides
        cx, cy, w = rng.uniform(-200, W + 200), rng.uniform(y1 * 0.25, y1 * 0.8), rng.uniform(300, 700)
        L.poly(ell_pts(cx, cy, w / 2, rng.uniform(8, 18), 0, 20, 0.12, rng), mix('#6A5A86', '#F4C488', cy / y1), grad=0.3, light=(0, -1), alpha=0.75)
        L.stroke([(cx - w * 0.4, cy + 8), (cx + w * 0.4, cy + 8)], '#FFD8A0', 3, alpha=0.6)
    L.tag('dawn sky'); L.tag('stratus bands')
    if sun:
        L.glow(sun[0], sun[1], 360, '#FFD890', 0.55); L.glow(sun[0], sun[1], 140, '#FFF2C8', 0.7); L.ellipse(sun[0], sun[1], 46, 46, '#FFF6DC')
        L.tag('solstice sun')
    for _ in range(7): x, y = rng.uniform(100, W - 100), rng.uniform(y1 * 0.15, y1 * 0.5); L.stroke([(x - 10, y + 4), (x, y), (x + 10, y + 4)], '#2A2236', 2.5)
    L.tag('rooks')

def boyne_valley(L, W, y, H, rng, frost=0.4):
    """Rolling drumlins with patchwork fields, hedgerows of dark dotted hawthorn, a tree line,
    the River Boyne in a mist band."""
    for k, (col, amp) in enumerate((('#6A7488', 60), ('#6E8460', 46), ('#7A9058', 36))):
        top = y - 120 + k * 50
        pts = [(x, top + np.sin(x / (240 - k * 40) + k * 2) * amp * 0.6 + rng.uniform(-6, 6)) for x in np.linspace(-20, W + 20, 18)]
        L.poly(pts + [(W + 20, H), (-20, H)], col, grad=0.3, light=LT)
        if k > 0:
            for j in range(8):   # hedgerows dividing fields
                x0 = rng.uniform(0, W); L.stroke([(x0, top + 20), (x0 + rng.uniform(-200, 200), top + 70 + k * 20)], '#3A4A2E', 6, 3, alpha=0.8)
                for d in range(6): L.ellipse(x0 + d * 20, top + 30 + d * 6, 7, 5, '#3A4A2E', alpha=0.8)
            for j in range(5):
                px = rng.uniform(0, W); L.poly(ell_pts(px, top + 40 + rng.uniform(0, 40), rng.uniform(80, 180), rng.uniform(14, 26), 0, 14, 0.1, rng), mix(col, '#C8B060' if j % 2 else '#5A7A3A', 0.25), alpha=0.6)   # field patches
        for j in range(16): tx = rng.uniform(0, W); ty = top + rng.uniform(-6, 12); L.poly(ell_pts(tx, ty - 14, rng.uniform(10, 22), rng.uniform(12, 20), 0, 12, 0.2, rng), shade(col, 0.4), grad=0.3, light=LT); L.stroke([(tx, ty), (tx, ty - 6)], '#3A2E28', 3)   # trees
    ry = y - 6; L.stroke([(x, ry + np.sin(x / 300) * 10) for x in np.linspace(-20, W + 20, 20)], '#A8B8D0', 16, alpha=0.85); L.stroke([(x, ry - 3 + np.sin(x / 300) * 10) for x in np.linspace(-20, W + 20, 20)], '#F4E0C0', 3, alpha=0.6)
    L.rect(0, ry - 40, W, ry + 30, '#E8E0E8', alpha=0.35, rough=0)   # river mist
    for t in ('Boyne valley drumlins', 'hedgerows', 'field patchwork', 'tree lines', 'River Boyne', 'river mist'): L.tag(t)

def frosty_meadow(L, W, y, H, rng, frost=0.5):
    L.rect(0, y, W, H, GRASS, grad=0.35, light=LT, rough=0)
    for _ in range(int(W * (H - y) / 900)):
        x, yy = rng.uniform(0, W), rng.uniform(y, H); t = (yy - y) / (H - y); ln = 6 + 22 * t
        L.stroke([(x, yy), (x + rng.uniform(-3, 3), yy - ln)], rng.choice([GRASS_D, light(GRASS, 0.2), FROST if rng.uniform() < frost else GRASS]), 1 + 2 * t, alpha=0.7)
    L.tag('frosted meadow')

def standing_stone(L, x, base, h, rng):
    w = h * rng.uniform(0.3, 0.45)
    pts = [(x - w / 2, base), (x - w * 0.55, base - h * 0.6), (x - w * 0.3, base - h), (x + w * 0.2, base - h * 0.96), (x + w * 0.5, base - h * 0.55), (x + w / 2, base)]
    L.poly(pts, GRANITE, grad=0.45, light=LT, mottle=0.12)
    for _ in range(6): L.poly(ell_pts(x + rng.uniform(-w / 3, w / 3), base - rng.uniform(0.2, 0.8) * h, w * 0.1, h * 0.05, 0, 8, 0.3, rng), rng.choice(['#C8C070', '#9AA868', '#E0D8A0']), alpha=0.7)   # lichen
    L.stroke(pts[3:5], light(GRANITE, 0.5), max(1.5, w * 0.05), alpha=0.7); outline(L, pts, max(1.2, w * 0.02), alpha=0.5)
    L.poly(ell_pts(x + w * 0.4, base + 4, w * 0.8, 6, 0, 10), '#2A2A3A', alpha=0.25)

def mound(L, cx, base, w, h, rng, sunlit=0.3, roofbox_glow=0.0):
    """Newgrange: grass dome, white quartz revetment studded with grey granite cobbles, kerbstones at the foot,
    the entrance with its roof box and the carved entrance stone in front."""
    dome = [(cx + w / 2 * np.cos(a), base - h * 0.55 - h * 0.45 * np.sin(a)) for a in np.linspace(0, np.pi, 40)]
    L.poly(dome + [(cx - w / 2, base - h * 0.4), (cx + w / 2, base - h * 0.4)], GRASS, grad=0.45, light=LT)
    for k in range(7):   # mowing bands following the dome
        r = 0.25 + k * 0.1; L.stroke([(cx + w / 2 * np.cos(a) * r, base - h * 0.55 - h * 0.45 * np.sin(a) * r) for a in np.linspace(0.15, np.pi - 0.15, 30)], light(GRASS, 0.12) if k % 2 else shade(GRASS, 0.12), 26, alpha=0.25)
    L.poly([(cx + w / 2 * np.cos(a), base - h * 0.55 - h * 0.45 * np.sin(a)) for a in np.linspace(np.pi * 0.55, np.pi, 20)] + [(cx - w / 2, base - h * 0.4), (cx - w * 0.1, base - h * 0.4)], shade(GRASS, 0.3), alpha=0.35)   # shadow side away from the sun
    for _ in range(1400):
        a = rng.uniform(0.05, np.pi - 0.05); r = rng.uniform(0.2, 1.0); x = cx + w / 2 * np.cos(a) * r; y = base - h * 0.55 - h * 0.45 * np.sin(a) * r ** 0.3
        L.stroke([(x, y), (x + rng.uniform(-2, 2), y - rng.uniform(4, 9))], rng.choice([GRASS_D, light(GRASS, 0.3), FROST, FROST]), 2, alpha=0.55)
    L.stroke(dome[2:-2], light(GRASS, 0.5 + sunlit), 5, alpha=0.6)   # sunlit crest
    wall_top = lambda x: base - h * 0.5 + ((x - cx) / (w / 2)) ** 2 * h * 0.1; wall_bot = lambda x: base - h * 0.08 + ((x - cx) / (w / 2)) ** 2 * h * 0.06
    xs = np.linspace(cx - w / 2, cx + w / 2, 40)
    wall = [(x, wall_top(x)) for x in xs] + [(x, wall_bot(x)) for x in xs[::-1]]
    L.poly(wall, QUARTZ, grad=0.35, light=LT, smooth=False, mottle=0.06)
    for _ in range(int(w * h / 900)):   # granite cobbles set in the quartz
        x = rng.uniform(cx - w / 2 + 10, cx + w / 2 - 10); y = rng.uniform(wall_top(x) + 6, wall_bot(x) - 6)
        L.poly(ell_pts(x, y, rng.uniform(5, 12), rng.uniform(4, 8), rng.uniform(0, 3), 8, 0.2, rng), rng.choice(['#6A6A70', '#8A8A90', '#5A5A60']), grad=0.4, light=LT)
    for _ in range(int(w * h / 1400)): x = rng.uniform(cx - w / 2, cx + w / 2); y = rng.uniform(wall_top(x), wall_bot(x)); L.ellipse(x, y, rng.uniform(1.5, 3), 1.5, '#FFFFFF', alpha=0.9)   # quartz glints
    L.stroke([(x, wall_top(x)) for x in xs], '#C8C4BC', 3, alpha=0.6)
    n = int(w / 70)   # kerbstones
    for k in range(n):
        x0 = cx - w / 2 + k * w / n; x1 = x0 + w / n - 4; yb = wall_bot((x0 + x1) / 2)
        kp = [(x0, yb + 26), (x0 + 3, yb - 14), (x1 - 3, yb - 18), (x1, yb + 26)]
        L.poly(kp, KERB, grad=0.4, light=LT, mottle=0.1); L.stroke(kp[1:3], light(KERB, 0.4), 2, alpha=0.6)
        if rng.uniform() < 0.3: spiral(L, (x0 + x1) / 2, yb + 4, 10, rng, 1.8, '#4A4844', w=2)
    ex = cx; ey = wall_bot(cx)   # entrance
    dw, dh = w * 0.045, h * 0.28
    L.rect(ex - dw - 18, ey - dh - 74, ex + dw + 18, ey, '#7A7A7E', grad=0.4, light=LT, rough=0)   # portal stones
    L.rect(ex - dw, ey - dh, ex + dw, ey, '#141010', rough=0)   # dark passage mouth
    L.rect(ex - dw - 24, ey - dh - 16, ex + dw + 24, ey - dh, '#9A9A9E', grad=0.4, light=LT, rough=0)   # lintel
    rb = (ex - dw * 0.9, ey - dh - 62, ex + dw * 0.9, ey - dh - 20)
    L.rect(*rb, '#1A1210', rough=0)   # roof box slot
    if roofbox_glow: L.rect(rb[0] + 4, rb[1] + 4, rb[2] - 4, rb[3] - 4, '#FFD070', rough=0, alpha=roofbox_glow); L.glow((rb[0] + rb[2]) / 2, (rb[1] + rb[3]) / 2, 60, GOLD, 0.6 * roofbox_glow)
    for k in range(4): L.stroke([(rb[0] + 6 + k * (rb[2] - rb[0] - 12) / 3, rb[1] + 2), (rb[0] + 6 + k * (rb[2] - rb[0] - 12) / 3, rb[3] - 2)], '#5A5A5E', 3, smooth=False)   # mullion stones
    L.rect(rb[0] - 10, rb[1] - 14, rb[2] + 10, rb[1], '#A0A0A4', grad=0.4, light=LT, rough=0)
    for k in range(4): L.stroke([(rb[0] + k * 16, rb[1] - 12), (rb[0] + k * 16 + 10, rb[1] - 2)], '#3A3834', 2); L.stroke([(rb[0] + k * 16 + 10, rb[1] - 12), (rb[0] + k * 16, rb[1] - 2)], '#3A3834', 2)   # carved X marks on the roof-box lintel
    es = [(ex - w * 0.11, ey + 50), (ex - w * 0.12, ey + 6), (ex - w * 0.08, ey - 18), (ex + w * 0.08, ey - 20), (ex + w * 0.12, ey + 4), (ex + w * 0.11, ey + 50)]   # entrance stone
    L.poly(es, '#8A8882', grad=0.45, light=LT, mottle=0.12); outline(L, es, 2, alpha=0.5)
    triple_spiral(L, ex - w * 0.045, ey + 14, w * 0.04, rng); spiral(L, ex + w * 0.05, ey + 12, w * 0.025, rng, 2.0); spiral(L, ex + w * 0.085, ey + 22, w * 0.018, rng, 1.8, flip=-1)
    lozenges(L, ex - w * 0.1, ey + 34, ex + w * 0.1, ey + 46, 7, w=2)
    for t in ('grass dome', 'white quartz revetment', 'granite cobbles', 'kerbstones', 'passage entrance', 'roof box', 'entrance stone spirals'): L.tag(t)

def sheep(L, x, base, s, rng, face='#2A2420'):
    L.poly(ell_pts(x, base - s * 0.25, s * 0.42, s * 0.22, 0, 18, 0.12, rng), '#F0ECE2', grad=0.4, light=LT)
    for _ in range(16): L.ellipse(x + rng.uniform(-0.35, 0.35) * s, base - s * rng.uniform(0.15, 0.42), s * 0.06, s * 0.05, rng.choice(['#FFFFFF', '#D8D2C4']), alpha=0.8)   # fleece curls
    for d in (-0.22, -0.1, 0.12, 0.24): L.stroke([(x + d * s, base - s * 0.1), (x + d * s, base)], face, s * 0.04)
    L.poly(ell_pts(x + s * 0.44, base - s * 0.32, s * 0.1, s * 0.13, 0.4, 12), face, grad=0.3, light=LT); L.ellipse(x + s * 0.47, base - s * 0.35, s * 0.015, s * 0.015, '#E8E0C0')
    L.poly(ell_pts(x + s * 0.36, base - s * 0.4, s * 0.07, s * 0.03, -0.5, 8), face)
    L.poly(ell_pts(x, base + 2, s * 0.45, s * 0.04, 0, 10), '#2A2A3A', alpha=0.25); L.tag('sheep')

def round_hut(L, x, base, w, h, rng, smoke=True):
    L.rect(x - w / 2, base - h * 0.45, x + w / 2, base, '#8A6A48', grad=0.35, light=LT, rough=0)
    for k in range(int(w / 8)): L.stroke([(x - w / 2 + k * 8, base - h * 0.45), (x - w / 2 + k * 8 + 4, base)], '#6A4E34', 2, alpha=0.6)   # wattle
    L.poly([(x - w * 0.62, base - h * 0.4), (x, base - h * 1.1), (x + w * 0.62, base - h * 0.4)], '#B8985A', grad=0.4, light=LT)   # thatch cone
    for k in range(12): L.stroke([(x, base - h * 1.08), (x - w * 0.6 + k * w * 0.1, base - h * 0.42)], shade('#B8985A', 0.3), 1.5, alpha=0.6)
    L.rect(x - w * 0.12, base - h * 0.3, x + w * 0.12, base, '#2A1E16', rough=0); L.glow(x, base - h * 0.15, w * 0.3, '#FFB060', 0.3)
    if smoke:
        for k in range(6): L.poly(ell_pts(x + k * 8 + rng.uniform(-4, 4), base - h * 1.1 - k * 22, 10 + k * 4, 8 + k * 3, 0, 12, 0.2, rng), '#C8C0C8', alpha=0.5 - k * 0.06)

def log_rollers_scene(L, x, base, s, rng):
    """A kerbstone on a timber sledge over log rollers, with hauling ropes."""
    for k in range(5): L.ellipse(x - s * 0.5 + k * s * 0.25, base - s * 0.05, s * 0.06, s * 0.05, '#7A5A3A', grad=0.3, light=LT); L.ellipse(x - s * 0.5 + k * s * 0.25, base - s * 0.05, s * 0.03, s * 0.025, '#C8A878')
    L.rect(x - s * 0.6, base - s * 0.14, x + s * 0.6, base - s * 0.09, '#6A4A30', grad=0.3, light=LT, rough=0)
    st = [(x - s * 0.5, base - s * 0.14), (x - s * 0.52, base - s * 0.4), (x - s * 0.2, base - s * 0.5), (x + s * 0.45, base - s * 0.44), (x + s * 0.52, base - s * 0.14)]
    L.poly(st, KERB, grad=0.45, light=LT, mottle=0.12); outline(L, st, 2, alpha=0.5); spiral(L, x, base - s * 0.3, s * 0.12, rng, 2.2)
    L.stroke([(x + s * 0.52, base - s * 0.25), (x + s * 1.6, base - s * 0.35)], '#C8A870', s * 0.02); L.stroke([(x + s * 0.52, base - s * 0.2), (x + s * 1.6, base - s * 0.22)], '#C8A870', s * 0.02)
    for t in ('log rollers', 'timber sledge', 'kerbstone', 'hauling ropes'): L.tag(t)

def neolithic_hauler(L, x, base, h, rng, lean=0.35, tunic='#8A6A48'):
    """Back view of a Neolithic worker leaning into a rope: hide tunic, leggings, wrapped feet."""
    u = h / 7.0; P = lambda a, b: (x + (a + lean * b * 0.3) * u, base - b * u)
    for d, ph in ((-1, 0.4), (1, -0.4)):
        L.stroke([P(d * 0.3, 3.4), P(d * 0.3 + ph, 1.8), P(d * 0.3 + ph * 1.6, 0.2)], '#5A4A3A', 0.5 * u, 0.4 * u)
        L.poly(ell_pts(*P(d * 0.3 + ph * 1.6 + 0.15, 0.1), 0.35 * u, 0.15 * u, 0, 10), '#6A5038')
    body = [P(-0.9, 3.0), P(-1.0, 5.4), P(-0.5, 6.0), P(0.5, 6.0), P(1.0, 5.4), P(0.9, 3.0)]
    L.poly(body, tunic, grad=0.4, light=LT)
    for k in range(10): L.stroke([P(-0.9 + k * 0.2, 3.0), P(-0.88 + k * 0.2, 2.75)], shade(tunic, 0.3), 0.06 * u)   # fringed hem
    L.stroke([P(-0.9, 3.9), P(0.9, 3.9)], '#4A3422', 0.15 * u)   # belt
    for d in (-1, 1): L.stroke([P(d * 0.85, 5.5), P(d * 0.9 + 0.6, 4.6), P(1.4, 4.4)], tunic if d > 0 else shade(tunic, 0.2), 0.42 * u, 0.3 * u)   # arms reaching to the rope
    L.poly(ell_pts(*P(0.05, 6.55), 0.5 * u, 0.58 * u, 0, 16), '#4A3424', grad=0.3, light=LT)   # hair from behind
    L.stroke([P(0.0, 6.2), P(-0.05, 5.3)], '#3A281A', 0.18 * u, 0.1 * u)   # braid
    L.stroke([P(0.95, 5.4), P(0.9, 3.1)], light(tunic, 0.5), 0.07 * u, alpha=0.7)
    outline(L, body, max(1.2, 0.03 * u), alpha=0.5)

def passage_section(L, W, H, y0, rng, beam=1.0):
    """Cut-away of the mound: cairn of rounded stones, the 19 m passage of orthostats rising gently
    to the cruciform chamber under a corbelled roof, the sunbeam running the whole way."""
    L.poly([(x, y0 + 300 - 300 * np.sin(np.pi * x / W) ** 0.8) for x in np.linspace(0, W, 40)] + [(W, H), (0, H)], '#7A6A58', grad=0.35, light=LT)
    for _ in range(900):
        x = rng.uniform(0, W); top = y0 + 300 - 300 * np.sin(np.pi * x / W) ** 0.8; y = rng.uniform(top + 30, H)
        L.poly(ell_pts(x, y, rng.uniform(10, 26), rng.uniform(7, 16), rng.uniform(0, 3), 8, 0.2, rng), rng.choice(['#8A7A66', '#6E604E', '#9A8A74', '#5E5244']), grad=0.4, light=LT)   # cairn stones
    L.poly([(x, y0 + 300 - 300 * np.sin(np.pi * x / W) ** 0.8) for x in np.linspace(0, W, 40)] + [(x, y0 + 330 - 300 * np.sin(np.pi * x / W) ** 0.8) for x in np.linspace(W, 0, 40)], GRASS, grad=0.3, light=LT)   # turf skin
    px0, py0, px1, py1 = W * 0.08, H * 0.72, W * 0.62, H * 0.64
    L.poly([(px0, py0 - 70), (px1, py1 - 70), (px1, py1), (px0, py0)], '#1A1410', smooth=False)   # passage
    for k in range(16):
        t = k / 15; x = px0 + (px1 - px0) * t; y = py0 + (py1 - py0) * t
        L.rect(x - 12, y - 90, x + 12, y - 70, '#9A948A', grad=0.4, light=LT, rough=0); L.rect(x - 12, y, x + 12, y + 20, '#8A847A', grad=0.4, light=LT, rough=0)   # orthostats + roof slabs
    cx, cy = W * 0.74, H * 0.6
    for k in range(9): ww = 160 - k * 16; L.rect(cx - ww, cy - 80 - k * 24, cx + ww, cy - 60 - k * 24, rng.choice(['#9A948A', '#8A847A', '#A8A296']), grad=0.4, light=LT, rough=0)   # corbelled roof
    L.rect(cx - 140, cy - 80, cx + 140, cy + 10, '#1A1410', rough=0)   # chamber
    L.rect(W * 0.06 - 10, py0 - 130, W * 0.06 + 30, py0 - 90, '#1A1210', rough=0)   # roof box
    if beam:
        L.poly([(-40, py0 - 170), (px0, py0 - 110), (cx + 120, cy - 10), (cx + 120, cy + 10), (px0, py0 - 4), (-40, py0 - 60)], GOLD, alpha=0.5 * beam)
        L.glow(cx + 60, cy, 160, '#FFD890', 0.6 * beam)
    L.poly(ell_pts(cx + 60, cy + 4, 50, 14, 0, 12), '#6A645A', grad=0.3, light=LT)   # basin stone
    for t in ('cairn stones', 'turf skin', '19 m passage', 'orthostats', 'cruciform chamber', 'corbelled roof', 'basin stone', 'roof box, cut-away'): L.tag(t)

def chamber_interior(L, W, H, rng, beam=1.0, floor_y=None):
    """Inside the chamber: corbelled vault of overlapping slabs rising into darkness, carved orthostats
    with spirals and lozenges, basin stone, the gold beam landing on the floor."""
    floor_y = floor_y or H * 0.72
    L.rect(0, 0, W, H, '#1E1814', rough=0)
    for k in range(14):
        ww = W * (0.9 - k * 0.055); y = floor_y - 520 - k * 70
        for j in range(int(ww / 120) + 1):
            sx = W / 2 - ww / 2 + j * 120; L.poly(ell_pts(sx + 60, y, 66, 30, rng.uniform(-0.1, 0.1), 12, 0.2, rng), mix('#5A4E42', '#2A221C', k / 14), grad=0.4, light=(0.2, 0.9))   # corbel slabs lit from below
    for side in (-1, 1):
        for k in range(4):
            x = W / 2 + side * (180 + k * 150); hgt = rng.uniform(380, 480)
            st = [(x - 70, floor_y), (x - 80, floor_y - hgt * 0.7), (x - 40, floor_y - hgt), (x + 50, floor_y - hgt * 0.95), (x + 75, floor_y - hgt * 0.6), (x + 70, floor_y)]
            L.poly(st, mix('#7A7064', '#3A322A', k / 4), grad=0.4, light=(-side * 0.4, 0.8), mottle=0.12)
            if k < 2:
                spiral(L, x, floor_y - hgt * 0.6, 38, rng, 2.4, '#2A221C', flip=side); spiral(L, x - side * 10, floor_y - hgt * 0.3, 26, rng, 2.0, '#2A221C', flip=-side)
                lozenges(L, x - 50, floor_y - hgt * 0.85, x + 50, floor_y - hgt * 0.78, 4, '#2A221C', 2)
    L.rect(0, floor_y, W, H, '#4A3E32', grad=0.3, light=(0, -1), rough=0)
    for _ in range(80): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(floor_y + 10, H), rng.uniform(8, 20), rng.uniform(4, 8), 0, 8, 0.3, rng), rng.choice(['#5A4E40', '#3A3028']), alpha=0.8)   # floor stones
    L.poly(ell_pts(W * 0.5, floor_y + 60, 150, 40, 0, 20), '#6A6052', grad=0.4, light=(0, -1)); L.poly(ell_pts(W * 0.5, floor_y + 52, 120, 26, 0, 20), '#3A3228')   # basin stone
    if beam:
        L.poly([(W * 0.42, 0), (W * 0.58, 0), (W * 0.62, floor_y + 40), (W * 0.38, floor_y + 40)], GOLD, alpha=0.32 * beam)
        L.poly(ell_pts(W * 0.5, floor_y + 30, 200, 36, 0, 20), '#FFD070', alpha=0.75 * beam); L.glow(W * 0.5, floor_y, 360, '#FFC860', 0.55 * beam)
        for _ in range(140): L.ellipse(rng.uniform(W * 0.42, W * 0.58), rng.uniform(0, floor_y), rng.uniform(1, 2.4), rng.uniform(1, 2.4), '#FFF2C8', alpha=rng.uniform(0.3, 0.8))   # dust motes in the beam
    for t in ('corbelled vault', 'carved orthostats', 'spirals', 'lozenges', 'basin stone', 'chamber floor', 'sunbeam' if beam else 'darkness'): L.tag(t)
