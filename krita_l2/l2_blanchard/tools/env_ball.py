"""Blanchard's balloon (9 Jan 1793) environment library, Level-2. Philadelphia on a clear January morning: red-brick
Georgian rows with white trim and dormers, the Christ Church steeple, the stone Walnut Street Jail with its cupola and
yard wall, rooftop crowds; the yellow silk balloon in its cord net with a blue, gilded car and flags; the frozen
Delaware with ice floes; the oak at Deptford in winter fields; and (1785) the white cliffs of Dover. Palette: brick
red, Georgian white, January blue sky, silk yellow and gold, car blue, river ice, winter field ochres."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
BRICK, BRICK_D = '#A84A34', '#6A2C20'
TRIM = '#F2EEE4'
SILK, SILK_D = '#F2C84A', '#C8962A'
CAR = '#2E4A8A'
ICE = '#E8F0F4'


def sky(L, W, y1, rng, mode='clear'):
    top, bot = {'clear': ('#5A90D0', '#E8F0F4'), 'high': ('#3A70C0', '#C8E0F4'), 'sea': ('#7AA8D8', '#F0F2F0')}[mode]
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix(top, bot, (k / 79) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    for _ in range(7):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.6), rng.uniform(160, 340)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy - rng.uniform(0, w * 0.12), w * 0.22, w * 0.1, 0, 14, 0.15, rng), '#FFFFFF', grad=0.35, light=LT, alpha=0.85)
    L.tag('January sky'); L.tag('clouds')


def georgian_row(L, x0, x1, base, h, rng, crowd=True):
    W = x1 - x0; x = x0
    while x < x1:
        w = rng.uniform(140, 200); hh = h * rng.uniform(0.85, 1.1)
        L.rect(x, base - hh, x + w, base, mix(BRICK, '#C87A5A', rng.uniform(0, 0.4)), grad=0.25, light=LT, rough=0)
        for k in range(int(hh / 12)): L.stroke([(x, base - k * 12), (x + w, base - k * 12)], BRICK_D, 1, alpha=0.2, smooth=False)
        for j in range(3):
            for i in range(3):
                wx, wy = x + 20 + i * (w - 40) / 3, base - hh + 30 + j * hh * 0.3
                L.rect(wx, wy, wx + 26, wy + hh * 0.18, '#3A4250', rough=0); L.rect(wx - 3, wy - 6, wx + 29, wy, TRIM, rough=0)
                L.stroke([(wx + 13, wy), (wx + 13, wy + hh * 0.18)], TRIM, 2, smooth=False); L.stroke([(wx, wy + hh * 0.09), (wx + 26, wy + hh * 0.09)], TRIM, 2, smooth=False)
        L.poly([(x - 4, base - hh), (x + w + 4, base - hh), (x + w - 20, base - hh - 60), (x + 20, base - hh - 60)], '#4A4A54', smooth=False)
        L.rect(x + w * 0.4, base - hh - 50, x + w * 0.4 + 30, base - hh - 10, TRIM, rough=0); L.rect(x + w * 0.8, base - hh - 90, x + w * 0.8 + 20, base - hh - 40, BRICK_D, rough=0)
        L.rect(x - 2, base - hh - 4, x + w + 2, base - hh + 4, TRIM, rough=0)
        if crowd and rng.random() < 0.6:
            for _ in range(rng.integers(2, 6)): px = x + rng.uniform(20, w - 20); L.ellipse(px, base - hh - 56, 6, 7, '#3A2A22'); L.poly(ell_pts(px, base - hh - 44, 7, 10, 0, 8), rng.choice(['#2A3A6A', '#6A2A22', '#3A3A3A']))
        x += w
    L.tag('Georgian brick rows'); L.tag('white sash windows'); L.tag('dormers'); L.tag('people on the rooftops')


def steeple(L, x, base, h):
    L.rect(x - 40, base - h * 0.45, x + 40, base, BRICK, grad=0.3, light=LT, rough=0); L.rect(x - 30, base - h * 0.62, x + 30, base - h * 0.45, TRIM, rough=0)
    L.rect(x - 22, base - h * 0.74, x + 22, base - h * 0.62, TRIM, rough=0); L.poly([(x - 16, base - h * 0.74), (x, base - h), (x + 16, base - h * 0.74)], TRIM, grad=0.3, light=LT, smooth=False)
    L.poly(ell_pts(x, base - h * 0.54, 12, 22, 0, 10), '#3A4250'); L.ellipse(x, base - h * 0.35, 18, 18, '#F4F0E0'); L.tag('Christ Church steeple')


def jail(L, x0, x1, base, h, rng):
    """The Walnut Street Jail (1770s): long rubble-stone block, rows of small barred windows, a central pediment and
    a little cupola; a high yard wall in front."""
    W = x1 - x0; cx = (x0 + x1) / 2
    L.rect(x0, base - h, x1, base, '#B8AA90', grad=0.3, light=LT, rough=0)
    for _ in range(int(W * h / 600)): L.ellipse(rng.uniform(x0, x1), rng.uniform(base - h, base), rng.uniform(4, 10), rng.uniform(3, 6), rng.choice(['#A8987C', '#C8BCA4', '#988A70']), alpha=0.6)
    for j in range(3):
        for i in range(int(W / 50)):
            wx = x0 + 20 + i * 50; wy = base - h + 30 + j * h * 0.28
            L.rect(wx, wy, wx + 20, wy + 30, '#2A2A30', rough=0); [L.stroke([(wx + 5 + k * 5, wy), (wx + 5 + k * 5, wy + 30)], '#8A8A90', 1.5, smooth=False) for k in range(3)]
    L.tag('rubble-stone jail'); L.tag('barred windows')
    L.poly([(cx - 120, base - h), (cx, base - h - 70), (cx + 120, base - h)], '#C8BCA4', grad=0.3, light=LT, smooth=False)
    L.poly([(x0 - 6, base - h), (x1 + 6, base - h), (x1 - 30, base - h - 50), (x0 + 30, base - h - 50)], '#5A5A64', smooth=False)
    L.rect(cx - 24, base - h - 130, cx + 24, base - h - 60, TRIM, rough=0); L.poly(ell_pts(cx, base - h - 132, 28, 26, 0, 16), '#5A7A6A'); L.stroke([(cx, base - h - 158), (cx, base - h - 190)], '#3A3A3A', 3)
    L.tag('jail cupola'); L.tag('pediment')


def yard_wall(L, x0, x1, base, h, rng):
    L.rect(x0, base - h, x1, base, '#A8987C', grad=0.3, light=LT, rough=0)
    for _ in range(int((x1 - x0) * h / 500)): L.ellipse(rng.uniform(x0, x1), rng.uniform(base - h, base), rng.uniform(4, 10), rng.uniform(3, 6), rng.choice(['#988A70', '#B8AA90']), alpha=0.6)
    L.rect(x0 - 4, base - h - 10, x1 + 4, base - h, '#C8BCA4', rough=0); L.tag('high yard wall')


def balloon(L, cx, cy, r, rng, car=True, pilot=None, slack=0.0, flags=True):
    """Blanchard's hydrogen balloon: yellow silk gores, a cord net gathered to a ring, the blue-and-gold car below."""
    sq = 1 - slack * 0.4
    L.poly(ell_pts(cx, cy, r, r * 1.05 * sq, 0, 48), SILK, grad=0.55, light=LT)
    for k in range(9):
        a = -1.2 + k * 0.3; L.stroke([(cx + np.sin(a + t * 0.0) * r * np.cos(t) * 0.98, cy + np.sin(t) * r * 1.03 * sq) for t in np.linspace(-1.5, 1.5, 20)] if False else [(cx + r * np.sin(a) * np.cos(t), cy - r * 1.05 * sq * np.sin(t)) for t in np.linspace(-1.5, 1.5, 20)], SILK_D, max(1.5, r * 0.01), alpha=0.6)
    L.tag('yellow silk gores')
    for k in range(7):
        a = -1.0 + k * 0.33; L.stroke([(cx + r * np.sin(a) * np.cos(t) * 1.01, cy - r * 1.06 * sq * np.sin(t)) for t in np.linspace(-0.3, 1.4, 12)] + [(cx + (k - 3) * r * 0.04, cy + r * 1.4)], '#8A7A5A', max(1, r * 0.006), alpha=0.7)
    for j in range(4): L.stroke([(cx + r * np.cos(a) * (0.3 + j * 0.2), cy - r * sq * (0.6 - j * 0.35) * 1.0) for a in np.linspace(-1.4, 1.4, 20)], '#8A7A5A', max(1, r * 0.005), alpha=0.5)
    L.tag('cord net')
    L.poly([(cx - r * 0.35, cy + r * 0.92 * sq), (cx + r * 0.35, cy + r * 0.92 * sq), (cx + r * 0.1, cy + r * 1.25), (cx - r * 0.1, cy + r * 1.25)], SILK_D, smooth=False); L.tag('appendix sleeve')
    L.poly(ell_pts(cx - r * 0.35, cy - r * 0.45, r * 0.25, r * 0.35, -0.4, 16), '#FFFFFF', alpha=0.25)
    outline(L, ell_pts(cx, cy, r, r * 1.05 * sq, 0, 48), max(2, r * 0.012), INK, 0.6)
    if car:
        cyc = cy + r * 1.55; cw = r * 0.42
        for d in (-1, 1): L.stroke([(cx + d * r * 0.1, cy + r * 1.3), (cx + d * cw * 0.5, cyc - r * 0.08)], '#6A5A3A', max(1.5, r * 0.008))
        if pilot: pilot(L, cx, cyc - r * 0.05, r * 0.32)
        L.poly([(cx - cw * 0.55, cyc - r * 0.08), (cx + cw * 0.55, cyc - r * 0.08), (cx + cw * 0.45, cyc + r * 0.1), (cx - cw * 0.45, cyc + r * 0.1)], CAR, grad=0.4, light=LT, smooth=False)
        L.stroke([(cx - cw * 0.55, cyc - r * 0.08), (cx + cw * 0.55, cyc - r * 0.08)], '#E8C04A', max(2, r * 0.02)); [L.ellipse(cx + k * cw * 0.2, cyc + r * 0.01, r * 0.015, r * 0.015, '#E8C04A') for k in range(-2, 3)]
        L.tag('blue and gilt car')
        if flags:
            for d, col in ((-1, '#B8302C'), (1, '#F4F0E8')):
                fx = cx + d * cw * 0.55; L.stroke([(fx, cyc - r * 0.08), (fx + d * r * 0.05, cyc - r * 0.35)], '#3A3A3A', 2)
                L.poly([(fx + d * r * 0.05, cyc - r * 0.35), (fx + d * r * 0.25, cyc - r * 0.3), (fx + d * r * 0.05, cyc - r * 0.24)], col, smooth=False)
            L.tag('flags of France and America')


