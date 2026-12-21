"""Lake Hillier (Middle Island, Recherche Archipelago) environments, Level 2 stylised illustration.
Midday Australian summer: high sun, saturated ocean blues against bubblegum pink, white salt crust.
Five-layer dressing plan lives in HILLIER_DRESSING.md."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
PINK, PINK_D, PINK_L = '#F08CB4', '#D8628E', '#FFC4DA'
SALT, SAND = '#F6F2EA', '#E8D8B0'
OCEAN_D, OCEAN, TURQ = '#123E7A', '#1E6AB0', '#3CC0D0'
EUC, EUC_D, PAPER = '#4E7A4A', '#2E5236', '#8AA070'

def sky_summer(L, W, y1, rng, clouds=6):
    keys = ['#3A86D8', '#5AA2E4', '#86BEEC', '#B8DAF2', '#DCEEF8']
    n = max(30, int(y1 / 5))
    for k in range(n):
        t = k / (n - 1) * (len(keys) - 1); i = min(int(t), len(keys) - 2)
        L.rect(0, y1 * k / n, W, y1 * (k + 1) / n + 8 if k < n - 1 else y1 + 40, mix(keys[i], keys[i + 1], t - i), rough=0, grad=0.0, mottle=0.0)
    for _ in range(clouds):
        cx, cy, w = rng.uniform(0, W), rng.uniform(y1 * 0.15, y1 * 0.75), rng.uniform(160, 340)
        for j in range(6): L.poly(ell_pts(cx + rng.uniform(-w / 2, w / 2), cy + rng.uniform(-w * 0.12, 0), w * rng.uniform(0.18, 0.3), w * rng.uniform(0.12, 0.2), 0, 16, 0.12, rng), '#FFFFFF', grad=0.4, light=(0.6, -0.8))
        L.poly(ell_pts(cx, cy + w * 0.06, w * 0.55, w * 0.06, 0, 16), '#C8D8EA', alpha=0.8)   # flat cool base
    L.tag('summer sky'); L.tag('cumulus')

def ocean(L, W, y0, y1, rng, near_turq=True):
    """Southern Ocean: deep blue far, turquoise in the shallows, sun glitter, swell lines."""
    n = max(20, int((y1 - y0) / 5))
    for k in range(n):
        t = k / (n - 1); c = mix('#1A4E8E', OCEAN, t) if not near_turq else mix(mix('#1A4E8E', OCEAN, t), TURQ, max(0, t - 0.6) * 1.5)
        L.rect(0, y0 + (y1 - y0) * k / n, W, y0 + (y1 - y0) * (k + 1) / n + 6, c, rough=0, grad=0.0, mottle=0.0)
    for _ in range(int(W * (y1 - y0) / 1800)):
        x, y = rng.uniform(0, W), rng.uniform(y0, y1); t = (y - y0) / max(1, y1 - y0); ln = 10 + 50 * t
        L.stroke([(x, y), (x + ln, y + rng.uniform(-1, 1))], rng.choice(['#FFFFFF', '#BFE6F4', shade(OCEAN, 0.2)]), 1 + 2.5 * t, alpha=0.5)   # swell + glitter
    L.tag('Southern Ocean'); L.tag('sun glitter'); L.tag('swell lines')

def islet(L, x, y, w, h, rng):
    pts = [(x + np.cos(a) * w * rng.uniform(0.8, 1.05), y + np.sin(a) * h * rng.uniform(0.8, 1.05)) for a in np.linspace(0, 6.28, 14)[:-1]]
    L.poly(pts, '#8A8A7A', grad=0.4, light=LT); L.poly([(px, py - h * 0.2) for px, py in pts if py < y], '#6A8A5A', alpha=0.8) if len([p for p in pts if p[1] < y]) > 2 else None
    L.stroke([(x - w, y + h * 0.6), (x + w, y + h * 0.6)], '#FFFFFF', 3, alpha=0.7)   # surf ring

def euc_tree(L, x, base, h, rng, col=EUC):
    """Paperbark / eucalypt: pale twisting trunk, clumped olive crowns with lit tops."""
    L.stroke([(x, base), (x + rng.uniform(-0.1, 0.1) * h, base - h * 0.5), (x + rng.uniform(-0.15, 0.15) * h, base - h * 0.8)], '#D8D0C0', max(2, h * 0.06), max(1, h * 0.03))
    for _ in range(7):
        cx, cy = x + rng.uniform(-0.3, 0.3) * h, base - h * rng.uniform(0.65, 1.0); r = h * rng.uniform(0.12, 0.2)
        L.poly(ell_pts(cx, cy, r, r * 0.8, 0, 12, 0.2, rng), rng.choice([col, EUC_D, PAPER]), grad=0.45, light=LT)
        L.poly(ell_pts(cx + r * 0.2, cy - r * 0.3, r * 0.5, r * 0.3, 0, 10, 0.2, rng), light(col, 0.35), alpha=0.6)

def forest_belt(L, x0, x1, y0, y1, rng, density=1.0):
    """Dense coastal forest seen from above at an angle: overlapping crowns, dark gaps, lit tops."""
    L.poly([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], EUC_D, smooth=False)
    for _ in range(int((x1 - x0) * (y1 - y0) / 220 * density)):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); r = rng.uniform(6, 14) * (0.6 + 0.6 * (y - y0) / max(1, y1 - y0))
        L.poly(ell_pts(x + r * 0.3, y + r * 0.3, r, r * 0.8, 0, 8), '#1E3A28', alpha=0.5)
        L.poly(ell_pts(x, y, r, r * 0.85, 0, 8), rng.choice([EUC, EUC_D, PAPER, '#5E8A52']), grad=0.45, light=LT)
    L.tag('coastal forest')

def pink_lake(L, cx, cy, rx, ry, rng, rot=0.0, crust=True):
    """The lake: bubblegum pink with deeper rose centre, sheen, white salt crust rim, crust crystals."""
    if crust:
        L.poly(ell_pts(cx, cy, rx * 1.07, ry * 1.12, rot, 40, 0.04, rng), SALT, grad=0.3, light=LT)
        for _ in range(int(rx)): a = rng.uniform(0, 6.28); r = rng.uniform(1.0, 1.1); L.ellipse(cx + np.cos(a + rot) * rx * r, cy + np.sin(a + rot) * ry * r, rng.uniform(1.5, 4), rng.uniform(1, 2.5), rng.choice(['#FFFFFF', '#E8E0D4', '#F8D8E4']), alpha=0.9)
    L.poly(ell_pts(cx, cy, rx, ry, rot, 40, 0.04, rng), PINK, grad=0.35, light=LT)
    L.poly(ell_pts(cx + rx * 0.05, cy + ry * 0.05, rx * 0.7, ry * 0.65, rot, 30, 0.05, rng), PINK_D, alpha=0.35)
    L.poly(ell_pts(cx - rx * 0.25, cy - ry * 0.35, rx * 0.45, ry * 0.15, rot - 0.1, 20), PINK_L, alpha=0.5)   # sky sheen
    for _ in range(int(rx / 6)): a = rng.uniform(0, 6.28); r = rng.uniform(0, 0.9); x, y = cx + np.cos(a) * rx * r, cy + np.sin(a) * ry * r; L.stroke([(x, y), (x + rng.uniform(8, 24), y)], '#FFD8E8', 1.5, alpha=0.5)   # ripples
    L.stroke([(cx + np.cos(a + rot) * rx * 0.98, cy + np.sin(a + rot) * ry * 0.98) for a in np.linspace(0, 6.3, 60)], '#FFFFFF', 2.5, alpha=0.6)   # crust edge line
    for t in ('Lake Hillier', 'salt crust rim', 'lake sheen'): L.tag(t)

def beach_strip(L, pts_top, pts_bot, rng):
    L.poly(pts_top + pts_bot[::-1], SAND, grad=0.35, light=LT)
    for _ in range(80): x0, y0 = pts_top[int(rng.integers(len(pts_top)))]; L.ellipse(x0 + rng.uniform(-20, 20), y0 + rng.uniform(2, 20), rng.uniform(1, 3), 1, '#FFF8E8', alpha=0.8)
    L.stroke(pts_bot, '#FFFFFF', 6, alpha=0.85); L.stroke([(x, y + 8) for x, y in pts_bot], '#BFEAF0', 10, alpha=0.6)   # surf + wet sand
    L.tag('white sand beach'); L.tag('surf line')

def granite_boulders(L, x, y, s, rng, n=5):
    for _ in range(n):
        bx, by = x + rng.uniform(-s, s), y + rng.uniform(-s * 0.3, s * 0.3); r = s * rng.uniform(0.2, 0.5)
        pts = ell_pts(bx, by, r, r * 0.7, rng.uniform(0, 1), 12, 0.15, rng); L.poly(pts, '#B8A898', grad=0.5, light=LT, mottle=0.12)
        L.poly(ell_pts(bx - r * 0.2, by + r * 0.2, r * 0.6, r * 0.3, 0, 10), '#E8A050', alpha=0.35)   # orange lichen
        outline(L, pts, max(1, r * 0.03), alpha=0.4)
    L.tag('granite boulders')

def dunaliella(L, x, y, s, rng, rot=0.0):
    """Dunaliella salina cell: pear-shaped, orange-red with carotenoid globules, two whip flagella."""
    c, sn = np.cos(rot), np.sin(rot); R = lambda u, v: (x + (u * c - v * sn) * s, y + (u * sn + v * c) * s)
    body = [R(np.cos(a) * 0.5 * (1 + 0.25 * np.cos(a)), np.sin(a) * 0.38) for a in np.linspace(0, 6.28, 24)]
    L.poly(body, '#E86A3A', grad=0.5, light=LT); L.poly([R(-0.1 + np.cos(a) * 0.22, np.sin(a) * 0.18) for a in np.linspace(0, 6.28, 16)], '#C8402A', alpha=0.6)
    for _ in range(7): L.ellipse(*R(rng.uniform(-0.35, 0.3), rng.uniform(-0.2, 0.2)), s * 0.05, s * 0.05, rng.choice(['#FFB060', '#FFD080']), alpha=0.85)   # carotenoid globules
    L.ellipse(*R(-0.2, -0.15), s * 0.08, s * 0.05, '#FFE0C0', alpha=0.6)   # highlight
    for d in (-1, 1): L.stroke([R(-0.62, d * 0.04), R(-0.9, d * 0.25), R(-1.2, d * 0.1), R(-1.5, d * 0.32)], '#F4C0A0', max(1, s * 0.03), max(0.5, s * 0.01), alpha=0.8)
    outline(L, body, max(1, s * 0.025), alpha=0.5)

def salt_crystal(L, x, y, s, rng):
    pts = [(x - s, y - s * 0.6), (x + s * 0.8, y - s), (x + s, y + s * 0.6), (x - s * 0.7, y + s)]
    L.poly(pts, '#F4F8FC', grad=0.5, light=LT, alpha=0.8, smooth=False); L.stroke([pts[0], pts[2]], '#FFFFFF', max(1, s * 0.08), alpha=0.7)

def carrot(L, x, y, s, rng, rot=0.0):
    c, sn = np.cos(rot), np.sin(rot); R = lambda u, v: (x + (u * c - v * sn) * s, y + (u * sn + v * c) * s)
    body = [R(0, -0.12), R(0.9, -0.03), R(1.0, 0.0), R(0.9, 0.03), R(0, 0.12)]
    L.poly(body, '#F07A2A', grad=0.5, light=LT)
    for k in range(6): L.stroke([R(0.1 + k * 0.13, -0.1 + k * 0.012), R(0.14 + k * 0.13, -0.06 + k * 0.01)], '#B8541A', max(1, s * 0.012), alpha=0.7)
    for k in range(5): L.stroke([R(0, 0), R(-0.4, -0.2 + k * 0.1), R(-0.6, -0.3 + k * 0.15)], '#4A8A3A', max(1, s * 0.025), max(1, s * 0.01))
    L.stroke([R(0.05, -0.08), R(0.7, -0.02)], '#FFB070', max(1, s * 0.015), alpha=0.6); outline(L, body, max(1, s * 0.012), alpha=0.5)

def tall_ship(L, x, base, s, rng):
    """HMS Investigator (1802), a three-masted sloop under sail, seen from the beam."""
    hull = [(x - s * 0.5, base - s * 0.08), (x + s * 0.55, base - s * 0.1), (x + s * 0.45, base + s * 0.04), (x - s * 0.4, base + s * 0.05)]
    L.poly(hull, '#3A2A1E', grad=0.4, light=LT); L.stroke([(x - s * 0.48, base - s * 0.05), (x + s * 0.52, base - s * 0.07)], '#D8B860', s * 0.012)
    for k in range(6): L.rect(x - s * 0.35 + k * s * 0.13, base - s * 0.04, x - s * 0.32 + k * s * 0.13, base - s * 0.015, '#1A1410', rough=0)   # gunports
    for mx, mh in ((-0.25, 0.75), (0.05, 0.9), (0.33, 0.7)):
        L.stroke([(x + mx * s, base - s * 0.08), (x + mx * s, base - s * mh)], '#4A3626', s * 0.012)
        for j in range(3):
            y0 = base - s * (0.12 + j * mh * 0.28); w = s * (0.16 - j * 0.03)
            L.poly([(x + mx * s - w, y0 - s * 0.2), (x + mx * s + w, y0 - s * 0.2), (x + mx * s + w * 1.05, y0), (x + mx * s - w * 1.05, y0)], '#F2EAD8', grad=0.4, light=LT)
    L.stroke([(x + s * 0.55, base - s * 0.1), (x + s * 0.8, base - s * 0.25)], '#4A3626', s * 0.01); L.poly([(x + s * 0.4, base - s * 0.5), (x + s * 0.78, base - s * 0.25), (x + s * 0.4, base - s * 0.2)], '#EDE4D0', alpha=0.95)   # jib
    L.stroke([(x + s * 0.05, base - s * 0.9), (x + s * 0.05, base - s * 0.98)], '#C9302C', s * 0.01); L.poly([(x + s * 0.05, base - s * 0.98), (x + s * 0.16, base - s * 0.96), (x + s * 0.05, base - s * 0.94)], '#C9302C')   # pennant
    L.stroke([(x - s * 0.6, base + s * 0.04), (x + s * 0.7, base + s * 0.02)], '#FFFFFF', s * 0.01, alpha=0.7)   # wake
    L.tag('HMS Investigator')

def microscope_view(L, W, H, cx, cy, r, rng):
    L.rect(0, 0, W, H, '#0E0E14', rough=0)
    L.poly(ell_pts(cx, cy, r, r, 0, 60), '#F8ECEE', grad=0.3, light=LT)
    L.glow(cx, cy, r * 0.8, '#FFFFFF', 0.4)
    for _ in range(60): L.ellipse(cx + rng.uniform(-r, r) * 0.9, cy + rng.uniform(-r, r) * 0.9, rng.uniform(2, 5), rng.uniform(1, 3), '#F0B8C8', alpha=0.5)   # halobacteria
    L.stroke([(cx + np.cos(a) * r, cy + np.sin(a) * r) for a in np.linspace(0, 6.3, 80)], '#2A2A30', 14, alpha=0.8)
    L.stroke([(cx - r * 0.8, cy + r * 0.75), (cx - r * 0.4, cy + r * 0.75)], '#2A2A30', 4); L.stroke([(cx - r * 0.8, cy + r * 0.72), (cx - r * 0.8, cy + r * 0.78)], '#2A2A30', 3); L.stroke([(cx - r * 0.4, cy + r * 0.72), (cx - r * 0.4, cy + r * 0.78)], '#2A2A30', 3)   # scale bar
    for t in ('microscope field', 'halobacteria', 'scale bar', 'lens rim'): L.tag(t)

def flinders_back(L, x, base, h, rng):
    """Matthew Flinders, 1802, from behind on the summit: navy tailcoat, white breeches, black boots,
    bicorne hat, brass telescope raised to the eye."""
    u = h / 7.2; P = lambda a, b: (x + a * u, base - b * u)
    for d in (-1, 1):
        L.poly([P(d * 0.12, 3.3), P(d * 0.62, 3.3), P(d * 0.55, 1.6), P(d * 0.2, 1.6)], '#ECE6D6', grad=0.3, light=LT, smooth=False)   # breeches
        L.poly([P(d * 0.18, 1.7), P(d * 0.6, 1.7), P(d * 0.62, 0.0), P(d * 0.12, 0.0)], '#1A1614', grad=0.4, light=LT, smooth=False); L.stroke([P(d * 0.2, 1.65), P(d * 0.58, 1.65)], '#8A6A4A', 0.12 * u)   # boots with cuffs
    coat = [P(-1.0, 3.0), P(-1.05, 5.5), P(-0.55, 6.05), P(0.55, 6.05), P(1.05, 5.5), P(1.0, 3.0)]
    L.poly(coat, '#1E2A4A', grad=0.4, light=LT)
    L.poly([P(-0.6, 3.1), P(-0.15, 3.1), P(-0.05, 1.9), P(-0.55, 2.0)], '#1A2442', grad=0.3, light=LT); L.poly([P(0.15, 3.1), P(0.6, 3.1), P(0.6, 2.0), P(0.05, 1.9)], '#22305A', grad=0.3, light=LT)   # coat tails
    for k in range(2): L.ellipse(*P(-0.15 + k * 0.3, 3.15), 0.06 * u, 0.06 * u, '#D8B860')   # tail buttons
    L.stroke([P(0.0, 6.0), P(0.0, 3.2)], '#141C34', 0.05 * u, alpha=0.6)   # back seam
    L.stroke([P(-1.05, 5.5), P(-1.25, 4.9), P(-0.6, 6.4)], '#1E2A4A', 0.42 * u, 0.32 * u)   # left arm up to the scope
    L.stroke([P(1.05, 5.5), P(1.25, 5.0), P(0.55, 6.45)], '#22305A', 0.42 * u, 0.32 * u)
    for d in (-1, 1): L.stroke([P(d * 1.2, 4.95), P(d * 1.27, 5.05)], '#D8B860', 0.3 * u, alpha=0.9)   # gold cuff braid
    L.poly(ell_pts(*P(0.0, 6.55), 0.45 * u, 0.5 * u, 0, 16), '#5A3A26', grad=0.3, light=LT); L.stroke([P(0.0, 6.2), P(0.0, 5.95)], '#2A1A12', 0.12 * u)   # hair, queue ribbon
    L.poly([P(-0.85, 6.85), P(-0.3, 7.25), P(0.3, 7.25), P(0.85, 6.85), P(0.4, 6.95), P(-0.4, 6.95)], '#141414', grad=0.3, light=LT)   # bicorne
    L.ellipse(*P(0.5, 7.0), 0.08 * u, 0.08 * u, '#E8D8A0')   # cockade
    L.stroke([P(0.6, 6.45), P(1.9, 6.75)], '#C8A040', 0.18 * u, 0.12 * u); L.stroke([P(1.6, 6.7), P(1.9, 6.75)], '#8A6A2A', 0.2 * u)   # brass telescope
    L.stroke([P(1.0, 5.5), P(0.98, 3.1)], light('#1E2A4A', 0.5), 0.07 * u, alpha=0.7)   # rim light
    outline(L, coat, max(1.2, 0.03 * u), alpha=0.5); L.tag('Matthew Flinders')
