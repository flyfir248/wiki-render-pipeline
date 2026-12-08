"""Level-2 illustration primitives for the Buffett-method painter (paint.Layer / record.RecLayer).
Every object is built primary -> secondary -> tertiary: silhouette, then structure, then light, texture and line.
One light: sun upper right (LIGHT). Shadow colours are hue-shifted toward violet, lights toward warm."""
import numpy as np
LIGHT = np.array([0.6, -0.8]); INK = '#3A2418'

def mix(a, b, t):
    a = np.array([int(a[i:i + 2], 16) for i in (1, 3, 5)], float); b = np.array([int(b[i:i + 2], 16) for i in (1, 3, 5)], float)
    c = np.clip(a + (b - a) * t, 0, 255).astype(int); return '#%02X%02X%02X' % tuple(c)
def shade(c, t=0.35): return mix(mix(c, '#2A1E3A', t), c, 0.15)     # cool, violet-leaning shadow
def light(c, t=0.35): return mix(c, '#FFF2D0', t)                    # warm light
def ell_pts(cx, cy, rx, ry, rot=0.0, n=18, wob=0.0, rng=None):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); r = 1 + (rng.uniform(-wob, wob, n) if rng is not None and wob else 0)
    x, y = np.cos(a) * rx * r, np.sin(a) * ry * r; c, s = np.cos(rot), np.sin(rot)
    return [(cx + xi * c - yi * s, cy + xi * s + yi * c) for xi, yi in zip(x, y)]
def outline(L, pts, w=2.5, col=INK, alpha=0.75, closed=True): L.stroke(list(pts) + ([pts[0]] if closed else []), col, w, w * 0.6, alpha=alpha)

# ---------------- organic objects ----------------
def grape(L, x, y, r, base, rng, rot=0.0, line=True):
    """One berry: body, core shadow crescent, reflected light, bloom, specular. Slightly oval and tilted."""
    rx, ry = r * rng.uniform(0.9, 1.0), r * rng.uniform(1.02, 1.15); rot = rot + rng.uniform(-0.4, 0.4)
    col = mix(base, rng.choice(['#D8E07A', '#9AB04A', '#C8C060']), rng.uniform(0, 0.35))
    body = ell_pts(x, y, rx, ry, rot, 16); L.poly(body, col, grad=0.25, light=(0.6, -0.8))
    L.poly(ell_pts(x - rx * 0.18, y + ry * 0.2, rx * 0.8, ry * 0.75, rot, 14), shade(col, 0.3), alpha=0.55)
    L.ellipse(x + rx * 0.35, y - ry * 0.38, rx * 0.22, ry * 0.16, light(col, 0.8), alpha=0.85)
    L.stroke([(x - rx * 0.7, y + ry * 0.4), (x - rx * 0.2, y + ry * 0.8)], light(col, 0.3), r * 0.12, alpha=0.5)   # reflected light
    if line: outline(L, body, max(1.2, r * 0.06), alpha=0.5)

def grape_cluster(L, x, y, s, rng, base='#B8C85A', n=None, line=True):
    """Tapering cone of berries packed with jitter, back-to-front; stem, peduncle and tendril."""
    L.stroke([(x, y - s * 0.62), (x + s * 0.04, y - s * 0.78), (x + s * 0.12, y - s * 0.86)], '#6A5038', s * 0.035, s * 0.025)
    L.stroke([(x + s * 0.1, y - s * 0.84), (x + s * 0.2, y - s * 0.95), (x + s * 0.28, y - s * 0.9), (x + s * 0.26, y - s * 0.84)], '#7A8A3A', s * 0.008, alpha=0.8)  # tendril
    pts = []
    n = n or int(34 + s / 12)
    for i in range(n):
        t = rng.uniform(0, 1) ** 0.8; w = (1 - t) * 0.42 + 0.06
        pts.append((x + rng.uniform(-w, w) * s * 0.85 + np.sin(t * 3) * s * 0.04, y - s * 0.55 + t * s * 1.1, rng.uniform(0.08, 0.11) * s))
    for i in range(int(n * 0.3)): pts.append((x + rng.uniform(-0.3, 0.3) * s, y - s * 0.5 + rng.uniform(0, 0.25) * s, 0.1 * s))   # fuller shoulders
    pts.sort(key=lambda p: (p[1] * 0.3 + (p[0] - x) * -0.2))   # paint back (upper-left) first
    for px, py, r in pts: L.stroke([(px, py - r), (px + r * 0.1, py - r * 1.4)], '#6A6A3A', r * 0.12, alpha=0.6)  # pedicels peeking
    for px, py, r in pts: grape(L, px, py, r, base, rng, line=line)

