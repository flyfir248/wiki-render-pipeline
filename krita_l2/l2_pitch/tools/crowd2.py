"""Level-2 crowd people (seen from behind or 3/4 behind, waist up), for plazas and parties.
Each person: torso in a coat or top with folds and a sun/lamp rim, neck, head from behind with hair masses and strand
highlights, ears, optional hat / party hat / scarf / raised arm with a cava glass or a bag of grapes. Varied
colours, sizes and poses so no two neighbours match. rim = direction of the key light (+1 right, -1 left)."""
import numpy as np
from illus import mix, shade, light, ell_pts, outline, INK

COATS = ['#2E3A5A', '#5A2E2A', '#3A2E26', '#2E4A3E', '#6A5A4A', '#C9302C', '#E8C04A', '#4A3A5A', '#8A6A4A', '#1E2430', '#7A2A3A', '#3A5A7A']
HAIRS = ['#1E140E', '#3A2A1E', '#5A3A22', '#8A6A3A', '#C8A060', '#2A2A2E', '#6A2A1A', '#9A9A9A']
SKINS = ['#E8B08A', '#D0946A', '#B87A52', '#8A5A3A', '#F0C8A8', '#C68A60']

def person_back(L, x, base, h, rng, rim=1, key='#FFE2A0', raise_arm=None, hat=None, female=None, line=True):
    """x, base = bottom centre of the visible torso; h = head-to-waist height."""
    u = h / 3.0
    coat = rng.choice(COATS); hair = rng.choice(HAIRS); skin = rng.choice(SKINS)
    female = rng.random() < 0.5 if female is None else female
    hat = hat if hat is not None else rng.choice(['none', 'none', 'none', 'party', 'cap', 'beanie', 'party'])
    raise_arm = raise_arm if raise_arm is not None else rng.choice([None, None, 'glass', 'grapes', 'phone', None])
    sw = rng.uniform(0.9, 1.15)   # build
    tilt = rng.uniform(-0.08, 0.08)
    P = lambda a, b: (x + a * u * sw + tilt * b * u, base - b * u)
    # torso / coat
    tor = [P(-1.0, -1.5), P(-1.05, 1.0), P(-0.9, 1.7), P(-0.45, 1.95), P(0.45, 1.95), P(0.9, 1.7), P(1.05, 1.0), P(1.0, -1.5)]
    L.poly(tor, coat, grad=0.3, light=(0.6 * rim, -0.8))
    L.poly([P(-rim * 1.0, 0), P(-rim * 1.05, 1.0), P(-rim * 0.9, 1.7), P(-rim * 0.6, 1.85), P(-rim * 0.5, 1.0), P(-rim * 0.5, 0)], shade(coat, 0.35), alpha=0.55)   # shadow half
    for k in range(3): L.stroke([P(-0.3 + k * 0.3, 1.6), P(-0.35 + k * 0.32, 0.9), P(-0.3 + k * 0.3, 0.1)], shade(coat, 0.3), u * 0.04, u * 0.02, alpha=0.45)   # back folds
    L.stroke([P(0.0, 1.9), P(0.0, 0.0)], shade(coat, 0.4), u * 0.025, alpha=0.4)   # centre-back seam
    L.stroke([P(rim * 0.5, 1.92), P(rim * 0.92, 1.68), P(rim * 1.04, 1.0)], light(key, 0.2), u * 0.07, u * 0.03, alpha=0.75)   # key-light rim on the shoulder
    if rng.random() < 0.4:   # scarf
        sc = rng.choice(['#E8C04A', '#C9302C', '#E8E2D6', '#4A7A9A'])
        L.poly([P(-0.5, 1.9), P(0.5, 1.9), P(0.55, 1.68), P(-0.55, 1.68)], sc, grad=0.3, light=(0.6 * rim, -0.8))
        L.poly([P(0.2 * rim, 1.7), P(0.4 * rim, 1.7), P(0.38 * rim, 1.1), P(0.24 * rim, 1.1)], shade(sc, 0.15)); [L.stroke([P(0.22 * rim + k * 0.04 * rim, 1.1), P(0.22 * rim + k * 0.04 * rim, 1.02)], sc, u * 0.02) for k in range(5)]
    if line: outline(L, tor, u * 0.035, alpha=0.5, closed=False)
    # neck + head from behind
    L.poly([P(-0.22, 1.86), P(0.22, 1.86), P(0.2, 2.25), P(-0.2, 2.25)], shade(skin, 0.4), smooth=False)
    L.stroke([P(-0.42, 1.93), P(0.0, 1.88), P(0.42, 1.93)], shade(coat, 0.15), u * 0.16, u * 0.12)   # collar
    hx, hy = P(0, 2.55); r = u * 0.5
    for d in (-1, 1): L.ellipse(hx + d * r * 0.92, hy + r * 0.05, r * 0.16, r * 0.24, skin if d == rim else shade(skin, 0.3))   # ears
    if female and rng.random() < 0.7:   # long hair over the shoulders
        L.poly([(hx - r * 1.0, hy - r * 0.2), (hx - r * 1.1, hy + r * 1.6), (hx - r * 0.3, hy + r * 2.1), (hx + r * 0.3, hy + r * 2.1), (hx + r * 1.1, hy + r * 1.6), (hx + r * 1.0, hy - r * 0.2)], hair, grad=0.3, light=(0.6 * rim, -0.8))
        for k in range(9): t = -0.9 + k * 0.225; L.stroke([(hx + t * r * 0.6, hy - r * 0.6), (hx + t * r * 1.05, hy + r * 1.0), (hx + t * r * 0.9, hy + r * 1.95)], light(hair, 0.3) if k % 3 == 0 else shade(hair, 0.3), r * 0.05, r * 0.02, alpha=0.6)
    head = ell_pts(hx, hy + r * 0.05, r * 0.92, r * 0.98, 0, 20)
    L.poly(head, hair, grad=0.35, light=(0.6 * rim, -0.8))
    for k in range(10): a = -2.6 + k * 0.25; L.stroke([(hx + np.cos(a) * r * 0.2, hy - r * 0.6), (hx + np.cos(a) * r * 0.85, hy + np.sin(a + 1.6) * r * 0.5)], light(hair, 0.35) if k % 3 == 0 else shade(hair, 0.25), r * 0.05, r * 0.02, alpha=0.55)   # strand flow from the crown
    L.stroke([(hx + rim * r * 0.45, hy - r * 0.85), (hx + rim * r * 0.9, hy - r * 0.2), (hx + rim * r * 0.85, hy + r * 0.4)], light(key, 0.3), r * 0.1, r * 0.03, alpha=0.7)   # hair rim
    if not female: L.poly([(hx - r * 0.42, hy + r * 0.78), (hx + r * 0.42, hy + r * 0.78), (hx + r * 0.36, hy + r * 1.05), (hx - r * 0.36, hy + r * 1.05)], shade(skin, 0.35), alpha=0.8, smooth=False); L.stroke([(hx - r * 0.45, hy + r * 0.78), (hx + r * 0.45, hy + r * 0.78)], shade(hair, 0.2), r * 0.08)   # nape under short hair
    if line: outline(L, head, max(1.0, r * 0.05), alpha=0.5)
    # hats
    if hat == 'party':
        hc = rng.choice(['#E84A6A', '#4AC4E8', '#E8C04A', '#8AE84A'])
        cone = [(hx - r * 0.5, hy - r * 0.7), (hx + r * 0.1 * rim, hy - r * 2.0), (hx + r * 0.55, hy - r * 0.7)]
        L.poly(cone, hc, grad=0.35, light=(0.6 * rim, -0.8), smooth=False)
        for k in range(3): L.stroke([(hx - r * (0.42 - k * 0.12), hy - r * (0.8 + k * 0.35)), (hx + r * (0.45 - k * 0.12), hy - r * (0.8 + k * 0.35))], '#FFFFFF', r * 0.06, alpha=0.7)
        L.ellipse(hx + r * 0.1 * rim, hy - r * 2.02, r * 0.14, r * 0.14, '#FFF2C0')
    elif hat == 'cap':
        hc = rng.choice(['#2E3A5A', '#C9302C', '#3A3A3A']); L.poly([(hx - r * 0.95, hy - r * 0.15), (hx - r * 0.85, hy - r * 0.8), (hx, hy - r * 1.08), (hx + r * 0.85, hy - r * 0.8), (hx + r * 0.95, hy - r * 0.15)], hc, grad=0.3, light=(0.6 * rim, -0.8))
        L.stroke([(hx - r * 0.95, hy - r * 0.15), (hx + r * 0.95, hy - r * 0.15)], shade(hc, 0.4), r * 0.08)
    elif hat == 'beanie':
        hc = rng.choice(['#C9302C', '#E8E2D6', '#4A7A9A', '#E8C04A']); L.poly([(hx - r * 0.98, hy - r * 0.05), (hx - r * 0.9, hy - r * 0.75), (hx, hy - r * 1.1), (hx + r * 0.9, hy - r * 0.75), (hx + r * 0.98, hy - r * 0.05)], hc, grad=0.3, light=(0.6 * rim, -0.8))
        for k in range(8): L.stroke([(hx - r * 0.8 + k * r * 0.23, hy - r * 0.05), (hx - r * 0.8 + k * r * 0.23, hy - r * 0.3)], shade(hc, 0.3), r * 0.05, alpha=0.6)
        L.ellipse(hx, hy - r * 1.15, r * 0.25, r * 0.22, light(hc, 0.3))
    # raised arm with a prop
    if raise_arm:
        side = rng.choice([-1, 1]); sx, sy = P(side * 0.85, 1.6); ex, ey = sx + side * u * 0.35, sy - u * 0.8; wx, wy = ex - side * u * 0.05, ey - u * 0.8
        L.stroke([(sx, sy), (ex, ey)], coat, u * 0.42, u * 0.34); L.stroke([(sx + side * u * 0.12, sy), (ex + side * u * 0.12, ey)], light(key, 0.2), u * 0.06, alpha=0.6)
        L.stroke([(ex, ey), (wx, wy)], coat, u * 0.34, u * 0.28)
        L.ellipse(wx, wy - u * 0.12, u * 0.17, u * 0.2, skin, grad=0.3, light=(0.6 * rim, -0.8))   # fist
        if raise_arm == 'glass':
            L.poly([(wx - u * 0.1, wy - u * 0.3), (wx + u * 0.1, wy - u * 0.3), (wx + u * 0.07, wy - u * 0.85), (wx - u * 0.07, wy - u * 0.85)], '#F2E6B0', alpha=0.75, smooth=False)
            L.stroke([(wx - u * 0.04, wy - u * 0.8), (wx - u * 0.05, wy - u * 0.4)], '#FFFFFF', u * 0.03, alpha=0.8)
            for k in range(4): L.ellipse(wx + rng.uniform(-0.05, 0.05) * u, wy - u * rng.uniform(0.4, 0.8), u * 0.015, u * 0.015, '#FFFFFF', alpha=0.8)   # bubbles
        elif raise_arm == 'grapes':
            for k in range(9): L.ellipse(wx + ((k % 3) - 1) * u * 0.1, wy - u * 0.32 - (k // 3) * u * 0.1 + (k % 2) * u * 0.03, u * 0.07, u * 0.07, '#B8C85A', grad=0.3, light=(0.6 * rim, -0.8))
            L.poly([(wx - u * 0.22, wy - u * 0.2), (wx + u * 0.22, wy - u * 0.2), (wx + u * 0.2, wy - u * 0.62), (wx - u * 0.2, wy - u * 0.62)], '#F2F2F2', alpha=0.3, smooth=False)   # clear bag
        else:
            L.poly([(wx - u * 0.13, wy - u * 0.15), (wx + u * 0.13, wy - u * 0.15), (wx + u * 0.13, wy - u * 0.65), (wx - u * 0.13, wy - u * 0.65)], '#1E1E24', smooth=False)
            L.poly([(wx - u * 0.1, wy - u * 0.19), (wx + u * 0.1, wy - u * 0.19), (wx + u * 0.1, wy - u * 0.6), (wx - u * 0.1, wy - u * 0.6)], '#8AC8F0', smooth=False, grad=0.3)   # phone screen filming the clock
    return dict(head=(hx, hy))

def crowd2(L, rng, x0, x1, y_back, rows, h0, h1, rim=1, key='#FFE2A0', haze='#2A2A4A', hats=None, props=True):
    """Rows of people from behind, back row smallest; each farther row gets a cooler, hazier wash so depth reads."""
    for r in range(rows):
        t = r / max(1, rows - 1); y = y_back + t * (rows - 1) * h0 * 0.45 + t * t * 120; h = h0 + (h1 - h0) * t
        n = int((x1 - x0) / (h * 0.62)); xs = np.linspace(x0, x1, n) + rng.uniform(-h * 0.15, h * 0.15, n)
        for xx in xs: person_back(L, xx, y + rng.uniform(-h * 0.06, h * 0.06), h * rng.uniform(0.9, 1.08), rng, rim=rim, key=key, line=t > 0.4, hat=(rng.choice(hats) or 'none') if hats else (None if props else 'none'), raise_arm=None if props else False)
        if r < rows - 1: L.rect(x0 - 200, y - h * 1.6, x1 + 200, y + 10, haze, alpha=0.18 * (1 - t), rough=0)   # depth haze between rows
