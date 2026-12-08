"""Level-2 Pando (Fishlake, Utah) environments: autumn quaking aspens with chalk-white bark, black branch scars and
golden crowns made of individual leaf clusters; Fishlake plateau, conifer ridges, meadow, leaf litter; mule deer
and elk; wire fence; log-cabin ranger station; aerial view; shared root system; blue whale for scale."""
import numpy as np
from illus import mix, shade, light, ell_pts, outline, INK

GOLD, GOLD2, GOLD3, LEAFG, BARK, CONIFER = '#E8B83A', '#F6D86A', '#D89A2A', '#9AAA4A', '#EEEAE0', '#2E4A3A'
LT = (0.6, -0.8)

def sky_autumn(L, W, y1, rng, sun=(1050, 260)):
    L.rect(0, 0, W, y1 + 4, '#7FB0DC', grad=0.5, light=(0, -1), rough=0)
    for k in range(20): t = k / 19; L.rect(0, y1 * (0.4 + 0.6 * t), W, y1 * (0.4 + 0.6 * t) + y1 * 0.035, '#F2E8D0', alpha=0.04 + 0.05 * t, rough=0)
    if sun: L.glow(sun[0], sun[1], 300, '#FFF2D0', 0.7)
    from illus import cloud
    for cx, cy, w in ((250, y1 * 0.25, 280), (780, y1 * 0.15, 360), (1150, y1 * 0.4, 220)): cloud(L, cx, cy, w, rng)
    L.tag('autumn sky'); L.tag('cumulus clouds'); L.tag('afternoon sun')

def plateau(L, W, y, rng):
    """Fishlake plateau: violet far ridge with snow dusting, nearer forested slopes of dark spruce with golden aspen bands."""
    xs = np.linspace(-40, W + 40, 16); ys = y - 260 + np.sin(xs / 300) * 60 - rng.uniform(0, 50, len(xs))
    L.poly(list(zip(xs, ys)) + [(W + 40, y + 20), (-40, y + 20)], '#8A8AAE', grad=0.3, light=LT)
    for x, yy in zip(xs, ys): L.stroke([(x, yy + 6), (x + 30, yy + 40)], '#F2F2F8', 5, 2, alpha=0.7)
    L.rect(-10, y - 220, W + 10, y + 20, '#C8D0E0', alpha=0.25, rough=0)
    xs2 = np.linspace(-40, W + 40, 12); ys2 = y - 120 + np.sin(xs2 / 180 + 2) * 40
    L.poly(list(zip(xs2, ys2)) + [(W + 40, y + 30), (-40, y + 30)], CONIFER, grad=0.3, light=LT)
    for _ in range(int(W / 6)):   # spruce spires on the ridge
        x = rng.uniform(0, W); yb = np.interp(x, xs2, ys2) + rng.uniform(0, 140); h = rng.uniform(16, 34)
        L.poly([(x - h * 0.25, yb), (x, yb - h), (x + h * 0.25, yb)], rng.choice([CONIFER, '#24402E', '#3A5A44']), smooth=False)
    for _ in range(int(W / 14)):   # golden aspen bands on the slope
        x = rng.uniform(0, W); yb = np.interp(x, xs2, ys2) + rng.uniform(40, 150)
        L.poly(ell_pts(x, yb, rng.uniform(12, 30), rng.uniform(8, 16), 0, 10, 0.2, rng), rng.choice([GOLD, GOLD3, GOLD2]), alpha=0.95)
    L.tag('Fishlake plateau'); L.tag('spruce ridge'); L.tag('distant golden aspens')

def meadow(L, W, y, H, rng, col='#A8A060'):
    L.rect(0, y, W, H, col, grad=0.3, light=(0, -1), rough=0)
    L.rect(0, y, W, y + (H - y) * 0.2, '#D8D8C8', alpha=0.2, rough=0)
    for _ in range(int(W * 0.35)):
        yy = y + (H - y) * rng.uniform(0, 1) ** 1.4; xx = rng.uniform(0, W); sz = 3 + (yy - y) / (H - y) * 30
        c = rng.choice(['#B8A860', '#8A8A4A', '#C8B070', '#9A6A2A', '#D8C080'])
        for j in range(4): a = rng.uniform(-0.7, 0.7); L.stroke([(xx, yy), (xx + np.sin(a) * sz, yy - np.cos(a) * sz)], c, max(1, sz * 0.1), 0.5, alpha=0.9)
    for _ in range(int(W * 0.12)):   # fallen leaves on the ground
        yy = y + (H - y) * rng.uniform(0, 1) ** 1.2; xx = rng.uniform(0, W); sz = 2 + (yy - y) / (H - y) * 14
        L.poly(ell_pts(xx, yy, sz, sz * 0.6, rng.uniform(0, 3), 8), rng.choice([GOLD, GOLD3, GOLD2, '#C87A2A']), alpha=0.9)
    L.tag('autumn meadow'); L.tag('fallen leaves'); L.tag('grass tufts')

