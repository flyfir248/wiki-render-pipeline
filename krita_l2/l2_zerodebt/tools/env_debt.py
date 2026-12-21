"""Zero national debt (8 Jan 1835) environment library, Level-2. Washington in January 1835: the President's House with
its new north portico, muddy Pennsylvania Avenue, carriages, gas-less oil lamps, bare elms; the Capitol with its low
copper-sheathed Bulfinch dome; the Treasury ledger room (tall desks, ledgers, strongboxes, scales, coin stacks); a
state 'pet' bank on a brick street; the Panic of 1837 (shuttered shops, notices, worthless notes). Palette: whitewashed
sandstone, brick reds, winter greys, ledger cream and green baize, gold and silver coin, ink black."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
WHITE, WHITE_D = '#F0ECE2', '#B8B0A0'
BRICK, BRICK_D = '#A8503A', '#6A3024'
BAIZE = '#2E5A3A'
LEDGER = '#EEE4C8'
GOLD, SILVER = '#E0B84A', '#C8CCD0'
INKC = '#1E1A16'


def sky(L, W, y1, rng, mode='winter'):
    top, bot = {'winter': ('#7A90A8', '#E4E2DC'), 'sunset': ('#4A4A7A', '#F0A878'), 'grey': ('#8A9098', '#D8D4CC')}[mode]
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix(top, bot, (k / 79) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    for _ in range(7):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.55), rng.uniform(160, 340)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.22, w * 0.08, 0, 14, 0.15, rng), '#F4F0EA' if mode != 'sunset' else '#F8C0A0', grad=0.3, light=LT, alpha=0.75)
    L.tag('winter sky' if mode != 'sunset' else 'sunset sky'); L.tag('clouds')


def elm(L, x, base, h, rng, col='#4A3E36'):
    L.stroke([(x, base), (x + rng.uniform(-8, 8), base - h * 0.55)], col, h * 0.05)
    def br(px, py, a, l, w, d):
        if d == 0 or l < 6: return
        ex, ey = px + np.cos(a) * l, py + np.sin(a) * l; L.stroke([(px, py), (ex, ey)], col, w)
        for da in (-0.4, 0.35): br(ex, ey, a + da + rng.uniform(-0.2, 0.2), l * 0.72, w * 0.65, d - 1)
    for a in (-2.4, -1.9, -1.2, -0.7): br(x, base - h * 0.5, a, h * 0.26, h * 0.022, 5)
    L.tag('bare elms')


def presidents_house(L, cx, base, w, rng, snow=True):
    """The President's House, north front, 1835: whitewashed sandstone, two storeys, pedimented windows, the
    Ionic north portico (1829), balustraded roof, chimneys, lamp on an iron arch over the steps."""
    h = w * 0.36; x0, x1 = cx - w / 2, cx + w / 2
    L.rect(x0, base - h, x1, base, WHITE, grad=0.25, light=LT, rough=0)
    for k in range(int(h / 14)): L.stroke([(x0, base - k * 14), (x1, base - k * 14)], WHITE_D, 1, alpha=0.25, smooth=False)
    n = 11
    for i in range(n):
        wx = x0 + w * (i + 0.5) / n
        if abs(wx - cx) < w * 0.14: continue
        for fy in (base - h * 0.12, base - h * 0.58):
            L.rect(wx - w * 0.018, fy - h * 0.28, wx + w * 0.018, fy, '#3A4250', rough=0); L.rect(wx - w * 0.018, fy - h * 0.15, wx + w * 0.018, fy - h * 0.14, WHITE, rough=0)
            if fy < base - h * 0.3: L.poly([(wx - w * 0.026, fy - h * 0.29), (wx, fy - h * 0.36), (wx + w * 0.026, fy - h * 0.29)], WHITE_D, smooth=False)
            else: L.poly(ell_pts(wx, fy - h * 0.3, w * 0.024, h * 0.04, 0, 10), WHITE_D)
    L.tag('pedimented windows')
    L.rect(x0 - 8, base - h - 18, x1 + 8, base - h, WHITE_D, rough=0); [L.rect(x0 + k * w / 60, base - h - 46, x0 + k * w / 60 + w / 160, base - h - 18, WHITE, rough=0) for k in range(60)]
    L.rect(x0 - 8, base - h - 54, x1 + 8, base - h - 44, WHITE_D, rough=0); L.tag('roof balustrade')
    for k in range(4): chx = x0 + w * (0.15 + k * 0.23); L.rect(chx, base - h - 100, chx + w * 0.025, base - h - 44, '#C8BCA8', rough=0)
    L.tag('chimneys')
    pw = w * 0.26
    L.rect(cx - pw / 2, base - h - 10, cx + pw / 2, base - h + 10, WHITE_D, rough=0)
    for k in range(4):
        px = cx - pw / 2 + pw * (k + 0.5) / 4; L.rect(px - w * 0.012, base - h + 10, px + w * 0.012, base, '#F8F4EC', grad=0.4, light=LT, rough=0); L.poly(ell_pts(px, base - h + 12, w * 0.018, h * 0.03, 0, 10), WHITE_D)
    L.poly([(cx - pw / 2 - 10, base - h - 10), (cx, base - h - w * 0.09), (cx + pw / 2 + 10, base - h - 10)], WHITE, grad=0.3, light=LT, smooth=False); L.poly(ell_pts(cx, base - h - w * 0.04, w * 0.02, h * 0.04, 0, 10), WHITE_D)
    L.tag('Ionic north portico'); L.tag('pediment')
    L.rect(cx - w * 0.03, base - h * 0.4, cx + w * 0.03, base, '#3A2A22', rough=0); L.poly(ell_pts(cx, base - h * 0.4, w * 0.03, h * 0.06, 0, 12), '#E8C870', alpha=0.8); L.tag('front door with fanlight')
    L.stroke([(cx - w * 0.05, base - h * 0.45), (cx, base - h * 0.6), (cx + w * 0.05, base - h * 0.45)], '#2A2A2E', 3); L.poly(ell_pts(cx, base - h * 0.57, 8, 12, 0, 10), '#FFD88A'); L.tag('iron lamp arch')
    for k in range(5): L.rect(cx - pw / 2 - k * 10, base + k * 6, cx + pw / 2 + k * 10, base + k * 6 + 6, '#E8E2D6', rough=0)
    L.tag('portico steps')
    if snow:
        for x in np.linspace(x0, x1, 40): L.ellipse(x + rng.uniform(-10, 10), base - h - 56, rng.uniform(10, 20), 5, '#FFFFFF', alpha=0.9)
        L.tag('snow on the roof')
    flag(L, cx, base - h - w * 0.09, w * 0.14, rng)


def flag(L, x, y, h, rng, t=0.0):
    """US flag of 1835 (24 stars), on a pole."""
    L.stroke([(x, y), (x, y - h)], '#3A3A3A', 3); fw, fh = h * 0.6, h * 0.34
    for k in range(13):
        yy = y - h + k * fh / 13; wave = lambda u: 6 * np.sin(u * 5 + t * 4)
        L.poly([(x + u * fw, yy + wave(u)) for u in np.linspace(0, 1, 8)] + [(x + u * fw, yy + fh / 13 + wave(u)) for u in np.linspace(1, 0, 8)], '#B8302C' if k % 2 == 0 else '#F4F0E8', smooth=False)
    L.poly([(x, y - h), (x + fw * 0.42, y - h + wave(0.4)), (x + fw * 0.42, y - h + fh * 0.54), (x, y - h + fh * 0.54)], '#2A3A6A', smooth=False)
    for k in range(24): L.ellipse(x + fw * 0.04 + (k % 6) * fw * 0.065, y - h + fh * 0.05 + (k // 6) * fh * 0.12, 1.5, 1.5, '#FFFFFF')
    L.tag('24-star flag')


def avenue(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#7A6A5A', rough=0, grad=0.3)
    for _ in range(200): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(10, 40), rng.uniform(3, 9), rng.choice(['#5A4A3A', '#8A7A6A', '#E8EEF2']), alpha=0.6)
    for k in range(4): L.stroke([(W * (0.3 + k * 0.1), y), (W * (0.1 + k * 0.25), H)], '#5A4A3A', 6, alpha=0.4)
    L.tag('muddy Pennsylvania Avenue'); L.tag('wheel ruts'); L.tag('slush')


def carriage(L, x, base, s, rng, f=1, col='#2A2A34'):
    L.ellipse(x - f * s * 0.95, base - s * 0.75, s * 0.5, s * 0.25, rng.choice(['#5A3A2A', '#2A1E1A', '#E8E0D0']), grad=0.4, light=LT)
    for k in (-0.3, -0.1, 0.15, 0.35): L.stroke([(x - f * s * (0.95 + k), base - s * 0.6), (x - f * s * (0.95 + k), base)], '#2A1E18', s * 0.07)
    L.poly([(x - s * 0.5, base - s * 0.4), (x - s * 0.4, base - s * 1.05), (x + s * 0.5, base - s * 1.05), (x + s * 0.6, base - s * 0.4)], col, grad=0.35, light=LT, smooth=False)
    L.rect(x - s * 0.3, base - s * 0.95, x + s * 0.3, base - s * 0.6, '#8A9AAA', alpha=0.7, rough=0)
    for wx in (x - s * 0.35, x + s * 0.45): L.stroke([(wx + np.cos(a) * s * 0.32, base - s * 0.32 + np.sin(a) * s * 0.32) for a in np.linspace(0, 6.3, 24)], '#C8302C', s * 0.04)
    L.ellipse(x - f * s * 0.45, base - s * 1.2, s * 0.1, s * 0.14, '#2A2A30'); L.rect(x - f * s * 0.45 - s * 0.09, base - s * 1.45, x - f * s * 0.45 + s * 0.09, base - s * 1.32, '#1A1A1E', rough=0)
    L.tag('carriage and coachman')


def oil_lamp(L, x, base, h):
    L.rect(x - 5, base - h, x + 5, base, '#2A2A2E', rough=0); L.poly([(x - 16, base - h), (x + 16, base - h), (x + 12, base - h - 40), (x - 12, base - h - 40)], '#F8E0A0', smooth=False)
    L.poly([(x - 20, base - h - 40), (x + 20, base - h - 40), (x, base - h - 58)], '#2A2A2E', smooth=False); L.tag('oil street lamp')


def capitol(L, cx, base, w, rng, mode='sunset'):
    """The Capitol in 1835: two wings and the centre with a low copper-sheathed wooden dome (Bulfinch), a portico."""
    h = w * 0.22; c = WHITE if mode != 'sunset' else '#F4D8C0'
    L.rect(cx - w / 2, base - h, cx + w / 2, base, c, grad=0.3, light=LT, rough=0)
    for i in range(24): wx = cx - w / 2 + w * (i + 0.5) / 24; L.rect(wx - 5, base - h * 0.8, wx + 5, base - h * 0.2, '#5A6070' if mode != 'sunset' else '#FFD88A', rough=0)
    L.rect(cx - w * 0.14, base - h * 1.25, cx + w * 0.14, base, c, rough=0)
    for k in range(8): px = cx - w * 0.12 + k * w * 0.034; L.rect(px - 4, base - h * 1.15, px + 4, base - h * 0.1, '#FFFFFF', rough=0)
    L.poly([(cx - w * 0.15, base - h * 1.25), (cx, base - h * 1.55), (cx + w * 0.15, base - h * 1.25)], c, grad=0.3, light=LT, smooth=False)
    L.poly([(cx + np.cos(a) * w * 0.12, base - h * 1.5 - np.sin(a) * w * 0.07) for a in np.linspace(0, np.pi, 20)], '#5A8A7A', grad=0.4, light=LT)
    L.rect(cx - 10, base - h * 1.5 - w * 0.09, cx + 10, base - h * 1.5 - w * 0.06, '#5A8A7A', rough=0)
    for d in (-1, 1): L.poly([(cx + d * w * 0.36 + np.cos(a) * w * 0.06, base - h - np.sin(a) * w * 0.035) for a in np.linspace(0, np.pi, 14)], '#5A8A7A')
    L.tag('the Capitol, Bulfinch dome'); L.tag('Capitol wings'); L.tag('Capitol portico')
    for k in range(8): L.rect(cx - w * 0.2 - k * 12, base + k * 8, cx + w * 0.2 + k * 12, base + k * 8 + 8, '#E8E2D6', rough=0)
    L.tag('Capitol steps')


def ledger_room(L, W, H, rng):
    """The Treasury's register room: tall windows, standing desks, shelves of ledgers, a clock, a strongroom door."""
    L.rect(0, 0, W, H, '#C8B898', grad=0.3, light=LT, rough=0); L.rect(0, H * 0.62, W, H, '#6A4A30', rough=0); L.tag('plastered walls'); L.tag('plank floor')
    for k in range(2):
        wx = W * (0.12 + k * 0.32); L.rect(wx, H * 0.08, wx + W * 0.16, H * 0.5, '#D8E4EC', rough=0); [L.stroke([(wx + W * 0.16 * j / 3, H * 0.08), (wx + W * 0.16 * j / 3, H * 0.5)], '#E8E0D0', 4, smooth=False) for j in range(1, 3)]
        [L.stroke([(wx, H * (0.08 + j * 0.07)), (wx + W * 0.16, H * (0.08 + j * 0.07))], '#E8E0D0', 4, smooth=False) for j in range(1, 6)]
        L.poly([(wx, H * 0.5), (wx + W * 0.16, H * 0.5), (wx + W * 0.24, H * 0.62), (wx + W * 0.06, H * 0.62)], '#FFF4D8', alpha=0.25, smooth=False)
    L.tag('tall sash windows'); L.tag('window light on the floor')
    bx = W * 0.72
    for r in range(6):
        y = H * (0.06 + r * 0.09); L.rect(bx, y + H * 0.08, bx + W * 0.26, y + H * 0.09, '#5A3A22', rough=0); x = bx + 4
        while x < bx + W * 0.25:
            ww = rng.uniform(16, 28); hh = H * rng.uniform(0.06, 0.075); L.rect(x, y + H * 0.08 - hh, x + ww, y + H * 0.08, rng.choice(['#3A5A3A', '#5A2A22', '#2A3A5A', '#6A4A2A']), rough=0); L.rect(x + 2, y + H * 0.08 - hh * 0.7, x + ww - 2, y + H * 0.08 - hh * 0.6, '#E8DCC0', rough=0); x += ww + 2
    L.tag('shelves of ledgers'); L.tag('labelled spines')
    L.ellipse(W * 0.6, H * 0.14, 34, 34, '#F4ECD8'); outline(L, ell_pts(W * 0.6, H * 0.14, 34, 34, 0, 20), 3, '#5A3A22', 0.9); L.stroke([(W * 0.6, H * 0.14), (W * 0.6, H * 0.12)], INKC, 2); L.tag('wall clock')
    L.rect(W * 0.04, H * 0.3, W * 0.1, H * 0.62, '#4A4A50', grad=0.3, light=LT, rough=0); [L.ellipse(W * 0.07, H * (0.36 + k * 0.08), 6, 6, '#8A8A90') for k in range(3)]; L.tag('iron strongroom door')


