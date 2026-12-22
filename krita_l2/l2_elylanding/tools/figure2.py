"""Level-2 full-body figure: 1909 Alicante grape grower, 3/4 view facing right, contrapposto.
Weight on the back leg, basket on the left hip, right hand lifting a cluster to inspect it.
Built in head units (u): head, ribcage and pelvis masses, limbs as tapered tubes with joints,
then clothes over forms (folds at stress points), materials, light from upper right, line weight."""
import numpy as np
from illus import mix, shade, light, ell_pts, outline, grape_cluster, INK
SK = '#C68A60'; SK_S = shade(SK, 0.32); SK_L = light(SK, 0.25)
SHIRT, VEST, SASH, CORD, HAT, ROPE = '#EFE6D4', '#2E2E3C', '#B02A26', '#6A5038', '#E0C98E', '#D8C8A0'
BASKET = 'grapes'   # hip basket contents: 'grapes', 'seedlings', or None for no basket
HOLD = 'grapes'     # front hand: 'grapes', 'seedling', 'wheat', 'pole'
OUTDOOR = False     # hiker kit: boots, zip vest, belt instead of espadrilles, buttons, sash
HATWEAVE = True    # straw weave on the hat; False for a felt ranger hat

def tube(L, a, b, w0, w1, col, lit=True, bulge=0.14, line=True):
    """Limb segment as a tapered polygon with a muscle bulge in the upper third, shaded far side, lit near edge, outline."""
    a = np.array(a, float); b = np.array(b, float); d = b - a; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6)
    ts = np.linspace(0, 1, 9); w = (w0 + (w1 - w0) * ts) * 0.5 * (1 + bulge * np.sin(np.pi * np.clip(ts * 1.4, 0, 1)))
    ws = (w0 + (w1 - w0) * ts) * 0.5
    left = [tuple(a + d * t + n * wi * 1.0) for t, wi in zip(ts, w)]; right = [tuple(a + d * t - n * wi) for t, wi in zip(ts, ws)]
    pts = left + right[::-1]; L.poly(pts, col, grad=0.3, light=(0.6, -0.8))
    L.poly(right + [tuple(a + d * t - n * wi * 0.2) for t, wi in zip(ts[::-1], ws[::-1])], shade(col, 0.32), alpha=0.6)   # core shadow on the far side
    if lit: L.stroke([tuple(a + d * t + n * wi * 0.75) for t, wi in zip(ts[1:-1], w[1:-1])], light(col, 0.4), w0 * 0.1, w1 * 0.06, alpha=0.7)   # warm rim from the sun
    if line: L.stroke(left, INK, max(1.0, w0 * 0.06), max(1.0, w1 * 0.05), alpha=0.55); L.stroke(right, INK, max(1.0, w0 * 0.08), max(1.0, w1 * 0.07), alpha=0.6)

def hand(L, wx, wy, u, ang, grip=False, col=SK):
    """Hand from wrist: palm block, four fingers (3 phalanges, slight curl), opposed thumb, knuckle marks."""
    c, s = np.cos(ang), np.sin(ang)
    R = lambda x, y: (wx + x * c - y * s, wy + x * s + y * c)
    palm = [R(0, -0.16 * u), R(0.42 * u, -0.2 * u), R(0.48 * u, 0.12 * u), R(0.05 * u, 0.2 * u)]
    L.poly(palm, col, grad=0.3, light=(0.6, -0.8), smooth=True)
    for k in range(4):
        y0 = -0.15 * u + k * 0.1 * u; ln = (0.36 - abs(k - 1.2) * 0.05) * u; curl = 0.9 if grip else 0.25
        p0 = R(0.44 * u, y0); p1 = R(0.44 * u + ln * 0.5, y0 + ln * 0.1 * curl); p2 = R(0.44 * u + ln * (0.85 - 0.4 * curl), y0 + ln * 0.5 * curl)
        L.stroke([p0, p1, p2], col if k else light(col, 0.1), 0.095 * u, 0.075 * u); L.stroke([p0, p1, p2], shade(col, 0.3), 0.03 * u, alpha=0.35)
        L.ellipse(*R(0.44 * u, y0), 0.03 * u, 0.025 * u, shade(col, 0.25), alpha=0.6)
    L.stroke([R(0.1 * u, -0.15 * u), R(0.28 * u, -0.32 * u), R(0.42 * u, -0.34 * u)], light(col, 0.05), 0.11 * u, 0.08 * u)   # thumb
    L.stroke([R(0.05 * u, 0.18 * u), R(0.45 * u, 0.14 * u)], shade(col, 0.4), 0.025 * u, alpha=0.5)   # heel-of-hand crease