def leaf_cluster(L, x, y, r, rng, cols=(GOLD, GOLD2, GOLD3), n=None, lit=True):
    """A clump of round aspen leaves: dark interior, mid leaves, sun-lit leaves on the upper right, a few green holdouts."""
    L.poly(ell_pts(x, y, r, r * 0.85, 0, 16, 0.15, rng), shade(cols[2], 0.35), alpha=0.95)
    n = n or int(8 + r / 4)
    for _ in range(n):
        a = rng.uniform(0, 6.28); d = rng.uniform(0, 1) ** 0.7 * r * 0.85; lx, ly = x + np.cos(a) * d, y + np.sin(a) * d * 0.85
        up = (np.cos(a) * 0.6 - np.sin(a) * 0.8) > 0.2
        c = light(rng.choice(cols), 0.35) if (up and lit) else rng.choice(cols)
        if rng.random() < 0.06: c = LEAFG
        lr = rng.uniform(0.12, 0.2) * r
        L.poly(ell_pts(lx, ly, lr, lr * 0.85, rng.uniform(0, 3), 8), c, alpha=0.95)

def aspen(L, x, base, h, w, rng, crown=True, scars=True, lean=0.0):
    """Quaking aspen: tapering chalk-white trunk with a cool shadow side, black diamond branch scars ('eyes'),
    horizontal lenticels, darker furrowed base; side branches into a narrow golden crown of leaf clusters."""
    top = (x + lean * h, base - h)
    L.poly([(x - w / 2, base), (x - w * 0.18 + lean * h, base - h), (x + w * 0.18 + lean * h, base - h), (x + w / 2, base)], BARK, grad=0.35, light=LT, smooth=False)
    L.poly([(x - w / 2, base), (x - w * 0.18 + lean * h, base - h), (x - w * 0.05 + lean * h, base - h), (x - w * 0.12, base)], shade(BARK, 0.3), alpha=0.6, smooth=False)   # shadow side
    L.stroke([(x + w * 0.38, base), (x + w * 0.14 + lean * h, base - h)], light(BARK, 0.5), max(1, w * 0.06), alpha=0.6)   # sun edge
    for _ in range(int(h / 18)):
        t = rng.uniform(0.05, 0.95); px = x + lean * h * t; ww = w * (1 - t * 0.64) * 0.5
        L.stroke([(px - ww * rng.uniform(0.2, 0.9), base - h * t), (px + ww * rng.uniform(0.1, 0.8), base - h * t)], '#4A4A48', max(1, w * 0.03), alpha=0.55)   # lenticels
    if scars:
        for _ in range(int(h / 170) + 1):
            t = rng.uniform(0.2, 0.85); px = x + lean * h * t + rng.uniform(-0.2, 0.2) * w; py = base - h * t; s = min(w * rng.uniform(0.1, 0.2), 30)
            L.poly([(px - s, py), (px, py - s * 0.45), (px + s, py), (px, py + s * 0.45)], '#2A2826', smooth=True, alpha=0.88)   # the dark 'eye'
            L.stroke([(px - s * 0.8, py - s * 0.3), (px + s * 0.8, py - s * 0.3)], light(BARK, 0.3), max(1, s * 0.12), alpha=0.5)   # lit upper lid
            L.stroke([(px - s * 1.4, py - s * 0.2), (px - s * 0.6, py - s * 0.7)], '#1E1E1E', s * 0.2, alpha=0.7)
    L.poly([(x - w * 0.55, base), (x - w * 0.45, base - h * 0.1), (x + w * 0.45, base - h * 0.08), (x + w * 0.55, base)], '#5A5048', alpha=0.85)   # dark base
    for k in range(5): L.stroke([(x - w * 0.4 + k * w * 0.2, base), (x - w * 0.38 + k * w * 0.2, base - h * 0.08)], '#2A2420', max(1, w * 0.04), alpha=0.6)
    if crown:
        for k in range(5):
            t = 0.62 + k * 0.08; px = x + lean * h * t; py = base - h * t; d = rng.choice([-1, 1])
            L.stroke([(px, py), (px + d * h * 0.08, py - h * 0.06)], BARK, max(1.5, w * 0.12), max(1, w * 0.05))
        for k in range(9):
            t = rng.uniform(0.62, 1.0); px = x + lean * h * t + rng.uniform(-1, 1) * h * 0.07; py = base - h * t
            leaf_cluster(L, px, py, h * rng.uniform(0.05, 0.08), rng)
    L.tag('quaking aspen')

