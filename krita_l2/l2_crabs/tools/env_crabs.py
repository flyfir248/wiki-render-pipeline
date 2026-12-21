"""Christmas Island red crab migration, Level 2 stylised illustration.
Wet-season light: dappled green rainforest, wet asphalt, a waning moon over dark terraces, pre-dawn shore.
Five-layer dressing plan lives in CRABS_DRESSING.md."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
CRAB, CRAB_D, CRAB_L = '#D8261E', '#8A1410', '#FF6A4A'
FOREST, FOREST_D, MOSS = '#3E6E3A', '#1E3A24', '#6A9A3A'
LITTER = ['#8A5A30', '#A86E3A', '#6A4424', '#C8904A', '#5A3A20']

def red_crab(L, x, y, s, rng, rot=0.0, claws_up=0.0, gravid=False):
    """Gecarcoidea natalis seen from above-front: domed scarlet carapace with lit crown and cool rim shadow,
    eye stalks, two claws (raised by claws_up), eight jointed legs with dark tips; females can carry an egg mass."""
    c, sn = np.cos(rot), np.sin(rot); R = lambda u, v: (x + (u * c - v * sn) * s, y + (u * sn + v * c) * s)
    L.poly([R(np.cos(a) * 0.7, 0.25 + np.sin(a) * 0.25) for a in np.linspace(0, 6.28, 16)], '#1A1010', alpha=0.25)   # contact shadow
    for side in (-1, 1):
        for k in range(4):   # legs: coxa -> knee -> tip
            a0 = -0.15 + k * 0.32; hip = R(side * 0.5, -0.12 + k * 0.13); knee = R(side * (0.88 + 0.03 * k), -0.3 + k * 0.24); tip = R(side * (1.0 - 0.02 * k), 0.12 + k * 0.2)
            L.stroke([hip, knee], CRAB if k % 2 else shade(CRAB, 0.15), max(1.5, s * 0.15), max(1.2, s * 0.12)); L.stroke([hip, knee], CRAB_L, max(1, s * 0.03), alpha=0.5)
            L.stroke([knee, tip], shade(CRAB, 0.1), max(1.2, s * 0.11), max(0.8, s * 0.04)); L.stroke([(knee[0] + (tip[0] - knee[0]) * 0.8, knee[1] + (tip[1] - knee[1]) * 0.8), tip], '#2A1008', max(0.8, s * 0.04))
            L.ellipse(*knee, s * 0.04, s * 0.04, CRAB_L, alpha=0.7)
        lift = claws_up * 0.3   # claw: merus, carpus, chela
        sh = R(side * 0.42, -0.3); el = R(side * 0.62, -0.5 - lift); ch = R(side * 0.42, -0.68 - lift * 1.3)
        L.stroke([sh, el], CRAB, max(1.5, s * 0.18), max(1.2, s * 0.15)); L.stroke([el, ch], CRAB, max(1.5, s * 0.16))
        L.poly(ell_pts(ch[0], ch[1], s * 0.24, s * 0.16, rot + side * 0.5 - claws_up * 0.4, 14), CRAB, grad=0.5, light=LT); L.ellipse(ch[0] - s * 0.05, ch[1] - s * 0.05, s * 0.08, s * 0.04, CRAB_L, alpha=0.6)
        L.stroke([R(side * 0.28, -0.78 - lift * 1.3), R(side * 0.4, -0.86 - lift * 1.3)], '#F4C8A0', max(1, s * 0.05), alpha=0.9)   # pale claw tips
    body = [R(np.cos(a) * 0.6 * (1 + 0.22 * np.cos(2 * a)), np.sin(a) * 0.44) for a in np.linspace(0, 6.28, 28)]
    L.poly(body, CRAB, grad=0.55, light=LT)
    L.poly([R(np.cos(a) * 0.4, -0.08 + np.sin(a) * 0.22) for a in np.linspace(0, 6.28, 20)], CRAB_L, alpha=0.45)   # lit dome
    L.ellipse(*R(-0.15, -0.18), s * 0.12, s * 0.06, '#FFC8B0', alpha=0.6)   # specular
    L.stroke([R(-0.5, 0.15), R(0, 0.38), R(0.5, 0.15)], CRAB_D, max(1, s * 0.06), alpha=0.6)   # rim shadow
    for side in (-1, 1): L.stroke([R(side * 0.12, -0.12), R(side * 0.1, 0.08)], CRAB_D, max(0.8, s * 0.025), alpha=0.45)   # gastric grooves
    for _ in range(10): L.ellipse(*R(rng.uniform(-0.45, 0.45), rng.uniform(-0.3, 0.3)), s * 0.015, s * 0.015, CRAB_D, alpha=0.5)   # pitted shell
    for side in (-1, 1):
        L.stroke([R(side * 0.16, -0.38), R(side * 0.2, -0.55)], CRAB_D, max(1, s * 0.05)); L.ellipse(*R(side * 0.2, -0.58), s * 0.07, s * 0.07, '#140A08'); L.ellipse(*R(side * 0.18, -0.6), s * 0.02, s * 0.02, '#FFFFFF')   # eye stalks
    if gravid: L.poly(ell_pts(*R(0, 0.32), s * 0.32, s * 0.12, rot, 14), '#4A2A20', grad=0.3, light=LT)   # dark brood mass
    outline(L, body, max(1, s * 0.025), alpha=0.55)

def mini_crab(L, x, y, s, rng, col=CRAB):
    """Cheap crab for crowds: body, four leg strokes a side, two claw dots."""
    for side in (-1, 1):
        for k in range(4): L.stroke([(x + side * s * 0.3, y + (k - 1.5) * s * 0.12), (x + side * s * 0.75, y + (k - 1.5) * s * 0.25 + s * 0.15)], shade(col, 0.15), max(1, s * 0.08))
        L.ellipse(x + side * s * 0.38, y - s * 0.4, s * 0.15, s * 0.11, col)
    L.ellipse(x, y, s * 0.45, s * 0.33, col, grad=0.4, light=LT); L.ellipse(x - s * 0.1, y - s * 0.1, s * 0.15, s * 0.08, light(col, 0.4), alpha=0.7)

def crab_swarm(L, x0, x1, y0, y1, n, s0, s1, rng, col=CRAB):
    for _ in range(n):
        y = rng.uniform(y0, y1); t = (y - y0) / max(1, y1 - y0); s = s0 + (s1 - s0) * t
        mini_crab(L, rng.uniform(x0, x1), y, s * rng.uniform(0.8, 1.2), rng, col=mix(col, '#5A6A8A', 0.3 * (1 - t)))

def rainforest_bg(L, W, H, rng, floor_y):
    """Tall canopy: cool distant trunks in haze, mid trunks with buttress roots and moss, light shafts, hanging lianas."""
    L.rect(0, 0, W, H, '#7AA06A', grad=0.4, light=(0, 1), rough=0)
    for depth, col, n in ((0.2, '#9AB888', 14), (0.5, '#6A8A5A', 10), (0.8, '#4A6A44', 7)):
        for _ in range(n):
            x = rng.uniform(0, W); w = 14 + 40 * depth; L.rect(x - w / 2, 0, x + w / 2, floor_y + 20, col, grad=0.35, light=LT, rough=0)
            if depth > 0.4:
                L.poly([(x - w * 1.6, floor_y + 20), (x - w * 0.5, floor_y - 120 * depth), (x + w * 0.5, floor_y - 120 * depth), (x + w * 1.6, floor_y + 20)], col, grad=0.3, light=LT)   # buttress roots
                for _ in range(6): L.ellipse(x + rng.uniform(-w / 2, w / 2), rng.uniform(100, floor_y), w * 0.3, 10, MOSS, alpha=0.5)   # moss
    for _ in range(40): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(0, H * 0.35), rng.uniform(80, 200), rng.uniform(40, 90), 0, 14, 0.25, rng), rng.choice([FOREST, FOREST_D, '#5A8A44']), grad=0.4, light=LT, alpha=0.95)   # canopy masses
    for _ in range(5): x = rng.uniform(0, W); L.poly([(x, 0), (x + 80, 0), (x + 260, floor_y), (x + 140, floor_y)], '#F4F8D0', alpha=0.12)   # light shafts
    for _ in range(8): x = rng.uniform(0, W); L.stroke([(x, 0), (x + rng.uniform(-40, 40), H * 0.3), (x + rng.uniform(-20, 20), H * 0.5)], '#3A4A2A', 4, 2, alpha=0.8)   # lianas
    for t in ('rainforest canopy', 'hazy far trunks', 'buttress roots', 'moss', 'light shafts', 'lianas'): L.tag(t)

def forest_floor(L, W, y0, y1, rng):
    L.rect(0, y0, W, y1, '#6A4424', grad=0.35, light=LT, rough=0)
    for _ in range(int(W * (y1 - y0) / 250)):
        x, y = rng.uniform(0, W), rng.uniform(y0, y1); t = (y - y0) / max(1, y1 - y0); s = 4 + 16 * t
        L.poly(ell_pts(x, y, s, s * 0.45, rng.uniform(0, 3), 8, 0.2, rng), rng.choice(LITTER), grad=0.3, light=LT, alpha=0.95)
    L.tag('leaf litter')

def pandanus(L, x, base, h, rng, dark=False):
    """Screw pine: stilt roots, forked trunk with leaf scars, drooping strap-leaf crowns, a ripe fruit."""
    tc = '#3A3A4A' if dark else '#8A7A5A'
    for k in range(5): L.stroke([(x + (k - 2) * h * 0.06, base), (x + (k - 2) * h * 0.02, base - h * 0.18), (x, base - h * 0.24)], tc, max(2, h * 0.018))   # stilt roots
    tops = [(x - h * 0.16, base - h * 0.78), (x + h * 0.14, base - h * 0.72)]
    for tx, ty in tops:
        L.stroke([(x, base - h * 0.2), (x + (tx - x) * 0.3, base - h * 0.5), (tx, ty)], tc, max(3, h * 0.04), max(2, h * 0.025))
        for q in range(6): t = q / 6; L.stroke([(x + (tx - x) * t - h * 0.015, base - h * (0.25 + 0.5 * t)), (x + (tx - x) * t + h * 0.015, base - h * (0.25 + 0.5 * t))], shade(tc, 0.35), 1.5, alpha=0.6)   # leaf scars
        for k in range(16):
            a = -np.pi / 2 + (k - 7.5) * 0.24; ln = h * rng.uniform(0.32, 0.46)
            mid = (tx + np.cos(a) * ln * 0.55, ty + np.sin(a) * ln * 0.45 - h * 0.03); tip = (tx + np.cos(a) * ln, ty + np.sin(a) * ln * 0.25 + h * 0.14)   # strap leaf droops at the tip
            gcol = rng.choice(['#22283A', '#2A3044']) if dark else rng.choice(['#4A7A3A', '#6A9A4A', '#3A6A34', '#5A8A3E'])
            L.stroke([(tx, ty), mid, tip], gcol, max(2, h * 0.03), 1)
            if not dark: L.stroke([(tx, ty), mid, tip], light(gcol, 0.3), max(1, h * 0.006), alpha=0.6)   # midrib highlight
    if not dark: L.ellipse(tops[1][0], tops[1][1] + h * 0.05, h * 0.05, h * 0.065, '#E08A2A'); [L.ellipse(tops[1][0] + rng.uniform(-1, 1) * h * 0.03, tops[1][1] + h * 0.05 + rng.uniform(-1, 1) * h * 0.04, h * 0.008, h * 0.008, '#A85A1A') for _ in range(10)]   # fruit
    L.tag('pandanus')

def fern(L, x, base, s, rng):
    for k in range(7):
        a = -np.pi / 2 + (k - 3) * 0.35; tip = (x + np.cos(a) * s, base + np.sin(a) * s * 0.8)
        L.stroke([(x, base), tip], '#3A6A2A', max(1.5, s * 0.03))
        for j in range(8): t = (j + 1) / 9; px, py = x + (tip[0] - x) * t, base + (tip[1] - base) * t; L.stroke([(px, py), (px + np.cos(a + 1.2) * s * 0.12 * (1 - t), py + np.sin(a + 1.2) * s * 0.12 * (1 - t))], '#5A8A3A', max(1, s * 0.02)); L.stroke([(px, py), (px + np.cos(a - 1.2) * s * 0.12 * (1 - t), py + np.sin(a - 1.2) * s * 0.12 * (1 - t))], '#4A7A34', max(1, s * 0.02))
    L.tag('ferns')

def road(L, W, y0, y1, vx, rng, wet=True):
    L.poly([(vx - 40, y0), (vx + 40, y0), (W + 200, y1), (-200, y1)], '#3A3A40', grad=0.3, light=LT)
    for k in range(10): t = ((k + 0.5) / 10) ** 1.8; ya = y0 + (y1 - y0) * t; yb = y0 + (y1 - y0) * min(1, t + 0.03); L.poly([(vx - 2 - 6 * t, ya), (vx + 2 + 6 * t, ya), (vx + 2 + 8 * t, yb), (vx - 2 - 8 * t, yb)], '#E8E0C0', smooth=False)   # centre dashes
    L.stroke([(vx - 36, y0), (-160, y1)], '#E8E8E0', 5, alpha=0.8); L.stroke([(vx + 36, y0), (W + 160, y1)], '#E8E8E0', 5, alpha=0.8)
    if wet:
        for _ in range(30): x = rng.uniform(0, W); y = rng.uniform(y0 + 40, y1); L.poly(ell_pts(x, y, rng.uniform(20, 70), rng.uniform(3, 8), 0, 12), '#8AA0B8', alpha=0.35)   # puddles reflecting sky
    for t in ('wet asphalt road', 'centre line', 'puddles'): L.tag(t)

def crab_barrier(L, x0, y0, x1, y1, h, rng):
    """Plastic crab fence: low grey sheeting on stakes, angled to funnel crabs."""
    L.poly([(x0, y0), (x1, y1), (x1, y1 - h), (x0, y0 - h)], '#B8C0C4', grad=0.3, light=LT, alpha=0.9, smooth=False)
    for k in range(int(abs(x1 - x0) / 60) + 1): t = k / max(1, int(abs(x1 - x0) / 60)); px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; L.stroke([(px, py), (px, py - h * 1.2)], '#4A4A4E', 4)
    L.stroke([(x0, y0 - h), (x1, y1 - h)], '#E8ECEE', 2, alpha=0.8); L.tag('crab barrier fence')

def crab_bridge(L, x, y, w, h, rng):
    """The crab bridge: a steel mesh-sided overpass on two towers, ramps at each end."""
    for side in (-1, 1): L.rect(x + side * w * 0.42 - 14, y, x + side * w * 0.42 + 14, y + h, '#6A727C', grad=0.35, light=LT, rough=0)   # towers
    L.rect(x - w / 2, y - 40, x + w / 2, y, '#8A929C', grad=0.3, light=LT, rough=0)   # deck
    for k in range(int(w / 16)): L.stroke([(x - w / 2 + k * 16, y - 40), (x - w / 2 + k * 16 + 16, y)], '#5A626C', 1.5, alpha=0.8); L.stroke([(x - w / 2 + k * 16 + 16, y - 40), (x - w / 2 + k * 16, y)], '#5A626C', 1.5, alpha=0.8)   # mesh
    for side in (-1, 1): L.poly([(x + side * w / 2, y), (x + side * (w / 2 + 160), y + h), (x + side * (w / 2 + 130), y + h), (x + side * w / 2, y - 20)], '#7A828C', grad=0.3, light=LT)   # ramps
    L.tag('crab bridge'); L.tag('bridge mesh')

def road_sign(L, x, base, h, text_lines=3):
    L.stroke([(x, base), (x, base - h)], '#6A6A70', max(3, h * 0.03))
    L.poly([(x, base - h * 1.3), (x + h * 0.3, base - h), (x, base - h * 0.7), (x - h * 0.3, base - h)], '#F2C200', grad=0.3, light=LT, smooth=False); L.stroke([(x, base - h * 1.3), (x + h * 0.3, base - h), (x, base - h * 0.7), (x - h * 0.3, base - h), (x, base - h * 1.3)], '#1A1A1A', max(2, h * 0.02), smooth=False)
    mini_crab(L, x, base - h, h * 0.16, None, col='#1A1A1A'); L.tag('crab crossing sign')

def moon_phase(L, x, y, r, phase, col='#F4EED8'):
    L.ellipse(x, y, r, r, '#2A3048'); L.ellipse(x, y, r, r, col, grad=0.3, light=LT)
    off = (1 - phase) * 2 * r; L.ellipse(x - off, y, r, r, '#2A3048', alpha=0.95) if phase < 1 else None

def terrace_coast(L, W, y_cliff, H, rng, night=True):
    """Limestone terraces stepping down to the sea: lit ledge tops, cracked cliff faces with strata,
    shaded pinnacle karst, rock pools, wave-cut notch and surf foam at the base."""
    cols = ['#4E4E62', '#5C5C70', '#44445A'] if night else ['#BEB6A4', '#ACA492', '#CCC4B2']
    top_l = '#8A90B8' if night else '#EEE6D2'
    for k in range(3):
        y = y_cliff + k * 120; c = cols[k]
        pts = [(x, y + np.sin(x / 120 + k) * 12 + rng.uniform(-6, 6)) for x in np.linspace(-20, W + 20, 30)]
        L.poly(pts + [(W + 20, y + 140), (-20, y + 140)], c, grad=0.4, light=LT, mottle=0.14)
        L.poly(pts + [(p[0], p[1] + 18) for p in pts[::-1]], top_l, alpha=0.45)   # lit ledge top
        L.stroke(pts, light(top_l, 0.2), 3, alpha=0.7)
        for q in range(3): L.stroke([(p[0], p[1] + 40 + q * 28 + np.sin(p[0] / 70 + q) * 4) for p in pts], shade(c, 0.25), 2, alpha=0.45)   # strata
        for _ in range(W // 45):   # vertical solution cracks
            x0 = rng.uniform(0, W); y0 = y + rng.uniform(16, 40); L.stroke([(x0, y0), (x0 + rng.uniform(-6, 6), y0 + rng.uniform(40, 100))], shade(c, 0.45), rng.uniform(1.5, 3.5), alpha=0.6)
        for _ in range(W // 60): L.ellipse(rng.uniform(0, W), y + rng.uniform(30, 120), rng.uniform(4, 10), rng.uniform(3, 6), shade(c, 0.5), alpha=0.5)   # pitting
        for x, yy in pts[::2]:   # pinnacles, lit side + shadow side
            hgt = rng.uniform(14, 44); w = rng.uniform(8, 14)
            L.poly([(x - w, yy + 2), (x, yy - hgt), (x + w, yy + 2)], light(c, 0.18), smooth=False)
            L.poly([(x, yy - hgt), (x + w, yy + 2), (x + w * 0.2, yy + 2)], shade(c, 0.3), alpha=0.8, smooth=False)
        for _ in range(4): px = rng.uniform(0, W); L.poly(ell_pts(px, y + 8, rng.uniform(20, 45), 5, 0, 12), '#3A4A7A' if night else '#7AB8D0', alpha=0.75); L.stroke([(px - 12, y + 6), (px + 8, y + 6)], '#F4EED8' if night else '#FFFFFF', 1.5, alpha=0.6)   # rock pools
    yb = y_cliff + 2 * 120 + 140
    L.poly([(x, yb - 10 + np.sin(x / 50) * 6) for x in np.linspace(-20, W + 20, 40)] + [(W + 20, yb + 6), (-20, yb + 6)], shade(cols[2], 0.5), alpha=0.8)   # wave-cut notch
    for _ in range(W // 8): x = rng.uniform(0, W); L.ellipse(x, yb + rng.uniform(-4, 14), rng.uniform(6, 18), rng.uniform(3, 7), '#E8F0F8', alpha=rng.uniform(0.5, 0.9))   # surf foam
    L.tag('limestone terraces'); L.tag('pinnacle karst'); L.tag('surf at the cliff foot')

def sea_night(L, W, y0, y1, rng, moon_x=None):
    for k in range(30): t = k / 29; L.rect(0, y0 + (y1 - y0) * k / 30, W, y0 + (y1 - y0) * (k + 1) / 30 + 4, mix('#1A2448', '#2A3A6A', t), rough=0, grad=0.0, mottle=0.0)
    if moon_x is not None:
        for _ in range(60): y = rng.uniform(y0, y1); L.stroke([(moon_x - rng.uniform(5, 40), y), (moon_x + rng.uniform(5, 40), y)], '#F4EED8', 2, alpha=0.5)   # moon path
    for _ in range(80): x, y = rng.uniform(0, W), rng.uniform(y0, y1); L.stroke([(x, y), (x + rng.uniform(10, 40), y)], '#5A6A9A', 1.5, alpha=0.5)
    L.tag('Indian Ocean'); L.tag('moon path')

def egg_cloud(L, x, y, s, rng):
    for _ in range(40): a = rng.uniform(0, 6.28); r = rng.uniform(0, s); L.ellipse(x + np.cos(a) * r, y + np.sin(a) * r * 0.6, rng.uniform(1, 2.5), rng.uniform(1, 2.5), '#3A2018', alpha=0.7)
    L.poly(ell_pts(x, y, s, s * 0.6, 0, 16, 0.2, rng), '#E8F0F8', alpha=0.25)
