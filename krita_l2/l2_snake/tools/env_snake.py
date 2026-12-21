"""Snake Island (2 Jan) environment library, Level-2. Queimada Grande off São Paulo: blue South Atlantic, a steep
granite island capped with Atlantic forest, the automatic lighthouse, Brazilian Navy patrol boat, forest floor with
bromeliads, the golden lancehead (stylised, calm, never striking), migrating songbirds. Palette: deep Atlantic blue,
granite grey-pink, emerald forest, the snake's straw-gold with cocoa blotches."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
SEA, SEA_D = '#2E7AA8', '#1A4A78'
GRANITE, GRANITE_S = '#A8968E', '#6E5E5A'
FOREST, FOREST_D = '#2E7A3A', '#1A4A2A'
GOLD, GOLD_S, BLOTCH = '#D8B058', '#A8803A', '#7A5530'


def sky(L, W, y1, rng, mode='day'):
    top, bot = {'day': ('#3A88C8', '#D8ECF4'), 'sunset': ('#4A4A8A', '#FFA070'), 'haze': ('#7AA0C0', '#E8EEF0'), 'ice': ('#8AA8C8', '#E8EEF4')}[mode]
    n = max(30, int(y1 / 5))
    for k in range(n): L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 3, mix(top, bot, (k / (n - 1)) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(80, y1 * 0.6), rng.uniform(200, 400)
        for j in range(6): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy - rng.uniform(0, w * 0.14), w * 0.22, w * 0.12, 0, 16, 0.15, rng), '#FFFFFF' if mode != 'sunset' else '#FFC8A0', grad=0.35, light=LT, alpha=0.95)
    if mode == 'sunset': L.poly(ell_pts(W * 0.72, y1 - 30, 70, 70, 0, 24), '#FFE6A0'); L.glow(W * 0.72, y1 - 30, 380, '#FFB060', 0.6); L.tag('setting sun')
    L.tag('South Atlantic sky'); L.tag('cumulus')


def sea(L, W, y0, y1, rng, mode='day', chop=1.0):
    c0, c1 = (SEA_D, SEA) if mode != 'sunset' else ('#2A3A6A', '#C87A6A')
    for k in range(24): L.rect(0, y0 + (y1 - y0) * k / 24, W, y0 + (y1 - y0) * (k + 1) / 24 + 2, mix(c1, c0, k / 24), rough=0, grad=0.0, mottle=0.05)
    for _ in range(int(130 * chop)):
        t = rng.uniform(0, 1) ** 0.7; y = y0 + (y1 - y0) * t; x = rng.uniform(0, W); w_ = 10 + 70 * t
        L.stroke([(x, y), (x + w_ * 0.5, y - 3 - 5 * t), (x + w_, y)], light(c1, 0.35), 1.5 + 2 * t, alpha=0.6)
        if rng.uniform() < 0.15: L.stroke([(x + w_ * 0.3, y - 3), (x + w_ * 0.6, y - 6 * t)], '#F4FAFF', 2 + 2 * t, alpha=0.8)
    if mode == 'sunset': L.poly([(W * 0.72 - 30, y0), (W * 0.72 + 30, y0), (W * 0.72 + 160, y1), (W * 0.72 - 160, y1)], '#FFD090', alpha=0.25); L.tag('sun glitter')
    L.tag('open Atlantic'); L.tag('whitecaps')


def island(L, cx, base, w, h, rng, lighthouse=True, mode='day', birds=True, surf=True):
    """Queimada Grande: steep granite flanks streaked with guano and water stains, grassy shoulders, a dome of
    Atlantic forest on top, surf at the foot, the small white lighthouse on the south ridge."""
    P = lambda a, b: (cx + a * w, base - b * h)
    rock = [P(-0.5, 0), P(-0.44, 0.22), P(-0.36, 0.45), P(-0.22, 0.62), P(-0.05, 0.72), P(0.12, 0.7), P(0.28, 0.58), P(0.4, 0.38), P(0.48, 0.15), P(0.52, 0)]
    g = GRANITE if mode == 'day' else mix(GRANITE, '#C86A5A', 0.25)
    L.poly(rock, g, grad=0.45, light=LT, mottle=0.15)
    rx = [-0.5, -0.44, -0.36, -0.22, -0.05, 0.12, 0.28, 0.4, 0.48, 0.52]; ry = [0, 0.22, 0.45, 0.62, 0.72, 0.7, 0.58, 0.38, 0.15, 0]
    for k in range(34):
        x = rng.uniform(-0.42, 0.46); top = np.interp(x, rx, ry) - 0.04; y0_ = rng.uniform(top * 0.4, top)
        L.stroke([P(x, y0_), P(x + rng.uniform(-0.015, 0.015), y0_ * 0.6), P(x + rng.uniform(-0.02, 0.02), rng.uniform(0.0, 0.08))], rng.choice([GRANITE_S, GRANITE_S, light(g, 0.2), '#E8E4DA']), rng.uniform(5, 13), 2, alpha=rng.uniform(0.18, 0.35))   # streaks and guano
    for k in range(9):   # ledges and cracks
        x = rng.uniform(-0.4, 0.4); y_ = rng.uniform(0.08, np.interp(x, rx, ry) - 0.08); L.stroke([P(x - 0.03, y_), P(x, y_ + 0.008), P(x + 0.035, y_ - 0.005)], shade(g, 0.35), 3, 1.5, alpha=0.35); L.stroke([P(x - 0.03, y_ + 0.012), P(x + 0.03, y_ + 0.008)], light(g, 0.35), 2, 1, alpha=0.4)
    L.poly([P(-0.5, 0), P(-0.44, 0.22), P(-0.36, 0.45), P(-0.3, 0.3), P(-0.25, 0)], shade(g, 0.25), alpha=0.45)   # shadow flank
    L.tag('granite cliffs')
    gr = [P(-0.38, 0.42), P(-0.25, 0.58), P(-0.05, 0.68), P(0.15, 0.66), P(0.3, 0.52), P(0.36, 0.42), P(0.2, 0.48), P(0.0, 0.52), P(-0.2, 0.46)]
    L.poly(gr, '#8AA050' if mode == 'day' else '#7A7A4A', grad=0.35, light=LT, mottle=0.15); L.tag('grassy shoulders')
    fc = FOREST if mode == 'day' else mix(FOREST, '#4A3A4A', 0.35)
    for _ in range(46):
        a, b = rng.uniform(-0.3, 0.26), rng.uniform(0.55, 0.78); r = rng.uniform(0.03, 0.06)
        if b > 0.72 - abs(a) * 0.6: b = 0.72 - abs(a) * 0.6
        L.poly(ell_pts(*P(a, b), r * w, r * w * 0.75, 0, 12, 0.2, rng), rng.choice([fc, shade(fc, 0.15), light(fc, 0.1)]), grad=0.4, light=LT)
    L.tag('Atlantic forest canopy')
    if surf: L.stroke([P(x, 0.004 + 0.004 * np.sin(x * 40)) for x in np.linspace(-0.52, 0.54, 30)], '#E8F4FA', max(3, h * 0.02), alpha=0.7)
    for k in range(40 if surf else 0): x = rng.uniform(-0.52, 0.54); L.poly(ell_pts(*P(x, rng.uniform(-0.01, 0.03)), rng.uniform(4, 24), rng.uniform(2, 7), rng.uniform(-0.2, 0.2), 10, 0.3, rng), '#F4FAFF', alpha=rng.uniform(0.6, 0.95))
    if surf: L.tag('surf on the rocks')
    if lighthouse:
        lx, ly = P(0.33, 0.5); s_ = h * 0.16
        L.rect(lx - s_ * 0.12, ly - s_, lx + s_ * 0.12, ly, '#F4F2EC', grad=0.35, light=LT, rough=0); L.rect(lx - s_ * 0.16, ly - s_ * 1.12, lx + s_ * 0.16, ly - s_, '#C9302C', rough=0)
        L.ellipse(lx, ly - s_ * 1.06, s_ * 0.08, s_ * 0.05, '#FFE6A0'); L.glow(lx, ly - s_ * 1.06, s_ * 0.6, '#FFE6A0', 0.35 if mode == 'day' else 0.7); L.tag('automatic lighthouse')
    if birds:
        for _ in range(8): bx, by = P(rng.uniform(-0.6, 0.6), rng.uniform(0.8, 1.2)); L.stroke([(bx - 8, by), (bx, by - 4), (bx + 8, by)], '#2A2A30', 2)
        L.tag('frigatebirds over the island')
    L.tag('Queimada Grande')


def mainland(L, W, y, rng):
    for k, (h, c) in enumerate(((120, '#8AA0B8'), (80, '#7A98A0'))):
        pts = [(x, y - h * (0.4 + 0.6 * np.sin(x / (220 + k * 80) + k) ** 2)) for x in np.linspace(-20, W + 20, 30)]
        L.poly(pts + [(W + 20, y), (-20, y)], c, grad=0.3, light=LT, alpha=0.9)
    L.tag('Serra do Mar on the mainland')


def beach(L, W, y0, y1, rng):
    L.rect(0, y0, W, y1, '#E8D8B0', grad=0.3, light=LT, rough=0, mottle=0.12)
    L.stroke([(x, y0 + 5 * np.sin(x / 50)) for x in np.linspace(-20, W + 20, 40)], '#FFFFFF', 5, alpha=0.8)
    for _ in range(30): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y0, y1), rng.uniform(3, 7), rng.uniform(2, 4), 0, 8), rng.choice(['#F4E8D8', '#D8C8B0']), alpha=0.85)
    L.tag('Itanhaém beach'); L.tag('shells')


def patrol_boat(L, x, base, s, rng, facing=1, wake=True):
    """Brazilian Navy patrol boat: grey hull with pennant number blocks, white bridge, mast with radar and the green-
    and-gold flag, a bow gun shrouded under canvas."""
    f = facing; k = s / 100; X = lambda a: x + a * k * f
    L.poly([(X(-200), base - 40 * k), (X(160), base - 44 * k), (X(220), base - 70 * k), (X(190), base - 2 * k), (X(-190), base)], '#8A9098', grad=0.4, light=LT, smooth=False)
    L.stroke([(X(-195), base - 8 * k), (X(195), base - 8 * k)], '#2A2A30', 4 * k)
    for j in range(3): L.rect(min(X(110 + j * 18), X(124 + j * 18)), base - 34 * k, max(X(110 + j * 18), X(124 + j * 18)), base - 16 * k, '#F4F2EC', rough=0)
    L.rect(min(X(-80), X(40)), base - 90 * k, max(X(-80), X(40)), base - 44 * k, '#E8E8E4', grad=0.35, light=LT, rough=0)
    for j in range(5): L.rect(min(X(-70 + j * 22), X(-56 + j * 22)), base - 82 * k, max(X(-70 + j * 22), X(-56 + j * 22)), base - 70 * k, '#2A3A4A', rough=0)
    L.stroke([(X(-20), base - 90 * k), (X(-20), base - 160 * k)], '#5A5E64', 3 * k); L.stroke([(X(-40), base - 140 * k), (X(0), base - 140 * k)], '#5A5E64', 2 * k); L.tag('radar mast')
    fx, fy = X(-20), base - 160 * k
    L.rect(min(fx, fx - 40 * k * f), fy, max(fx, fx - 40 * k * f), fy + 26 * k, '#2E9A4A', rough=0); L.poly([(fx - 20 * k * f, fy + 3 * k), (fx - 36 * k * f, fy + 13 * k), (fx - 20 * k * f, fy + 23 * k), (fx - 4 * k * f, fy + 13 * k)], '#F2D040'); L.ellipse(fx - 20 * k * f, fy + 13 * k, 5 * k, 5 * k, '#2A4A9A'); L.tag('Brazilian flag')
    L.poly(ell_pts(X(120), base - 52 * k, 16 * k, 10 * k, 0, 10), '#6A7068', grad=0.3, light=LT); L.tag('bow gun under canvas')
    if wake: [L.stroke([(X(-200 - j * 40), base + j * 4), (X(-260 - j * 60), base + 8 + j * 6)], '#F4FAFF', 6 - j, alpha=0.8) for j in range(5)]; L.tag('wake')
    L.tag('Brazilian Navy patrol boat')


def buoy(L, x, base, s):
    L.poly([(x - s * 0.3, base), (x + s * 0.3, base), (x + s * 0.18, base - s * 0.5), (x - s * 0.18, base - s * 0.5)], '#E8C040', grad=0.35, light=LT, smooth=False)
    L.stroke([(x - s * 0.24, base - s * 0.25), (x + s * 0.24, base - s * 0.25)], '#1A1A1A', s * 0.08); L.stroke([(x, base - s * 0.5), (x, base - s * 0.9)], '#3A3A40', s * 0.04)
    L.poly([(x - s * 0.15, base - s * 0.9), (x + s * 0.15, base - s * 0.9), (x, base - s * 1.1)], '#1A1A1A'); L.tag('yellow warning buoy')


def forest_floor(L, W, y0, y1, rng):
    L.rect(0, y0, W, y1, '#5A4A34', grad=0.3, light=LT, rough=0, mottle=0.2)
    L.rect(0, y0, W, y0 + 60, '#3A3A2A', rough=0, alpha=0.5)
    for x in np.linspace(-40, W + 40, int(W / 90)): big_leaves(L, x + rng.uniform(-30, 30), y0 + rng.uniform(10, 40), rng.uniform(80, 140), rng, 5, '#3A6A34')
    L.tag('understory fringe')
    for _ in range(300):
        x, y = rng.uniform(0, W), rng.uniform(y0, y1); a = rng.uniform(0, 3.14); s = rng.uniform(8, 20) * (0.5 + (y - y0) / (y1 - y0))
        L.poly(ell_pts(x, y, s, s * 0.4, a, 8), rng.choice(['#8A6A3A', '#A8804A', '#6A5030', '#C8A060', '#7A5A2A']), alpha=0.85)
    L.tag('leaf litter')
    for _ in range(10): x, y = rng.uniform(0, W), rng.uniform(y0, y1); boulder(L, x, y, rng.uniform(40, 90), rng)
    L.tag('granite boulders')


def boulder(L, x, y, r, rng):
    L.poly(ell_pts(x + r * 0.1, y + r * 0.32, r * 1.05, r * 0.25, 0, 14), '#1E1612', alpha=0.35)
    body = ell_pts(x, y, r, r * 0.55, rng.uniform(-0.15, 0.15), 14, 0.22, rng)
    L.poly(body, GRANITE, grad=0.6, light=LT, mottle=0.25); outline(L, body, 2, alpha=0.35)
    L.poly(ell_pts(x - r * 0.25, y - r * 0.22, r * 0.45, r * 0.16, -0.2, 10), light(GRANITE, 0.3), alpha=0.6)
    L.stroke([(x - r * 0.2, y - r * 0.3), (x - r * 0.05, y), (x + r * 0.15, y + r * 0.15)], GRANITE_S, 2.5, 1, alpha=0.7)
    for _ in range(5): L.ellipse(x + rng.uniform(-r * 0.6, r * 0.6), y + rng.uniform(-r * 0.3, r * 0.2), r * 0.08, r * 0.05, rng.choice(['#B8C890', '#D8D8B0', '#8AAA6A']), alpha=0.8)   # lichen
    L.poly(ell_pts(x + r * 0.2, y - r * 0.4, r * 0.3, r * 0.1, 0, 10), '#6A9A4A', alpha=0.7)   # moss cap


def bromeliad(L, x, base, s, rng, col='#4A8A3A', flower='#E83A5A'):
    for k in range(11):
        a = -np.pi / 2 + (k - 5) * 0.26; ln = s * (0.6 + 0.4 * (1 - abs(k - 5) / 5))
        tip = (x + np.cos(a) * ln, base + np.sin(a) * ln * 0.8 + s * 0.15 * abs(np.cos(a)))
        L.stroke([(x, base), ((x + tip[0]) / 2, (base + tip[1]) / 2 - s * 0.05), tip], col if k % 2 else shade(col, 0.15), s * 0.12, s * 0.02)
        L.stroke([(x, base), tip], light(col, 0.3), 1.5, alpha=0.5)
    L.poly([(x - s * 0.05, base - s * 0.2), (x, base - s * 0.55), (x + s * 0.05, base - s * 0.2)], flower, grad=0.4, light=LT)
    for j in range(5): L.poly(ell_pts(x + (j - 2) * s * 0.03, base - s * (0.3 + j * 0.05), s * 0.03, s * 0.015, 0.5, 6), '#F2D060')
    L.tag('bromeliads')


def ferns(L, x, base, s, rng):
    for k in range(7):
        a = -np.pi / 2 + (k - 3) * 0.35; tip = (x + np.cos(a) * s, base + np.sin(a) * s * 0.9)
        L.stroke([(x, base), tip], '#3A6A2A', s * 0.02)
        for j in range(12):
            t = (j + 1) / 13; px, py = x + (tip[0] - x) * t, base + (tip[1] - base) * t; ln = s * 0.14 * (1 - t * 0.7)
            for d in (-1, 1): L.stroke([(px, py), (px + np.cos(a + d * 1.2) * ln, py + np.sin(a + d * 1.2) * ln)], '#4A8A3A' if j % 2 else '#5A9A3A', s * 0.025, s * 0.005)
    L.tag('ferns')


def tree_trunk(L, x, base, h, w, rng, lianas=True):
    L.poly([(x - w, base), (x - w * 0.7, base - h), (x + w * 0.7, base - h), (x + w, base)], '#6A5A48', grad=0.4, light=LT, mottle=0.18)
    for k in range(7): L.stroke([(x - w * 0.6 + k * w * 0.2, base), (x - w * 0.45 + k * w * 0.15, base - h)], '#4A3E30', 2, alpha=0.5)
    for k in range(5): L.poly([(x - w * (1.0 + k * 0.1), base), (x - w * 0.6, base - w * (0.4 + k * 0.2)), (x - w * 0.5, base)], '#5A4A38', alpha=0.9) if k < 2 else None
    for _ in range(12): L.poly(ell_pts(x + rng.uniform(-w * 0.6, w * 0.6), base - rng.uniform(0, h), w * 0.15, w * 0.08, 0, 8), '#8AAA6A', alpha=0.6)
    L.tag('mossy trunk')
    if lianas: [L.stroke([(x + rng.uniform(-w, w), base - h), (x + rng.uniform(-w * 2, w * 2), base - h * 0.5), (x + rng.uniform(-w, w), base)], '#5A6A3A', 4, alpha=0.8) for _ in range(3)]; L.tag('lianas')


def branch(L, x0, y0, x1, y1, w, rng):
    mid = ((x0 + x1) / 2, (y0 + y1) / 2 - abs(x1 - x0) * 0.08)
    L.stroke([(x0, y0), mid, (x1, y1)], '#6A5A48', w, w * 0.5)
    L.stroke([(x0, y0 - w * 0.3), mid, (x1, y1 - w * 0.2)], '#8A7A60', w * 0.2, alpha=0.6)
    for _ in range(int(abs(x1 - x0) / 60)):
        t = rng.uniform(0.2, 0.9); px = x0 + (x1 - x0) * t; py = y0 + (y1 - y0) * t
        for j in range(3): a = rng.uniform(-2.6, -0.5); L.poly(ell_pts(px + np.cos(a) * w * 1.5, py + np.sin(a) * w * 1.5, w * 1.2, w * 0.5, a, 10), rng.choice(['#3A7A3A', '#4A8A3A', '#2E6A2E']), grad=0.35, light=LT)
    L.tag('branch with leaves')


def lancehead(L, path, w, rng, tongue=0.0, look=1, blink=False):
    """Golden lancehead (Bothrops insularis), stylised and calm: straw-gold body thickest mid-length, tapering to a
    fine tail and a slim neck; dark-edged cocoa saddle triangles dropping from the spine with pale rims; shaded belly
    side and a lit dorsal ridge; rows of keeled scales; an arrow-shaped head with a cream lip line, postocular stripe,
    heat pit, big gold eye with a vertical pupil, and (optionally) a flicking forked tongue. Never shown striking."""
    pts = [np.array(p, float) for p in path]; n = len(pts)
    seg = [pts[0]]
    for i in range(n - 1):
        for t in np.linspace(0, 1, 10, endpoint=False)[1:]:
            p0, p1 = pts[max(0, i - 1)], pts[min(n - 1, i + 2)]   # Catmull-Rom for a smooth sinuous body
            a_, b_, c_, d_ = p0, pts[i], pts[i + 1], p1
            seg.append(0.5 * (2 * b_ + (-a_ + c_) * t + (2 * a_ - 5 * b_ + 4 * c_ - d_) * t * t + (-a_ + 3 * b_ - 3 * c_ + d_) * t ** 3))
        seg.append(pts[i + 1])
    m = len(seg)
    def prof(i):
        t = i / (m - 1)
        tail = min(1, t / 0.4) ** 0.8; neck = 1 - 0.38 * max(0, (t - 0.88) / 0.12) ** 1.2
        return w * (0.06 + 0.94 * tail) * neck
    wd = [prof(i) for i in range(m)]
    N = []
    for i in range(m):
        d = seg[min(m - 1, i + 1)] - seg[max(0, i - 1)]; nr = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        N.append(nr if nr[1] < 0 or (abs(nr[1]) < 0.2 and i > 0 and np.dot(nr, N[-1]) > 0) else -nr)
    up = lambda i, k: tuple(seg[i] + N[i] * wd[i] * k)
    for i in range(m - 1): L.stroke([tuple(seg[i] + np.array([5, 8])), tuple(seg[i + 1] + np.array([5, 8]))], '#1E1612', wd[i] * 1.1, wd[i + 1] * 1.1, alpha=0.3)   # contact shadow
    for i in range(m - 1): L.stroke([tuple(seg[i]), tuple(seg[i + 1])], shade(GOLD, 0.45), wd[i] + max(2, w * 0.08), wd[i + 1] + max(2, w * 0.08))   # dark rim
    for i in range(m - 1): L.stroke([tuple(seg[i]), tuple(seg[i + 1])], GOLD, wd[i], wd[i + 1])
    for i in range(m - 1): L.stroke([up(i, -0.32), up(i + 1, -0.32)], GOLD_S, wd[i] * 0.34, alpha=0.6)   # shaded flank
    for i in range(m - 1): L.stroke([up(i, -0.42), up(i + 1, -0.42)], '#F2E2B0', wd[i] * 0.12, alpha=0.75)   # cream belly scutes edge
    for i in range(m - 1): L.stroke([up(i, 0.28), up(i + 1, 0.28)], '#F4DC90', wd[i] * 0.16, alpha=0.6)   # lit dorsal ridge
    for i in range(3, m - 8, 5):   # saddle blotches: dark triangles from the spine, pale-rimmed
        d = seg[i + 1] - seg[i]; tg = d / (np.linalg.norm(d) + 1e-6); c = seg[i]; ww = wd[i]
        tri = [tuple(c + N[i] * ww * 0.48 - tg * ww * 0.34), tuple(c + N[i] * ww * 0.48 + tg * ww * 0.34), tuple(c - N[i] * ww * 0.2 + tg * ww * 0.08), tuple(c - N[i] * ww * 0.2 - tg * ww * 0.08)]
        L.poly(tri, BLOTCH, alpha=0.9, smooth=False); L.stroke(tri + [tri[0]], '#F0D890', ww * 0.05, alpha=0.7)
        L.stroke([tri[0], tri[1]], shade(BLOTCH, 0.35), ww * 0.07, alpha=0.8)
        if i + 2 < m - 8: q = seg[i + 2] - N[i + 2] * wd[i + 2] * 0.3; L.ellipse(q[0], q[1], wd[i + 2] * 0.08, wd[i + 2] * 0.06, BLOTCH, alpha=0.7)   # small lateral spot
    for i in range(1, m - 4):   # keeled scale rows
        if i % 2: continue
        d = seg[i + 1] - seg[i]
        for o in (-0.2, 0.0, 0.2, 0.36):
            q = seg[i] + N[i] * wd[i] * o + rng.uniform(-0.5, 0.5, 2); L.stroke([tuple(q), tuple(q + d * 0.45)], shade(GOLD, 0.25) if o < 0.3 else light(GOLD, 0.3), max(1, wd[i] * 0.04), alpha=0.45)
    h0 = seg[-4]; h1 = seg[-1]; d = h1 - h0; ang = np.arctan2(d[1], d[0]); hl = w * 1.9; hw = w * 0.82
    c, s = np.cos(ang), np.sin(ang); fl = 1 if np.cos(ang) >= 0 else -1
    R = lambda a, b: (h1[0] + a * c - b * fl * s, h1[1] + a * s + b * fl * c)
    head = [R(-hl * 0.12, -hw * 0.55), R(hl * 0.25, -hw * 0.95), R(hl * 0.62, -hw * 0.72), R(hl * 0.92, -hw * 0.32), R(hl, -hw * 0.05), R(hl * 0.95, hw * 0.25), R(hl * 0.6, hw * 0.62), R(hl * 0.2, hw * 0.85), R(-hl * 0.12, hw * 0.5)]
    L.poly([(x + 5, y + 8) for x, y in head], '#1E1612', alpha=0.3)
    L.poly(head, GOLD, grad=0.5, light=LT); outline(L, head, max(1.5, w * 0.06), alpha=0.6)
    L.poly([R(hl * 0.2, hw * 0.35), R(hl * 0.6, hw * 0.3), R(hl * 0.95, hw * 0.18), R(hl * 0.6, hw * 0.6), R(hl * 0.2, hw * 0.8)], '#F2E2B0', alpha=0.85)   # cream lip line
    L.poly([R(hl * 0.62, -hw * 0.08), R(hl * 0.4, hw * 0.06), R(hl * 0.0, hw * 0.3), R(-hl * 0.08, hw * 0.12), R(hl * 0.4, -hw * 0.12)], BLOTCH, alpha=0.75)   # postocular stripe
    for k in range(4): L.stroke([R(hl * (0.25 + k * 0.15), -hw * (0.82 - k * 0.12)), R(hl * (0.32 + k * 0.15), -hw * (0.6 - k * 0.12))], shade(GOLD, 0.3), max(1, w * 0.03), alpha=0.5)   # crown scales
    L.stroke([R(hl * 0.5, -hw * 0.62), R(hl * 0.82, -hw * 0.42)], shade(GOLD, 0.45), w * 0.09)   # brow (supraocular) ridge
    ex, ey = R(hl * 0.64, -hw * 0.22 * look)
    L.ellipse(ex, ey, w * 0.22, w * 0.22, shade(GOLD, 0.35)); L.ellipse(ex, ey, w * 0.2, w * 0.2, '#E8B838')
    L.ellipse(ex - w * 0.03, ey - w * 0.04, w * 0.14, w * 0.12, '#F4DC70', alpha=0.7)
    if blink: L.stroke([(ex - w * 0.22, ey), (ex + w * 0.22, ey)], BLOTCH, w * 0.1)
    else:
        L.poly([(ex, ey - w * 0.18), (ex + w * 0.045, ey), (ex, ey + w * 0.18), (ex - w * 0.045, ey)], '#140E0A')
        L.ellipse(ex - w * 0.07, ey - w * 0.08, w * 0.045, w * 0.045, '#FFFFFF'); L.ellipse(ex + w * 0.06, ey + w * 0.07, w * 0.02, w * 0.02, '#FFFFFF', alpha=0.7)
    L.ellipse(*R(hl * 0.86, hw * 0.02), w * 0.07, w * 0.055, '#2A1A12'); L.ellipse(*R(hl * 0.97, -hw * 0.1), w * 0.04, w * 0.03, '#2A1A12')   # heat pit and nostril
    L.stroke([R(hl * 0.98, hw * 0.12), R(hl * 0.5, hw * 0.45), R(hl * 0.05, hw * 0.5)], shade(GOLD, 0.5), max(1, w * 0.04), alpha=0.6)   # mouth line
    if tongue > 0:
        t0 = R(hl * 0.98, hw * 0.12); t1 = R(hl * (1.0 + 0.55 * tongue), hw * 0.16)
        L.stroke([t0, t1], '#3A1A2A', w * 0.07); L.stroke([t1, R(hl * (1.12 + 0.55 * tongue), hw * 0.02)], '#3A1A2A', w * 0.05, w * 0.02); L.stroke([t1, R(hl * (1.12 + 0.55 * tongue), hw * 0.32)], '#3A1A2A', w * 0.05, w * 0.02)
    L.tag('golden lancehead')


def songbird(L, x, y, s, rng, col='#8A6A4A', breast='#E8C890', pose='perch', facing=1):
    """Small migrant passerine (a thrush-like songbird): round body, short bill, wing bar, eye-ring."""
    f = facing
    if pose == 'fly':
        L.poly([(x, y), (x - s * 0.9 * f, y - s * 0.7), (x - s * 0.4 * f, y - s * 0.1)], shade(col, 0.1), grad=0.3, light=LT); L.poly([(x, y), (x - s * 0.7 * f, y + s * 0.5), (x - s * 0.3 * f, y + s * 0.1)], col, grad=0.3, light=LT)
    body = ell_pts(x, y, s * 0.55, s * 0.38, -0.2 * f, 16); L.poly(body, col, grad=0.45, light=LT); L.poly(ell_pts(x + s * 0.1 * f, y + s * 0.1, s * 0.35, s * 0.22, -0.2 * f, 12), breast, grad=0.3, light=LT)
    for _ in range(6): L.ellipse(x + rng.uniform(0, s * 0.3) * f, y + rng.uniform(0, s * 0.2), s * 0.03, s * 0.03, shade(breast, 0.4))
    L.poly([(x - s * 0.45 * f, y - s * 0.05), (x - s * 0.95 * f, y + s * 0.05), (x - s * 0.9 * f, y + s * 0.18), (x - s * 0.4 * f, y + s * 0.12)], shade(col, 0.2))   # tail
    hx, hy = x + s * 0.45 * f, y - s * 0.28; L.poly(ell_pts(hx, hy, s * 0.24, s * 0.22, 0, 14), col, grad=0.4, light=LT)
    L.poly([(hx + s * 0.2 * f, hy - s * 0.03), (hx + s * 0.42 * f, hy + s * 0.02), (hx + s * 0.2 * f, hy + s * 0.06)], '#3A3A30')
    L.ellipse(hx + s * 0.08 * f, hy - s * 0.04, s * 0.06, s * 0.06, '#F4F0E4'); L.ellipse(hx + s * 0.08 * f, hy - s * 0.04, s * 0.04, s * 0.04, '#1A1A1A')
    if pose == 'perch':
        L.stroke([(x - s * 0.1 * f, y + s * 0.3), (x - s * 0.12 * f, y + s * 0.5)], '#6A5A48', s * 0.04); L.stroke([(x + s * 0.1 * f, y + s * 0.3), (x + s * 0.08 * f, y + s * 0.5)], '#6A5A48', s * 0.04)
    L.stroke([(x - s * 0.3 * f, y - s * 0.12), (x + s * 0.1 * f, y - s * 0.2)], light(col, 0.4), s * 0.05, alpha=0.8)   # wing bar
    L.tag('migrating songbird')


def land_bridge(L, W, y0, H, rng, level=0.0):
    """Ice-age coast: the island as a hill joined to the mainland by low ground; level 0..1 floods it."""
    L.rect(0, y0, W, H, '#7A9A5A', grad=0.3, light=LT, rough=0, mottle=0.12)
    for _ in range(40): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y0, H), rng.uniform(20, 50), rng.uniform(10, 20), 0, 10, 0.3, rng), '#5A7A3A', alpha=0.7)
    L.tag('ice-age lowland')
    wl = H - (H - y0) * (0.15 + 0.75 * level)
    L.rect(0, wl, W, H, SEA, grad=0.3, light=LT, rough=0, alpha=0.95); L.stroke([(x, wl + 4 * np.sin(x / 40)) for x in np.linspace(0, W, 40)], '#F4FAFF', 4)
    L.tag('rising sea')


def crown(L, cx, cy, r, col, rng, n=12, haze=0.0):
    """A tree crown built from clustered leaf masses: dark underside, mid body, sunlit top-left puffs."""
    c = mix(col, '#A8C8A0', haze)
    L.poly(ell_pts(cx + r * 0.05, cy + r * 0.25, r * 1.0, r * 0.5, 0, 16, 0.2, rng), shade(c, 0.35), alpha=0.9)
    for _ in range(n):
        a = rng.uniform(0, 2 * np.pi); d = rng.uniform(0, r * 0.7); rr = r * rng.uniform(0.3, 0.5)
        L.poly(ell_pts(cx + np.cos(a) * d, cy + np.sin(a) * d * 0.6, rr, rr * 0.75, 0, 12, 0.25, rng), rng.choice([c, shade(c, 0.12), light(c, 0.08)]), grad=0.45, light=LT)
    for _ in range(n // 2):
        a = rng.uniform(-2.6, -1.2); d = rng.uniform(r * 0.3, r * 0.75); rr = r * rng.uniform(0.15, 0.28)
        L.poly(ell_pts(cx + np.cos(a) * d, cy + np.sin(a) * d * 0.6, rr, rr * 0.7, 0, 10, 0.25, rng), light(c, 0.3), alpha=0.85)
    for _ in range(n):   # leaf-edge flecks for texture
        a = rng.uniform(0, 2 * np.pi); d = r * rng.uniform(0.6, 1.0); x, y = cx + np.cos(a) * d, cy + np.sin(a) * d * 0.6
        L.poly(ell_pts(x, y, r * 0.06, r * 0.03, a, 6), rng.choice([shade(c, 0.2), light(c, 0.2)]), alpha=0.9)


def fork_trunk(L, x, base, top, w, rng, col='#6A5A48', haze=0.0, moss=True):
    c = mix(col, '#A8B8A0', haze)
    L.poly([(x - w, base), (x - w * 0.6, top + (base - top) * 0.3), (x - w * 0.5, top), (x + w * 0.5, top), (x + w * 0.6, top + (base - top) * 0.3), (x + w, base)], c, grad=0.45, light=LT, mottle=0.15)
    for d in (-1, 1): L.stroke([(x + d * w * 0.3, top + 4), (x + d * w * 3.2, top - (base - top) * 0.12)], c, w * 0.55, w * 0.25)   # fork limbs
    for k in range(5): L.stroke([(x - w * 0.5 + k * w * 0.25, base), (x - w * 0.35 + k * w * 0.18, top)], shade(c, 0.25), max(1.5, w * 0.06), alpha=0.45)   # bark grooves
    L.stroke([(x - w * 0.55, base), (x - w * 0.42, top)], light(c, 0.3), max(2, w * 0.12), alpha=0.5)   # rim light
    if moss:
        for _ in range(int(6 + w / 6)): L.poly(ell_pts(x + rng.uniform(-w * 0.6, w * 0.6), rng.uniform(top, base), w * 0.22, w * 0.1, 0, 8), mix('#7AA05A', '#A8B8A0', haze), alpha=0.65)


def jucara(L, x, base, h, rng, haze=0.0):
    c = mix('#3A6A34', '#A8C8A0', haze); tx = x + h * 0.04
    L.stroke([(x, base), (tx, base - h)], mix('#8A8070', '#A8B8A0', haze), h * 0.022, h * 0.016)
    for k in range(10): L.stroke([(x - h * 0.012, base - h * k * 0.1), (x + h * 0.012, base - h * k * 0.1)], mix('#6A6050', '#A8B8A0', haze), 2, alpha=0.6)
    for j in range(10):
        a = -np.pi / 2 + (j - 4.5) * 0.36; ln = h * 0.22; tip = (tx + np.cos(a) * ln, base - h + np.sin(a) * ln * 0.6 + ln * 0.35 * abs(np.sin(a + np.pi / 2)))
        mid = ((tx + tip[0]) / 2, (base - h + tip[1]) / 2 - ln * 0.12)
        L.stroke([(tx, base - h), mid, tip], c, 4, 1.5)
        for t in np.linspace(0.1, 0.95, 14):
            px = (1 - t) ** 2 * tx + 2 * (1 - t) * t * mid[0] + t * t * tip[0]; py = (1 - t) ** 2 * (base - h) + 2 * (1 - t) * t * mid[1] + t * t * tip[1]
            for d in (-1, 1): L.stroke([(px, py), (px + d * ln * 0.05, py + ln * 0.14 * (1 - t * 0.4))], c if d < 0 else light(c, 0.12), 3, 1, alpha=0.9)
    L.tag('juçara palms')


def tree_fern(L, x, base, h, rng, haze=0.0):
    c = mix('#4A8A3A', '#A8C8A0', haze)
    L.stroke([(x, base), (x + h * 0.03, base - h)], mix('#5A4A38', '#A8B8A0', haze), h * 0.05, h * 0.04)
    for j in range(9):
        a = -np.pi / 2 + (j - 4) * 0.42; ln = h * 0.5; top = (x + h * 0.03, base - h)
        tip = (top[0] + np.cos(a) * ln, top[1] + np.sin(a) * ln * 0.4 + ln * 0.4 * abs(np.cos(a)))
        L.stroke([top, ((top[0] + tip[0]) / 2, (top[1] + tip[1]) / 2 - ln * 0.08), tip], c, ln * 0.05, 1)
        for t in np.linspace(0.15, 0.9, 10):
            px, py = top[0] + (tip[0] - top[0]) * t, top[1] + (tip[1] - top[1]) * t - ln * 0.08 * np.sin(np.pi * t)
            for d in (-1, 1): L.stroke([(px, py), (px + d * ln * 0.07 * (1 - t * 0.6), py + ln * 0.06)], shade(c, 0.1) if d < 0 else light(c, 0.1), 2, 1)
    L.tag('tree ferns')


def big_leaves(L, x, y, s, rng, n=6, col='#3A7A3A'):
    """Understory: heliconia / philodendron leaves with midribs."""
    for _ in range(n):
        a = rng.uniform(-2.6, -0.5); ln = s * rng.uniform(0.6, 1.0); cx, cy = x + np.cos(a) * ln * 0.5, y + np.sin(a) * ln * 0.5
        pts = ell_pts(cx, cy, ln * 0.5, ln * 0.18, a, 14); c = rng.choice([col, shade(col, 0.15), light(col, 0.1)])
        L.poly(pts, c, grad=0.45, light=LT); L.stroke([(x, y), (cx + np.cos(a) * ln * 0.48, cy + np.sin(a) * ln * 0.48)], light(c, 0.35), max(1.5, s * 0.015), alpha=0.8)
        for t in (-0.3, 0.0, 0.3): q = (cx + np.cos(a) * ln * t, cy + np.sin(a) * ln * t); L.stroke([q, (q[0] + np.cos(a - 0.9) * ln * 0.14, q[1] + np.sin(a - 0.9) * ln * 0.14)], shade(c, 0.2), 1.5, alpha=0.6)


def atlantic_forest_bg(L, W, H, rng, ground=0.82):
    """Deep Atlantic-forest backdrop in three depth bands with aerial haze, forked trunks, layered crowns, juçara palms,
    tree ferns, epiphytes, catenary lianas and a lit understory."""
    for k in range(48): t = k / 48; L.rect(0, H * t, W, H * (k + 1) / 48 + 3, mix(mix('#F0F4C0', '#8AB87A', min(1, t * 1.6)), '#2E4A2E', max(0, t - 0.55) * 2), rough=0, grad=0.0, mottle=0.06)
    for _ in range(8): L.glow(rng.uniform(0, W), rng.uniform(100, H * 0.4), rng.uniform(150, 300), '#FFF6C0', 0.35)
    L.tag('sunlit gaps in the canopy')
    gy = H * ground
    for x in np.linspace(-40, W + 40, 9): fork_trunk(L, x + rng.uniform(-50, 50), gy, H * rng.uniform(0.22, 0.32), rng.uniform(10, 18), rng, haze=0.65, moss=False)
    for x in np.linspace(-80, W + 80, 7): crown(L, x + rng.uniform(-60, 60), H * rng.uniform(0.14, 0.24), rng.uniform(140, 210), '#5A8A4A', rng, 12, haze=0.55)
    L.tag('distant trees in green haze')
    for x in (180, 640, 1100): jucara(L, x + rng.uniform(-60, 60), gy, H * rng.uniform(0.4, 0.5), rng, haze=0.35)
    tree_fern(L, 420, gy, H * 0.2, rng, haze=0.25)
    for x in np.linspace(-60, W + 60, 8):
        cx, cy = x + rng.uniform(-50, 50), H * rng.uniform(0.3, 0.42); fork_trunk(L, cx, gy, cy + 20, rng.uniform(9, 14), rng, haze=0.45, moss=False); crown(L, cx, cy, rng.uniform(110, 170), '#4A7A40', rng, 12, haze=0.4)
    for x in np.linspace(0, W, 6):
        cx, cy = x + rng.uniform(-50, 50), H * rng.uniform(0.5, 0.62); fork_trunk(L, cx, gy, cy + 20, rng.uniform(8, 12), rng, haze=0.35, moss=False); crown(L, cx, cy, rng.uniform(90, 140), '#4A7A40', rng, 10, haze=0.35)
    L.tag('sub-canopy trees')
    for x in np.linspace(80, W - 80, 4): fork_trunk(L, x + rng.uniform(-60, 60), gy + 20, H * rng.uniform(0.12, 0.2), rng.uniform(26, 40), rng, haze=0.25)
    for x in np.linspace(-40, W + 40, 6): crown(L, x + rng.uniform(-60, 60), H * rng.uniform(0.04, 0.14), rng.uniform(170, 240), '#3A7A3A', rng, 16, haze=0.15)
    L.tag('forked canopy trees')
    for _ in range(5):   # catenary lianas between trunks
        x0, x1 = rng.uniform(0, W * 0.5), rng.uniform(W * 0.5, W); y0 = rng.uniform(H * 0.15, H * 0.35); sag = rng.uniform(80, 220)
        L.stroke([(x0 + (x1 - x0) * t, y0 + sag * np.sin(np.pi * t)) for t in np.linspace(0, 1, 12)], '#4A5A34', rng.uniform(3, 6), 2, alpha=0.85)
    for _ in range(14): x = rng.uniform(0, W); y = rng.uniform(H * 0.1, H * 0.3); L.stroke([(x, y), (x + rng.uniform(-10, 10), y + rng.uniform(200, 600))], '#4A6A3A', 3, 1, alpha=0.7)
    L.tag('hanging lianas')
    for _ in range(10): bromeliad(L, rng.uniform(0, W), rng.uniform(H * 0.25, H * 0.6), rng.uniform(40, 70), rng, col='#5A8A3A', flower=rng.choice(['#E83A5A', '#F2A030']))
    L.tag('epiphytes on the trunks')
    L.rect(0, gy - 40, W, H, '#2E4A2A', rough=0, grad=0.3, light=LT, mottle=0.15)
    for x in np.linspace(-40, W + 40, 14): big_leaves(L, x + rng.uniform(-40, 40), gy + rng.uniform(-20, 60), rng.uniform(120, 200), rng, 6, '#3A6A34')
    L.tag('understory leaves')