def standing_desk(L, x, base, s, rng):
    L.poly([(x - s * 0.6, base - s), (x + s * 0.6, base - s * 1.15), (x + s * 0.6, base - s * 1.05), (x - s * 0.6, base - s * 0.92)], '#7A5236', grad=0.3, light=LT, smooth=False)
    for dx in (-0.5, 0.5): L.stroke([(x + dx * s, base - s * 0.95), (x + dx * s, base)], '#5A3A22', s * 0.06)
    L.poly([(x - s * 0.45, base - s * 1.02), (x + s * 0.4, base - s * 1.12), (x + s * 0.42, base - s * 1.04), (x - s * 0.43, base - s * 0.95)], LEDGER, smooth=False)
    L.stroke([(x + s * 0.5, base - s * 1.12), (x + s * 0.6, base - s * 1.35)], '#F4ECD8', 3); L.tag('standing clerk desk')


def ledger(L, x, y, w, h, rng, stage=0, entries=8):
    """An open Treasury register: ruled columns, inked figures, the last line ruled off to nothing."""
    L.poly([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2 + 8), (x + w / 2 - 6, y + h / 2), (x - w / 2 + 6, y + h / 2 - 8)], '#5A2A22', grad=0.3, light=LT, smooth=False)
    L.poly([(x - w / 2 + 16, y - h / 2 + 12), (x + w / 2 - 16, y - h / 2 + 20), (x + w / 2 - 20, y + h / 2 - 14), (x - w / 2 + 20, y + h / 2 - 20)], LEDGER, grad=0.2, light=LT, smooth=False)
    L.stroke([(x, y - h / 2 + 14), (x, y + h / 2 - 16)], '#B8A880', 3)
    for k in range(entries + 4):
        yy = y - h / 2 + 50 + k * (h - 90) / (entries + 4); L.stroke([(x - w / 2 + 30, yy), (x + w / 2 - 30, yy + 4)], '#9AB0C8', 1.2, alpha=0.7)
    for cxl in (x - w * 0.3, x + w * 0.2, x + w * 0.36): L.stroke([(cxl, y - h / 2 + 40), (cxl, y + h / 2 - 30)], '#C87A7A', 1.5, alpha=0.7)
    shown = min(entries, 3 + stage * 2)
    for k in range(shown):
        yy = y - h / 2 + 46 + k * (h - 90) / (entries + 4)
        L.stroke([(x - w * 0.42, yy - 6), (x - w * 0.32, yy - 8)], INKC, 2); L.stroke([(x - w * 0.28, yy - 6), (x + w * 0.1, yy - 4)], '#3A3028', 1.5, alpha=0.6)
        n = max(1, 6 - k); L.stroke([(x + w * 0.36 - n * 14, yy - 6), (x + w * 0.42, yy - 5)], INKC, 2.5)
    if stage >= 2:
        yy = y - h / 2 + 46 + shown * (h - 90) / (entries + 4)
        L.stroke([(x + w * 0.2, yy - 14), (x + w * 0.44, yy - 12)], INKC, 3); L.stroke([(x + w * 0.2, yy - 8), (x + w * 0.44, yy - 6)], INKC, 3)
        L.stroke([(x + w * 0.36 + np.cos(a) * 12, yy + 14 + np.sin(a) * 18) for a in np.linspace(0, 6.3, 20)], INKC, 3.5)
    L.tag('Treasury register')