def vine_leaf(L, x, y, s, rot, rng, col='#5A8A3A', line=True, autumn=0.0):
    """Palmate grape leaf: rounded 5-lobe outline from a radius function, fine serration, open petiole sinus,
    main + secondary veins, two-tone light/shadow halves, optional autumn edge. s = leaf radius, rot radians."""
    c = mix(col, '#C9A03A', autumn); th = np.linspace(-np.pi * 0.92, np.pi * 0.92, 90)
    r = s * (0.78 + 0.22 * np.cos(5 * th * 0.92 / 0.92 * 0.9) ** 2) * (1 - 0.35 * np.exp(-((np.abs(th) - np.pi * 0.92) / 0.25) ** 2))
    r = r * (1 + 0.035 * np.sign(np.sin(th * 38)))   # serration
    px, py = r * np.sin(th), -r * np.cos(th) * 0.95 + s * 0.12
    cr, sr = np.cos(rot), np.sin(rot); P = [(x + a * cr - b * sr, y + a * sr + b * cr) for a, b in zip(px, py)] + [(x, y + s * 0.18 * cr)]
    L.poly(P, c, grad=0.3, light=(0.6, -0.8), smooth=False)
    half = [(x, y)] + P[:45]; L.poly(half, shade(c, 0.22), alpha=0.4, smooth=False)
    if autumn > 0.2: [L.ellipse(x + (P[k][0] - x) * 0.85, y + (P[k][1] - y) * 0.85, s * 0.08, s * 0.06, '#B8862A', alpha=0.45) for k in range(0, 90, 11)]
    for a in (-2.3, -1.2, 0.0, 1.2, 2.3):
        ex, ey = s * 0.82 * np.sin(a * 0.75), -s * 0.82 * np.cos(a * 0.75) * 0.95 + s * 0.12
        L.stroke([(x, y), (x + ex * cr - ey * sr, y + ex * sr + ey * cr)], light(c, 0.3), max(1.4, s * 0.03), max(0.8, s * 0.008), alpha=0.75)
        for t in (0.4, 0.65):
            mx, my = ex * t, ey * t; for_side = 0.35
            L.stroke([(x + mx * cr - my * sr, y + mx * sr + my * cr), (x + (mx + ey * 0.15) * cr - (my - ex * 0.15) * sr, y + (mx + ey * 0.15) * sr + (my - ex * 0.15) * cr)], light(c, 0.2), max(1, s * 0.012), alpha=0.5)
    L.stroke([(x, y + s * 0.15), (x - sr * s * 0.45, y + cr * s * 0.5)], '#8A7A3A', s * 0.045, s * 0.025)   # petiole
    if line: outline(L, P, max(1.2, s * 0.02), col=shade(c, 0.6), alpha=0.55)

def gnarled_trunk(L, x, base, h, rng, col='#6A5038'):
    """Bush-trained (en vaso) vine: twisted trunk splitting into 3-4 arms, bark strips and knots."""
    pts = [(x, base)]; cx = x
    for k in range(1, 6): cx += rng.uniform(-h * 0.06, h * 0.06); pts.append((cx, base - h * 0.55 * k / 5))
    L.stroke(pts, col, h * 0.1, h * 0.07)
    L.stroke([(p[0] + h * 0.025, p[1]) for p in pts], light(col, 0.3), h * 0.025, alpha=0.6)
    L.stroke([(p[0] - h * 0.03, p[1]) for p in pts], shade(col, 0.4), h * 0.03, alpha=0.6)
    top = pts[-1]; arms = []
    for k, a in enumerate(np.linspace(-1.0, 1.0, 4)):
        e = (top[0] + np.sin(a) * h * 0.55, top[1] - np.cos(a) * h * 0.45 - rng.uniform(0, h * 0.1))
        m = ((top[0] + e[0]) / 2 + rng.uniform(-h * 0.05, h * 0.05), (top[1] + e[1]) / 2 - h * 0.05)
        L.stroke([top, m, e], col, h * 0.05, h * 0.025); L.stroke([top, m, e], light(col, 0.3), h * 0.012, alpha=0.5); arms.append(e)
    for k in range(5): yk = base - rng.uniform(0.1, 0.5) * h; L.stroke([(x - h * 0.03, yk), (x + h * 0.02, yk - h * 0.03)], shade(col, 0.5), h * 0.008, alpha=0.7)  # bark fissures
    L.ellipse(x + h * 0.01, base - h * 0.3, h * 0.025, h * 0.018, shade(col, 0.5))   # knot
    return arms

def vine_bush(L, x, base, h, rng, clusters=2, leaves=16, autumn=0.15, line=True, detail=1.0):
    arms = gnarled_trunk(L, x, base, h, rng)
    lv = [(rng.uniform(-0.75, 0.75) * h + x, base - rng.uniform(0.45, 1.1) * h, rng.uniform(0.12, 0.2) * h, rng.uniform(-0.8, 0.8)) for _ in range(int(leaves * detail))]
    lv.sort(key=lambda v: -v[1])
    for i, (lx, ly, ls, lr) in enumerate(lv[::-1]):
        vine_leaf(L, lx, ly, ls, lr, rng, col=['#4E7E34', '#5A8A3A', '#6A9A42', '#46723A'][i % 4], autumn=autumn * rng.uniform(0, 1.5), line=line)
        if i == len(lv) // 2:
            for k in range(clusters): grape_cluster(L, x + (k - (clusters - 1) / 2) * h * 0.4, base - h * 0.32, h * 0.32, rng, line=line, n=int(18 + 14 * detail))

