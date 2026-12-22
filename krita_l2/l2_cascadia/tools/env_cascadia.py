"""Cascadia earthquake (26 Jan 1700) environment library, Level-2. A winter night on the Pacific Northwest coast:
moonlit surf, sea stacks, a dark wall of cedar and spruce, cedar-plank houses and canoes drawn up on the beach; the
fault in cross-section; a dawn harbour town in Japan with tiled roofs and fishing boats as the wave comes in; an
official's writing desk with brush and ink; and the grey ghost forest of drowned cedars in a tidal marsh today.
Palette: night navy and moon silver, cedar red-brown, spruce green-black, surf white, Edo tile grey, ink black,
ghost-forest silver, marsh gold."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
CEDAR, SPRUCE, TILE, GHOST = '#8A4A30', '#16261E', '#4A5058', '#B8B4AC'


def nsky(L, W, y1, rng, mode='night'):
    top, bot = {'night': ('#08101E', '#2A3A58'), 'dawn': ('#5A7AA8', '#F4D8B8'), 'day': ('#7A9AC0', '#E8ECEC')}[mode]
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix(top, bot, (k / 79) ** 1.1), rough=0)
    if mode == 'night':
        for _ in range(110): L.ellipse(rng.uniform(0, W), rng.uniform(0, y1 * 0.8), 1.5, 1.5, '#F4F0E8', alpha=rng.uniform(0.3, 0.9))
        L.poly(ell_pts(W * 0.78, y1 * 0.22, 46, 46, 0, 22), '#F4F0D8'); L.glow(W * 0.78, y1 * 0.22, 160, '#C8D8F4', 0.3); L.tag('a winter moon'); L.tag('stars')
    else:
        for _ in range(5):
            cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(200, 340)
            L.poly(ell_pts(cx, cy, w * 0.5, w * 0.07, 0, 16, 0.15, rng), '#FFFFFF' if mode == 'day' else '#F8E0C8', alpha=0.6)
        L.tag('clouds')
    L.tag('the sky')


def sea(L, W, y, H, rng, mode='night'):
    L.rect(-20, y, W + 20, H, {'night': '#0E1A2C', 'dawn': '#3A5A7A', 'day': '#4A6A80'}[mode], rough=0, grad=0.3)
    for _ in range(60): x = rng.uniform(0, W); yy = rng.uniform(y, H); L.stroke([(x, yy), (x + rng.uniform(30, 90), yy)], '#8AA0C0' if mode == 'night' else '#C8D8E8', 2, alpha=0.5)
    L.tag('the Pacific')


def forest_wall(L, x0, x1, base, h, rng, col=SPRUCE, ghost=False):
    for x in np.arange(x0, x1, 26):
        hh = h * rng.uniform(0.7, 1.1)
        if ghost:
            L.stroke([(x, base), (x + rng.uniform(-6, 6), base - hh)], GHOST, rng.uniform(5, 10))
            for k in range(3): yy = base - hh * rng.uniform(0.5, 0.9); L.stroke([(x, yy), (x + rng.uniform(-30, 30), yy - rng.uniform(10, 30))], GHOST, 3)
        else:
            L.poly([(x - 22, base), (x, base - hh), (x + 22, base)], col, smooth=False); L.poly([(x - 16, base - hh * 0.35), (x, base - hh * 0.8), (x + 16, base - hh * 0.35)], light(col, 0.08), smooth=False)


def sea_stack(L, x, base, w, h, rng, night=True):
    L.poly([(x - w / 2, base), (x - w * 0.4, base - h * 0.7), (x - w * 0.2, base - h), (x + w * 0.25, base - h * 0.95), (x + w * 0.45, base - h * 0.6), (x + w / 2, base)], '#1E2228' if night else '#5A5A60', grad=0.3, light=LT, smooth=False)
    forest_wall(L, x - w * 0.2, x + w * 0.25, base - h * 0.92, h * 0.25, rng)


def beach(L, W, y, H, rng, night=True):
    L.rect(-20, y, W + 20, H, '#3A3A48' if night else '#B8A888', rough=0, grad=0.3)
    for _ in range(30): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(10, 30), rng.uniform(5, 12), 0, 10), '#2A2A34' if night else '#8A8A80', alpha=0.7)
    L.tag('the beach'); L.tag('driftwood and stones')


def surf(L, W, y, rng, n=6, night=True):
    for k in range(n): L.stroke([(x, y + k * 18 + 6 * np.sin(x / 60 + k)) for x in np.linspace(-20, W + 20, 30)], '#C8D8F0' if night else '#F4F8F8', 3, alpha=0.6)
    L.tag('surf')


def plank_house(L, x, base, w, h, rng, lit=True):
    L.rect(x - w / 2, base - h, x + w / 2, base, CEDAR, grad=0.35, light=LT, rough=0)
    for k in range(int(w / 22)): L.stroke([(x - w / 2 + k * 22, base - h), (x - w / 2 + k * 22, base)], shade(CEDAR, 0.3), 2)
    L.poly([(x - w * 0.55, base - h), (x, base - h - w * 0.18), (x + w * 0.55, base - h)], shade(CEDAR, 0.2), smooth=False)
    L.rect(x - w * 0.06, base - h * 0.45, x + w * 0.06, base, '#1A1008', rough=0)
    if lit: L.glow(x, base - h * 0.2, w * 0.3, '#FFB060', 0.45); [L.stroke([(x + w * 0.1 + j * 6, base - h - w * 0.15), (x + w * 0.14 + j * 8, base - h - w * 0.4)], '#8A8A94', 4, alpha=0.3) for j in range(3)]


def canoe(L, x, base, s, night=True):
    L.poly([(x - s, base - s * 0.08), (x - s * 0.8, base - s * 0.03), (x + s * 0.8, base - s * 0.03), (x + s * 1.05, base - s * 0.18), (x + s * 0.85, base + s * 0.06), (x - s * 0.85, base + s * 0.06)], '#5A2A1A' if night else CEDAR, grad=0.4, light=LT, smooth=False)
    L.stroke([(x - s * 0.6, base - s * 0.02), (x + s * 0.6, base - s * 0.02)], '#C9302C', 2, alpha=0.6)


def fault_section(L, x, y, w, h, rng, slip=0.0):
    L.rect(x, y, x + w, y + h, '#5A4A3A', rough=0); L.rect(x, y, x + w * 0.45, y + h * 0.25, '#1E3A5A', rough=0)
    L.poly([(x, y + h * 0.25), (x + w * 0.45, y + h * 0.25), (x + w, y + h * 0.9), (x + w, y + h), (x, y + h)], '#3A5A6A', grad=0.3, light=LT, smooth=False)
    L.poly([(x + w * 0.45 - slip * w * 0.04, y + h * 0.25 - slip * 14), (x + w, y + h * 0.2 - slip * 14), (x + w, y + h * 0.85), (x + w * 0.45, y + h * 0.27)], '#7A6A50', grad=0.3, light=LT, smooth=False)
    L.stroke([(x + w * 0.45, y + h * 0.25), (x + w, y + h * 0.88)], '#C9302C', 5)
    for k in range(5): L.stroke([(x + w * (0.1 + k * 0.08), y + h * 0.6), (x + w * (0.16 + k * 0.08), y + h * 0.68)], '#F4D03A', 4)


def jp_house(L, x, base, w, h, rng, roof=TILE):
    L.rect(x - w / 2, base - h, x + w / 2, base, '#E8DCC4', grad=0.3, light=LT, rough=0)
    for k in range(4): L.stroke([(x - w / 2 + k * w / 3, base - h), (x - w / 2 + k * w / 3, base)], '#4A3424', 3)
    L.stroke([(x - w / 2, base - h * 0.5), (x + w / 2, base - h * 0.5)], '#4A3424', 3)
    L.poly([(x - w * 0.66, base - h + 4), (x - w * 0.5, base - h - w * 0.28), (x + w * 0.5, base - h - w * 0.28), (x + w * 0.66, base - h + 4)], roof, grad=0.35, light=LT, smooth=False)
    for k in range(int(w / 12)): L.stroke([(x - w * 0.6 + k * 12, base - h), (x - w * 0.46 + k * 12, base - h - w * 0.26)], shade(roof, 0.3), 1.5, alpha=0.5)
    L.stroke([(x - w * 0.52, base - h - w * 0.28), (x + w * 0.52, base - h - w * 0.28)], shade(roof, 0.4), 6)


def jp_boat(L, x, base, s):
    L.poly([(x - s, base - s * 0.1), (x + s * 0.9, base - s * 0.15), (x + s * 1.1, base - s * 0.35), (x + s * 0.8, base + s * 0.05), (x - s * 0.9, base + s * 0.05)], '#6A4A30', grad=0.4, light=LT, smooth=False)
    L.stroke([(x, base - s * 0.1), (x, base - s * 1.2)], '#4A3424', max(2, s * 0.04)); L.rect(x - s * 0.4, base - s * 1.1, x + s * 0.4, base - s * 0.35, '#E8DCC0', alpha=0.9, rough=0)


def wave(L, W, y, h, rng, crest=1.0, col='#3A6A8A'):
    pts = [(-20, y + h)] + [(x, y + h * 0.3 - h * crest * 0.5 * np.exp(-((x - W * 0.6) / (W * 0.3)) ** 2) + rng.uniform(-6, 6)) for x in np.linspace(0, W, 30)] + [(W + 20, y + h)]
    L.poly(pts, col, grad=0.35, light=LT); L.stroke(pts[1:-1], '#F4F8F8', 6, alpha=0.8)
    for _ in range(20): x = rng.uniform(0, W); L.poly(ell_pts(x, y + h * 0.25 - h * crest * 0.5 * np.exp(-((x - W * 0.6) / (W * 0.3)) ** 2), 14, 8, 0, 8), '#FFFFFF', alpha=0.7)


def scroll(L, x, y, w, h, rng, lines=6):
    L.rect(x, y, x + w, y + h, '#F2EAD6', grad=0.25, light=LT, rough=0); L.rect(x - 10, y, x, y + h, '#8A5A3A', rough=0); L.rect(x + w, y, x + w + 10, y + h, '#8A5A3A', rough=0)
    for k in range(lines):
        cx = x + w - (k + 1) * w / (lines + 1)
        for j in range(8): L.stroke([(cx - 6, y + 20 + j * (h - 40) / 8), (cx + 6, y + 26 + j * (h - 40) / 8)], '#1A1A1E', 3, alpha=0.85)


def brush_set(L, x, y, s):
    L.rect(x, y, x + s * 0.5, y + s * 0.2, '#1A1A1E', grad=0.4, light=LT, rough=0); L.poly(ell_pts(x + s * 0.25, y + s * 0.08, s * 0.18, s * 0.06, 0, 12), '#0A0A0A')
    L.stroke([(x + s * 0.7, y + s * 0.15), (x + s * 1.3, y - s * 0.2)], '#8A6A3A', max(3, s * 0.04)); L.poly([(x + s * 0.64, y + s * 0.18), (x + s * 0.72, y + s * 0.12), (x + s * 0.62, y + s * 0.26)], '#1A1A1E', smooth=False)


def marsh(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#9A8A50', rough=0, grad=0.3)
    for _ in range(80): x = rng.uniform(0, W); yy = rng.uniform(y, H); L.stroke([(x, yy), (x + rng.uniform(-4, 4), yy - rng.uniform(14, 40))], rng.choice(['#B8A860', '#7A6A3A', '#C8B870']), 2)
    for _ in range(6): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y + 30, H), rng.uniform(60, 140), rng.uniform(10, 20), 0, 14), '#6A8AA0', alpha=0.7)
    L.tag('a tidal marsh'); L.tag('tide channels')


def tree_ring(L, x, y, r, rng, mark=1.0):
    L.poly(ell_pts(x, y, r, r * 0.9, 0, 40), '#C8A070', grad=0.4, light=LT)
    for k in range(18): rr = r * (1 - k / 18); L.stroke([(x + np.cos(a) * rr, y + np.sin(a) * rr * 0.9) for a in np.linspace(0, 6.3, 40)], '#8A6A40', 2, alpha=0.7)
    L.stroke([(x + np.cos(a) * r, y + np.sin(a) * r * 0.9) for a in np.linspace(0, 6.3, 40)], '#5A3A20', 6)
    if mark: L.stroke([(x + np.cos(a) * r * 0.94, y + np.sin(a) * r * 0.85) for a in np.linspace(0, 6.3, 40)], '#C9302C', 4, alpha=mark)