def coins(L, x, y, n, rng, col=GOLD, s=1.0):
    for k in range(n):
        cx = x + rng.uniform(-60, 60) * s; cy = y - k * 6 * s if k < n // 2 else y + rng.uniform(-10, 20) * s
        L.poly(ell_pts(cx, cy, 20 * s, 7 * s, 0, 14), col, grad=0.5, light=LT); L.stroke([(cx - 20 * s, cy), (cx + 20 * s, cy)], shade(col, 0.3), 1.2, alpha=0.6)
    L.tag('gold and silver coin')


def strongbox(L, x, base, s):
    L.rect(x - s, base - s * 0.8, x + s, base, '#3A3A40', grad=0.4, light=LT, rough=0); L.rect(x - s, base - s * 0.85, x + s, base - s * 0.7, '#4A4A52', rough=0)
    for dx in (-0.8, 0.8): L.rect(x + dx * s - s * 0.06, base - s * 0.8, x + dx * s + s * 0.06, base, '#2A2A30', rough=0)
    L.rect(x - s * 0.15, base - s * 0.55, x + s * 0.15, base - s * 0.3, '#C8A048', rough=0); L.ellipse(x, base - s * 0.43, s * 0.04, s * 0.06, '#1A1A1E'); L.tag('iron strongbox')