def blanchard_tiny(L, x, y, s):
    """Blanchard in the car: a small figure in a blue coat with a cocked hat, waving."""
    L.poly(ell_pts(x, y - s * 0.3, s * 0.14, s * 0.25, 0, 10), '#2A3A6A'); L.ellipse(x, y - s * 0.62, s * 0.09, s * 0.1, '#EEBC9C')
    L.poly([(x - s * 0.16, y - s * 0.7), (x, y - s * 0.82), (x + s * 0.16, y - s * 0.7), (x, y - s * 0.66)], '#1A1A20', smooth=False)
    L.stroke([(x + s * 0.1, y - s * 0.45), (x + s * 0.28, y - s * 0.8)], '#2A3A6A', s * 0.06); L.poly([(x + s * 0.28, y - s * 0.8), (x + s * 0.4, y - s * 0.9), (x + s * 0.34, y - s * 0.76)], '#F4F0E8', smooth=False)


def delaware(L, W, y, H, rng):
    for k in range(50): L.rect(-20, y + (H - y) * k / 50, W + 20, y + (H - y) * (k + 1) / 50 + 3, mix('#7AA0B8', '#3A5A70', k / 49), rough=0)
    for _ in range(60):
        t = rng.uniform(0, 1) ** 0.7; yy = y + (H - y) * t; ww = 20 + 120 * t
        L.poly(ell_pts(rng.uniform(0, W), yy, ww, ww * 0.18, rng.uniform(-0.2, 0.2), 10, 0.3, rng), ICE, grad=0.3, light=LT, alpha=0.9)
    L.tag('the Delaware River'); L.tag('ice floes')


