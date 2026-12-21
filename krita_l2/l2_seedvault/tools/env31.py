"""Level-2 environments and props for the Twelve Grapes Short: Puerta del Sol at midnight (Casa de Correos and its
clock tower), fireworks, ornate clock face ringed with grapes, a modern living room on New Year's Eve, a party table,
an 1890s dining room, and a painted globe. One key light per scene; cool shadows, warm lights, rim light, texture."""
import numpy as np
from illus import mix, shade, light, ell_pts, outline, grape, grape_cluster, INK

NIGHT, NIGHT2, GOLD, BRICK, STONE = '#141E3A', '#2A3A6A', '#E8C04A', '#B8604A', '#E8DCC4'
LAMP = '#FFD890'

def night_sky(L, W, H, horizon, rng, stars=90):
    L.rect(0, 0, W, horizon + 4, NIGHT, grad=0.55, light=(0, 1), rough=0)
    L.glow(W / 2, horizon, W * 0.9, '#4A3A6A', 0.55); L.glow(W / 2, horizon, W * 0.5, '#8A5A5A', 0.3)   # city glow on the low sky
    for _ in range(stars):
        x, y = rng.uniform(0, W), rng.uniform(0, horizon * 0.7); s = rng.uniform(1.2, 3.2)
        L.ellipse(x, y, s, s, '#FFFFFF', alpha=rng.uniform(0.5, 1))
        if s > 2.8: L.stroke([(x - s * 3, y), (x + s * 3, y)], '#FFFFFF', 1, alpha=0.5); L.stroke([(x, y - s * 3), (x, y + s * 3)], '#FFFFFF', 1, alpha=0.5)
    L.tag('New Year night sky'); L.tag('stars')

def firework(L, x, y, r, col, rng, n=34):
    L.glow(x, y, r * 1.3, col, 0.45)
    for k in range(n):
        a = k * 2 * np.pi / n + rng.uniform(-0.05, 0.05); rr = r * rng.uniform(0.75, 1.0)
        pts = [(x + np.cos(a) * rr * t, y + np.sin(a) * rr * t + (t ** 2) * r * 0.18) for t in (0.15, 0.5, 0.85, 1.0)]   # trails droop
        L.stroke(pts, light(col, 0.2), r * 0.012, r * 0.03, alpha=0.85)
        L.ellipse(*pts[-1], r * 0.025, r * 0.025, light(col, 0.6))
    for _ in range(18): a = rng.uniform(0, 2 * np.pi); d = rng.uniform(0.2, 0.9) * r; L.ellipse(x + np.cos(a) * d, y + np.sin(a) * d, r * 0.012, r * 0.012, '#FFFFFF', alpha=0.9)
    L.ellipse(x, y, r * 0.06, r * 0.06, '#FFFFFF', alpha=0.9)

def window(L, x, y, w, h, lit, rng, balcony=True, shutters=None, frame=STONE):
    """Tall Madrid window: stone surround and pediment, glass lit warm or dark, mullions, curtains, iron balcony."""
    L.rect(x - w * 0.18, y - h * 0.16, x + w * 1.18, y + h * 1.06, frame, grad=0.25, light=(0.6, -0.8), rough=0)
    L.poly([(x - w * 0.25, y - h * 0.16), (x + w * 0.5, y - h * 0.36), (x + w * 1.25, y - h * 0.16)], frame, smooth=False, grad=0.3, light=(0.6, -0.8))   # pediment
    L.stroke([(x - w * 0.25, y - h * 0.16), (x + w * 1.25, y - h * 0.16)], shade(frame, 0.4), max(1.5, w * 0.05))
    gl = mix(LAMP, '#FFF2D0', rng.uniform(0, 0.5)) if lit else mix(NIGHT2, '#1A2030', 0.5)
    L.rect(x, y, x + w, y + h, gl, grad=0.35, light=(0, 1), rough=0)
    if lit:
        L.glow(x + w / 2, y + h / 2, w * 1.4, LAMP, 0.25)
        cc = rng.choice(['#C9302C', '#E8C890', '#6A8A5A', '#E8E2D6'])
        L.poly([(x, y), (x + w * 0.28, y), (x + w * 0.18, y + h * 0.6), (x, y + h)], cc, alpha=0.75); L.poly([(x + w, y), (x + w * 0.72, y), (x + w * 0.82, y + h * 0.6), (x + w, y + h)], cc, alpha=0.75)   # curtains
        if rng.random() < 0.35: L.ellipse(x + w * 0.5, y + h * 0.55, w * 0.14, w * 0.16, '#3A2A2A', alpha=0.7); L.poly([(x + w * 0.3, y + h), (x + w * 0.35, y + h * 0.68), (x + w * 0.65, y + h * 0.68), (x + w * 0.7, y + h)], '#3A2A2A', alpha=0.7)   # silhouette at the window
    L.stroke([(x + w / 2, y), (x + w / 2, y + h)], shade(frame, 0.5), max(1.2, w * 0.05)); L.stroke([(x, y + h * 0.4), (x + w, y + h * 0.4)], shade(frame, 0.5), max(1.2, w * 0.04))
    if shutters: [L.rect(x + d * w * 0.55 - w * (0.55 if d < 0 else -0.45), y, x + d * w * 0.55 - w * (0.0 if d < 0 else -1.0), y + h, shutters, grad=0.2) for d in (-1, 1)]
    if balcony:
        by = y + h * 1.0; L.rect(x - w * 0.3, by, x + w * 1.3, by + h * 0.06, shade(frame, 0.2), rough=0)
        L.stroke([(x - w * 0.28, by - h * 0.28), (x + w * 1.28, by - h * 0.28)], '#1E1A1E', max(1.5, w * 0.06))
        for k in range(9): xx = x - w * 0.25 + k * w * 1.5 / 8; L.stroke([(xx, by - h * 0.28), (xx, by)], '#1E1A1E', max(1, w * 0.03))
        for k in range(4): xx = x - w * 0.12 + k * w * 0.4; L.poly(ell_pts(xx, by - h * 0.14, w * 0.07, h * 0.08, 0, 10), '#1E1A1E', alpha=0.9)   # wrought-iron scrolls