def _limb(pts, ws):
    """Tapered limb polygon from a centreline and per-point widths."""
    import math
    left, right = [], []
    for i, (p, w) in enumerate(zip(pts, ws)):
        a = pts[min(i + 1, len(pts) - 1)]; b = pts[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]; n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        left.append((p[0] + nx * w / 2, p[1] + ny * w / 2)); right.append((p[0] - nx * w / 2, p[1] - ny * w / 2))
    return left + right[::-1]

def deer2(L, x, base, s, rng, col='#9A7A58', head_down=False, elk=False):
    """Mule deer / elk in profile facing right, built as a real silhouette: shoulder hump, deep chest, tucked flank,
    rounded haunch; tapered jointed legs (stifle forward, hock back, knee), hooves with dew claws; neck flowing into a
    wedge head with big ears, dark nose, eye with highlight; pale rump with black-tipped tail (deer) or buff rump,
    dark mane and legs (elk); coat flow strokes, rim light, belly shadow, cast shadow, variable outline."""
    import math
    P = lambda u, v: (x + u * s, base - v * s)
    dk = shade(col, 0.4); lt = '#EDE2CC'
    legc = shade(col, 0.25) if elk else col; mane = '#4E3624' if elk else col
    L.poly(ell_pts(x + s * 0.0, base - s * 0.005, s * 0.62, s * 0.05, 0, 18), '#3A3024', alpha=0.3)   # cast shadow
    hind = [(-0.34, 0.66), (-0.27, 0.47), (-0.42, 0.29), (-0.39, 0.05)]; fore = [(0.27, 0.66), (0.25, 0.47), (0.28, 0.25), (0.29, 0.05)]
    hw = [0.17, 0.11, 0.055, 0.04]; fw = [0.13, 0.085, 0.05, 0.04]
    for far in (True, False):
        for cl, ws, ph in ((hind, hw, 0.0), (fore, fw, 0.0)):
            off = (0.07, -0.01) if far else (0.0, 0.0)
            pts = [P(u + off[0] + (0.03 if far and cl is fore else 0), v + off[1]) for u, v in cl]
            c = shade(legc, 0.35) if far else legc
            L.poly(_limb(pts, [w * s for w in ws]), c, grad=0.25, light=LT, smooth=True)
            if not far:
                L.stroke(pts[1:], light(c, 0.35), max(1, s * 0.012), alpha=0.5)   # sunlit front edge
                outline(L, _limb(pts, [w * s for w in ws]), max(1.2, s * 0.006), alpha=0.45)
            fx, fy = pts[-1]
            L.poly([(fx - s * 0.03, fy), (fx + s * 0.03, fy), (fx + s * 0.04, base), (fx - s * 0.035, base)], '#1C1612', smooth=False)   # hoof
            L.ellipse(fx - s * 0.03, fy - s * 0.01, s * 0.012, s * 0.009, '#2A2018')   # dew claw
    if head_down: ncl = [(0.2, 0.78), (0.42, 0.72), (0.54, 0.46), (0.6, 0.27)]; hx, hy = P(0.62, 0.22); ang = 1.15
    else: ncl = [(0.2, 0.78), (0.36, 0.98), (0.44, 1.1), (0.49, 1.2)]; hx, hy = P(0.52, 1.22); ang = 0.35
    npts = [P(u, v) for u, v in ncl]; nw = [0.26 * s, 0.2 * s, 0.14 * s, 0.11 * s]
    neck = _limb(npts, nw); nl = len(npts); eA, eB = neck[:nl], neck[nl:][::-1]
    wi = P(0.14, 0.92); dw = lambda e: (e[0][0] - wi[0]) ** 2 + (e[0][1] - wi[1]) ** 2
    outer, inner = (eA, eB) if dw(eA) < dw(eB) else (eB, eA)   # back-of-neck edge starts nearest the withers
    torso = [P(-0.5, 0.78), P(-0.47, 0.86), P(-0.3, 0.9), P(-0.05, 0.88), P(0.14, 0.92)] + outer[1:] + inner[1:][::-1] + [
             P(0.4, 0.68), P(0.36, 0.54), P(0.26, 0.5), P(0.05, 0.51), P(-0.18, 0.55), P(-0.3, 0.5), P(-0.44, 0.56), P(-0.51, 0.67)]
    L.poly(torso, col, grad=0.4, light=LT)
    L.poly([P(-0.3, 0.52), P(-0.15, 0.6), P(0.05, 0.58), P(0.3, 0.57), P(0.36, 0.54), P(0.26, 0.5), P(0.05, 0.51), P(-0.18, 0.55)], shade(col, 0.35), alpha=0.75)   # belly shadow
    L.poly([P(-0.2, 0.555), P(0.0, 0.535), P(0.2, 0.52), P(0.05, 0.505)], lt if not elk else '#3A2818', alpha=0.5)   # pale belly line / dark elk belly
    L.stroke([P(0.12, 0.88), P(0.2, 0.74), P(0.24, 0.62)], shade(col, 0.2), s * 0.02, s * 0.006, alpha=0.5)   # shoulder blade
    L.stroke([P(-0.2, 0.84), P(-0.28, 0.7), P(-0.27, 0.56)], shade(col, 0.22), s * 0.02, s * 0.006, alpha=0.5)   # haunch muscle
    L.stroke([P(-0.46, 0.875), P(-0.2, 0.9), P(0.1, 0.9)], light(col, 0.45), s * 0.022, s * 0.008, alpha=0.7)   # back rim light
    for _ in range(46):   # coat flow
        u, v = rng.uniform(-0.42, 0.3), rng.uniform(0.6, 0.86); px, py = P(u, v)
        L.stroke([(px, py), (px - s * 0.03, py + s * 0.018)], rng.choice([shade(col, 0.18), light(col, 0.2)]), max(0.8, s * 0.006), alpha=0.45)
    if elk:
        L.poly([P(-0.505, 0.68), P(-0.48, 0.84), P(-0.42, 0.87), P(-0.38, 0.78), P(-0.41, 0.66)], '#E2CFA4', grad=0.2, alpha=0.8)   # buff rump
        L.stroke([P(-0.5, 0.8), P(-0.53, 0.74)], '#B89E70', s * 0.035, s * 0.02)
    else:
        L.poly([P(-0.505, 0.66), P(-0.48, 0.84), P(-0.42, 0.87), P(-0.37, 0.76), P(-0.42, 0.62)], lt, grad=0.2, alpha=0.85)   # white rump
        L.stroke([P(-0.5, 0.84), P(-0.53, 0.76), P(-0.525, 0.69)], lt, s * 0.045, s * 0.03); L.stroke([P(-0.527, 0.71), P(-0.523, 0.66)], '#1A1410', s * 0.035, s * 0.012)   # tail, black tip
    outline(L, torso, max(1.5, s * 0.008), alpha=0.5)
    if elk: L.poly([outer[1]] + outer[2:] + inner[2:][::-1] + [inner[1]], mane, grad=0.3, light=LT, alpha=0.92)   # dark elk neck
    if elk:
        for _ in range(24):
            t = rng.uniform(0.3, 0.85); i = min(int(t * 3), 2); f = t * 3 - i; px = npts[i][0] + (npts[i + 1][0] - npts[i][0]) * f; py = npts[i][1] + (npts[i + 1][1] - npts[i][1]) * f
            L.stroke([(px, py + s * 0.05), (px + s * 0.02, py + s * 0.11)], '#3A2616', s * 0.015, s * 0.004, alpha=0.7)   # shaggy throat mane
    else:
        L.stroke(npts[1:], lt, s * 0.03, s * 0.015, alpha=0.35)   # pale throat
    ca, sa = math.cos(ang), math.sin(ang)
    H = lambda lx, ly: (hx + (lx * ca - ly * sa) * s, hy + (lx * sa + ly * ca) * s)
    def ear(sign, c):
        r = [H(-0.03, -0.06), H(-0.1 - 0.02 * sign, -0.17), H(-0.19 - 0.03 * sign, -0.2), H(-0.14, -0.11), H(-0.07, -0.05)]
        L.poly(r, c, grad=0.25, light=LT); L.poly([H(-0.05, -0.07), H(-0.11, -0.15), H(-0.16, -0.16), H(-0.12, -0.1)], '#C8A898' if c == col else shade('#C8A898', 0.3), alpha=0.6)
        outline(L, r, max(1, s * 0.005), alpha=0.4)
    if not elk: ear(-1, shade(col, 0.3))
    head = [H(-0.09, 0.0), H(-0.06, -0.07), H(0.04, -0.085), H(0.16, -0.05), H(0.26, -0.01), H(0.29, 0.03), H(0.27, 0.07), H(0.16, 0.08), H(0.04, 0.08), H(-0.06, 0.06)]
    L.poly(head, col if not elk else light(mane, 0.15), grad=0.35, light=LT)
    if not elk: L.poly([H(-0.02, -0.075), H(0.1, -0.065), H(0.14, -0.04), H(0.02, -0.035)], shade(col, 0.45), alpha=0.7)   # dark forehead
    L.poly([H(0.2, 0.02), H(0.25, 0.0), H(0.27, 0.04), H(0.24, 0.075), H(0.2, 0.07)], lt, alpha=0.8)   # pale muzzle band
    L.poly([H(0.25, -0.005), H(0.295, 0.025), H(0.285, 0.06), H(0.255, 0.05)], '#1A1410', smooth=True)   # nose
    L.ellipse(*H(0.07, -0.02), s * 0.024, s * 0.02, '#120C08'); L.ellipse(*H(0.075, -0.026), s * 0.008, s * 0.008, '#FFFFFF')   # eye + catchlight
    L.stroke([H(0.1, -0.012), H(0.14, 0.01)], '#2A1E16', s * 0.01, s * 0.004, alpha=0.6)   # tear gland line
    outline(L, head, max(1.2, s * 0.007), alpha=0.5)
    if elk:
        for d, cl in ((1, '#B8AC90'), (0, '#E2D6BA')):
            o = d * 0.04; beam = [H(-0.02 + o, -0.07), H(-0.12 + o, -0.26), H(-0.28 + o, -0.42), H(-0.5 + o, -0.5), H(-0.66 + o, -0.48)]
            L.stroke(beam, cl, s * 0.035, s * 0.014)
            for i in (1, 2, 3):
                p = beam[i]; q = (p[0] + (beam[i][0] - beam[i - 1][0]) * 0.1 + s * 0.12 * sa, p[1] - s * 0.12 * ca)
                L.stroke([p, ((p[0] + q[0]) / 2 + s * 0.02, (p[1] + q[1]) / 2), q], cl, s * 0.02, s * 0.006)
            L.stroke(beam[:3], light(cl, 0.4), s * 0.008, alpha=0.6)
        ear(1, light(mane, 0.2))
    else:
        ear(1, col)
    L.tag('elk' if elk else 'mule deer')

