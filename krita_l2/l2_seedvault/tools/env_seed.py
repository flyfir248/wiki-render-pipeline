"""Svalbard Global Seed Vault environments, Level 2 (stylised illustration).
One key light per scene: LT = (0.6, -0.8). Shadows go cool violet via shade(), lights warm via light().
Five-layer dressing plan lives in SEEDVAULT_DRESSING.md next to this file."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
SNOW, SNOW_SH, SNOW_LT = '#E8EEF6', '#A8B4CC', '#FFFFFF'
NAVY, TEAL, AUR, AUR2 = '#0E1630', '#1E3A5A', '#5CF2A6', '#9A6AE8'
CONC, CONC_D = '#9AA2AC', '#6A7280'
ICE = '#CFE6F4'

# ------------------------------------------------------------------ sky, land, sea
def polar_sky(L, W, y1, rng, aurora=True):
    """Polar-night sky: cumulative navy to teal gradient, star field with a few glinting stars,
    aurora drawn as hanging curtains of vertical rays, green at the hem fading to violet at the top."""
    bands = [NAVY, '#13204A', '#1A2E5A', '#22406A', '#2E5674', '#3E6A80']
    for k, c in enumerate(bands):
        y = y1 * k / len(bands); L.rect(0, y, W, y1 + 40, c, grad=0.25, light=(0, 1), rough=0, alpha=0.9 if k else 1.0)
    for _ in range(380):
        x, y = rng.uniform(0, W), rng.uniform(0, y1 * 0.85); r = rng.uniform(0.8, 2.2)
        L.ellipse(x, y, r, r, rng.choice(['#FFFFFF', '#DDE8FF', '#FFF2D0']), alpha=rng.uniform(0.4, 0.95))
    for _ in range(9):
        x, y = rng.uniform(0, W), rng.uniform(0, y1 * 0.6); r = rng.uniform(8, 14)
        L.stroke([(x - r, y), (x + r, y)], '#FFFFFF', 1.6, alpha=0.7); L.stroke([(x, y - r), (x, y + r)], '#FFFFFF', 1.6, alpha=0.7); L.glow(x, y, r * 1.6, '#DDE8FF', 0.4)
    L.tag('polar night sky'); L.tag('stars')
    if aurora:
        for c in range(3):
            y0 = y1 * (0.2 + c * 0.17); amp = rng.uniform(60, 120); ph = rng.uniform(0, 6); length = rng.uniform(0.7, 1.0) * W; x0 = rng.uniform(-100, W - length + 100)
            xs = np.linspace(x0, x0 + length, 150)
            for i, x in enumerate(xs):
                yb = y0 + np.sin(x / 260 + ph) * amp + np.sin(x / 90 + ph * 2) * 18; hgt = rng.uniform(140, 300) * (0.6 + 0.4 * np.sin(i / 9) ** 2)
                fade = min(1, i / 15, (len(xs) - i) / 15)
                if rng.uniform() < 0.35: continue
                a0 = rng.uniform(0.06, 0.2) * fade
                L.stroke([(x, yb), (x + 6, yb - hgt * 0.5)], AUR, rng.uniform(3, 12), 1.5, alpha=a0)
                L.stroke([(x + 6, yb - hgt * 0.5), (x + 10, yb - hgt)], AUR2, rng.uniform(3, 9), 1, alpha=a0 * 0.6)
            hem = [(x, y0 + np.sin(x / 260 + ph) * amp + np.sin(x / 90 + ph * 2) * 18) for x in xs[::6]]
            L.stroke(hem, AUR, 60, alpha=0.08); L.stroke([(x, y - 60) for x, y in hem], AUR, 90, alpha=0.06); L.stroke(hem, '#C8FFE0', 3, alpha=0.3)   # soft body + hem
            L.glow(x0 + length / 2, y0, 380, AUR, 0.18)
        L.tag('aurora curtains')

def svalbard_peaks(L, W, y, rng, lit=0.0):
    """Flat-topped Svalbard mountains in three ranges: plateau tops with crisp snow cornices, steep talus
    flanks, tapered snow gullies between dark rock ribs, aurora-lit ridge edges, haze between ranges."""
    for k, (col, top, n) in enumerate((('#5A6688', 300, 4), ('#6A7698', 220, 5), ('#7E8AA8', 140, 4))):
        xs = np.sort(rng.uniform(-200, W + 200, n)); pts = [(-40, y)]
        for cx in xs:
            w = rng.uniform(260, 420); h = top * rng.uniform(0.8, 1.15)
            pts += [(cx - w * 0.55, y - h * 0.35), (cx - w * 0.32, y - h * 0.92), (cx - w * 0.1, y - h), (cx + w * 0.2, y - h * 0.98), (cx + w * 0.34, y - h * 0.9), (cx + w * 0.55, y - h * 0.3)]
        pts += [(W + 40, y)]
        pts = sorted(pts[1:-1], key=lambda p: p[0]); pts = [(-40, y)] + pts + [(W + 40, y)]
        L.poly(pts + [(W + 40, y + 20), (-40, y + 20)], col, grad=0.4, light=LT, smooth=True)
        for i in range(1, len(pts) - 1):   # gullies and ribs down the flanks
            px, py = pts[i]
            if py > y - top * 0.5: continue
            for j in range(4):
                gx = px + rng.uniform(-50, 50); ln = rng.uniform(0.15, 0.45) * (y - py); wd = rng.uniform(3, 7)
                L.poly([(gx - wd, py + 14), (gx + wd, py + 14), (gx + rng.uniform(-10, 10), py + 14 + ln)], SNOW if j % 2 == 0 else shade(col, 0.4), alpha=0.4 if j % 2 == 0 else 0.35, smooth=False)
        tops = [p for p in pts if p[1] < y - top * 0.85]
        for i in range(len(pts) - 1):   # snow lying on the plateau tops
            if pts[i][1] < y - top * 0.85 and pts[i + 1][1] < y - top * 0.85: L.stroke([(pts[i][0], pts[i][1] + 5), (pts[i + 1][0], pts[i + 1][1] + 5)], SNOW_LT, 9, alpha=0.85)
        L.stroke(pts, light(col, 0.4 + lit), 2.5, alpha=0.55)
        L.rect(-40, y - top * 0.3, W + 40, y + 20, '#8AA0C0', alpha=0.12, rough=0)   # haze between ranges
    L.tag('Svalbard peaks'); L.tag('snow gullies')

def fjord(L, x0, x1, y, h, rng):
    L.rect(x0, y, x1, y + h, '#1E2E4E', grad=0.3, light=(0, -1), rough=0)
    for _ in range(40):
        x = rng.uniform(x0, x1); yy = rng.uniform(y + 4, y + h - 4); L.stroke([(x, yy), (x + rng.uniform(20, 70), yy)], rng.choice([AUR, '#8AA8D0', '#FFE8B0']), 2, alpha=0.35)   # reflections
    for _ in range(10):
        x = rng.uniform(x0, x1); yy = rng.uniform(y + 6, y + h - 6); L.poly(ell_pts(x, yy, rng.uniform(14, 40), rng.uniform(3, 6), 0, 10, 0.3, rng), ICE, alpha=0.85)   # floes
    L.tag('Adventfjorden'); L.tag('sea ice')

def longyearbyen(L, x0, x1, base, rng, n=9, s=1.0):
    """Colourful wooden houses on stilts, warm lit windows, above-ground utility pipes, street lamps, old coal cableway pylons."""
    cols = ['#C9302C', '#E8B83A', '#3A6A9A', '#4E8A5A', '#E07A3A', '#8A4A7A', '#D8D0C0']
    xs = np.sort(rng.uniform(x0, x1, n))
    for x in xs:
        w, h = rng.uniform(50, 90) * s, rng.uniform(34, 56) * s; b = base + rng.uniform(-14, 14) * s; c = rng.choice(cols)
        for k in range(4): L.stroke([(x + k * w / 3, b), (x + k * w / 3, b - 8 * s)], '#3A3A44', 3 * s)   # stilts
        L.rect(x, b - 8 * s - h, x + w, b - 8 * s, c, grad=0.3, light=LT, rough=0)
        for k in range(int(w / 9)): L.stroke([(x + k * 9 * s, b - 8 * s - h), (x + k * 9 * s, b - 8 * s)], shade(c, 0.3), 1, alpha=0.4)   # board lines
        L.poly([(x - 5 * s, b - 8 * s - h), (x + w / 2, b - 8 * s - h - 22 * s), (x + w + 5 * s, b - 8 * s - h)], SNOW, grad=0.3, light=LT, smooth=False)   # snowy roof
        for k in range(int(w / 26)):
            wx = x + 8 * s + k * 26 * s; L.rect(wx, b - 8 * s - h * 0.7, wx + 12 * s, b - 8 * s - h * 0.3, '#FFD88A', rough=0); L.glow(wx + 6 * s, b - 8 * s - h * 0.5, 26 * s, '#FFC860', 0.35)
    L.stroke([(x0, base + 14 * s), (x1, base + 10 * s)], '#8A8E98', 5 * s, alpha=0.8); L.stroke([(x0, base + 8 * s), (x1, base + 4 * s)], '#6A7080', 4 * s, alpha=0.7)   # utilidor pipes
    for x in np.linspace(x0 + 30, x1 - 30, 4):
        L.stroke([(x, base + 14 * s), (x, base - 70 * s)], '#4A4A54', 3 * s); L.ellipse(x, base - 70 * s, 5 * s, 5 * s, '#FFE0A0'); L.glow(x, base - 60 * s, 50 * s, '#FFC870', 0.35)
    for x in (x0 - 40, x1 + 30):   # coal cableway pylons (Taubanesentralen)
        L.stroke([(x - 14 * s, base), (x, base - 120 * s), (x + 14 * s, base)], '#4A3A30', 4 * s, smooth=False); L.stroke([(x - 9 * s, base - 50 * s), (x + 9 * s, base - 50 * s)], '#4A3A30', 3 * s)
    L.stroke([(x0 - 40, base - 120 * s), (x1 + 30, base - 120 * s)], '#3A3030', 1.5, alpha=0.7)
    for t in ('Longyearbyen houses', 'lit windows', 'utility pipes', 'street lamps', 'cableway pylons'): L.tag(t)

def snowfield(L, W, y, H, rng, glow_x=None):
    L.rect(0, y, W, H, SNOW_SH, grad=0.35, light=(0, -1), rough=0)
    for k in range(8):   # wind-sculpted sastrugi ridges
        yy = y + (H - y) * (k + 1) / 9; pts = [(x, yy + np.sin(x / 150 + k) * 14) for x in np.linspace(-20, W + 20, 18)]
        L.stroke(pts, SNOW_LT, rng.uniform(4, 9), alpha=0.6); L.stroke([(x, yy2 + 8) for x, yy2 in pts], SNOW_SH, 3, alpha=0.4)
    for _ in range(160):
        x, yy = rng.uniform(0, W), rng.uniform(y, H); L.ellipse(x, yy, rng.uniform(1, 3), 1, '#FFFFFF', alpha=0.7)   # glitter
    if glow_x is not None: L.glow(glow_x, y + 120, 420, '#7AF0D0', 0.25)
    L.tag('sastrugi snowfield'); L.tag('snow glitter')

# ------------------------------------------------------------------ the vault
def vault_wedge(L, x, base, s, rng, glow=True):
    """The entrance: a narrow concrete wedge jutting from the slope, front face covered by the glowing
    light-art installation (prisms and mirror shards), steel door at the foot, snow on the roof edge."""
    side = [(x - 0.18 * s, base), (x - 0.18 * s, base - 0.62 * s), (x + 0.02 * s, base - 0.9 * s), (x + 0.6 * s, base - 0.5 * s), (x + 0.6 * s, base)]
    L.poly(side, CONC, grad=0.4, light=LT, smooth=False, mottle=0.1)
    for k in range(6): L.stroke([(x - 0.12 * s + k * 0.12 * s, base), (x - 0.12 * s + k * 0.12 * s, base - (0.6 - k * 0.02) * s)], shade(CONC, 0.2), 1.5, alpha=0.5, smooth=False)   # formwork panel joints
    for k in range(4): L.stroke([(x - 0.18 * s, base - k * 0.15 * s), (x + 0.6 * s, base - k * 0.12 * s)], shade(CONC, 0.15), 1.2, alpha=0.4, smooth=False)
    for _ in range(14): px = rng.uniform(x - 0.1 * s, x + 0.5 * s); L.stroke([(px, base - rng.uniform(0.1, 0.5) * s), (px + 2, base - rng.uniform(0, 0.1) * s)], '#5A6270', 2, alpha=0.35)   # rust and melt streaks
    front = [(x - 0.18 * s, base), (x - 0.18 * s, base - 0.62 * s), (x - 0.34 * s, base - 0.58 * s), (x - 0.34 * s, base)]
    L.poly(front, '#2A3A48', smooth=False)
    if glow:
        L.glow(x - 0.26 * s, base - 0.35 * s, 0.2 * s, '#6AF0D8', 0.5)
        for _ in range(140):   # light-art shards
            px, py = rng.uniform(x - 0.335 * s, x - 0.185 * s), rng.uniform(base - 0.6 * s, base - 0.18 * s); r = rng.uniform(0.008, 0.02) * s
            L.poly([(px, py - r), (px + r * 0.7, py), (px, py + r), (px - r * 0.7, py)], rng.choice(['#A8FFF0', '#5AE0D0', '#E8FFFF', '#7AC8FF', '#D0A8FF']), smooth=False, alpha=rng.uniform(0.6, 1))
        L.stroke([(x - 0.34 * s, base - 0.58 * s), (x - 0.18 * s, base - 0.62 * s)], '#E8FFFF', 3, alpha=0.8)
    L.rect(x - 0.31 * s, base - 0.16 * s, x - 0.21 * s, base, '#3A4450', grad=0.3, light=LT, rough=0); L.stroke([(x - 0.26 * s, base - 0.16 * s), (x - 0.26 * s, base)], '#1A2028', 2)   # steel double door
    L.ellipse(x - 0.245 * s, base - 0.08 * s, 2, 2, '#C8C8C8'); L.ellipse(x - 0.235 * s, base - 0.18 * s, 0.012 * s, 0.006 * s, '#FFE8A0'); L.glow(x - 0.235 * s, base - 0.18 * s, 0.06 * s, '#FFE0A0', 0.5)   # lamp over door
    L.poly([(x - 0.36 * s, base - 0.58 * s), (x - 0.18 * s, base - 0.64 * s), (x + 0.02 * s, base - 0.92 * s), (x + 0.62 * s, base - 0.51 * s), (x + 0.6 * s, base - 0.47 * s), (x + 0.02 * s, base - 0.86 * s), (x - 0.18 * s, base - 0.6 * s)], SNOW, grad=0.3, light=LT, smooth=False)   # snow cap
    outline(L, side, 2, alpha=0.5)
    bank = [(x + 0.12 * s, base), (x + 0.3 * s, base - 0.3 * s), (x + 0.45 * s, base - 0.62 * s), (x + 0.62 * s, base - 0.8 * s), (x + 0.62 * s, base)]
    L.poly(bank, SNOW_SH, grad=0.45, light=LT); L.stroke(bank[:4], SNOW_LT, 0.012 * s, alpha=0.8)   # mountainside swallowing the rear of the wedge
    for k in range(5): L.stroke([(x + (0.2 + k * 0.08) * s, base - (0.1 + k * 0.1) * s), (x + (0.3 + k * 0.08) * s, base - (0.05 + k * 0.1) * s)], '#8A9AB4', 0.006 * s, alpha=0.5)
    L.poly([(x - 0.4 * s, base), (x + 0.7 * s, base), (x + 0.5 * s, base + 0.06 * s), (x - 0.5 * s, base + 0.05 * s)], '#3A4A6A', alpha=0.35)   # contact shadow
    for t in ('Seed Vault entrance', 'light artwork', 'steel door', 'door lamp', 'concrete formwork'): L.tag(t)

def snowmobile(L, x, base, s, rng, col='#C9302C'):
    L.stroke([(x - 0.5 * s, base), (x + 0.55 * s, base), (x + 0.7 * s, base - 0.08 * s)], '#2A2A30', 0.05 * s, smooth=False)   # skis
    L.poly([(x - 0.45 * s, base - 0.04 * s), (x + 0.1 * s, base - 0.04 * s), (x + 0.1 * s, base - 0.18 * s), (x - 0.45 * s, base - 0.18 * s)], '#2A2A2E', smooth=False)   # track
    for k in range(7): L.ellipse(x - 0.4 * s + k * 0.08 * s, base - 0.11 * s, 0.025 * s, 0.025 * s, '#4A4A50')
    body = [(x - 0.5 * s, base - 0.16 * s), (x + 0.45 * s, base - 0.14 * s), (x + 0.62 * s, base - 0.22 * s), (x + 0.3 * s, base - 0.4 * s), (x - 0.1 * s, base - 0.34 * s), (x - 0.5 * s, base - 0.32 * s)]
    L.poly(body, col, grad=0.4, light=LT); L.poly([(x - 0.45 * s, base - 0.32 * s), (x + 0.0 * s, base - 0.34 * s), (x + 0.02 * s, base - 0.42 * s), (x - 0.45 * s, base - 0.4 * s)], '#1A1A1E', grad=0.3, light=LT)   # seat
    L.poly([(x + 0.18 * s, base - 0.38 * s), (x + 0.3 * s, base - 0.4 * s), (x + 0.26 * s, base - 0.56 * s)], '#8AB8D8', alpha=0.7, smooth=False)   # windscreen
    L.ellipse(x + 0.55 * s, base - 0.22 * s, 0.035 * s, 0.025 * s, '#FFF2C0'); L.stroke([(x - 0.5 * s, base - 0.33 * s), (x + 0.3 * s, base - 0.4 * s)], light(col, 0.5), 0.012 * s, alpha=0.7)
    L.poly([(x - 0.45 * s, base - 0.41 * s), (x - 0.1 * s, base - 0.42 * s), (x - 0.1 * s, base - 0.45 * s), (x - 0.45 * s, base - 0.44 * s)], SNOW, alpha=0.9)   # snow dusting
    outline(L, body, max(1.2, 0.008 * s), alpha=0.5); L.tag('snowmobile')

def marker_pole(L, x, base, h):
    L.stroke([(x, base), (x - 2, base - h)], '#E8B83A', max(3, h * 0.03), smooth=False)
    for k in range(3): L.stroke([(x, base - h * (0.5 + k * 0.15)), (x - 1, base - h * (0.56 + k * 0.15))], '#1A1A1A', max(3, h * 0.03), smooth=False)
    L.ellipse(x - 2, base - h, h * 0.03, h * 0.03, '#E83A2A'); L.tag('marker pole')

def snow_drift_fg(L, W, y, rng, H=None):
    H = H or y + 400
    for k in range(9):
        cx = -60 + k * (W + 120) / 8 + rng.uniform(-40, 40)
        L.poly(ell_pts(cx, y + rng.uniform(0, 80), rng.uniform(140, 220), rng.uniform(70, 120), 0, 20, 0.12, rng), SNOW if k % 2 else '#D8E2EE', grad=0.4, light=LT)
    L.rect(0, y + 80, W, H, '#D8E2EE', grad=0.3, light=(0, -1), rough=0)
    for _ in range(40): x = rng.uniform(0, W); L.stroke([(x, y + 60), (x + rng.uniform(-10, 10), y + 20)], '#6A7A8A', 2, alpha=0.4)   # buried grass stalks
    L.tag('snow drifts')

# ------------------------------------------------------------------ inside
def steel_door_wall(L, W, H, rng):
    """Inner portal: frosted concrete, a huge steel door with rivets, hazard chevrons, keypad, sign."""
    L.rect(0, 0, W, H, '#8A929C', grad=0.3, light=LT, rough=0, mottle=0.12)
    for k in range(int(W / 160) + 1): L.stroke([(k * 160, 0), (k * 160, H)], shade('#8A929C', 0.2), 2, alpha=0.5, smooth=False)
    dx0, dx1, dy0, dy1 = W * 0.18, W * 0.82, H * 0.12, H * 0.86
    L.rect(dx0 - 30, dy0 - 30, dx1 + 30, dy1, '#5A626C', grad=0.3, light=LT, rough=0)   # frame
    L.rect(dx0, dy0, dx1, dy1, '#7A8692', grad=0.4, light=LT, rough=0, mottle=0.04)
    for i in range(4):
        for j in range(12): L.ellipse(dx0 + 30 + i * (dx1 - dx0 - 60) / 3, dy0 + 30 + j * (dy1 - dy0 - 60) / 11, 6, 6, '#B8C2CC', grad=0.4, light=LT)
    for k in range(3): L.stroke([(dx0, dy0 + (k + 1) * (dy1 - dy0) / 4), (dx1, dy0 + (k + 1) * (dy1 - dy0) / 4)], '#5A6672', 4, smooth=False)
    L.rect(dx1 - 90, dy0 + (dy1 - dy0) * 0.45, dx1 - 50, dy0 + (dy1 - dy0) * 0.6, '#3A4450', rough=0); L.stroke([(dx1 - 70, dy0 + (dy1 - dy0) * 0.47), (dx1 - 70, dy0 + (dy1 - dy0) * 0.58)], '#C8CCD0', 8)   # handle
    for k in range(10):   # hazard chevrons on the sill
        x = dx0 - 30 + k * (dx1 - dx0 + 60) / 10; L.poly([(x, dy1), (x + 30, dy1), (x + 60, dy1 + 40), (x + 30, dy1 + 40)], '#E8B83A' if k % 2 == 0 else '#1A1A1A', smooth=False)
    L.rect(dx0 + 40, dy0 - 120, dx0 + 460, dy0 - 50, '#2A3A5A', rough=0); [L.stroke([(dx0 + 60, dy0 - 100 + k * 18), (dx0 + 440 - k * 90, dy0 - 100 + k * 18)], '#E8ECF2', 6) for k in range(3)]   # sign plate
    L.rect(dx1 + 60, H * 0.45, dx1 + 130, H * 0.56, '#2A2E34', rough=0); [L.ellipse(dx1 + 78 + (k % 3) * 17, H * 0.47 + (k // 3) * 20, 5, 5, '#8A9AA8') for k in range(9)]; L.ellipse(dx1 + 95, H * 0.545, 5, 5, '#3AE06A'); L.glow(dx1 + 95, H * 0.545, 20, '#3AE06A', 0.5)   # keypad
    for _ in range(260):   # hoar frost crystals
        x, y = rng.uniform(0, W), rng.uniform(0, H); r = rng.uniform(2, 7)
        if rng.uniform() < 0.5 or x < dx0 or x > dx1: L.stroke([(x - r, y), (x + r, y)], '#F4FAFF', 1.2, alpha=0.6); L.stroke([(x, y - r), (x, y + r)], '#F4FAFF', 1.2, alpha=0.6)
    L.rect(0, 0, W, 60, '#E8F2FA', alpha=0.5, rough=2)   # frost along the ceiling
    for t in ('steel vault door', 'rivets', 'hazard chevrons', 'keypad', 'door sign', 'hoar frost', 'concrete wall'): L.tag(t)

def tunnel_interior(L, W, H, vx, vy, rng, depth=10):
    """Access tunnel in one-point perspective: corrugated steel rings near, smooth concrete deeper,
    ceiling lamps, cable trays and pipes, yellow guide line, frost, bright doors at the end."""
    L.rect(0, 0, W, H, '#4A525C', rough=0)
    for k in range(depth, -1, -1):
        t = (k + 1) / (depth + 1); rx, ry = W * 0.62 * t ** 1.6 + 30, H * 0.36 * t ** 1.6 + 26
        col = mix('#C8D2DC', '#6A7480', t * 0.6) if k > depth * 0.4 else mix('#A8B2BC', '#5A646E', t)
        L.poly(ell_pts(vx, vy, rx, ry, 0, 40), col, grad=0.35, light=(0, 1))
        L.stroke(ell_pts(vx, vy, rx, ry, 0, 40) + [ell_pts(vx, vy, rx, ry, 0, 40)[0]], shade(col, 0.35), max(1.5, 6 * t), alpha=0.7)   # ring joints
        if k > depth * 0.4:
            for j in range(16): a = j / 16 * np.pi * 2; L.stroke([(vx + np.cos(a) * rx * 0.98, vy + np.sin(a) * ry * 0.98), (vx + np.cos(a) * rx * 0.9, vy + np.sin(a) * ry * 0.9)], light(col, 0.3), max(1, 3 * t), alpha=0.4)   # corrugation
        L.poly(ell_pts(vx, vy - ry * 0.92, 18 * t + 3, 6 * t + 2, 0, 10), '#FFF8E0'); L.glow(vx, vy - ry * 0.85, 90 * t + 20, '#FFF2D0', 0.35)   # ceiling lamp
    L.poly([(vx - 24, vy + 10), (vx + 24, vy + 10), (W * 0.75, H), (W * 0.25, H)], '#5A626C', grad=0.3, light=(0, -1))   # floor
    L.stroke([(vx, vy + 10), (W * 0.5, H)], '#E8B83A', 6, 2.0); L.stroke([(vx - 20, vy + 10), (W * 0.27, H)], '#E8ECF0', 3, 1, alpha=0.4); L.stroke([(vx + 20, vy + 10), (W * 0.73, H)], '#E8ECF0', 3, 1, alpha=0.4)
    for side in (-1, 1):   # cable trays and pipes along the walls
        L.stroke([(vx + side * 30, vy - 20), (W * 0.5 + side * W * 0.62, H * 0.3)], '#3A3E44', 18, 3); L.stroke([(vx + side * 26, vy - 26), (W * 0.5 + side * W * 0.6, H * 0.24)], '#E8B83A' if side < 0 else '#3A6AB0', 10, 2)
        L.stroke([(vx + side * 34, vy + 4), (W * 0.5 + side * W * 0.64, H * 0.5)], '#8A9298', 26, 4); L.stroke([(vx + side * 33, vy + 2), (W * 0.5 + side * W * 0.63, H * 0.48)], '#C8D0D8', 6, 1, alpha=0.6)
    L.rect(vx - 20, vy - 28, vx + 20, vy + 10, '#FFFDF2', rough=0); L.glow(vx, vy - 10, 160, '#FFF8E0', 0.6)   # far doors, bright
    for _ in range(120): x, y = rng.uniform(0, W), rng.uniform(0, H * 0.4); L.ellipse(x, y, rng.uniform(1, 3), rng.uniform(1, 2), '#F4FAFF', alpha=0.6)   # frost on the roof
    for t in ('corrugated steel tube', 'concrete tunnel', 'ceiling lamps', 'cable trays', 'pipes', 'yellow guide line', 'far doors', 'frost'): L.tag(t)

BOXC = ['#1E2126', '#2A2E34', '#1E2126', '#3A5A8A', '#1E2126', '#8A2A26', '#2E4A3A', '#C8C2B4', '#1E2126', '#5A5E64']
def seed_box(L, x, y, w, h, col, rng, frost=0.4):
    L.rect(x, y, x + w, y + h, col, grad=0.35, light=LT, rough=0)
    L.rect(x, y, x + w, y + h * 0.16, light(col, 0.2), rough=0)   # lid lip
    L.rect(x + w * 0.2, y + h * 0.36, x + w * 0.8, y + h * 0.66, '#F2EEE4', rough=0)   # label
    for k in range(int(w * 0.5 / 5)): L.stroke([(x + w * 0.24 + k * 5, y + h * 0.42), (x + w * 0.24 + k * 5, y + h * 0.54)], '#1A1A1A', 1 + (k % 3 == 0), smooth=False)   # barcode
    L.stroke([(x + w * 0.24, y + h * 0.6), (x + w * 0.6, y + h * 0.6)], '#5A5A5A', 1.4)
    if frost: L.rect(x, y, x + w, y + h * 0.08, '#F4FAFF', alpha=frost, rough=1.5)
    L.stroke([(x, y + h), (x + w, y + h)], '#0E1014', 2, alpha=0.6, smooth=False)

def shelf_hall(L, W, H, vx, vy, rng, rows=6):
    """Seed hall aisle in one-point perspective: tall racks both sides stacked with sealed boxes from many
    nations, frost on every edge, cold strip lights on the ceiling, aisle floor with reflection."""
    L.rect(0, 0, W, H, '#C8D6E2', grad=0.3, light=(0, 1), rough=0)
    for k in range(9): y = vy - 40 - k * k * 8; L.stroke([(0, y - k * 20), (W, y - k * 20)], '#E8F2FA', 2, alpha=0.4)
    for k in range(7): t = (k + 1) / 7; L.stroke([(vx - 70 * t, vy - 200 - 700 * t * t), (vx + 70 * t, vy - 200 - 700 * t * t)], '#FFFFFF', 4 + 14 * t, alpha=0.9); L.glow(vx, vy - 200 - 700 * t * t, 60 + 120 * t, '#F4FAFF', 0.3)   # strip lights
    L.poly([(vx - 60, vy), (vx + 60, vy), (W + 100, H), (-100, H)], '#9AA8B6', grad=0.35, light=(0, -1))
    L.stroke([(vx, vy), (W * 0.5, H)], '#E8ECF0', 30, 2, alpha=0.25)   # floor sheen
    for side in (-1, 1):
        for c in range(14, -1, -1):   # rack columns receding
            t0, t1 = (c / 15) ** 1.7, ((c + 1) / 15) ** 1.7
            xa, xb = vx + side * (60 + (W * 0.75) * t0), vx + side * (60 + (W * 0.75) * t1)
            ya0, ya1 = vy - 260 - 1300 * t0, vy + 20 + 900 * t0; yb0, yb1 = vy - 260 - 1300 * t1, vy + 20 + 900 * t1
            for r in range(rows):
                f0, f1 = r / rows, (r + 1) / rows
                ytop_a, ybot_a = ya0 + (ya1 - ya0) * f0, ya0 + (ya1 - ya0) * f1; ytop_b, ybot_b = yb0 + (yb1 - yb0) * f0, yb0 + (yb1 - yb0) * f1
                col = BOXC[int(rng.integers(len(BOXC)))]
                face = [(xa, ytop_a + (ybot_a - ytop_a) * 0.1), (xb, ytop_b + (ybot_b - ytop_b) * 0.1), (xb, ybot_b), (xa, ybot_a)]
                L.poly(face, col, grad=0.3, light=LT, smooth=False)
                L.poly([(xa + (xb - xa) * 0.3, ytop_a + (ybot_a - ytop_a) * 0.42), (xa + (xb - xa) * 0.7, ytop_b + (ybot_b - ytop_b) * 0.42), (xa + (xb - xa) * 0.7, ytop_b + (ybot_b - ytop_b) * 0.68), (xa + (xb - xa) * 0.3, ytop_a + (ybot_a - ytop_a) * 0.68)], '#F2EEE4', smooth=False, alpha=0.95)   # labels
                L.stroke([(xa, ybot_a), (xb, ybot_b)], '#D8E2EC', max(1.5, 6 * t1), smooth=False); L.stroke([(xa, ybot_a + 2), (xb, ybot_b + 2)], '#F4FAFF', max(1, 3 * t1), alpha=0.8, smooth=False)   # shelf + frost
            L.stroke([(xb, yb0), (xb, yb1)], '#6A7684', max(2, 10 * t1), smooth=False); L.stroke([(xb + side * 2, yb0), (xb + side * 2, yb1)], '#E8F2FA', max(1, 3 * t1), alpha=0.7, smooth=False)   # upright, frosted
    for _ in range(200): x, y = rng.uniform(0, W), rng.uniform(0, H); L.ellipse(x, y, rng.uniform(1, 2.5), 1, '#FFFFFF', alpha=0.5)
    for t in ('steel racks', 'sealed seed boxes', 'box labels', 'frosted shelves', 'strip lights', 'aisle floor', 'far wall'): L.tag(t)

def foil_packet(L, x, y, s, rng, rot=0.0):
    c, sn = np.cos(rot), np.sin(rot); R = lambda u, v: (x + (u * c - v * sn) * s, y + (u * sn + v * c) * s)
    body = [R(-0.5, -0.7), R(0.5, -0.7), R(0.5, 0.7), R(-0.5, 0.7)]
    L.poly(body, '#B8C2CC', grad=0.5, light=LT, smooth=False)
    for k in range(5): L.stroke([R(-0.5, -0.5 + k * 0.25), R(0.5, -0.45 + k * 0.25)], rng.choice(['#F4F8FC', '#8A96A2']), 0.04 * s, alpha=0.5)   # crinkle highlights
    L.poly([R(-0.5, -0.7), R(0.5, -0.7), R(0.5, -0.55), R(-0.5, -0.55)], '#8A96A2', smooth=False)   # heat seal
    L.poly([R(-0.35, -0.2), R(0.35, -0.2), R(0.35, 0.25), R(-0.35, 0.25)], '#F2EEE4', smooth=False); [L.stroke([R(-0.28, -0.1 + k * 0.1), R(0.2 - k * 0.08, -0.1 + k * 0.1)], '#3A3A3A', 0.025 * s) for k in range(3)]
    outline(L, body, max(1, 0.02 * s), alpha=0.5)

def dial(L, cx, cy, r, val, vmin=-30, vmax=10, unit='°C'):
    L.ellipse(cx + r * 0.08, cy + r * 0.1, r * 1.06, r * 1.06, '#2A3A4A', alpha=0.3)
    L.ellipse(cx, cy, r * 1.08, r * 1.08, '#8A929C', grad=0.4, light=LT); L.ellipse(cx, cy, r, r, '#F4F2EC', grad=0.2, light=LT)
    for k in range(9):
        a = np.pi * (0.75 + 1.5 * k / 8); L.stroke([(cx + np.cos(a) * r * 0.82, cy + np.sin(a) * r * 0.82), (cx + np.cos(a) * r * 0.95, cy + np.sin(a) * r * 0.95)], '#2A2A2A', r * 0.04, smooth=False)
    a0 = np.pi * 0.75; a1 = a0 + 1.5 * np.pi * (0 - vmin) / (vmax - vmin)
    L.stroke([(cx + np.cos(a) * r * 0.75, cy + np.sin(a) * r * 0.75) for a in np.linspace(a0, a1, 20)], '#3A8AD8', r * 0.07, alpha=0.8)   # blue sub-zero arc
    a = a0 + 1.5 * np.pi * (val - vmin) / (vmax - vmin)
    L.stroke([(cx - np.cos(a) * r * 0.15, cy - np.sin(a) * r * 0.15), (cx + np.cos(a) * r * 0.8, cy + np.sin(a) * r * 0.8)], '#C9302C', r * 0.05, r * 0.02)
    L.ellipse(cx, cy, r * 0.08, r * 0.08, '#2A2A2A'); L.poly(ell_pts(cx - r * 0.3, cy - r * 0.45, r * 0.4, r * 0.18, -0.5, 14), '#FFFFFF', alpha=0.4)   # glass glint
    L.rect(cx - r * 1.08, cy - r * 1.08, cx + r * 1.08, cy - r * 0.95, '#F4FAFF', alpha=0.6, rough=1.5)   # frost on top
    L.tag('wall thermometer')

# ------------------------------------------------------------------ outside world
def storm_sky(L, W, y1, rng):
    for k, c in enumerate(['#2A2A3A', '#3A3A4A', '#4A4652', '#6A5E5A', '#8A765E']):
        L.rect(0, y1 * k / 5, W, y1 + 40, c, grad=0.2, light=(0, 1), rough=0, alpha=0.9 if k else 1)
    for _ in range(18):
        cx, cy = rng.uniform(-100, W + 100), rng.uniform(40, y1 * 0.7); w = rng.uniform(260, 520)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w / 3, w / 3), cy + rng.uniform(-30, 30), w * rng.uniform(0.25, 0.4), w * 0.12, 0, 16, 0.15, rng), rng.choice(['#4A4A5A', '#5A5662', '#3A3A48']), grad=0.4, light=(0.6, 0.8), alpha=0.8)
        L.stroke([(cx - w * 0.4, cy + w * 0.1), (cx + w * 0.4, cy + w * 0.1)], '#8A7A6A', 4, alpha=0.4)   # lit undersides
    for k in range(3): x = rng.uniform(100, W - 100); L.stroke([(x + rng.uniform(-30, 30), y1 * 0.6 + j * 40) for j in range(int(y1 * 0.4 / 40))], '#5A5A6A', 50, 20, alpha=0.25)   # rain shafts
    L.tag('storm clouds'); L.tag('rain shafts'); L.tag('dust-light horizon')

def cracked_earth(L, W, y, H, rng):
    L.rect(0, y, W, H, '#B88A5A', grad=0.35, light=LT, rough=0)
    for _ in range(int(W * (H - y) / 5000)):
        cx, cy = rng.uniform(0, W), rng.uniform(y, H); t = (cy - y) / (H - y); r = 12 + 60 * t
        pts = [(cx + np.cos(a) * r * rng.uniform(0.7, 1.1), cy + np.sin(a) * r * 0.45 * rng.uniform(0.7, 1.1)) for a in np.linspace(0, 6.28, 7)[:-1]]
        L.poly(pts, rng.choice(['#C89A68', '#B8885A', '#D0A472']), grad=0.3, light=LT, smooth=False); L.stroke(pts + [pts[0]], '#4A3020', 1 + 3 * t, alpha=0.8, smooth=False)
    L.tag('cracked earth')

def dead_wheat(L, x0, x1, base, h, rng, n=80):
    for _ in range(n):
        x = rng.uniform(x0, x1); hh = h * rng.uniform(0.6, 1.1); bend = rng.uniform(0.2, 0.7)
        tip = (x + hh * bend, base - hh * (1 - bend * 0.6))
        L.stroke([(x, base), (x + hh * bend * 0.2, base - hh * 0.6), tip], rng.choice(['#A88A5A', '#8A6E44', '#C8A870']), max(1.5, h * 0.02), 1)
        L.poly(ell_pts(tip[0], tip[1], h * 0.05, h * 0.018, 0.9, 8), '#9A7A4A', grad=0.3, light=LT)   # drooping empty ear
    L.tag('withered wheat')

def dead_tree(L, x, base, h, rng):
    L.stroke([(x, base), (x - h * 0.05, base - h * 0.5), (x + h * 0.04, base - h)], '#3A2E2A', h * 0.07, h * 0.02)
    for k in range(6):
        t = 0.4 + k * 0.1; px = x + (rng.uniform(-0.04, 0.04)) * h; py = base - h * t; d = 1 if k % 2 else -1
        L.stroke([(px, py), (px + d * h * 0.18, py - h * 0.12), (px + d * h * 0.3, py - h * 0.1)], '#3A2E2A', h * 0.025, h * 0.006)
    L.tag('dead tree')

def tractor(L, x, base, s, rng):
    L.ellipse(x - 0.3 * s, base - 0.25 * s, 0.25 * s, 0.25 * s, '#2A2420', grad=0.3, light=LT); L.ellipse(x - 0.3 * s, base - 0.25 * s, 0.12 * s, 0.12 * s, '#8A3A22')
    L.ellipse(x + 0.35 * s, base - 0.14 * s, 0.14 * s, 0.14 * s, '#2A2420', grad=0.3, light=LT); L.ellipse(x + 0.35 * s, base - 0.14 * s, 0.06 * s, 0.06 * s, '#8A3A22')
    body = [(x - 0.1 * s, base - 0.25 * s), (x + 0.5 * s, base - 0.25 * s), (x + 0.52 * s, base - 0.42 * s), (x + 0.0 * s, base - 0.45 * s)]
    L.poly(body, '#A8442A', grad=0.4, light=LT, streak=0.3); L.rect(x - 0.4 * s, base - 0.8 * s, x - 0.1 * s, base - 0.4 * s, '#8A3A22', grad=0.4, light=LT, rough=0)   # cab
    L.rect(x - 0.36 * s, base - 0.74 * s, x - 0.14 * s, base - 0.56 * s, '#4A5A6A', alpha=0.7, rough=0); L.stroke([(x + 0.38 * s, base - 0.45 * s), (x + 0.38 * s, base - 0.7 * s)], '#2A2420', 0.03 * s)
    for _ in range(12): L.ellipse(x + rng.uniform(-0.1, 0.5) * s, base - rng.uniform(0.26, 0.44) * s, 0.02 * s, 0.015 * s, '#5A2A18', alpha=0.7)   # rust
    outline(L, body, 1.5, alpha=0.5); L.tag('abandoned tractor')

def mountains_lebanon(L, W, y, rng):
    for col, top in (('#8A92B0', 330), ('#9AA0B4', 240)):
        pts = [(x, y - top + np.sin(x / 170 + top) * 40 + rng.uniform(-10, 10)) for x in np.linspace(-20, W + 20, 20)]
        L.poly(pts + [(W + 20, y + 10), (-20, y + 10)], col, grad=0.35, light=LT)
        if top > 300: L.poly([(x, yy) for x, yy in pts] + [(x, yy + 40 + 20 * np.sin(x / 50)) for x, yy in pts[::-1]], '#F4F6FA', alpha=0.85)   # snow caps
    L.tag('Mount Lebanon range'); L.tag('snow caps')

def trial_plots(L, W, y, H, vx, rng):
    """Research field: strips of green crops in perspective, numbered plot stakes, drip lines, a polytunnel."""
    L.rect(0, y, W, H, '#7A6A48', grad=0.3, light=LT, rough=0)
    n = 12
    for k in range(n):
        xa0, xa1 = vx + (k - n / 2) * 14, vx + (k + 1 - n / 2) * 14; xb0, xb1 = W / 2 + (k - n / 2) * 260, W / 2 + (k + 1 - n / 2) * 260
        if k % 2 == 0:
            g = ['#6A9A3A', '#8AB848', '#5A8A34', '#A8B85A'][k // 2 % 4]
            L.poly([(xa0, y), (xa1, y), (xb1 - 30, H), (xb0 + 30, H)], g, grad=0.35, light=LT, smooth=False)
            for j in range(16):
                t = (j / 16) ** 1.8; yy = y + (H - y) * t; xl = xa0 + (xb0 - xa0) * t + 6; xr = xa1 + (xb1 - xa1) * t - 6
                for m in range(int(3 + 6 * t)): px = xl + (xr - xl) * (m + 0.5) / int(3 + 6 * t); L.stroke([(px, yy), (px - 4 * t, yy - 30 * t - 3), (px + 4 * t, yy - 40 * t - 4)], light(g, 0.25), max(1, 4 * t), alpha=0.8)   # seedling tufts
        else:
            L.stroke([((xa0 + xa1) / 2, y), ((xb0 + xb1) / 2, H)], '#2A2A2A', 1.5, 4, alpha=0.7)   # drip line
    for k in range(6):
        t = ((k + 1) / 7) ** 1.6; yy = y + (H - y) * t; xx = vx + (W * 0.4) * t * (1 if k % 2 else -1) * 0.8
        L.stroke([(xx, yy), (xx, yy - 50 * t - 8)], '#D8C8A0', max(2, 8 * t)); L.rect(xx - 18 * t - 4, yy - 70 * t - 12, xx + 18 * t + 4, yy - 48 * t - 8, '#FFFFFF', rough=0)   # plot stakes
    for t in ('trial plots', 'seedling rows', 'drip lines', 'plot stakes'): L.tag(t)

def polytunnel(L, x, base, w, h, rng):
    pts = [(x + w * t, base - h * np.sin(np.pi * t)) for t in np.linspace(0, 1, 20)]
    L.poly(pts + [(x + w, base), (x, base)], '#E8ECEE', grad=0.4, light=LT, alpha=0.85)
    for k in range(1, 6): xx = x + w * k / 6; L.stroke([(xx, base), (xx, base - h * np.sin(np.pi * k / 6))], '#A8B0B8', 2, alpha=0.7)
    L.poly([(x + w * 0.4, base), (x + w * 0.6, base), (x + w * 0.6, base - h * 0.6), (x + w * 0.4, base - h * 0.6)], '#5A7A4A', alpha=0.6, smooth=False)   # plants seen through the door
    L.tag('polytunnel')

def permafrost_section(L, W, H, y_surf, rng, vault_y, vault_x0):
    """Cut-away of Platåberget: snow skin, frozen sandstone strata in blue-violet, permafrost zone highlighted,
    the tunnel sloping in and three vault chambers deep in the rock."""
    for k in range(9):
        y0 = y_surf + k * (H - y_surf) / 9; c = ['#7A86A8', '#5E6A90', '#8A8AA8', '#56648A', '#76749A', '#4E5C86', '#6A6890', '#465482', '#3E4A78'][k]
        L.poly([(x, y0 + np.sin(x / 210 + k) * 18) for x in np.linspace(-20, W + 20, 16)] + [(W + 20, H), (-20, H)], c, grad=0.25, light=LT)
    for _ in range(320):
        x, y = rng.uniform(0, W), rng.uniform(y_surf + 40, H); L.stroke([(x, y), (x + rng.uniform(10, 30), y + rng.uniform(-2, 2))], '#C8E2F4', 1.5, alpha=0.4)   # ice lenses
    L.poly([(x, y_surf + np.sin(x / 140) * 26) for x in np.linspace(-20, W + 20, 20)] + [(W + 20, y_surf + 60), (-20, y_surf + 60)], SNOW, grad=0.3, light=LT)   # snow skin
    L.rect(0, y_surf + 70, W, H, '#8AC8F0', alpha=0.12, rough=0)
    L.stroke([(0, y_surf + 70), (W, y_surf + 70)], '#BFE6FF', 3, alpha=0.7, smooth=False)   # top of permafrost
    L.stroke([(vault_x0 - 520, y_surf + 40), (vault_x0 - 60, vault_y - 10), (vault_x0, vault_y)], '#2A3040', 38, smooth=False); L.stroke([(vault_x0 - 520, y_surf + 40), (vault_x0 - 60, vault_y - 10), (vault_x0, vault_y)], '#FFE8B0', 4, alpha=0.6, smooth=False)   # tunnel
    for k in range(3):
        cx = vault_x0 + 110 + k * 200; L.rect(cx - 85, vault_y - 100, cx + 85, vault_y + 40, '#20283A', rough=0); L.glow(cx, vault_y - 30, 120, '#9AD8FF', 0.45); L.stroke([(cx - 85, vault_y - 100), (cx + 85, vault_y - 100)], '#BFE6FF', 4, alpha=0.8, smooth=False)
        for r in range(4): L.rect(cx - 72, vault_y - 88 + r * 32, cx + 72, vault_y - 66 + r * 32, rng.choice(['#3A5A8A', '#5A5E64', '#8A2A26']), rough=0)
    
    for t in ('snow skin', 'frozen strata', 'ice lenses', 'permafrost line', 'access tunnel cut-away', 'vault chambers'): L.tag(t)

# ------------------------------------------------------------------ people (Krita layers)
def keeper_back(L, x, base, h, rng, col='#C9302C'):
    """Keeper seen from behind in a red expedition parka with fur-ruffed hood, dark trousers, boots."""
    u = h / 7.0; P = lambda a, b: (x + a * u, base - b * u)
    for d in (-1, 1):
        L.poly([P(d * 0.15, 3.4), P(d * 0.75, 3.3), P(d * 0.7, 0.4), P(d * 0.25, 0.4)], '#2E3440' if d < 0 else '#3A404C', grad=0.3, light=LT, smooth=False)   # legs
        L.poly([P(d * 0.2, 0.45), P(d * 0.8, 0.45), P(d * 0.85, 0.0), P(d * 0.15, 0.0)], '#1E1E22', grad=0.3, light=LT)   # boots
    body = [P(-1.0, 3.2), P(-1.05, 5.4), P(-0.6, 6.0), P(0.6, 6.0), P(1.05, 5.4), P(1.0, 3.2)]
    L.poly(body, col, grad=0.4, light=LT)
    for k in range(5): L.stroke([P(-1.0, 3.5 + k * 0.45), P(1.0, 3.5 + k * 0.45)], shade(col, 0.35), 0.06 * u, alpha=0.5)   # baffles
    L.stroke([P(-1.0, 3.7), P(1.0, 3.7)], '#F4F4E4', 0.14 * u, alpha=0.9)   # reflective band
    for d in (-1, 1): L.poly([P(d * 1.0, 5.3), P(d * 1.35, 4.6), P(d * 1.3, 3.2), P(d * 1.05, 3.1), P(d * 0.95, 4.6)], shade(col, 0.15) if d < 0 else col, grad=0.35, light=LT)   # arms
    L.poly(ell_pts(*P(0, 6.4), 0.62 * u, 0.62 * u, 0, 20), col, grad=0.4, light=LT)   # hood
    for k in range(60): a = rng.uniform(0, 6.28); r = 0.62 * u; L.stroke([(P(0, 6.4)[0] + np.cos(a) * r, P(0, 6.4)[1] + np.sin(a) * r), (P(0, 6.4)[0] + np.cos(a) * (r + 0.12 * u), P(0, 6.4)[1] + np.sin(a) * (r + 0.12 * u))], rng.choice(['#E8DCC4', '#C8B494']), 0.05 * u, 0.02 * u, alpha=0.6)   # ruff edge
    L.stroke([P(0.95, 5.4), P(1.0, 3.3)], light(col, 0.5), 0.07 * u, alpha=0.7)   # rim
    outline(L, body, max(1.2, 0.03 * u), alpha=0.5); L.tag('vault keeper')