# ---------------- terrain, trees, buildings ----------------
def soil_rows(L, W, horizon, H, vp_x, rows, rng, col='#C9A26A'):
    """Ploughed soil in perspective: wavy furrow ridges (lit crest, violet shadow trough), clods along the crests,
    colour cooling and fading toward the horizon."""
    L.rect(0, horizon, W, H, col, grad=0.3, light=(0, -1))
    L.rect(0, horizon, W, horizon + (H - horizon) * 0.25, mix(col, '#D8C8C0', 0.4), alpha=0.35, rough=0)   # aerial fade
    n = rows * 3
    for k in range(n):
        t = (k + 0.5) / n; xb = -W * 0.8 + t * W * 2.6
        m = 22; ss = np.linspace(0.02, 1, m) ** 1.15
        ph = rng.uniform(0, 6); amp = rng.uniform(3, 7)
        crest = [(vp_x + (xb - vp_x) * s_ + np.sin(s_ * 18 + ph) * amp * s_, horizon + 4 + (H - horizon - 4) * s_) for s_ in ss]
        wmax = 4 + 26 * abs(t - 0.5) + 10
        trough = [(px - wmax * s_ * 0.9 * np.sign(xb - vp_x + 1e-3), py) for (px, py), s_ in zip(crest, ss)]
        L.stroke(trough, shade(col, 0.35), 1.5, wmax * 0.9, alpha=0.45)
        L.stroke(crest, light(col, 0.3), 1, wmax * 0.35, alpha=0.6)
        for j in range(int(10 + 30 * abs(t - 0.5))):
            s_ = rng.uniform(0.05, 1) ** 0.8; i = int(s_ * (m - 1)); px, py = crest[i]; sz = 1 + s_ * 9
            L.ellipse(px + rng.uniform(-1, 1) * sz * 2, py + rng.uniform(-1, 1) * sz, sz, sz * 0.6, rng.choice([shade(col, 0.4), light(col, 0.35), '#8A6A4A']), alpha=0.85)
    for _ in range(int(W * 0.08)):
        yy = horizon + (H - horizon) * rng.uniform(0, 1) ** 1.6; xx = rng.uniform(0, W); sz = 1.5 + (yy - horizon) / (H - horizon) * 9
        L.ellipse(xx, yy, sz, sz * 0.6, rng.choice([shade(col, 0.4), light(col, 0.3), '#8A6A4A']), alpha=0.8)   # loose stones
        L.ellipse(xx - sz * 0.6, yy + sz * 0.5, sz, sz * 0.3, shade(col, 0.5), alpha=0.35)   # their shadows

def olive_tree(L, x, base, h, rng, line=True):
    L.stroke([(x, base), (x - h * 0.05, base - h * 0.3), (x + h * 0.03, base - h * 0.5)], '#6A5A48', h * 0.09, h * 0.05)
    L.stroke([(x - h * 0.02, base - h * 0.35), (x - h * 0.2, base - h * 0.6)], '#6A5A48', h * 0.04, h * 0.02)
    for k in range(9):
        cx, cy = x + rng.uniform(-0.35, 0.35) * h, base - h * rng.uniform(0.55, 0.95); r = h * rng.uniform(0.14, 0.22)
        blob = ell_pts(cx, cy, r, r * 0.7, 0, 14, 0.18, rng)
        L.poly(blob, rng.choice(['#7A8A5A', '#6A7A4E', '#8A9A6A']), grad=0.35, light=(0.6, -0.8))
        L.poly(ell_pts(cx + r * 0.25, cy - r * 0.25, r * 0.5, r * 0.3, 0, 10, 0.2, rng), '#A8B88A', alpha=0.6)
    L.ellipse(x, base, h * 0.4, h * 0.05, '#5A4A3A', alpha=0.35)