def fence(L, x0, x1, base, h, rng, posts=8):
    """Ranch fence: weathered timber posts with grain, four strands of wire with sag and barbs, staples."""
    xs = np.linspace(x0, x1, posts)
    for x in xs:
        L.poly([(x - h * 0.05, base), (x - h * 0.04, base - h), (x + h * 0.04, base - h * 1.02), (x + h * 0.05, base)], '#8A7458', grad=0.4, light=LT, smooth=False)
        for k in range(3): L.stroke([(x - h * 0.02 + k * h * 0.02, base), (x - h * 0.02 + k * h * 0.018, base - h)], shade('#8A7458', 0.3), 1.5, alpha=0.6)
        L.poly(ell_pts(x, base, h * 0.12, h * 0.03, 0, 10), '#3A3024', alpha=0.3)
    for k in range(4):
        yy = base - h * (0.25 + k * 0.22)
        for a, b in zip(xs, xs[1:]):
            L.stroke([(a, yy), ((a + b) / 2, yy + h * 0.04), (b, yy)], '#5A5A5E', 1.6, alpha=0.9)
            for t in np.linspace(0.15, 0.85, 4): bx = a + (b - a) * t; by = yy + h * 0.04 * np.sin(np.pi * t); L.stroke([(bx - 3, by - 3), (bx + 3, by + 3)], '#5A5A5E', 1.2)
    L.tag('wire fence'); L.tag('timber posts')

