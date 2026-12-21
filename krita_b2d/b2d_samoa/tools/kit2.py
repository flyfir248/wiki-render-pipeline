"""Environment kit for the Buffett film: painted props and set pieces built on the Layer API."""
import numpy as np
from props import hand, books, newspaper, LINE
from warren2 import bust, AGE

def sky(L, top, bottom, x0=0, y0=0, x1=None, y1=None):
    x1 = x1 or L.W; y1 = y1 or L.H
    L.rect(x0, y0, x1, (y0 + y1) / 2, top, grad=0.15, light=(0, 1), rough=0)
    L.rect(x0, (y0 + y1) / 2 - 2, x1, y1, bottom, grad=0.15, light=(0, -1), rough=0)

def clouds(L, rng, n, y0, y1, col='#FBEACB', alpha=0.6):
    for _ in range(n):
        x = rng.uniform(0, L.W); y = rng.uniform(y0, y1); w = rng.uniform(120, 320)
        L.ellipse(x, y, w, w * 0.18, col, alpha=alpha)
        L.ellipse(x + w * 0.3, y - w * 0.08, w * 0.5, w * 0.16, col, alpha=alpha * 0.8)

def building(L, x, base, w, h, col, win='#5E6E80', rng=None, lit=0.0, roof=None, cornice=True, tag=None):
    L.rect(x, base - h, x + w, base, col, grad=0.2, light=(1, -1), streak=0.06, tag=tag)
    if cornice: L.rect(x - 6, base - h - 10, x + w + 6, base - h + 8, '#E8D6B4', alpha=0.5)
    if roof: L.poly([(x - 10, base - h), (x + w / 2, base - h - roof), (x + w + 10, base - h)], '#5A4038', smooth=False)
    ww = max(24, w // 9); gap = ww * 0.8
    for wy in np.arange(base - h + 40, base - 60, ww * 1.8):
        for wx in np.arange(x + gap, x + w - ww, ww + gap):
            on = rng is not None and rng.random() < lit
            L.rect(wx, wy, wx + ww, wy + ww * 1.35, '#F2C873' if on else win, grad=0.3, rough=0.4)

def house(L, x, base, w, h, col, roofcol='#5A4038', rng=None, lit=0.0, porch=True, tag=None):
    L.rect(x, base - h, x + w, base, col, grad=0.2, light=(1, -1), streak=0.05, tag=tag)
    L.poly([(x - 25, base - h + 5), (x + w / 2, base - h - h * 0.55), (x + w + 25, base - h + 5)], roofcol, smooth=False, grad=0.2)
    for k in range(2):
        on = rng is not None and rng.random() < lit
        L.rect(x + w * (0.15 + 0.5 * k), base - h * 0.7, x + w * (0.35 + 0.5 * k), base - h * 0.35, '#F2C873' if on else '#5E6E80', grad=0.3)
    L.rect(x + w * 0.42, base - h * 0.55, x + w * 0.58, base, '#5A3A26')
    if porch: L.rect(x - 10, base - h * 0.62, x + w + 10, base - h * 0.56, '#E9DCC2')

def tree(L, x, base, h, col='#7E8F55', trunk='#6A5038', tag=None):
    L.rect(x - h * 0.04, base - h * 0.55, x + h * 0.04, base, trunk)
    L.poly([(x - h * 0.4, base - h * 0.5), (x - h * 0.3, base - h * 0.85), (x, base - h), (x + h * 0.32, base - h * 0.88), (x + h * 0.42, base - h * 0.55), (x, base - h * 0.42)], col, grad=0.3, light=(1, -1), streak=0.06, tag=tag)

def pole(L, x, top, base, tag=None):
    L.rect(x - 6, top, x + 6, base, '#5E4A3A', tag=tag); L.rect(x - 50, top + 20, x + 50, top + 30, '#5E4A3A')

def wires(L, y, xs):
    pts = [(0, y + 20)] + [(x, y) for x in xs] + [(L.W, y + 20)]
    L.stroke(pts, '#4A3C30', 2.5); L.stroke([(a, b + 30) for a, b in pts], '#4A3C30', 2)

def car(L, x, base, s, col='#2B2D33', era=1940, tag=None):
    """side view, facing right, s = length px"""
    h = s * 0.42 if era < 1960 else s * 0.33
    if era < 1935:  # Model A style
        L.rect(x, base - h * 0.55, x + s, base - h * 0.15, col, grad=0.2)
        L.rect(x + s * 0.25, base - h, x + s * 0.65, base - h * 0.5, col, grad=0.2)
        L.rect(x + s * 0.3, base - h * 0.92, x + s * 0.6, base - h * 0.6, '#8FA3B2')
    else:
        L.poly([(x, base - h * 0.2), (x + s * 0.06, base - h * 0.55), (x + s * 0.25, base - h * 0.62), (x + s * 0.35, base - h), (x + s * 0.7, base - h), (x + s * 0.82, base - h * 0.62), (x + s, base - h * 0.5), (x + s, base - h * 0.2)], col, grad=0.3, light=(0.5, -1), tag=tag)
        L.poly([(x + s * 0.38, base - h * 0.92), (x + s * 0.67, base - h * 0.92), (x + s * 0.76, base - h * 0.62), (x + s * 0.32, base - h * 0.62)], '#8FA3B2', smooth=False, grad=0.3)
    for wx in (0.2, 0.8):
        L.ellipse(x + s * wx, base - h * 0.15, h * 0.24, h * 0.24, '#1E1E20'); L.ellipse(x + s * wx, base - h * 0.15, h * 0.1, h * 0.1, '#B9B2A4')
    if tag and era < 1935: L.tag(tag)

def person(L, x, ground, h, coat, hat=None, skin='#E3A882', dress=False, basket=False, sit=False, paper=False, hair='#3A2A20', tag=None):
    s = h / 7
    if not sit:
        if dress:
            L.poly([(x - s * 0.9, ground - h * 0.55), (x + s * 0.9, ground - h * 0.55), (x + s * 1.2, ground - h * 0.12), (x - s * 1.2, ground - h * 0.12)], coat, smooth=False, grad=0.2)
            for lx in (-0.35, 0.35): L.rect(x + lx * s - s * 0.12, ground - h * 0.13, x + lx * s + s * 0.12, ground - 4, skin)
        else:
            for lx in (-0.4, 0.4): L.rect(x + lx * s - s * 0.25, ground - h * 0.48, x + lx * s + s * 0.25, ground - 4, '#3E3A36')
    top = ground - h * (0.82 if not sit else 0.62)
    L.poly([(x - s * 0.95, top + s * 0.2), (x, top), (x + s * 0.95, top + s * 0.2), (x + s * 0.85, top + h * 0.38), (x - s * 0.85, top + h * 0.38)], coat, grad=0.25, light=(0.7, -1))
    L.ellipse(x, top - s * 0.55, s * 0.5, s * 0.6, skin, grad=0.2, light=(1, -1))
    L.ellipse(x - s * 0.08, top - s * 0.85, s * 0.48, s * 0.3, hair)
    if hat: L.ellipse(x, top - s * 1.0, s * 0.85, s * 0.18, hat); L.ellipse(x, top - s * 1.18, s * 0.5, s * 0.3, hat)
    if basket: L.ellipse(x + s * 1.0, top + h * 0.32, s * 0.55, s * 0.35, '#B88A50', streak=0.2)
    if sit:
        L.rect(x - s * 0.8, ground - h * 0.25, x + s * 1.6, ground - h * 0.17, '#3E3A36'); L.rect(x + s * 1.3, ground - h * 0.25, x + s * 1.6, ground - 4, '#3E3A36')
    if paper: L.poly([(x - s * 1.4, top + s * 0.4), (x + s * 1.3, top + s * 0.3), (x + s * 1.2, top + s * 2.3), (x - s * 1.3, top + s * 2.4)], '#ECE4D0', smooth=False, grad=0.1)
    if tag: L.tag(tag)

def crowd(L, rng, n, x0, x1, ground, h, palette=('#5A4A3A', '#3E4A5A', '#6E3A34', '#4A5A44', '#7A6A58', '#2E3440'), tag=None):
    for _ in range(n):
        x = rng.uniform(x0, x1); hh = h * rng.uniform(0.9, 1.08)
        person(L, x, ground + rng.uniform(-6, 6), hh, palette[rng.integers(len(palette))], hat=('#3A2E26' if rng.random() < 0.4 else None), hair=['#3A2A20', '#6E4A2A', '#8A8278', '#1E1814'][rng.integers(4)])
    if tag: L.tag(tag)

def desk(L, y, col='#6A3E26', x0=-60, x1=None, tag='desk'):
    x1 = x1 or L.W + 60
    L.poly([(x0, y + 30), (x1, y), (x1, L.H), (x0, L.H)], col, smooth=False, grad=0.2, light=(1, -1), streak=0.07, tag=tag)
    L.rect(x0, y - 2, x1, y + 26, '#8A5634', grad=0.1)

def stack(L, x, y, w, n, cols=('#E9E2D2', '#DCCFB0', '#EFE8DA', '#C9BC9C'), dy=30, tag=None):
    for k in range(n): L.rect(x + k * 3, y - (k + 1) * dy, x + w - k * 3, y - k * dy, cols[k % len(cols)], grad=0.1, rough=0.6)
    if tag: L.tag(tag)

def window(L, x0, y0, x1, y1, inner, frame='#E2D6BC'):
    L.rect(x0 - 20, y0 - 20, x1 + 20, y1 + 26, frame, grad=0.2)
    L.rect(x0, y0, x1, y1, inner, grad=0.4, light=(0, 1))

def lamp_fg(W=500, H=900, shade='#2E5A3E'):
    pass