def scales(L, x, base, s, tilt=0.0):
    L.stroke([(x, base), (x, base - s)], '#C8A048', s * 0.05); L.poly(ell_pts(x, base, s * 0.3, s * 0.08, 0, 12), '#C8A048')
    a = tilt; L.stroke([(x - s * 0.6 * np.cos(a), base - s - s * 0.6 * np.sin(a)), (x + s * 0.6 * np.cos(a), base - s + s * 0.6 * np.sin(a))], '#C8A048', s * 0.04)
    for d in (-1, 1):
        px, py = x + d * s * 0.6 * np.cos(a), base - s + d * s * 0.6 * np.sin(a)
        L.stroke([(px, py), (px - s * 0.15, py + s * 0.4)], '#8A7A4A', 1.5); L.stroke([(px, py), (px + s * 0.15, py + s * 0.4)], '#8A7A4A', 1.5); L.poly(ell_pts(px, py + s * 0.42, s * 0.2, s * 0.05, 0, 12), '#C8A048')
    L.tag('brass coin scales')


def hourglass(L, x, y, s, t=0.0):
    L.rect(x - s * 0.5, y - s * 1.05, x + s * 0.5, y - s * 0.95, '#6A4428', rough=0); L.rect(x - s * 0.5, y + s * 0.95, x + s * 0.5, y + s * 1.05, '#6A4428', rough=0)
    for dx in (-0.42, 0.42): L.stroke([(x + dx * s, y - s * 0.95), (x + dx * s, y + s * 0.95)], '#6A4428', s * 0.05)
    L.poly([(x - s * 0.35, y - s * 0.92), (x + s * 0.35, y - s * 0.92), (x + s * 0.04, y), (x + s * 0.35, y + s * 0.92), (x - s * 0.35, y + s * 0.92), (x - s * 0.04, y)], '#D8E8F0', alpha=0.45, smooth=False)
    top = 1 - t; L.poly([(x - s * 0.33 * top, y - s * 0.9 * top + s * 0.02), (x + s * 0.33 * top, y - s * 0.9 * top + s * 0.02), (x, y - s * 0.04)], '#E0B060', smooth=False) if top > 0.05 else None
    L.poly([(x - s * 0.33, y + s * 0.9), (x + s * 0.33, y + s * 0.9), (x + s * 0.33 * t, y + s * 0.9 - s * 0.5 * t), (x - s * 0.33 * t, y + s * 0.9 - s * 0.5 * t)], '#E0B060', smooth=False)
    L.stroke([(x, y), (x, y + s * 0.9 - s * 0.5 * t)], '#E0B060', 2); L.tag('hourglass running')