def roots(L, xs, y, rng, w=1300):
    """One shared root system: a thick golden rhizome with fine feeder roots and root hairs, shoots rising to each trunk."""
    main = [(-40, y + 40), (w * 0.3, y - 20), (w * 0.6, y + 50), (w + 40, y - 10)]
    L.stroke(main, '#C9902A', 34, 26); L.stroke(main, '#F2C04A', 16, 12); L.stroke([(p[0], p[1] - 8) for p in main], '#FFE8A0', 4, alpha=0.8)
    for x in xs:
        yy = np.interp(x, [p[0] for p in main], [p[1] for p in main])
        L.stroke([(x, y - 300), (x + rng.uniform(-30, 30), y - 150), (x, yy)], '#E8B03A', 18, 12)
        for _ in range(5):
            a = rng.uniform(0.3, 2.8); ln = rng.uniform(80, 260); bx, by = x + rng.uniform(-60, 60), yy + rng.uniform(0, 30)
            pts = [(bx, by), (bx + np.cos(a) * ln * 0.5, by + np.sin(a) * ln * 0.5), (bx + np.cos(a + 0.3) * ln, by + np.sin(a + 0.3) * ln)]
            L.stroke(pts, '#C9902A', 8, 2, alpha=0.9)
            for t in range(4): p = pts[1] if t < 2 else pts[2]; L.stroke([p, (p[0] + rng.uniform(-30, 30), p[1] + rng.uniform(10, 40))], '#D8A84A', 2, 0.5, alpha=0.7)   # root hairs
    L.tag('one shared root system'); L.tag('feeder roots')

