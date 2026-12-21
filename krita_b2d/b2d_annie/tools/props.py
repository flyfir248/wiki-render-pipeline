import numpy as np
from paint import Layer, hexc
LINE = '#2A1A14'
def hand(L, x, y, s, skin, shade, angle=0, flip=False, grip=True):
    """Simple painted hand: palm + 4 finger strokes + thumb. s = hand length px."""
    a = np.deg2rad(angle); f = -1 if flip else 1
    def P(u, v):  # u along fingers, v across
        return (x + (u * np.cos(a) - v * f * np.sin(a)) * s, y + (u * np.sin(a) + v * f * np.cos(a)) * s)
    L.poly([P(-0.3, -0.28), P(0.25, -0.30), P(0.35, 0.22), P(-0.25, 0.30)], skin, grad=0.2)
    for k in range(4):
        v = -0.24 + k * 0.16
        L.stroke([P(0.2, v), P(0.5 if grip else 0.65, v + 0.02), P(0.58 if grip else 0.8, v + (0.12 if grip else 0.02))], skin, 0.14 * s, 0.11 * s)
        L.stroke([P(0.45, v + 0.07), P(0.5, v + 0.07)], shade, 0.02 * s, alpha=0.7)
    L.stroke([P(-0.1, -0.3), P(0.15, -0.48), P(0.32, -0.5)], skin, 0.15 * s, 0.11 * s)
    L.stroke([P(-0.25, 0.30), P(0.35, 0.22)], shade, 0.05 * s, alpha=0.6)

def books(L, x0, y0, x1, h, rng, palette=('#7A2E2A', '#2F4A52', '#5D7A4E', '#B8873E', '#4E3A5E', '#8A5A3A', '#D9C7A4', '#3E4A6E')):
    x = x0
    while x < x1 - 10:
        w = rng.integers(14, 32); hh = h * rng.uniform(0.72, 1.0)
        c = palette[rng.integers(len(palette))]
        if rng.random() < 0.08:   # leaning book
            L.poly([(x, y0), (x + w, y0), (x + w + hh * 0.3, y0 - hh * 0.95), (x + hh * 0.3, y0 - hh)], c, smooth=False, grad=0.2, rough=0.6)
            x += w + hh * 0.3
        else:
            L.rect(x, y0 - hh, x + w, y0, c, grad=0.25, light=(1, -1), rough=0.6)
            L.rect(x + 2, y0 - hh * 0.8, x + w - 2, y0 - hh * 0.75, '#E9D9A8', alpha=0.5, rough=0.3)
            x += w + 1

def newspaper(L, pts, rng, col='#ECE4D0'):
    """pts: 4 corners TL, TR, BR, BL. Draws paper with unreadable column marks and a blank headline bar."""
    L.poly(pts, col, smooth=False, grad=0.12)
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    def P(u, v): return (x0 + (x1 - x0) * u + (x3 - x0) * v, y0 + (y1 - y0) * u + (y3 - y0) * v)
    L.poly([P(0.06, 0.05), P(0.94, 0.05), P(0.94, 0.15), P(0.06, 0.15)], '#3A3430', smooth=False, alpha=0.75, rough=0.4)
    L.poly([P(0.06, 0.2), P(0.45, 0.2), P(0.45, 0.48), P(0.06, 0.48)], '#8C8478', smooth=False, alpha=0.6)
    for c in range(4):
        u0 = 0.06 + c * 0.225
        for r in range(14):
            v = 0.52 + r * 0.032 if c < 2 else 0.2 + r * 0.05
            if v > 0.95: break
            L.stroke([P(u0, v), P(u0 + 0.19 * rng.uniform(0.6, 1), v)], '#9A9284', 1.6, alpha=0.7, smooth=False, rough=0.2)