def grower2(L, x, base, h, rng, line=True):
    u = h / 7.6
    P = lambda xu, yu: (x + xu * u, base - yu * u)
    # ---------- back leg (weight), front leg relaxed ----------
    for (hip, knee, ank, col) in ((P(-0.35, 3.75), P(-0.45, 2.0), P(-0.55, 0.3), shade(CORD, 0.15)), (P(0.35, 3.75), P(0.75, 2.05), P(0.95, 0.32), CORD)):
        def side(p, q, w): d = np.array(q, float) - np.array(p, float); n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6); return n * w
        n1 = side(hip, knee, 1); n2 = side(knee, ank, 1)
        leg = [tuple(np.array(hip) + n1 * u * 0.42), tuple(np.array(knee) + (n1 + n2) / 2 * u * 0.31), tuple(np.array(ank) + n2 * u * 0.26), tuple(np.array(ank) - n2 * u * 0.26), tuple(np.array(knee) - (n1 + n2) / 2 * u * 0.31), tuple(np.array(hip) - n1 * u * 0.4)]
        L.poly(leg, col, grad=0.3, light=(0.6, -0.8), smooth=False)
        L.poly([leg[3], leg[4], leg[5], tuple(np.array(hip) - n1 * u * 0.12), tuple(np.array(knee) - (n1 + n2) / 2 * u * 0.08), tuple(np.array(ank) - n2 * u * 0.06)], shade(col, 0.3), alpha=0.55, smooth=False)
        if line: outline(L, leg, u * 0.03, alpha=0.5)
        for k in range(9): t = k / 8; xx = hip[0] + (ank[0] - hip[0]) * t; yy = hip[1] + (ank[1] - hip[1]) * t; L.stroke([(xx - u * 0.18, yy), (xx - u * 0.18, yy + u * 0.2)], shade(col, 0.2), u * 0.02, alpha=0.4)   # corduroy wale
        L.stroke([(knee[0] - u * 0.2, knee[1] - u * 0.2), (knee[0] + u * 0.02, knee[1] - u * 0.05), (knee[0] + u * 0.22, knee[1] - u * 0.18)], shade(col, 0.45), u * 0.03, alpha=0.7); L.stroke([(knee[0] - u * 0.15, knee[1] + u * 0.25), (knee[0] + u * 0.18, knee[1] + u * 0.15)], shade(col, 0.4), u * 0.025, alpha=0.6)   # knee folds
        L.stroke([(ank[0] - u * 0.28, ank[1] - u * 0.5), (ank[0] + u * 0.2, ank[1] - u * 0.35)], shade(col, 0.4), u * 0.035, alpha=0.6)   # break over the shoe
        L.poly([(ank[0] - u * 0.3, ank[1] - u * 0.12), (ank[0] + u * 0.28, ank[1] - u * 0.12), (ank[0] + u * 0.25, ank[1] + u * 0.04), (ank[0] - u * 0.27, ank[1] + u * 0.04)], light(col, 0.15))   # rolled cuff
        sh = [(ank[0] - u * 0.32, ank[1]), (ank[0] + u * 0.35, ank[1] - u * 0.02), (ank[0] + u * 0.78, ank[1] + u * 0.2), (ank[0] + u * 0.8, ank[1] + u * 0.32), (ank[0] - u * 0.34, ank[1] + u * 0.32)]
        if OUTDOOR:   # leather hiking boot, lug sole, laces
            sh = [(ank[0] - u * 0.34, ank[1] - u * 0.35), (ank[0] + u * 0.3, ank[1] - u * 0.35), (ank[0] + u * 0.4, ank[1] + u * 0.02), (ank[0] + u * 0.85, ank[1] + u * 0.14), (ank[0] + u * 0.86, ank[1] + u * 0.34), (ank[0] - u * 0.36, ank[1] + u * 0.34)]
            L.poly(sh, '#5A3A24', grad=0.35, light=(0.6, -0.8)); L.rect(ank[0] - u * 0.38, ank[1] + u * 0.26, ank[0] + u * 0.88, ank[1] + u * 0.36, '#1E1A18')
            for k in range(7): L.rect(ank[0] - u * 0.34 + k * u * 0.18, ank[1] + u * 0.33, ank[0] - u * 0.26 + k * u * 0.18, ank[1] + u * 0.38, '#1E1A18')   # lugs
            for k in range(4): L.stroke([(ank[0] + u * (0.05 + k * 0.08), ank[1] - u * (0.28 - k * 0.1)), (ank[0] + u * (0.22 + k * 0.08), ank[1] - u * (0.3 - k * 0.1))], '#D8B048', u * 0.03)   # laces
            L.stroke([(ank[0] - u * 0.3, ank[1] - u * 0.3), (ank[0] + u * 0.28, ank[1] - u * 0.3)], '#7A2A20', u * 0.06)   # padded collar
            L.stroke([(ank[0] + u * 0.45, ank[1] + u * 0.08), (ank[0] + u * 0.8, ank[1] + u * 0.18)], light('#5A3A24', 0.35), u * 0.035, alpha=0.7)   # toe-cap shine
            if line: outline(L, sh, u * 0.03, alpha=0.5)
            continue
        L.poly(sh, ROPE, grad=0.25, light=(0.6, -0.8)); L.rect(ank[0] - u * 0.34, ank[1] + u * 0.24, ank[0] + u * 0.82, ank[1] + u * 0.32, '#8A7A5A')   # jute sole
        for k in range(6): L.stroke([(ank[0] - u * 0.3 + k * u * 0.18, ank[1] + u * 0.25), (ank[0] - u * 0.22 + k * u * 0.18, ank[1] + u * 0.31)], shade('#8A7A5A', 0.4), u * 0.02)
        L.stroke([(ank[0] - u * 0.28, ank[1] - u * 0.05), (ank[0] + u * 0.1, ank[1] + u * 0.12), (ank[0] + u * 0.3, ank[1] - u * 0.1)], '#1E2A4A', u * 0.05)   # ankle ribbon
        if line: outline(L, sh, u * 0.03, alpha=0.5)
    # ---------- torso: shirt over ribcage, waistcoat, sash ----------
    tor = [P(-0.9, 5.75), P(-0.45, 6.15), P(-0.2, 6.25), P(0.55, 6.2), P(0.95, 5.85), P(1.0, 5.3), P(0.9, 4.4), P(0.85, 3.6), P(-0.8, 3.6), P(-0.9, 4.6)]
    L.poly(tor, SHIRT, grad=0.3, light=(0.6, -0.8))
    v1 = [P(-0.88, 5.7), P(-0.45, 6.05), P(-0.25, 6.0), P(-0.05, 5.3), P(-0.1, 3.75), P(-0.82, 3.75), P(-0.98, 4.7)]
    v2 = [P(0.6, 6.12), P(0.3, 6.0), P(0.2, 5.3), P(0.22, 3.75), P(0.86, 3.75), P(0.98, 4.8), P(0.97, 5.6), P(0.9, 5.85)]
    L.poly(v1, shade(VEST, 0.15), grad=0.25, light=(0.6, -0.8)); L.poly(v2, VEST, grad=0.3, light=(0.6, -0.8))
    L.stroke([P(0.3, 6.0), P(0.22, 5.3), P(0.25, 3.8)], light(VEST, 0.35), u * 0.03, alpha=0.8)   # front edge catch-light
    L.stroke([P(0.62, 6.08), P(0.93, 5.82), P(0.97, 5.0), P(0.86, 3.9)], light(VEST, 0.55), u * 0.045, u * 0.02, alpha=0.75)   # sun rim on the vest
    for k in range(4): L.stroke([P(0.35 + k * 0.12, 5.9), P(0.3 + k * 0.14, 5.2 - k * 0.1), P(0.4 + k * 0.12, 4.4)], shade(VEST, 0.3), u * 0.02, alpha=0.4)   # drape folds
    L.stroke([P(-0.85, 4.1), P(-0.5, 3.95), P(-0.1, 3.95)], shade(SHIRT, 0.4), u * 0.03, alpha=0.5)   # shirt blousing over the sash
    for k in range(10): L.stroke([P(0.25, 5.95 - k * 0.22), P(0.22, 5.88 - k * 0.22)], shade(VEST, 0.5), u * 0.012, alpha=0.6)   # edge stitching
    if OUTDOOR:   # zip vest: zip line, puller, quilt baffles
        L.stroke([P(0.27, 6.0), P(0.26, 3.95)], '#1E1E22', u * 0.035); L.rect(*P(0.24, 5.7), *P(0.34, 5.45), '#C8C8D0')
        for k in range(5): L.stroke([P(-0.8, 5.55 - k * 0.35), P(-0.2, 5.5 - k * 0.35)], shade(VEST, 0.35), u * 0.025, alpha=0.6); L.stroke([P(0.3, 5.5 - k * 0.35), P(0.9, 5.45 - k * 0.35)], shade(VEST, 0.35), u * 0.025, alpha=0.6)
    else:
        for k in range(5): L.ellipse(*P(0.27, 5.6 - k * 0.38), u * 0.055, u * 0.055, '#B8963A'); L.ellipse(*P(0.29, 5.62 - k * 0.38), u * 0.02, u * 0.02, '#F2E2A0')
    L.stroke([P(0.6, 4.6), P(0.9, 4.6)], shade(VEST, 0.5), u * 0.04); L.stroke([P(-0.7, 4.6), P(-0.35, 4.62)], shade(VEST, 0.5), u * 0.04)   # welt pockets
    if not OUTDOOR: L.stroke([P(0.32, 4.75), P(0.5, 4.5), P(0.66, 4.62)], '#C9A24A', u * 0.02)   # watch chain
    for k in range(40): L.ellipse(*P(rng.uniform(-0.8, 0.9), rng.uniform(3.8, 5.9)), u * 0.012, u * 0.012, light(VEST, 0.2), alpha=0.35)   # wool fleck
    L.poly([P(-0.25, 6.2), P(0.05, 5.65), P(0.3, 6.15)], SK_S); L.stroke([P(-0.25, 6.2), P(0.05, 5.65), P(0.3, 6.15)], shade(SHIRT, 0.3), u * 0.04)   # open collar
    if OUTDOOR:   # webbing belt with buckle
        L.poly([P(-0.84, 3.82), P(0.88, 3.8), P(0.87, 3.6), P(-0.83, 3.62)], SASH, grad=0.3, light=(0.6, -0.8), smooth=False)
        L.rect(*P(0.12, 3.86), *P(0.38, 3.56), '#9A9AA2'); L.rect(*P(0.17, 3.8), *P(0.33, 3.62), shade(SASH, 0.3))
    else:
      sash = [P(-0.84, 3.98), P(0.05, 4.02), P(0.88, 3.95), P(0.86, 3.5), P(0.05, 3.46), P(-0.82, 3.5)]; L.poly(sash, SASH, grad=0.3, light=(0.6, -0.8), smooth=False)
      for k in range(4): L.stroke([P(-0.82, 3.9 - k * 0.11), P(0.05, 3.94 - k * 0.11), P(0.86, 3.88 - k * 0.11)], shade(SASH, 0.4) if k % 2 else light(SASH, 0.25), u * 0.035, alpha=0.7)
      L.poly([P(-0.8, 3.6), P(-1.05, 2.8), P(-0.92, 2.72), P(-0.75, 2.85), P(-0.62, 3.5)], shade(SASH, 0.2)); L.stroke([P(-1.02, 2.8), P(-0.75, 2.86)], '#E8C04A', u * 0.03)   # tail + fringe
    # ---------- back arm: hand on the basket rim; basket on hip ----------
    bx, by = P(-1.25, 3.4)
    if BASKET == 'pack':   # hiking daypack slung behind the back shoulder
        pk = [P(-1.45, 6.0), P(-0.55, 6.25), P(-0.45, 3.9), P(-1.35, 3.7), P(-1.55, 4.6)]
        L.poly(pk, '#8A3A2A', grad=0.35, light=(0.6, -0.8))
        L.poly([P(-1.38, 5.0), P(-0.6, 5.15), P(-0.55, 4.0), P(-1.3, 3.85)], shade('#8A3A2A', 0.15), grad=0.3, light=(0.6, -0.8))   # front pocket
        L.stroke([P(-1.36, 4.98), P(-0.6, 5.13)], '#2A1E1A', u * 0.04, alpha=0.8)   # zip
        for k in range(18): q = P(rng.uniform(-1.45, -0.5), rng.uniform(3.8, 6.1)); L.ellipse(q[0], q[1], u * 0.05, u * 0.03, shade('#8A3A2A', 0.25), alpha=0.35)   # ripstop mottle
        L.stroke([P(-1.4, 5.95), P(-0.6, 6.2)], light('#8A3A2A', 0.35), u * 0.05, alpha=0.7)   # sunlit top seam
        L.stroke([P(-1.48, 4.4), P(-1.52, 3.2)], '#3A3A3A', u * 0.06, alpha=0.9)   # hip-belt tail
        if line: outline(L, pk, u * 0.03, alpha=0.6)
        L.stroke([P(-0.55, 6.2), P(-0.05, 5.4), P(0.15, 4.4)], '#2A2A2E', u * 0.09); L.rect(*P(0.0, 5.0), *P(0.14, 4.85), '#9A9AA2')   # shoulder strap + buckle
    if BASKET and BASKET != 'pack':
        L.poly([(bx - u * 1.05, by - u * 0.35), (bx + u * 0.9, by - u * 0.45), (bx + u * 0.75, by + u * 1.0), (bx - u * 0.9, by + u * 1.05)], '#B08850', grad=0.35, light=(0.6, -0.8))
        for k in range(8): L.stroke([(bx - u * 1.0 + k * 0.02 * u, by - u * 0.3 + k * u * 0.17), (bx + u * 0.88 - k * 0.02 * u, by - u * 0.4 + k * u * 0.17)], shade('#B08850', 0.35) if k % 2 else light('#B08850', 0.35), u * 0.075, alpha=0.85)
        for k in range(11): L.stroke([(bx - u * 1.0 + k * u * 0.19, by - u * 0.4), (bx - u * 0.85 + k * u * 0.16, by + u * 1.0)], shade('#B08850', 0.45), u * 0.03, alpha=0.55)
        if BASKET == 'grapes':
            for k in range(4): grape_cluster(L, bx - u * 0.6 + k * u * 0.42, by - u * 0.3, u * 0.75, rng, n=14, line=line)
        else:
            for k in range(7): sx = bx - u * 0.8 + k * u * 0.26; L.ellipse(sx, by - u * 0.38, u * 0.12, u * 0.07, '#5A4030'); [L.poly(ell_pts(sx + d * u * 0.08, by - u * 0.55, u * 0.1, u * 0.05, d * 0.6, 8), '#6AA03A', grad=0.3, light=(0.6, -0.8)) for d in (-1, 1)]   # seedling plugs
    vl = None
    tube(L, P(-0.7, 5.7), P(-1.15, 4.6), u * 0.44, u * 0.38, shade(SHIRT, 0.2))
    L.stroke([P(-1.32, 4.72), P(-0.98, 4.68)], shade(SHIRT, 0.4), u * 0.09)   # rolled sleeve
    tube(L, P(-1.15, 4.65), (bx - u * 0.35, by - u * 0.35), u * 0.32, u * 0.27, SK_S)
    hand(L, bx - u * 0.35, by - u * 0.38, u, 0.3, grip=True, col=SK_S)
    # ---------- front arm: lifting a cluster ----------
    sh, el, wr = P(0.78, 5.75), P(1.35, 4.75), P(1.5, 5.85)
    tube(L, sh, el, u * 0.44, u * 0.38, SHIRT)
    for k in range(3): L.stroke([(el[0] - u * 0.25, el[1] - u * (0.15 + k * 0.12)), (el[0] + u * 0.05, el[1] - u * (0.05 + k * 0.12))], shade(SHIRT, 0.35), u * 0.035, alpha=0.7)   # elbow folds
    L.poly([(el[0] - u * 0.3, el[1] - u * 0.15), (el[0] + u * 0.32, el[1] - u * 0.25), (el[0] + u * 0.3, el[1] + u * 0.05), (el[0] - u * 0.28, el[1] + u * 0.12)], light(SHIRT, 0.1)); L.stroke([(el[0] - u * 0.28, el[1] + u * 0.1), (el[0] + u * 0.3, el[1] + u * 0.02)], shade(SHIRT, 0.4), u * 0.03)   # rolled sleeve
    tube(L, el, wr, u * 0.32, u * 0.26, SK)
    for k in range(5): L.stroke([(el[0] + u * 0.02 + k * 0.02 * u, el[1] - u * (0.3 + k * 0.15)), (el[0] + u * 0.12 + k * 0.02 * u, el[1] - u * (0.35 + k * 0.15))], shade(SK, 0.3), u * 0.012, alpha=0.5)   # forearm hair
    if HOLD == 'pole':   # trekking pole planted ahead
        tip = (wr[0] + u * 1.1, base + u * 0.2)
        gx, gy = wr[0] + u * 0.3, wr[1]
        L.stroke([(gx, gy - u * 0.3), tip], '#4A4A52', u * 0.08, u * 0.05)
        L.stroke([(gx - u * 0.03, gy - u * 0.3), (tip[0] - u * 0.04, tip[1])], light('#4A4A52', 0.5), u * 0.025, alpha=0.6)   # metal glint
        L.stroke([(gx - u * 0.04, gy - u * 0.55), (gx + u * 0.04, gy + u * 0.3)], '#1E1E22', u * 0.17)   # foam grip
        L.ellipse(tip[0] - u * 0.06, tip[1] - u * 0.35, u * 0.16, u * 0.05, '#2A2A2E')   # basket
    hand(L, wr[0], wr[1], u, -0.35, grip=True)
    if HOLD == 'grapes': grape_cluster(L, wr[0] + u * 0.3, wr[1] + u * 1.25, u * 1.35, rng, n=34, line=line)
    elif HOLD == 'seedling':   # a seedling plug held up to check the roots
        cx, cy = wr[0] + u * 0.35, wr[1] + u * 0.35
        L.poly(ell_pts(cx, cy, u * 0.22, u * 0.18, 0, 12), '#5A4030', grad=0.3, light=(0.6, -0.8))
        for d in (-1, 0, 1): L.stroke([(cx + d * u * 0.05, cy + u * 0.15), (cx + d * u * 0.12, cy + u * 0.5)], '#E8DCC0', u * 0.025, u * 0.008)   # roots
        L.stroke([(cx, cy - u * 0.1), (cx + u * 0.02, cy - u * 0.6)], '#5A8A34', u * 0.05, u * 0.03)
        for d in (-1, 1): L.poly(ell_pts(cx + d * u * 0.2, cy - u * 0.55, u * 0.22, u * 0.09, d * 0.5, 10), '#7AB848', grad=0.3, light=(0.6, -0.8))
    elif HOLD == 'wheat':   # a fistful of dead wheat
        for k in range(5): a = -1.2 + k * 0.15; L.stroke([(wr[0] + u * 0.3, wr[1]), (wr[0] + u * 0.3 + np.cos(a) * u * 1.4, wr[1] + np.sin(a) * u * 1.4)], '#A88A5A', u * 0.04, u * 0.02); L.poly(ell_pts(wr[0] + u * 0.3 + np.cos(a) * u * 1.5, wr[1] + np.sin(a) * u * 1.5, u * 0.2, u * 0.07, a, 8), '#9A7A4A')
    if HOLD not in ('pole', 'none'): L.stroke([(wr[0] + u * 0.28, wr[1] + u * 0.05), (wr[0] + u * 0.55, wr[1] - u * 0.05)], SK, u * 0.09, u * 0.07)   # pinch over the stem
    # ---------- neck, head (3/4), hat ----------
    hx, hy = P(0.25, 6.95)
    L.poly([(hx - u * 0.28, hy + u * 0.35), (hx + u * 0.25, hy + u * 0.4), (hx + u * 0.32, hy + u * 0.95), (hx - u * 0.3, hy + u * 0.95)], SK_S)
    L.stroke([(hx - u * 0.12, hy + u * 0.45), (hx + u * 0.08, hy + u * 0.9)], shade(SK, 0.45), u * 0.04, alpha=0.6)   # sternomastoid
    head = [(hx - u * 0.45, hy - u * 0.35), (hx - u * 0.1, hy - u * 0.62), (hx + u * 0.3, hy - u * 0.58), (hx + u * 0.48, hy - u * 0.3), (hx + u * 0.5, hy - u * 0.1), (hx + u * 0.6, hy + u * 0.06), (hx + u * 0.5, hy + u * 0.14), (hx + u * 0.5, hy + u * 0.3), (hx + u * 0.42, hy + u * 0.42), (hx + u * 0.3, hy + u * 0.55), (hx + u * 0.05, hy + u * 0.62), (hx - u * 0.25, hy + u * 0.5), (hx - u * 0.45, hy + u * 0.1)]
    L.poly(head, SK, grad=0.3, light=(0.6, -0.8))
    L.poly([(hx - u * 0.05, hy + u * 0.2), (hx + u * 0.1, hy + u * 0.35), (hx + u * 0.05, hy + u * 0.58), (hx - u * 0.2, hy + u * 0.5)], SK_S, alpha=0.45)   # jaw underside in shadow
    L.poly([(hx + u * 0.1, hy - u * 0.12), (hx + u * 0.42, hy - u * 0.15), (hx + u * 0.4, hy + u * 0.02), (hx + u * 0.15, hy + u * 0.05)], SK_L, alpha=0.35)   # cheekbone light
    L.poly([(hx - u * 0.28, hy - u * 0.02), (hx - u * 0.12, hy - u * 0.08), (hx - u * 0.1, hy + u * 0.18), (hx - u * 0.22, hy + u * 0.24), (hx - u * 0.3, hy + u * 0.12)], shade(SK, 0.15)); L.stroke([(hx - u * 0.2, hy), (hx - u * 0.16, hy + u * 0.15)], shade(SK, 0.5), u * 0.03)   # ear
    L.poly([(hx - u * 0.46, hy - u * 0.38), (hx - u * 0.05, hy - u * 0.42), (hx - u * 0.02, hy - u * 0.25), (hx - u * 0.12, hy - u * 0.1), (hx - u * 0.3, hy + u * 0.3), (hx - u * 0.46, hy + u * 0.2)], '#3A2A20', grad=0.2)   # cropped hair behind the ear
    L.stroke([(hx + u * 0.02, hy - u * 0.3), (hx + u * 0.02, hy + u * 0.02)], '#3A2A20', u * 0.06, u * 0.03)   # sideburn
    L.poly([(hx - u * 0.26, hy - u * 0.04), (hx - u * 0.1, hy - u * 0.08), (hx - u * 0.08, hy + u * 0.16), (hx - u * 0.2, hy + u * 0.22), (hx - u * 0.28, hy + u * 0.1)], light(SK, 0.05)); L.stroke([(hx - u * 0.19, hy - u * 0.01), (hx - u * 0.14, hy + u * 0.14)], shade(SK, 0.5), u * 0.03)   # ear over hair
    L.poly([(hx + u * 0.42, hy - u * 0.12), (hx + u * 0.62, hy + u * 0.1), (hx + u * 0.58, hy + u * 0.16), (hx + u * 0.44, hy + u * 0.17)], light(SK, 0.12), smooth=False); L.ellipse(hx + u * 0.5, hy + u * 0.15, u * 0.04, u * 0.025, shade(SK, 0.55))   # nose + nostril
    L.stroke([(hx + u * 0.15, hy - u * 0.2), (hx + u * 0.42, hy - u * 0.2)], '#2A1E16', u * 0.06, u * 0.03)   # brow
    L.poly(ell_pts(hx + u * 0.3, hy - u * 0.07, u * 0.14, u * 0.08, 0.05, 14), SK_S, alpha=0.4)   # eye socket
    L.poly(ell_pts(hx + u * 0.31, hy - u * 0.07, u * 0.1, u * 0.055, 0.05, 14), '#F2ECE0'); L.ellipse(hx + u * 0.35, hy - u * 0.07, u * 0.045, u * 0.048, '#5A3A22'); L.ellipse(hx + u * 0.355, hy - u * 0.07, u * 0.022, u * 0.024, '#1A1210'); L.ellipse(hx + u * 0.365, hy - u * 0.085, u * 0.012, u * 0.012, '#FFFFFF')
    L.stroke([(hx + u * 0.22, hy - u * 0.0), (hx + u * 0.38, hy - u * 0.01)], SK_S, u * 0.015, alpha=0.5)   # lower lid
    L.stroke([(hx + u * 0.2, hy - u * 0.1), (hx + u * 0.3, hy - u * 0.135), (hx + u * 0.41, hy - u * 0.11)], '#2A1E16', u * 0.035, u * 0.02)   # upper lid
    for k in range(3): L.stroke([(hx + u * 0.15, hy - u * (0.06 - k * 0.04)), (hx + u * 0.07, hy - u * (0.03 - k * 0.06))], shade(SK, 0.4), u * 0.012, alpha=0.6)   # crow's feet
    L.stroke([(hx + u * 0.28, hy + u * 0.05), (hx + u * 0.3, hy + u * 0.3)], shade(SK, 0.35), u * 0.02, alpha=0.6)   # nasolabial
    L.poly([(hx + u * 0.27, hy + u * 0.22), (hx + u * 0.52, hy + u * 0.21), (hx + u * 0.55, hy + u * 0.31), (hx + u * 0.42, hy + u * 0.33), (hx + u * 0.3, hy + u * 0.31)], '#2E2018')   # moustache
    L.stroke([(hx + u * 0.33, hy + u * 0.38), (hx + u * 0.48, hy + u * 0.37)], '#7A3A2E', u * 0.03)   # lower lip
    for k in range(30): L.ellipse(hx + rng.uniform(-0.15, 0.45) * u, hy + rng.uniform(0.3, 0.6) * u, u * 0.008, u * 0.008, '#3A2A20', alpha=0.5)   # stubble
    if line: outline(L, head, u * 0.035, alpha=0.7)
    L.poly([(hx - u * 0.44, hy - u * 0.36), (hx + u * 0.5, hy - u * 0.36), (hx + u * 0.58, hy - u * 0.12), (hx + u * 0.2, hy - u * 0.16), (hx - u * 0.42, hy - u * 0.02)], '#2A1E3A', alpha=0.2)   # brim shadow over the brow, under the hat
    brim = ell_pts(hx + u * 0.05, hy - u * 0.42, u * 1.15, u * 0.26, -0.06, 28)
    L.poly(brim, HAT, grad=0.35, light=(0.6, -0.8))
    for k in range(10 if HATWEAVE else 0): a = k * 0.6; L.stroke([(hx + u * 0.05 + np.cos(a) * u * 0.45, hy - u * 0.42 + np.sin(a) * u * 0.1), (hx + u * 0.05 + np.cos(a) * u * 1.1, hy - u * 0.42 + np.sin(a) * u * 0.25)], shade(HAT, 0.2), u * 0.015, alpha=0.5)   # brim weave
    crown = [(hx - u * 0.48, hy - u * 0.45), (hx - u * 0.42, hy - u * 0.95), (hx + u * 0.05, hy - u * 1.05), (hx + u * 0.5, hy - u * 0.95), (hx + u * 0.55, hy - u * 0.47)]
    L.poly(crown, light(HAT, 0.08), grad=0.35, light=(0.6, -0.8))
    for k in range(8 if HATWEAVE else 0): L.stroke([(hx - u * 0.42 + k * u * 0.13, hy - u * 0.92), (hx - u * 0.44 + k * u * 0.135, hy - u * 0.5)], shade(HAT, 0.18), u * 0.014, alpha=0.5)
    for k in range(4 if HATWEAVE else 0): L.stroke([(hx - u * 0.45, hy - u * (0.6 + k * 0.1)), (hx + u * 0.52, hy - u * (0.6 + k * 0.1))], shade(HAT, 0.12), u * 0.01, alpha=0.4)
    L.stroke([(hx - u * 0.47, hy - u * 0.55), (hx + u * 0.54, hy - u * 0.56)], '#2A1E1A', u * 0.11)   # band
    fb = [p for p in brim if p[1] > hy - u * 0.42]; L.stroke(sorted(fb), light(HAT, 0.25), u * 0.04, alpha=0.6)   # sunlit front lip of the brim
    if line: outline(L, brim, u * 0.03, alpha=0.6); outline(L, crown, u * 0.03, closed=False, alpha=0.6)
    L.poly(ell_pts(x + u * 0.2, base + u * 0.32, u * 2.4, u * 0.28, 0, 20), '#3A2A3A', alpha=0.28)   # ground shadow