def blue_whale(L, x, y, s, rng):
    """Blue whale side view: long mottled blue-grey body, pale throat pleats, small dorsal fin, flippers, flukes, eye."""
    body = [(x, y), (x + s * 0.1, y - s * 0.07), (x + s * 0.35, y - s * 0.09), (x + s * 0.7, y - s * 0.06), (x + s * 0.88, y - s * 0.02), (x + s * 0.98, y - s * 0.05),
            (x + s * 1.02, y - s * 0.11), (x + s * 1.0, y), (x + s * 1.03, y + s * 0.08), (x + s * 0.92, y + s * 0.02), (x + s * 0.7, y + s * 0.05), (x + s * 0.35, y + s * 0.08), (x + s * 0.1, y + s * 0.06)]
    L.poly(body, '#5A7A9A', grad=0.4, light=LT)
    L.poly([(x + s * 0.02, y + s * 0.02), (x + s * 0.12, y + s * 0.06), (x + s * 0.4, y + s * 0.075), (x + s * 0.4, y + s * 0.04), (x + s * 0.1, y + s * 0.02)], '#A8C0D0', alpha=0.85)   # throat
    for k in range(10): L.stroke([(x + s * (0.04 + k * 0.035), y + s * 0.03), (x + s * (0.06 + k * 0.035), y + s * 0.07)], '#6A8AA8', 1.5, alpha=0.7)   # pleats
    for _ in range(60): L.ellipse(x + rng.uniform(0.1, 0.85) * s, y + rng.uniform(-0.06, 0.03) * s, rng.uniform(1, 4), rng.uniform(1, 3), rng.choice(['#8AA8C0', '#3A5A7A']), alpha=0.6)   # mottling
    L.poly([(x + s * 0.72, y - s * 0.06), (x + s * 0.76, y - s * 0.1), (x + s * 0.78, y - s * 0.055)], '#4A6A8A')   # dorsal fin
    L.poly([(x + s * 0.24, y + s * 0.05), (x + s * 0.32, y + s * 0.14), (x + s * 0.3, y + s * 0.05)], '#4A6A8A')   # flipper
    L.ellipse(x + s * 0.09, y - s * 0.005, s * 0.008, s * 0.006, '#101418')
    outline(L, body, max(1.5, s * 0.003), alpha=0.6)
    L.tag('blue whale')