def nj_fields(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#B8A070', rough=0, grad=0.3)
    for k in range(12): L.stroke([(-20, y + 20 + k * (H - y) / 12), (W + 20, y + 10 + k * (H - y) / 12)], '#8A7A50', 3, alpha=0.5)
    L.tag('winter stubble fields')
    for _ in range(60): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(10, 30), rng.uniform(4, 8), '#F0F4F6', alpha=0.7)
    L.tag('frost patches')
    L.stroke([(-20, y + 40), (W + 20, y + 30)], '#6A5038', 4); [L.stroke([(x, y + 10), (x + 4, y + 50)], '#6A5038', 4) for x in range(0, W, 80)]; L.tag('split-rail fence')


def oak(L, x, base, h, rng):
    L.poly([(x - h * 0.05, base), (x - h * 0.03, base - h * 0.45), (x + h * 0.03, base - h * 0.45), (x + h * 0.06, base)], '#4A3A2E', grad=0.4, light=LT)
    def br(px, py, a, l, w, d):
        if d == 0 or l < 6: return
        ex, ey = px + np.cos(a) * l, py + np.sin(a) * l; L.stroke([(px, py), (ex, ey)], '#4A3A2E', w)
        for da in (-0.55, 0.45): br(ex, ey, a + da + rng.uniform(-0.3, 0.3), l * 0.7, w * 0.62, d - 1)
    for a in (-2.6, -2.0, -1.4, -0.9, -0.4): br(x, base - h * 0.42, a, h * 0.28, h * 0.035, 6)
    for _ in range(40): L.ellipse(x + rng.uniform(-h * 0.5, h * 0.5), base - h * rng.uniform(0.5, 0.95), 6, 4, '#8A6A3A', alpha=0.7)
    L.tag('the Deptford oak'); L.tag('last brown oak leaves')