def bank_front(L, x0, x1, base, h, rng, shut=False):
    """A state 'pet' bank, 1836: Greek Revival granite front with four Doric columns on a brick street."""
    W = x1 - x0; L.rect(x0, base - h, x1, base, '#C8C4BC', grad=0.3, light=LT, rough=0)
    for k in range(4): px = x0 + W * (0.15 + k * 0.233); L.rect(px - W * 0.04, base - h * 0.85, px + W * 0.04, base - h * 0.06, '#E8E4DC', grad=0.4, light=LT, rough=0); [L.stroke([(px - W * 0.03 + j * W * 0.02, base - h * 0.84), (px - W * 0.03 + j * W * 0.02, base - h * 0.07)], '#B8B4AC', 1.5) for j in range(4)]
    L.poly([(x0 - 10, base - h), (x0 + W / 2, base - h - W * 0.16), (x1 + 10, base - h)], '#D8D4CC', grad=0.3, light=LT, smooth=False); L.rect(x0 - 10, base - h, x1 + 10, base - h * 0.88, '#B8B4AC', rough=0)
    L.rect(x0 + W * 0.4, base - h * 0.6, x0 + W * 0.6, base, '#2A2A30' if shut else '#5A3A22', rough=0)
    if shut: [L.stroke([(x0 + W * 0.4, base - h * 0.6 + k * 20), (x0 + W * 0.6, base - h * 0.6 + k * 20 + 10)], '#5A5A60', 3) for k in range(10)]
    L.rect(x0 + W * 0.25, base - h * 0.85 - 10, x0 + W * 0.75, base - h * 0.85 + 16, '#2A2A30', rough=0); [L.rect(x0 + W * (0.28 + k * 0.045), base - h * 0.85 - 4, x0 + W * (0.3 + k * 0.045), base - h * 0.85 + 10, GOLD, rough=0) for k in range(10)]
    L.tag('Greek Revival bank front'); L.tag('Doric columns'); L.tag('bank name board')
    for k in range(4): L.rect(x0 - k * 10, base + k * 6, x1 + k * 10, base + k * 6 + 6, '#B8B4AC', rough=0)
    L.tag('granite steps')