def casa_de_correos(L, x0, x1, base, h, rng):
    """The 1768 Royal House of the Post Office: brick body, stone quoins and cornice, three floors of balconied windows,
    central portico with columns and a balustrade. Clock tower drawn separately (clock_tower2)."""
    w = x1 - x0
    L.rect(x0, base - h, x1, base, BRICK, grad=0.3, light=(0.4, -0.8), rough=0)
    for k in range(int(h / 9)): L.stroke([(x0, base - k * 9), (x1, base - k * 9)], shade(BRICK, 0.2), 1, alpha=0.35)   # brick courses
    for k in range(40): bx, by = rng.uniform(x0, x1), rng.uniform(base - h, base); L.rect(bx, by, bx + 14, by + 7, rng.choice([light(BRICK, 0.15), shade(BRICK, 0.15)]), alpha=0.5, rough=0)
    for xx in np.linspace(x0, x1, 6): [L.rect(xx - 14, base - h + k * 26, xx + 14 + (k % 2) * 8, base - h + k * 26 + 20, STONE, grad=0.2, light=(0.6, -0.8), rough=0) for k in range(int(h / 26))]   # stone quoins
    L.rect(x0 - 10, base - h - 22, x1 + 10, base - h, STONE, grad=0.3, light=(0, -1), rough=0); L.stroke([(x0 - 10, base - h), (x1 + 10, base - h)], shade(STONE, 0.5), 4)   # cornice
    for k in range(int(w / 26)): L.rect(x0 + k * 26, base - h - 40, x0 + k * 26 + 10, base - h - 22, STONE, rough=0)   # balustrade
    L.rect(x0 - 10, base - h - 46, x1 + 10, base - h - 38, STONE, rough=0)
    floors = 3; fh = h / floors
    for f in range(floors):
        y = base - h + f * fh + fh * 0.28
        for k, xx in enumerate(np.linspace(x0 + w * 0.06, x1 - w * 0.12, 9)):
            if abs(xx + 30 - (x0 + x1) / 2) < w * 0.09 and f == floors - 1: continue
            window(L, xx, y, w * 0.045, fh * 0.5, rng.random() < 0.75, rng, balcony=f < floors - 1 or True)
        L.stroke([(x0, base - h + (f + 1) * fh - 6), (x1, base - h + (f + 1) * fh - 6)], STONE, 8)   # string course
    cx = (x0 + x1) / 2   # central portico
    L.rect(cx - w * 0.1, base - fh * 0.95, cx + w * 0.1, base, STONE, grad=0.3, light=(0.6, -0.8), rough=0)
    L.poly([(cx - w * 0.06, base), (cx - w * 0.06, base - fh * 0.55), (cx, base - fh * 0.7), (cx + w * 0.06, base - fh * 0.55), (cx + w * 0.06, base)], mix(LAMP, '#8A5A3A', 0.4), grad=0.3)   # lit arched door
    for d in (-1, 1):
        for k in (0.075, 0.095): L.rect(cx + d * w * k - 4, base - fh * 0.9, cx + d * w * k + 4, base, light(STONE, 0.3), rough=0); L.stroke([(cx + d * w * k + 4, base - fh * 0.9), (cx + d * w * k + 4, base)], shade(STONE, 0.4), 2)   # columns
    L.rect(x0, base - 18, x1, base, shade(STONE, 0.2), rough=0)   # plinth
    L.tag('Casa de Correos facade'); L.tag('balconies with iron railings'); L.tag('lit windows')

def clock_tower2(L, cx, base, h, rng, t=0.0):
    """Tower above the portico: stone body with pilasters, the 1866 clock face (roman numerals, hands near twelve),
    the bell cage and the time ball mast."""
    w = h * 0.36
    L.rect(cx - w / 2, base - h * 0.55, cx + w / 2, base, STONE, grad=0.35, light=(0.6, -0.8), rough=0)
    L.rect(cx - w / 2, base - h * 0.55, cx - w * 0.35, base, shade(STONE, 0.3), alpha=0.6, rough=0)
    for d in (-1, 1): L.rect(cx + d * w * 0.42 - 6, base - h * 0.55, cx + d * w * 0.42 + 6, base, light(STONE, 0.25), rough=0)   # pilasters
    L.poly([(cx - w * 0.62, base - h * 0.55), (cx, base - h * 0.68), (cx + w * 0.62, base - h * 0.55)], STONE, smooth=False, grad=0.3, light=(0.6, -0.8))   # pediment
    L.stroke([(cx - w * 0.62, base - h * 0.55), (cx + w * 0.62, base - h * 0.55)], shade(STONE, 0.5), 5)
    big_clock2(L, cx, base - h * 0.3, w * 0.36, rng, hour=11.98 + t, lit=True)
    # bell cage: iron frame, bell, lantern glow
    by = base - h * 0.68
    for d in (-1, 1): L.stroke([(cx + d * w * 0.3, by), (cx + d * w * 0.12, by - h * 0.22)], '#2A2A30', 5)
    L.stroke([(cx - w * 0.12, by - h * 0.22), (cx + w * 0.12, by - h * 0.22)], '#2A2A30', 5)
    L.poly([(cx - w * 0.1, by - h * 0.06), (cx - w * 0.08, by - h * 0.16), (cx, by - h * 0.19), (cx + w * 0.08, by - h * 0.16), (cx + w * 0.1, by - h * 0.06)], '#B8963A', grad=0.35, light=(0.6, -0.8))   # bell
    L.ellipse(cx + w * 0.03, by - h * 0.15, w * 0.02, w * 0.03, '#F2E2A0')
    L.stroke([(cx, by - h * 0.22), (cx, by - h * 0.42)], '#2A2A30', 4)   # mast
    L.ellipse(cx, by - h * 0.36, w * 0.07, w * 0.07, '#C8A040', grad=0.4, light=(0.6, -0.8)); L.ellipse(cx + w * 0.02, by - h * 0.375, w * 0.02, w * 0.02, '#FFF2C0')   # time ball
    L.glow(cx, base - h * 0.3, w * 0.9, '#FFF2C8', 0.35)
    outline(L, [(cx - w / 2, base), (cx - w / 2, base - h * 0.55), (cx + w / 2, base - h * 0.55), (cx + w / 2, base)], 3, alpha=0.5, closed=False)
    L.tag('the clock tower'); L.tag('time ball'); L.tag('bell')