def farmhouse(L, x, base, s, rng):
    L.rect(x - s, base - s * 0.8, x + s, base, '#E8E0D0', grad=0.3, light=LT, rough=0); L.poly([(x - s * 1.1, base - s * 0.8), (x, base - s * 1.4), (x + s * 1.1, base - s * 0.8)], '#5A4A44', smooth=False)
    for dx in (-0.6, 0.0, 0.6): L.rect(x + dx * s - s * 0.12, base - s * 0.6, x + dx * s + s * 0.12, base - s * 0.3, '#3A4250', rough=0)
    L.rect(x + s * 0.6, base - s * 1.5, x + s * 0.8, base - s * 1.1, '#8A5A4A', rough=0); L.poly(ell_pts(x + s * 0.7, base - s * 1.7, s * 0.2, s * 0.12, 0, 10), '#E8E8E8', alpha=0.6)
    L.tag('New Jersey farmhouse'); L.tag('chimney smoke')


def cliffs(L, W, y, H, rng):
    """The white cliffs of Dover, 1785: chalk faces with flint bands, green turf on top, the Channel below."""
    for k in range(50): L.rect(-20, y + (H - y) * k / 50, W + 20, y + (H - y) * (k + 1) / 50 + 3, mix('#7AB0C0', '#2A5A70', k / 49), rough=0)
    L.tag('the English Channel')
    top = [(x, y + 40 * np.sin(x / 140) + 20) for x in np.linspace(-20, W * 0.55, 16)]
    L.poly(top + [(W * 0.6, y + (H - y) * 0.42), (-20, y + (H - y) * 0.42)], '#F4F0E4', grad=0.35, light=LT)
    for k in range(8): L.stroke([(-20, y + 60 + k * 30), (W * 0.55, y + 50 + k * 32)], '#C8C4B8', 2, alpha=0.5)
    L.poly(top + [(W * 0.55, y - 10), (-20, y - 10)], '#6A9A4A', grad=0.3, light=LT); L.tag('white chalk cliffs'); L.tag('flint bands'); L.tag('cliff-top turf')
    for _ in range(80): t = rng.uniform(0, 1); L.stroke([(W * (0.55 + t * 0.4), y + (H - y) * (0.45 + t * 0.4)), (W * (0.57 + t * 0.4), y + (H - y) * (0.45 + t * 0.4))], '#FFFFFF', 2, alpha=0.6)
    L.tag('whitecaps')