def brick_street(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, BRICK_D, rough=0, grad=0.25)
    for k in range(30):
        yy = y + (H - y) * (k / 30) ** 1.3; L.stroke([(0, yy), (W, yy)], '#4A2018', 1.5, alpha=0.5, smooth=False)
        for x in np.arange((k % 2) * 30, W, 60): L.stroke([(x, yy), (x, yy + (H - y) / 30)], '#4A2018', 1, alpha=0.4, smooth=False)
    L.tag('brick pavement')


def notice_board(L, x, y, w, h, rng):
    L.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, '#6A4A30', rough=0)
    for k in range(5):
        px, py = x + rng.uniform(-w * 0.35, w * 0.35), y + rng.uniform(-h * 0.3, h * 0.3); pw, ph = rng.uniform(w * 0.2, w * 0.35), rng.uniform(h * 0.2, h * 0.35)
        L.rect(px - pw / 2, py - ph / 2, px + pw / 2, py + ph / 2, rng.choice(['#F4ECD8', '#E8DCC0', '#F0E0B0']), rough=0)
        L.rect(px - pw * 0.35, py - ph * 0.35, px + pw * 0.35, py - ph * 0.2, '#2A1E14', rough=0); [L.stroke([(px - pw * 0.35, py - ph * 0.05 + j * 8), (px + pw * 0.35, py - ph * 0.05 + j * 8)], '#5A4A3A', 1.5, alpha=0.6) for j in range(3)]
    L.tag('notices of suspended payments')


def banknote(L, x, y, w, rot, rng, col='#E8E0C8'):
    c, s = np.cos(rot), np.sin(rot); P = lambda u, v: (x + u * c - v * s, y + u * s + v * c); h = w * 0.45
    L.poly([P(-w / 2, -h / 2), P(w / 2, -h / 2), P(w / 2, h / 2), P(-w / 2, h / 2)], col, grad=0.2, light=LT, smooth=False)
    L.stroke([P(-w * 0.45, -h * 0.4), P(w * 0.45, -h * 0.4), P(w * 0.45, h * 0.4), P(-w * 0.45, h * 0.4), P(-w * 0.45, -h * 0.4)], '#3A5A3A', 1.5)
    L.poly(ell_pts(*P(0, 0), w * 0.12, h * 0.25, rot, 12), '#5A7A5A', alpha=0.6); L.poly(ell_pts(*P(-w * 0.32, 0), w * 0.06, w * 0.06, 0, 12), '#3A5A3A', alpha=0.7)