def masia(L, x, base, w, h, rng, line=True):
    """Valencian farmhouse: lime-washed walls with patched render, barrel-tile roof, arched door, shutters, chimney, vine pergola."""
    wall = '#EEE4D0'
    L.rect(x, base - h, x + w, base, wall, grad=0.2, light=(0.6, -0.8))
    for _ in range(6): px, py = x + rng.uniform(0.05, 0.85) * w, base - rng.uniform(0.1, 0.85) * h; L.poly(ell_pts(px, py, w * 0.05, h * 0.04, 0, 10, 0.3, rng), '#D8CBB0', alpha=0.6)   # patched render
    L.rect(x + w * 0.62, base - h, x + w, base, shade(wall, 0.25), alpha=0.5)   # side in shade
    roof = [(x - w * 0.06, base - h), (x + w * 0.3, base - h * 1.45), (x + w * 1.06, base - h * 1.45), (x + w * 1.1, base - h)]
    L.poly(roof, '#B8603E', grad=0.3, light=(0.6, -0.8), smooth=False)
    for k in range(int(w / 9)):
        tx = x - w * 0.04 + k * 9; L.stroke([(tx + w * 0.36 * (1 - 0), base - h * 1.43), (tx, base - h)], shade('#B8603E', 0.3) if k % 2 else light('#B8603E', 0.2), 3, alpha=0.6, smooth=False)   # tile channels
    L.stroke([(x - w * 0.06, base - h), (x + w * 1.1, base - h)], shade('#B8603E', 0.5), 4)
    L.poly([(x + w * 0.1, base), (x + w * 0.1, base - h * 0.45), (x + w * 0.2, base - h * 0.58), (x + w * 0.3, base - h * 0.45), (x + w * 0.3, base)], '#5A3A28', smooth=True)
    for wx in (x + w * 0.45, x + w * 0.75):
        L.rect(wx, base - h * 0.7, wx + w * 0.1, base - h * 0.45, '#3A4A5A'); L.rect(wx - w * 0.05, base - h * 0.72, wx, base - h * 0.43, '#4A6A5A'); L.rect(wx + w * 0.1, base - h * 0.72, wx + w * 0.15, base - h * 0.43, '#4A6A5A')
        L.rect(wx - w * 0.06, base - h * 0.43, wx + w * 0.16, base - h * 0.41, '#D8CBB0')
    L.rect(x + w * 0.8, base - h * 1.62, x + w * 0.88, base - h * 1.35, '#E8DCC4'); L.rect(x + w * 0.79, base - h * 1.65, x + w * 0.89, base - h * 1.6, '#B8603E')
    for k in range(6): L.stroke([(x - w * 0.3 + k * w * 0.06, base), (x - w * 0.3 + k * w * 0.06, base - h * 0.55)], '#6A5038', 3, smooth=False)
    L.stroke([(x - w * 0.32, base - h * 0.55), (x, base - h * 0.55)], '#6A5038', 4, smooth=False)
    for k in range(10): L.ellipse(x - w * 0.3 + rng.uniform(0, w * 0.3), base - h * rng.uniform(0.5, 0.62), w * 0.03, w * 0.02, rng.choice(['#5A8A3A', '#6A9A42']))
    if line: outline(L, [(x, base), (x, base - h), (x + w, base - h), (x + w, base)], 2, closed=False, alpha=0.5)

def hill_band(L, W, y, amp, col, rng, n=9, H=None, texture=True):
    xs = np.linspace(-50, W + 50, n); ys = y - amp * (0.5 + 0.5 * np.sin(xs / W * 5 + rng.uniform(0, 6))) - rng.uniform(0, amp * 0.3, n)
    pts = list(zip(xs, ys)) + [(W + 50, H), (-50, H)]; L.poly(pts, col, grad=0.25, light=(0.6, -0.8))
    if texture:
        for _ in range(int(W / 25)):
            px = rng.uniform(0, W); py = np.interp(px, xs, ys) + rng.uniform(10, (H - y) * 0.5)
            L.ellipse(px, py, rng.uniform(4, 10), rng.uniform(2, 5), shade(col, 0.25), alpha=0.6)   # scrub
    return xs, ys