def big_clock2(L, cx, cy, r, rng, hour=12.0, lit=False, ring=0, eaten=0):
    """Ornate clock: bronze bezel with beading, enamel dial, roman numerals as strokes, minute ticks, spade hands."""
    L.poly(ell_pts(cx, cy, r * 1.16, r * 1.16, 0, 40), '#8A6A2A', grad=0.4, light=(0.6, -0.8))
    for k in range(48): a = k * np.pi / 24; L.ellipse(cx + np.cos(a) * r * 1.08, cy + np.sin(a) * r * 1.08, r * 0.03, r * 0.03, light('#C8A040', 0.3) if np.sin(a - 2.2) > 0 else shade('#8A6A2A', 0.3))   # beading
    L.poly(ell_pts(cx, cy, r, r, 0, 40), '#FFF6E0' if lit else '#F2EAD6', grad=0.35, light=(0.6, -0.8))
    if lit: L.glow(cx, cy, r * 1.1, '#FFF6E0', 0.3)
    for k in range(60): a = k * np.pi / 30 - np.pi / 2; r0 = r * (0.86 if k % 5 else 0.8); L.stroke([(cx + np.cos(a) * r0, cy + np.sin(a) * r0), (cx + np.cos(a) * r * 0.92, cy + np.sin(a) * r * 0.92)], '#2A2018', r * (0.012 if k % 5 else 0.025))
    for k in range(12):   # roman numerals as short strokes
        a = k * np.pi / 6 - np.pi / 2; nx, ny = cx + np.cos(a) * r * 0.68, cy + np.sin(a) * r * 0.68; n = [12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11][k]
        bars = {12: 'XII', 1: 'I', 2: 'II', 3: 'III', 4: 'IIII', 5: 'V', 6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X', 11: 'XI'}[n]
        cw = r * 0.06; x = nx - cw * len(bars) / 2
        for ch in bars:
            if ch == 'I': L.stroke([(x + cw * 0.5, ny - r * 0.07), (x + cw * 0.5, ny + r * 0.07)], '#2A2018', r * 0.018)
            elif ch == 'V': L.stroke([(x, ny - r * 0.07), (x + cw * 0.5, ny + r * 0.07), (x + cw, ny - r * 0.07)], '#2A2018', r * 0.016, smooth=False)
            else: L.stroke([(x, ny - r * 0.07), (x + cw, ny + r * 0.07)], '#2A2018', r * 0.016); L.stroke([(x + cw, ny - r * 0.07), (x, ny + r * 0.07)], '#2A2018', r * 0.016)
            x += cw
    ha = (hour % 12) / 12 * 2 * np.pi - np.pi / 2; ma = (hour % 1) * 2 * np.pi - np.pi / 2
    for a, ln, wd in ((ha, 0.5, 0.05), (ma, 0.78, 0.035)):
        tip = (cx + np.cos(a) * r * ln, cy + np.sin(a) * r * ln)
        L.stroke([(cx - np.cos(a) * r * 0.12, cy - np.sin(a) * r * 0.12), tip], '#1A1410', r * wd, r * wd * 0.4)
        L.poly(ell_pts(cx + np.cos(a) * r * ln * 0.82, cy + np.sin(a) * r * ln * 0.82, r * wd * 1.3, r * wd * 0.7, a, 10), '#1A1410')   # spade
    L.ellipse(cx, cy, r * 0.06, r * 0.06, '#C8A040'); L.ellipse(cx + r * 0.015, cy - r * 0.015, r * 0.02, r * 0.02, '#FFF2C0')
    L.poly(ell_pts(cx + r * 0.3, cy - r * 0.4, r * 0.35, r * 0.12, -0.6, 16), '#FFFFFF', alpha=0.25)   # glass glint
    if ring:
        for k in range(ring):
            if k < eaten: continue
            a = k * 2 * np.pi / ring - np.pi / 2; grape(L, cx + np.cos(a) * r * 1.38, cy + np.sin(a) * r * 1.38, r * 0.12, '#B8C85A', rng)

def street_lamp(L, x, base, h, rng, lit=True):
    """Fernandino-style iron lamp post: fluted shaft, base, scroll arms, glass lanterns with warm glow."""
    L.poly([(x - h * 0.05, base), (x - h * 0.035, base - h * 0.12), (x + h * 0.035, base - h * 0.12), (x + h * 0.05, base)], '#2A2A30', grad=0.3, light=(0.6, -0.8), smooth=False)
    L.stroke([(x, base - h * 0.1), (x, base - h * 0.85)], '#2A2A30', h * 0.025, h * 0.016)
    for k in range(3): L.stroke([(x - h * 0.006 + k * h * 0.006, base - h * 0.15), (x - h * 0.004 + k * h * 0.004, base - h * 0.8)], '#4A4A54', 1.2, alpha=0.6)   # fluting
    for d in (-1, 1):
        L.stroke([(x, base - h * 0.8), (x + d * h * 0.1, base - h * 0.86), (x + d * h * 0.16, base - h * 0.84)], '#2A2A30', h * 0.012)
        lx, ly = x + d * h * 0.16, base - h * 0.9
        if lit: L.glow(lx, ly, h * 0.22, LAMP, 0.6)
        L.poly([(lx - h * 0.035, ly - h * 0.05), (lx + h * 0.035, ly - h * 0.05), (lx + h * 0.025, ly + h * 0.04), (lx - h * 0.025, ly + h * 0.04)], '#FFF0C0' if lit else '#6A7A8A', smooth=False, grad=0.3)
        L.poly([(lx - h * 0.045, ly - h * 0.05), (lx, ly - h * 0.085), (lx + h * 0.045, ly - h * 0.05)], '#2A2A30', smooth=False)
    L.poly([(x - h * 0.025, base - h * 0.95), (x, base - h * 1.02), (x + h * 0.025, base - h * 0.95)], '#2A2A30', smooth=False)
    L.tag('street lamp')

def paving(L, x0, x1, y0, y1, rng, col='#5A5260', vp=None, lamp=True):
    """Granite setts in perspective, wet sheen reflecting the warm lights."""
    L.rect(x0, y0, x1, y1, col, grad=0.3, light=(0, -1), rough=0)
    vp = vp or ((x0 + x1) / 2, y0 - 400)
    for k in range(14):
        t = k / 13; L.stroke([(vp[0] + (x0 - 400 + t * (x1 - x0 + 800) - vp[0]) * 0.32, y0), (x0 - 400 + t * (x1 - x0 + 800), y1)], shade(col, 0.3), 1.5, 4, alpha=0.5)
    y = y0; dy = 8
    while y < y1: L.stroke([(x0, y), (x1, y)], shade(col, 0.3), 1 + dy * 0.08, alpha=0.45); y += dy; dy *= 1.18
    if lamp:
        for _ in range(8): rx = rng.uniform(x0, x1); L.poly(ell_pts(rx, rng.uniform(y0 + 40, y1), rng.uniform(30, 90), rng.uniform(6, 16), 0, 12), LAMP, alpha=0.18)   # puddle reflections

# ---------------- interiors ----------------
def wallpaper(L, x0, y0, x1, y1, col, motif, rng, step=70):
    L.rect(x0, y0, x1, y1, col, grad=0.3, light=(0.6, -0.8), rough=0)
    for i, yy in enumerate(np.arange(y0 + step / 2, y1, step)):
        for xx in np.arange(x0 + (step / 2 if i % 2 else 0), x1, step):
            L.poly([(xx, yy - step * 0.22), (xx + step * 0.12, yy), (xx, yy + step * 0.22), (xx - step * 0.12, yy)], motif, alpha=0.45, smooth=True)   # damask lozenge
            L.ellipse(xx, yy, step * 0.04, step * 0.04, light(motif, 0.3), alpha=0.5)

def framed(L, x, y, w, h, rng, inner='#6A5A4A', frame='#B8963A', art='portrait'):
    L.rect(x - 10, y - 10, x + w + 10, y + h + 10, frame, grad=0.35, light=(0.6, -0.8), rough=0); L.rect(x, y, x + w, y + h, inner, grad=0.3, light=(0.6, -0.8), rough=0)
    if art == 'portrait': L.ellipse(x + w / 2, y + h * 0.38, w * 0.16, h * 0.15, '#D0A080'); L.poly([(x + w * 0.2, y + h), (x + w * 0.3, y + h * 0.6), (x + w * 0.7, y + h * 0.6), (x + w * 0.8, y + h)], '#2A2430')
    elif art == 'landscape': L.rect(x, y + h * 0.55, x + w, y + h, '#6A8A4A', rough=0); L.poly([(x, y + h * 0.6), (x + w * 0.4, y + h * 0.3), (x + w * 0.7, y + h * 0.55), (x + w, y + h * 0.45), (x + w, y + h * 0.6)], '#8A9AB8')
    L.poly([(x + w * 0.1, y + h * 0.05), (x + w * 0.5, y + h * 0.05), (x + w * 0.1, y + h * 0.4)], '#FFFFFF', alpha=0.12, smooth=False)   # glass glint
    L.stroke([(x + w + 10, y - 6), (x + w + 18, y + h + 16), (x - 4, y + h + 18)], '#1A1420', 6, alpha=0.3)   # cast shadow on the wall

def living_room(L, W, H, rng, tv_clock=True):
    """Modern Spanish flat at 23:59: warm lamp light, wallpaper, window with fireworks, TV with the Sol clock,
    bookshelf, plant, sofa back, paper garland, photos."""
    wallpaper(L, 0, 0, W, H * 0.72, '#E8C8A0', '#C8A070', rng, 80)
    L.rect(0, H * 0.72, W, H, '#8A5A3A', grad=0.3, light=(0, -1), rough=0); [L.stroke([(0, H * 0.72 + k * 40), (W, H * 0.72 + k * 40)], shade('#8A5A3A', 0.3), 2, alpha=0.5) for k in range(int(H * 0.28 / 40))]   # parquet
    L.rect(0, H * 0.7, W, H * 0.725, '#F2ECDC', rough=0)   # skirting
    wx0, wy0, wx1, wy1 = W * 0.62, H * 0.12, W * 0.95, H * 0.42   # window
    L.rect(wx0 - 16, wy0 - 16, wx1 + 16, wy1 + 16, '#F2ECDC', grad=0.2, rough=0); L.rect(wx0, wy0, wx1, wy1, NIGHT, grad=0.4, light=(0, 1), rough=0)
    for (fx, fy, fr, c) in ((0.3, 0.35, 0.32, '#E84A6A'), (0.72, 0.3, 0.26, '#4AC4E8'), (0.5, 0.7, 0.2, '#E8C04A')): firework(L, wx0 + (wx1 - wx0) * fx, wy0 + (wy1 - wy0) * fy, (wx1 - wx0) * fr, c, rng, n=24)
    for k in range(9): bx = wx0 + k * (wx1 - wx0) / 8; L.rect(bx, wy1 - (wy1 - wy0) * rng.uniform(0.1, 0.3), bx + (wx1 - wx0) / 8, wy1, '#0E1424', rough=0)   # rooftops
    L.stroke([((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], '#F2ECDC', 10); L.stroke([(wx0, (wy0 + wy1) / 2), (wx1, (wy0 + wy1) / 2)], '#F2ECDC', 8)
    for d, xx in ((-1, wx0 - 30), (1, wx1 + 30)): L.poly([(xx - 40, wy0 - 40), (xx + 40, wy0 - 40), (xx + 30 * d + 20, wy1 + 80), (xx - 30, wy1 + 80)], '#C9302C', grad=0.35, light=(0.6, -0.8)); [L.stroke([(xx - 30 + k * 18, wy0 - 30), (xx - 34 + k * 20, wy1 + 70)], shade('#C9302C', 0.35), 3, alpha=0.6) for k in range(4)]   # curtains with folds
    L.stroke([(wx0 - 90, wy0 - 44), (wx1 + 90, wy0 - 44)], '#B8963A', 8)
    # TV on a sideboard
    tx0, ty0, tx1, ty1 = W * 0.06, H * 0.34, W * 0.48, H * 0.56
    L.rect(tx0 - 30, ty1 + 10, tx1 + 30, H * 0.71, '#6A4A30', grad=0.3, light=(0.6, -0.8), rough=0); [L.rect(tx0 - 10 + k * (tx1 - tx0 + 40) / 3, ty1 + 40, tx0 - 20 + (k + 1) * (tx1 - tx0 + 40) / 3, H * 0.69, shade('#6A4A30', 0.15), rough=0) for k in range(3)]   # sideboard doors
    L.rect(tx0, ty0, tx1, ty1, '#141418', rough=0); L.rect(tx0 + 10, ty0 + 10, tx1 - 10, ty1 - 10, '#1E2A4A', grad=0.4, light=(0, 1), rough=0)
    if tv_clock: big_clock2(L, (tx0 + tx1) / 2, (ty0 + ty1) / 2 - 10, (ty1 - ty0) * 0.3, rng, hour=11.98, lit=True); L.rect(tx0 + 10, ty1 - 50, tx1 - 10, ty1 - 10, '#C9302C', alpha=0.85, rough=0); [L.rect(tx0 + 30 + k * 30, ty1 - 38, tx0 + 50 + k * 30, ty1 - 22, '#FFFFFF', alpha=0.8, rough=0) for k in range(5)]   # broadcast ticker
    L.glow((tx0 + tx1) / 2, (ty0 + ty1) / 2, (tx1 - tx0) * 0.8, '#8AB0E8', 0.2)
    L.poly([(tx1 - 60, ty0 + 12), (tx1 - 12, ty0 + 12), (tx1 - 12, ty0 + 70)], '#FFFFFF', alpha=0.08, smooth=False)
    # plant
    px, py = W * 0.56, H * 0.71
    L.poly([(px - 40, py), (px - 50, py - 90), (px + 50, py - 90), (px + 40, py)], '#C86A4A', grad=0.3, light=(0.6, -0.8), smooth=False)
    for k in range(12): a = -2.8 + k * 0.22; L.poly(ell_pts(px + np.cos(a) * 90, py - 150 + np.sin(a) * 90, 60, 18, a, 12), rng.choice(['#4A7A3A', '#5A8A4A', '#3A6A30']), grad=0.3, light=(0.6, -0.8)); L.stroke([(px, py - 90), (px + np.cos(a) * 120, py - 150 + np.sin(a) * 110)], '#2E5A2A', 2, alpha=0.6)
    framed(L, W * 0.1, H * 0.12, 150, 190, rng); framed(L, W * 0.3, H * 0.16, 200, 130, rng, art='landscape')
    for k in range(16): gx = W * 0.02 + k * W * 0.06; gy = H * 0.05 + np.sin(k * 0.8) * 20 + 30; L.poly([(gx, gy), (gx + 22, gy + 40), (gx - 22, gy + 40)], ['#E84A6A', GOLD, '#4AC4E8', '#8AE84A'][k % 4], smooth=False)   # paper garland
    L.stroke([(0, H * 0.05 + 30), (W, H * 0.05 + 30)], '#6A5A4A', 2)
    L.glow(W * 0.1, H * 0.3, W * 0.5, '#FFD890', 0.25)   # lamp warmth
    L.rect(0, 0, W, H, '#1A1430', alpha=0.12, rough=0)
    for t in ('living room wallpaper', 'window with fireworks', 'TV showing the clock', 'sideboard', 'house plant', 'framed photos', 'paper garland', 'curtains', 'parquet floor'): L.tag(t)

def party_table(L, W, H, rng, eaten=0, bowl_x=None):
    """Table front edge: lace cloth with folds, a plate of twelve grapes, cava bottle in an ice bucket, flutes,
    turrón, polvorones, party poppers, confetti."""
    ty = H * 0.32
    L.rect(0, ty, W, H, '#F2ECDC', grad=0.25, light=(0.6, -0.8), rough=0)
    for k in range(9): xx = k * W / 8; L.stroke([(xx, ty + 40), (xx + 10, H)], shade('#F2ECDC', 0.2), 6, 14, alpha=0.4)   # cloth folds
    for k in range(int(W / 30)): L.ellipse(15 + k * 30, H * 0.7, 10, 10, shade('#F2ECDC', 0.12), alpha=0.6)   # lace edge
    L.rect(0, ty, W, ty + 10, light('#F2ECDC', 0.4), rough=0)
    bx = bowl_x or W * 0.38
    L.poly(ell_pts(bx, ty + 60, 190, 52, 0, 30), '#FFFFFF', grad=0.3, light=(0.6, -0.8)); L.poly(ell_pts(bx, ty + 56, 150, 38, 0, 30), '#F0EEE8', grad=0.2); L.stroke([(bx - 170, ty + 70), (bx + 170, ty + 70)], '#B8963A', 2, alpha=0.6)
    for k in range(12):
        if k < eaten: continue
        a = k * 2 * np.pi / 12; grape(L, bx + np.cos(a) * 95, ty + 50 + np.sin(a) * 22, 24, '#B8C85A', rng)
    for k, fx in enumerate((W * 0.7, W * 0.78)):   # cava flutes
        L.poly([(fx - 24, ty - 160), (fx + 24, ty - 160), (fx + 14, ty - 40), (fx - 14, ty - 40)], '#F2E6B0', alpha=0.7, smooth=False); L.stroke([(fx, ty - 40), (fx, ty + 10)], '#E8F0F0', 6, alpha=0.8); L.poly(ell_pts(fx, ty + 14, 30, 8, 0, 12), '#E8F0F0', alpha=0.8)
        L.stroke([(fx - 16, ty - 150), (fx - 10, ty - 60)], '#FFFFFF', 4, alpha=0.7); [L.ellipse(fx + rng.uniform(-10, 10), ty - rng.uniform(60, 150), 2.5, 2.5, '#FFFFFF', alpha=0.9) for _ in range(8)]
    kx = W * 0.9   # bottle in an ice bucket
    L.poly([(kx - 60, ty - 80), (kx + 60, ty - 80), (kx + 50, ty + 40), (kx - 50, ty + 40)], '#C8D0D8', grad=0.45, light=(0.6, -0.8), smooth=False)
    L.poly([(kx - 22, ty - 80), (kx - 22, ty - 210), (kx - 10, ty - 260), (kx + 10, ty - 260), (kx + 22, ty - 210), (kx + 22, ty - 80)], '#1E3A2A', grad=0.4, light=(0.6, -0.8), smooth=False)
    L.rect(kx - 12, ty - 300, kx + 12, ty - 255, GOLD, grad=0.3, rough=0); L.rect(kx - 22, ty - 190, kx + 22, ty - 130, '#F2ECDC', rough=0); L.stroke([(kx + 12, ty - 250), (kx + 14, ty - 100)], '#FFFFFF', 4, alpha=0.5)
    for _ in range(6): L.poly(ell_pts(kx + rng.uniform(-40, 40), ty - 80 + rng.uniform(-10, 6), 14, 10, rng.uniform(0, 3), 6), '#E8F4FF', alpha=0.85, smooth=False)   # ice
    L.rect(W * 0.06, ty + 10, W * 0.2, ty + 60, '#E8D8B0', grad=0.3, rough=0); [L.ellipse(W * 0.08 + k * 16, ty + 35, 6, 5, '#B8864A') for k in range(8)]; L.rect(W * 0.06, ty + 6, W * 0.2, ty + 14, '#F2E6C8', rough=0)   # turrón bar with almonds
    for k in range(3): L.poly(ell_pts(W * 0.24 + k * 44, ty + 90, 20, 16, 0, 12), '#F2ECE0', grad=0.3, light=(0.6, -0.8))   # polvorones
    for k in range(2): px = W * 0.55 + k * 70; L.poly([(px, ty + 120), (px + 60, ty + 100), (px + 64, ty + 120), (px + 4, ty + 140)], ['#E84A6A', '#4AC4E8'][k], grad=0.3, smooth=False)   # poppers
    for _ in range(60): x, y = rng.uniform(0, W), rng.uniform(ty, H * 0.65); L.rect(x, y, x + 10, y + 6, rng.choice([GOLD, '#E84A6A', '#4AC4E8', '#8AE84A']), rough=0)
    for t in ('twelve grapes on a plate', 'cava flutes', 'cava bottle in ice', 'lace tablecloth', 'turrón', 'polvorones', 'party poppers', 'confetti'): L.tag(t)

def dining_1890(L, W, H, rng):
    """1890s bourgeois dining room at midnight: damask wallpaper, oak wainscot, gas chandelier, mantel with clock and
    candles, family portrait, night window, sideboard with silver."""
    wallpaper(L, 0, 0, W, H * 0.62, '#7A2E2A', '#A84A3A', rng, 70)
    L.rect(0, H * 0.62, W, H, '#5A3A22', grad=0.3, light=(0.6, -0.8), rough=0)
    for k in range(int(W / 160) + 1): x = k * 160; L.rect(x + 14, H * 0.65, x + 146, H * 0.9, shade('#5A3A22', 0.15), grad=0.3, rough=0); L.stroke([(x + 14, H * 0.65), (x + 146, H * 0.65)], light('#5A3A22', 0.3), 3)   # panels
    L.rect(0, H * 0.6, W, H * 0.63, '#3A2414', rough=0)   # dado rail
    framed(L, W * 0.08, H * 0.12, 260, 330, rng, inner='#4A3A2A')
    wx0, wy0, wx1, wy1 = W * 0.68, H * 0.1, W * 0.92, H * 0.5
    L.rect(wx0 - 14, wy0 - 14, wx1 + 14, wy1 + 14, '#3A2414', rough=0); L.rect(wx0, wy0, wx1, wy1, NIGHT, grad=0.4, light=(0, 1), rough=0); L.ellipse(wx1 - 70, wy0 + 80, 30, 30, '#F6F2E0'); L.glow(wx1 - 70, wy0 + 80, 90, '#F6F2E0', 0.3)
    for k in range(3): L.stroke([(wx0 + (wx1 - wx0) * k / 2, wy0), (wx0 + (wx1 - wx0) * k / 2, wy1)], '#3A2414', 8); L.stroke([(wx0, wy0 + (wy1 - wy0) * (k + 1) / 4), (wx1, wy0 + (wy1 - wy0) * (k + 1) / 4)], '#3A2414', 6)
    for d, xx in ((-1, wx0 - 20), (1, wx1 + 20)): L.poly([(xx - 50, wy0 - 50), (xx + 50, wy0 - 50), (xx + 40, wy1 + 120), (xx - 45, wy1 + 120)], '#2E4A3A', grad=0.35, light=(0.6, -0.8)); [L.stroke([(xx - 40 + k * 22, wy0 - 40), (xx - 42 + k * 24, wy1 + 110)], shade('#2E4A3A', 0.35), 3, alpha=0.6) for k in range(4)]   # velvet drapes
    mx = W * 0.45   # mantel
    L.rect(mx - 230, H * 0.42, mx + 230, H * 0.62, '#E8DCC4', grad=0.3, light=(0.6, -0.8), rough=0); L.rect(mx - 150, H * 0.48, mx + 150, H * 0.62, '#1E140E', rough=0); L.glow(mx, H * 0.58, 160, '#FF9A40', 0.5)
    for k in range(5): L.poly([(mx - 100 + k * 50, H * 0.62), (mx - 85 + k * 50, H * 0.55 - rng.uniform(0, 20)), (mx - 70 + k * 50, H * 0.62)], ['#FF9A40', '#FFD060'][k % 2], smooth=True)   # fire
    L.rect(mx - 250, H * 0.4, mx + 250, H * 0.425, '#E8DCC4', rough=0)
    big_clock2(L, mx, H * 0.33, 60, rng, hour=11.97); L.rect(mx - 80, H * 0.33 + 55, mx + 80, H * 0.4, '#3A2414', grad=0.3, rough=0)   # mantel clock on its case
    for d in (-1, 1):
        cx = mx + d * 170; L.rect(cx - 8, H * 0.32, cx + 8, H * 0.4, '#F2ECDC', rough=0); L.poly([(cx - 6, H * 0.32), (cx, H * 0.29), (cx + 6, H * 0.32)], '#FFD060'); L.glow(cx, H * 0.31, 60, '#FFD890', 0.5)   # candles
    cx, cy = W * 0.5, H * 0.04   # gas chandelier
    L.stroke([(cx, 0), (cx, cy + 60)], '#B8963A', 6)
    for k in range(5): a = k / 4 - 0.5; L.stroke([(cx, cy + 60), (cx + a * 300, cy + 90), (cx + a * 340, cy + 70)], '#B8963A', 5); L.glow(cx + a * 340, cy + 60, 80, '#FFE2A0', 0.6); L.poly(ell_pts(cx + a * 340, cy + 55, 16, 20, 0, 10), '#FFF2C8', alpha=0.85)
    L.rect(0, 0, W, H, '#2A1A1A', alpha=0.15, rough=0)
    for t in ('1890s dining room', 'damask wallpaper', 'oak wainscot', 'gas chandelier', 'mantel clock', 'fireplace', 'candles', 'family portrait', 'night window', 'velvet drapes'): L.tag(t)

CONT = {
 'na': [(-168,66),(-140,70),(-95,72),(-80,63),(-62,58),(-55,50),(-66,44),(-76,35),(-81,25),(-90,29),(-97,26),(-97,19),(-88,15),(-83,9),(-78,8),(-85,12),(-92,15),(-105,20),(-112,30),(-118,34),(-124,40),(-125,48),(-135,58),(-150,60),(-165,62)],
 'gl': [(-50,82),(-20,82),(-20,70),(-42,60),(-55,68)],
 'sa': [(-78,8),(-60,10),(-50,0),(-35,-6),(-40,-22),(-48,-27),(-58,-38),(-65,-55),(-72,-50),(-73,-40),(-71,-18),(-81,-5),(-80,2)],
 'eu': [(-10,36),(-9,43),(-2,44),(-5,48),(2,51),(8,54),(10,58),(5,62),(15,69),(28,71),(40,67),(60,68),(60,45),(40,42),(28,41),(24,36),(14,38),(12,44),(3,42),(-5,36)],
 'af': [(-17,21),(-17,14),(-8,5),(5,5),(9,4),(12,-5),(13,-17),(18,-34),(26,-34),(35,-24),(40,-15),(40,-3),(51,11),(43,12),(35,30),(25,32),(10,37),(-6,36),(-10,30)],
 'as': [(60,68),(80,73),(110,77),(140,72),(180,68),(160,60),(140,52),(130,42),(122,40),(122,30),(110,20),(106,10),(100,13),(98,8),(92,22),(80,15),(77,8),(72,20),(60,25),(50,30),(48,30),(36,36),(28,41),(40,42),(60,45)],
 'au': [(114,-22),(122,-18),(130,-12),(137,-12),(142,-11),(146,-19),(153,-26),(150,-37),(140,-38),(132,-32),(115,-34)],
 'uk': [(-5,50),(1,51),(0,53),(-3,58),(-6,57)],
}
LANDCOL = {'na': '#6A9A4A', 'gl': '#E8EEF2', 'sa': '#5A9A4A', 'eu': '#7AA058', 'af': '#C0A460', 'as': '#7A9A50', 'au': '#C09A5A', 'uk': '#7AA058'}

def globe2(L, cx, cy, r, rng, lon0=-35, lat0=18):
    """Painted globe in orthographic projection: real continent outlines, ocean depth, coast highlights, deserts and
    forests, graticule, night-side terminator, atmosphere rim; gold markers where the grape custom is kept."""
    l0, p0 = np.radians(lon0), np.radians(lat0)
    def proj(lon, lat):
        lo, la = np.radians(lon), np.radians(lat)
        x = np.cos(la) * np.sin(lo - l0); y = np.cos(p0) * np.sin(la) - np.sin(p0) * np.cos(la) * np.cos(lo - l0)
        vis = np.sin(p0) * np.sin(la) + np.cos(p0) * np.cos(la) * np.cos(lo - l0)
        if vis < 0: n = np.hypot(x, y) + 1e-6; x, y = x / n, y / n
        return cx + x * r, cy - y * r, vis
    L.glow(cx, cy, r * 1.3, '#6AA8E8', 0.35)
    L.poly(ell_pts(cx, cy, r, r, 0, 60), '#2A5A8E', grad=0.45, light=(0.6, -0.8))
    L.poly(ell_pts(cx - r * 0.1, cy + r * 0.1, r * 0.8, r * 0.8, 0, 40), '#1E4A7A', alpha=0.35)   # deep ocean
    for k, pts in CONT.items():
        dense = []
        for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
            for t in np.linspace(0, 1, 4, endpoint=False): dense.append((a + (c - a) * t, b + (d - b) * t))
        P = [proj(lo, la) for lo, la in dense]
        if max(p[2] for p in P) <= 0: continue
        Q = [(p[0], p[1]) for p in P]
        col = LANDCOL[k]; L.poly(Q, col, grad=0.3, light=(0.6, -0.8))
        L.stroke(Q + [Q[0]], light(col, 0.4), r * 0.006, alpha=0.6); L.stroke(Q + [Q[0]], '#BFE0FF', r * 0.012, alpha=0.18)   # coast + shallow water
    for (lo, la, rr, c) in ((10, 23, 14, '#E0C080'), (-62, -8, 12, '#3A7A3A'), (20, 0, 9, '#3A7A3A'), (-105, 40, 8, '#B89A6A')):   # Sahara, Amazon, Congo, Rockies
        x, y, v = proj(lo, la)
        if v > 0: L.poly(ell_pts(x, y, r * rr / 100, r * rr / 160, 0, 14, 0.2, rng), c, alpha=0.6)
    for k in range(-4, 5):   # meridians
        pts = [proj(lon0 + k * 30, la) for la in range(-90, 91, 10)]; L.stroke([(p[0], p[1]) for p in pts if p[2] > 0], '#E8F0FF', r * 0.004, alpha=0.25)
    for la in (-60, -30, 0, 30, 60):
        pts = [proj(lo, la) for lo in range(-180, 181, 10)]; vis = [(p[0], p[1]) for p in pts if p[2] > 0]
        if len(vis) > 2: L.stroke(vis, '#E8F0FF', r * 0.004, alpha=0.25)
    L.poly([(cx + np.cos(a) * r, cy + np.sin(a) * r) for a in np.linspace(np.pi * 0.35, np.pi * 1.35, 30)] + [(cx + np.cos(a) * r * 0.55 - r * 0.25, cy + np.sin(a) * r * 0.9) for a in np.linspace(np.pi * 1.35, np.pi * 0.35, 30)], '#0E1A3A', alpha=0.4)   # night side
    for _ in range(40):   # city lights on the night side
        x, y, v = proj(rng.uniform(-110, 30), rng.uniform(-30, 55))
        if v > 0 and x < cx - r * 0.2: L.ellipse(x, y, r * 0.006, r * 0.006, '#FFE2A0', alpha=0.8)
    L.stroke([(cx + np.cos(a) * r, cy + np.sin(a) * r) for a in np.linspace(-1.9, 0.6, 30)], '#BFE0FF', r * 0.03, r * 0.01, alpha=0.6)
    for (lo, la) in ((-4, 40), (-99, 19), (-76, -12), (-66, 18), (-58, -34)):   # Spain, Mexico, Peru, Puerto Rico, Uruguay
        x, y, v = proj(lo, la)
        if v > 0: L.glow(x, y, r * 0.1, GOLD, 0.7); L.ellipse(x, y, r * 0.022, r * 0.022, '#FFF2C0')
    L.poly(ell_pts(cx + r * 0.1, cy - r * 0.62, r * 0.2, r * 0.07, -0.3, 16), '#FFFFFF', alpha=0.16)
    outline(L, ell_pts(cx, cy, r, r, 0, 60), r * 0.01, alpha=0.6)
    L.tag('a globe'); L.tag('lit cities')