# ---------------- figure ----------------
def grower_figure(L, x, base, h, rng, line=True):
    """Full-body 1909 Alicante grape picker, 3/4 view facing right, basket on hip. h = full height.
    Construction: 7.5 heads tall; ribcage / pelvis masses; arms bent; clothing over forms with fold lines."""
    u = h / 7.5; SK, SKs = '#C98A5E', shade('#C98A5E', 0.3); SH, VE, SA, TR = '#F0E8D8', '#3A3A4A', '#B8302A', '#4A4038'
    hx, hy = x + u * 0.15, base - h + u * 0.5
    # legs (trousers) with knee break and folds
    for side, dx in ((-1, -0.35), (1, 0.3)):
        hip = (x + dx * u, base - u * 3.6); knee = (x + dx * u * 1.2 + u * 0.15 * side, base - u * 1.9); ank = (x + dx * u * 1.1 + u * 0.1, base - u * 0.25)
        L.stroke([hip, knee, ank], TR if side > 0 else shade(TR, 0.2), u * 0.62, u * 0.45)
        L.stroke([(knee[0] - u * 0.2, knee[1] - u * 0.1), (knee[0] + u * 0.15, knee[1] + u * 0.05)], shade(TR, 0.4), u * 0.05, alpha=0.7)
        L.stroke([(ank[0] - u * 0.2, ank[1] - u * 0.3), (ank[0] + u * 0.2, ank[1] - u * 0.2)], shade(TR, 0.4), u * 0.04, alpha=0.6)
        L.poly([(ank[0] - u * 0.25, ank[1]), (ank[0] + u * 0.55, ank[1] + u * 0.05), (ank[0] + u * 0.6, base), (ank[0] - u * 0.3, base)], '#D8C8A0', grad=0.2)   # espadrille
        L.stroke([(ank[0] - u * 0.2, ank[1] + u * 0.05), (ank[0] + u * 0.4, ank[1] + u * 0.12)], '#2A2A3A', u * 0.05)   # laces
    # torso: shirt, waistcoat, sash
    tor = [(x - u * 0.85, base - u * 5.9), (x + u * 0.95, base - u * 5.85), (x + u * 0.8, base - u * 3.6), (x - u * 0.75, base - u * 3.6)]
    L.poly(tor, SH, grad=0.25, light=(0.6, -0.8))
    vest = [(x - u * 0.85, base - u * 5.8), (x - u * 0.1, base - u * 5.5), (x - u * 0.2, base - u * 3.7), (x - u * 0.75, base - u * 3.7)]; L.poly(vest, VE, grad=0.2, light=(0.6, -0.8), smooth=False)
    vest2 = [(x + u * 0.95, base - u * 5.8), (x + u * 0.35, base - u * 5.5), (x + u * 0.3, base - u * 3.7), (x + u * 0.8, base - u * 3.7)]; L.poly(vest2, light(VE, 0.15), grad=0.2, smooth=False)
    for k in range(3): L.ellipse(x - u * 0.15, base - u * (5.2 - k * 0.45), u * 0.06, u * 0.06, '#C9A24A')
    L.poly([(x - u * 0.8, base - u * 3.95), (x + u * 0.85, base - u * 3.95), (x + u * 0.82, base - u * 3.5), (x - u * 0.78, base - u * 3.5)], SA, grad=0.25, light=(0.6, -0.8))
    L.poly([(x - u * 0.8, base - u * 3.7), (x - u * 1.0, base - u * 3.0), (x - u * 0.8, base - u * 2.95), (x - u * 0.62, base - u * 3.6)], shade(SA, 0.2))   # sash tail
    for k in range(4): L.stroke([(x - u * 0.7, base - u * (3.9 - k * 0.1)), (x + u * 0.8, base - u * (3.85 - k * 0.1))], shade(SA, 0.35), u * 0.02, alpha=0.6)
    for k in range(3): L.stroke([(x + u * 0.1 + k * u * 0.1, base - u * 5.4), (x + u * 0.05 + k * u * 0.12, base - u * 4.2)], shade(SH, 0.25), u * 0.03, alpha=0.6)   # shirt folds
    # back arm (in shadow) and front arm holding the basket
    L.stroke([(x - u * 0.7, base - u * 5.6), (x - u * 1.1, base - u * 4.5), (x - u * 0.9, base - u * 3.6)], shade(SH, 0.3), u * 0.45, u * 0.35)
    L.ellipse(x - u * 0.9, base - u * 3.45, u * 0.22, u * 0.25, SKs)
    # basket on the front hip
    bx, by = x + u * 1.3, base - u * 3.4
    L.poly([(bx - u * 1.0, by - u * 0.4), (bx + u * 1.0, by - u * 0.45), (bx + u * 0.8, by + u * 0.8), (bx - u * 0.8, by + u * 0.8)], '#B8945E', grad=0.3, light=(0.6, -0.8))
    for k in range(6): L.stroke([(bx - u * 0.95, by - u * 0.3 + k * u * 0.2), (bx + u * 0.95, by - u * 0.35 + k * u * 0.2)], shade('#B8945E', 0.3) if k % 2 else light('#B8945E', 0.3), u * 0.06, alpha=0.8)
    for k in range(9): L.stroke([(bx - u * 0.9 + k * u * 0.22, by - u * 0.4), (bx - u * 0.75 + k * u * 0.19, by + u * 0.8)], shade('#B8945E', 0.4), u * 0.03, alpha=0.6)
    for k in range(3): grape_cluster(L, bx - u * 0.5 + k * u * 0.5, by - u * 0.35, u * 0.9, rng, n=16, line=line)
    L.stroke([(bx - u * 1.0, by - u * 0.45), (bx - u * 0.2, by - u * 1.2), (bx + u * 1.0, by - u * 0.45)], '#8A6A3A', u * 0.08)   # handle
    L.stroke([(x + u * 0.8, base - u * 5.6), (x + u * 1.15, base - u * 4.6), (bx - u * 0.4, by - u * 0.3)], SH, u * 0.42, u * 0.32)   # front arm, rolled sleeve
    L.stroke([(x + u * 1.1, base - u * 4.7), (bx - u * 0.4, by - u * 0.3)], SK, u * 0.28, u * 0.24)   # forearm
    L.stroke([(x + u * 0.95, base - u * 4.85), (x + u * 1.25, base - u * 4.7)], shade(SH, 0.3), u * 0.08)   # sleeve roll
    # neck, head with jaw, ear, features; hat
    L.poly([(hx - u * 0.18, hy + u * 0.55), (hx + u * 0.22, hy + u * 0.55), (hx + u * 0.25, hy + u * 1.0), (hx - u * 0.25, hy + u * 1.0)], SKs)
    head = [(hx - u * 0.42, hy - u * 0.2), (hx - u * 0.1, hy - u * 0.55), (hx + u * 0.35, hy - u * 0.45), (hx + u * 0.5, hy - u * 0.05), (hx + u * 0.55, hy + u * 0.12), (hx + u * 0.45, hy + u * 0.35), (hx + u * 0.15, hy + u * 0.62), (hx - u * 0.25, hy + u * 0.5), (hx - u * 0.45, hy + u * 0.2)]
    L.poly(head, SK, grad=0.3, light=(0.6, -0.8)); L.poly([(hx - u * 0.45, hy - u * 0.1), (hx - u * 0.05, hy), (hx - u * 0.15, hy + u * 0.55), (hx - u * 0.4, hy + u * 0.35)], SKs, alpha=0.6)
    L.ellipse(hx - u * 0.18, hy + u * 0.05, u * 0.1, u * 0.15, SKs); L.stroke([(hx - u * 0.2, hy - u * 0.02), (hx - u * 0.16, hy + u * 0.1)], shade(SK, 0.5), u * 0.03)   # ear
    L.poly([(hx + u * 0.42, hy - u * 0.02), (hx + u * 0.6, hy + u * 0.15), (hx + u * 0.45, hy + u * 0.2)], light(SK, 0.1), smooth=False)   # nose
    L.ellipse(hx + u * 0.28, hy - u * 0.05, u * 0.05, u * 0.035, '#2A1E16'); L.stroke([(hx + u * 0.18, hy - u * 0.15), (hx + u * 0.38, hy - u * 0.13)], '#2E2018', u * 0.05)
    L.poly([(hx + u * 0.2, hy + u * 0.25), (hx + u * 0.5, hy + u * 0.22), (hx + u * 0.48, hy + u * 0.3), (hx + u * 0.22, hy + u * 0.32)], '#2E2018')   # moustache
    L.stroke([(hx + u * 0.05, hy + u * 0.25), (hx + u * 0.12, hy + u * 0.42)], shade(SK, 0.4), u * 0.025, alpha=0.6)   # nasolabial line
    L.ellipse(hx - u * 0.05, hy + u * 0.4, u * 0.25, u * 0.12, '#3A2A20', alpha=0.25)   # stubble
    L.poly([(hx - u * 1.0, hy - u * 0.3), (hx + u * 1.15, hy - u * 0.38), (hx + u * 0.95, hy - u * 0.2), (hx - u * 0.85, hy - u * 0.12)], '#D8C08A', grad=0.3, light=(0.6, -0.8))   # brim
    L.poly([(hx - u * 0.45, hy - u * 0.32), (hx - u * 0.35, hy - u * 0.85), (hx + u * 0.4, hy - u * 0.9), (hx + u * 0.5, hy - u * 0.35)], '#E2CC94', grad=0.3, light=(0.6, -0.8))
    for k in range(5): L.stroke([(hx - u * 0.4 + k * u * 0.18, hy - u * 0.85), (hx - u * 0.42 + k * u * 0.2, hy - u * 0.35)], shade('#E2CC94', 0.2), u * 0.02, alpha=0.5)   # straw weave
    L.stroke([(hx - u * 0.44, hy - u * 0.45), (hx + u * 0.49, hy - u * 0.47)], '#3A2A20', u * 0.09)
    L.poly([(hx - u * 0.95, hy - u * 0.18), (hx + u * 0.9, hy - u * 0.22), (hx + u * 0.2, hy + u * 0.3), (hx - u * 0.5, hy + u * 0.25)], '#2A1E3A', alpha=0.18)   # hat shadow on face
    if line:
        outline(L, head, u * 0.035); outline(L, tor, u * 0.03, alpha=0.5)
    L.poly(ell_pts(x + u * 0.6, base + u * 0.05, u * 2.2, u * 0.25, 0, 18), '#3A2A3A', alpha=0.3)   # cast shadow

def ox_cart(L, x, base, s, rng, line=True):
    """Two-wheeled Valencian cart (carro) piled with grapes, with an ox in harness."""
    wood, wood2 = '#8A5A34', '#6A4428'
    L.poly([(x - s * 0.55, base - s * 0.45), (x + s * 0.45, base - s * 0.45), (x + s * 0.5, base - s * 0.28), (x - s * 0.6, base - s * 0.28)], wood, grad=0.25, light=(0.6, -0.8), smooth=False)
    for k in range(6): L.stroke([(x - s * 0.55 + k * s * 0.2, base - s * 0.45), (x - s * 0.55 + k * s * 0.2, base - s * 0.28)], wood2, 3, smooth=False)
    for k in range(10): grape_cluster(L, x - s * 0.45 + (k % 5) * s * 0.2, base - s * (0.5 + 0.08 * (k // 5)), s * 0.18, rng, n=12, line=line)
    L.stroke([(x + s * 0.45, base - s * 0.35), (x + s * 1.15, base - s * 0.45)], wood2, s * 0.03)   # shafts
    L.ellipse(x - s * 0.05, base - s * 0.22, s * 0.24, s * 0.24, wood2); L.ellipse(x - s * 0.05, base - s * 0.22, s * 0.2, s * 0.2, '#C9A26A', alpha=0.25)
    for k in range(12): a = k * np.pi / 6; L.stroke([(x - s * 0.05, base - s * 0.22), (x - s * 0.05 + np.cos(a) * s * 0.2, base - s * 0.22 + np.sin(a) * s * 0.2)], wood2, 4, smooth=False)
    L.ellipse(x - s * 0.05, base - s * 0.22, s * 0.04, s * 0.04, '#3A2A1E')
    ox_body(L, x + s * 1.3, base, s * 0.75, rng)
    L.poly(ell_pts(x + s * 0.5, base + s * 0.02, s * 1.2, s * 0.06, 0, 16), '#3A2A3A', alpha=0.3)

def ox_body(L, x, base, s, rng):
    """Draught ox in profile facing right: humped body, dewlap, jointed legs, lyre horns, yoke, switching tail."""
    c = '#B8936A'; cs = shade(c, 0.32); cl = light(c, 0.3)
    for lx, ph in ((-0.42, 0.06), (0.32, -0.04)): L.stroke([(x + s * lx, base - s * 0.55), (x + s * (lx + ph), base - s * 0.28), (x + s * lx, base - s * 0.04)], cs, s * 0.1, s * 0.06)   # far legs
    body = [(x - s * 0.62, base - s * 0.9), (x - s * 0.2, base - s * 1.0), (x + s * 0.35, base - s * 1.08), (x + s * 0.55, base - s * 0.95), (x + s * 0.55, base - s * 0.6), (x + s * 0.3, base - s * 0.5), (x - s * 0.3, base - s * 0.52), (x - s * 0.62, base - s * 0.6)]
    L.poly(body, c, grad=0.35, light=(0.6, -0.8))
    L.poly([(x - s * 0.6, base - s * 0.68), (x + s * 0.5, base - s * 0.66), (x + s * 0.3, base - s * 0.5), (x - s * 0.3, base - s * 0.52)], cs, alpha=0.5)   # belly shadow
    L.stroke([(x - s * 0.55, base - s * 0.95), (x + s * 0.3, base - s * 1.06)], cl, s * 0.03, alpha=0.6)   # back rim light
    L.ellipse(x - s * 0.45, base - s * 0.8, s * 0.12, s * 0.14, cs, alpha=0.35); L.stroke([(x + s * 0.1, base - s * 0.62), (x + s * 0.2, base - s * 0.85)], cs, s * 0.015, alpha=0.5)   # hip bone, rib hint
    for lx, ph in ((-0.5, 0.05), (0.42, -0.05)):
        L.stroke([(x + s * lx, base - s * 0.6), (x + s * (lx + ph), base - s * 0.3), (x + s * lx, base - s * 0.05)], c, s * 0.12, s * 0.07)
        L.ellipse(x + s * (lx + ph * 0.6), base - s * 0.32, s * 0.05, s * 0.04, cs, alpha=0.6); L.poly([(x + s * (lx - 0.05), base - s * 0.06), (x + s * (lx + 0.06), base - s * 0.06), (x + s * (lx + 0.07), base), (x + s * (lx - 0.06), base)], '#3A2A22')   # hock, hoof
    L.stroke([(x - s * 0.62, base - s * 0.88), (x - s * 0.72, base - s * 0.6), (x - s * 0.68, base - s * 0.35)], c, s * 0.03); L.ellipse(x - s * 0.68, base - s * 0.33, s * 0.03, s * 0.06, '#3A2A22')   # tail
    L.poly([(x + s * 0.45, base - s * 0.62), (x + s * 0.62, base - s * 0.75), (x + s * 0.62, base - s * 0.45), (x + s * 0.48, base - s * 0.42)], cs, alpha=0.8)   # dewlap
    head = [(x + s * 0.5, base - s * 1.0), (x + s * 0.72, base - s * 0.98), (x + s * 0.88, base - s * 0.8), (x + s * 0.9, base - s * 0.66), (x + s * 0.78, base - s * 0.62), (x + s * 0.6, base - s * 0.75)]
    L.poly(head, c, grad=0.3, light=(0.6, -0.8)); L.poly([(x + s * 0.8, base - s * 0.75), (x + s * 0.92, base - s * 0.7), (x + s * 0.9, base - s * 0.62), (x + s * 0.78, base - s * 0.62)], '#5A4A44')   # muzzle
    L.ellipse(x + s * 0.72, base - s * 0.86, s * 0.025, s * 0.02, '#1A1210'); L.ellipse(x + s * 0.725, base - s * 0.865, s * 0.008, s * 0.008, '#FFFFFF')
    for d in (-1, 1): L.stroke([(x + s * 0.62, base - s * 0.98), (x + s * (0.58 + 0.08 * d), base - s * 1.12), (x + s * (0.66 + 0.1 * d), base - s * 1.2)], '#E8DCC4', s * 0.035, s * 0.012)   # lyre horns
    L.poly([(x + s * 0.55, base - s * 1.02), (x + s * 0.62, base - s * 1.06), (x + s * 0.6, base - s * 0.92)], cs)   # ear
    L.rect(x + s * 0.4, base - s * 1.08, x + s * 0.52, base - s * 0.9, '#5A3A28', grad=0.2); L.stroke([(x + s * 0.3, base - s * 1.06), (x + s * 0.62, base - s * 1.1)], '#6A4428', s * 0.04)   # yoke
    for k in range(60): px = x + rng.uniform(-0.55, 0.5) * s; py = base - rng.uniform(0.58, 1.0) * s; L.stroke([(px, py), (px - s * 0.02, py + s * 0.03)], cs if k % 3 else cl, s * 0.006, alpha=0.45)   # hair texture
    L.stroke([(x + s * 0.3, base - s * 1.02), (x + s * 0.4, base - s * 0.8), (x + s * 0.45, base - s * 0.6)], cs, s * 0.02, alpha=0.5)   # shoulder mass
    L.stroke([(x + s * 0.66, base - s * 0.98), (x + s * 0.8, base - s * 0.8), (x + s * 0.86, base - s * 0.66)], '#6A3A28', s * 0.012); L.stroke([(x + s * 0.62, base - s * 0.8), (x + s * 0.86, base - s * 0.76)], '#6A3A28', s * 0.012)   # halter
    L.ellipse(x + s * 0.87, base - s * 0.67, s * 0.015, s * 0.01, '#1A1210'); L.stroke([(x + s * 0.7, base - s * 0.875), (x + s * 0.745, base - s * 0.88)], cs, s * 0.008)   # nostril, eyelid
    L.stroke([(x - s * 0.72, base - s * 0.32), (x - s * 0.66, base - s * 0.24)], '#4A3A2E', s * 0.035, s * 0.01)   # tail tuft
    outline(L, body, s * 0.012, alpha=0.5); outline(L, head, s * 0.012, alpha=0.5)

def cloud(L, cx, cy, w, rng):
    """Cumulus: lit domed tops, flat shaded base, inner shadow pockets."""
    puffs = [(cx + rng.uniform(-0.45, 0.45) * w, cy - rng.uniform(0, 0.35) * w * 0.4, rng.uniform(0.16, 0.28) * w) for _ in range(9)]
    for px, py, r in sorted(puffs, key=lambda p: p[1]): L.poly(ell_pts(px, py, r, r * 0.8, 0, 16, 0.06, rng), '#FBFBF8', grad=0.35, light=(0.6, -0.8), alpha=0.95)
    L.poly([(cx - w * 0.55, cy + w * 0.06), (cx + w * 0.55, cy + w * 0.05), (cx + w * 0.4, cy + w * 0.13), (cx - w * 0.4, cy + w * 0.14)], '#C8D0E0', alpha=0.9)
    for px, py, r in puffs[:4]: L.poly(ell_pts(px - r * 0.2, py + r * 0.35, r * 0.6, r * 0.25, 0, 12), '#D8DEEA', alpha=0.6)

def stone_wall(L, x0, x1, y, h, rng, col='#C9B48A'):
    """Dry-stone terrace wall (marge): irregular stones with shadow underside."""
    L.rect(x0, y, x1, y + h, shade(col, 0.2))
    x = x0
    while x < x1:
        w = rng.uniform(0.6, 1.4) * h
        for row in (0, 1): L.poly(ell_pts(x + w / 2 + row * w * 0.4, y + h * (0.3 + row * 0.45), w * 0.48, h * 0.26, rng.uniform(-0.1, 0.1), 10, 0.15, rng), mix(col, rng.choice(['#D8C8A0', '#A89A78', '#C0A880']), 0.5), grad=0.3, light=(0.6, -0.8))
        x += w

def almond_tree(L, x, base, h, rng):
    L.stroke([(x, base), (x + h * 0.04, base - h * 0.4)], '#5A4A3A', h * 0.06, h * 0.035)
    for a in (-0.7, -0.2, 0.3, 0.8): L.stroke([(x + h * 0.04, base - h * 0.4), (x + np.sin(a) * h * 0.35, base - h * (0.6 + 0.25 * np.cos(a)))], '#5A4A3A', h * 0.02, h * 0.01)
    for _ in range(14): L.ellipse(x + rng.uniform(-0.4, 0.4) * h, base - h * rng.uniform(0.55, 0.95), h * 0.12, h * 0.08, rng.choice(['#7A9A5A', '#8AAA62', '#6A8A4E']), grad=0.3, light=(0.6, -0.8), alpha=0.9)
