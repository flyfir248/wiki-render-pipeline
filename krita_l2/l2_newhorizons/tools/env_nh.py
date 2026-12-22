"""New Horizons launch (19 Jan 2006) environment library, Level-2. Cape Canaveral in January: blue Florida sky, palmetto
scrub, lightning towers and an Atlas V on its pad in a column of smoke; deep space with Earth, the Moon and Jupiter; the
little triangular probe with its big white dish and its nuclear battery; the 2006 astronomers' vote in Prague with yellow
cards; Pluto with its pale heart and its moon Charon; and the dark Kuiper belt beyond. Palette: Florida sky blue, launch
white and orange, space navy, Pluto tan and cream, Charon grey, foil gold."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
SPACE = '#080A1A'
FOIL, FOIL_D = '#E0B040', '#9A7010'
PLUTO, PLUTO_D, HEART = '#C8A07A', '#7A5A3E', '#F2E6D2'


def fsky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#3A7AC8', '#D8ECF4', (k / 79) ** 1.1), rough=0)
    for _ in range(5):
        cx, cy, w = rng.uniform(0, W), rng.uniform(80, y1 * 0.5), rng.uniform(160, 300)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.22, w * 0.07, 0, 14, 0.15, rng), '#FFFFFF', alpha=0.7)
    L.tag('Florida sky'); L.tag('clouds')


def scrub(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#7A8A4A', rough=0, grad=0.25)
    for _ in range(90): x = rng.uniform(0, W); yy = rng.uniform(y, H); L.poly(ell_pts(x, yy, rng.uniform(20, 50), rng.uniform(10, 20), 0, 10, 0.3, rng), rng.choice(['#5A6A3A', '#8A9A5A', '#4A5A2E']))
    L.tag('palmetto scrub'); L.rect(-20, y - 20, W + 20, y, '#4A7AA0', rough=0); L.tag('the Banana River')


def pad(L, x, base, s):
    L.rect(x - s, base - s * 0.15, x + s, base, '#8A8A90', rough=0); L.tag('launch pad')
    for tx in (x - s * 0.8, x + s * 0.8): L.stroke([(tx, base - s * 0.15), (tx, base - s * 2.4)], '#5A5A64', max(4, s * 0.03)); [L.stroke([(tx - s * 0.06, base - s * (0.3 + k * 0.3)), (tx + s * 0.06, base - s * (0.45 + k * 0.3))], '#5A5A64', 2) for k in range(7)]
    L.tag('lightning towers'); L.stroke([(x - s * 0.8, base - s * 2.4), (x, base - s * 2.6), (x + s * 0.8, base - s * 2.4)], '#3A3A40', 2); L.tag('catenary wire')


def atlas(L, x, base, s, rng, burn=1.0):
    L.rect(x - s * 0.12, base - s * 1.8, x + s * 0.12, base - s * 0.2, '#E8E4DA', grad=0.4, light=LT, rough=0); L.rect(x - s * 0.12, base - s * 0.9, x + s * 0.12, base - s * 0.2, '#C8783A', grad=0.4, light=LT, rough=0); L.tag('Atlas V rocket')
    L.poly([(x - s * 0.13, base - s * 1.8), (x, base - s * 2.1), (x + s * 0.13, base - s * 1.8)], '#F4F2EC', grad=0.3, light=LT, smooth=False); L.tag('payload fairing')
    for dx in (-0.2, 0.2, -0.28, 0.28, -0.34): L.rect(x + dx * s - s * 0.04, base - s * 0.7, x + dx * s + s * 0.04, base - s * 0.2, '#F4F2EC', rough=0)
    L.tag('solid boosters')
    if burn:
        L.poly([(x - s * 0.3, base - s * 0.2), (x + s * 0.3, base - s * 0.2), (x, base + s * 0.9 * burn)], '#FFB040', alpha=0.9, smooth=False); L.poly([(x - s * 0.15, base - s * 0.2), (x + s * 0.15, base - s * 0.2), (x, base + s * 0.5 * burn)], '#FFF4C8', smooth=False); L.tag('rocket flame')


def smoke(L, x, base, s, rng, n=14):
    for _ in range(n): L.poly(ell_pts(x + rng.uniform(-s * 1.4, s * 1.4), base + rng.uniform(-s * 0.2, s * 0.4), rng.uniform(s * 0.2, s * 0.5), rng.uniform(s * 0.12, s * 0.3), 0, 14, 0.2, rng), rng.choice(['#F4F2EC', '#D8D4CC', '#E8E4DA']), alpha=0.85)
    L.tag('billowing exhaust clouds')


def stars(L, W, H, rng, n=200):
    L.rect(0, 0, W, H, SPACE, rough=0)
    for _ in range(n): L.ellipse(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 3), rng.uniform(1, 3), '#F4F0E8', alpha=rng.uniform(0.3, 1.0))
    L.poly(ell_pts(W * 0.6, H * 0.4, W * 0.6, H * 0.07, -0.5, 20), '#2A2A5A', alpha=0.3); L.tag('starfield'); L.tag('the Milky Way')


def planet(L, x, y, r, base, rng, bands=None):
    L.poly(ell_pts(x, y, r, r, 0, 40), base, grad=0.55, light=LT)
    if bands: [L.poly(ell_pts(x, y - r * 0.6 + k * r * 0.25, r * 0.95, r * 0.06, 0, 20), bands[k % len(bands)], alpha=0.6) for k in range(6)]
    for k in range(5): L.poly(ell_pts(x + r * (0.15 + k * 0.05), y + r * (0.1 + k * 0.04), r * (0.95 - k * 0.12), r * (0.95 - k * 0.12), 0, 36), '#000008', alpha=0.08)


def earth(L, x, y, r, rng):
    planet(L, x, y, r, '#2A6AC8', rng); [L.poly(ell_pts(x + rng.uniform(-r * 0.5, r * 0.5), y + rng.uniform(-r * 0.5, r * 0.5), r * 0.25, r * 0.15, rng.uniform(0, 3), 12, 0.3, rng), '#4A8A4A') for _ in range(4)]
    [L.poly(ell_pts(x + rng.uniform(-r * 0.6, r * 0.6), y + rng.uniform(-r * 0.6, r * 0.6), r * 0.3, r * 0.06, 0, 12), '#FFFFFF', alpha=0.6) for _ in range(5)]; L.tag('Earth')


def probe(L, x, y, s, rng, glint=0.0):
    """New Horizons: a 2.1 m white dish on top of a gold-foil triangular body, a black RTG on a short boom."""
    L.poly(ell_pts(x, y - s * 0.42, s * 0.42, s * 0.16, 0, 30), '#F4F2EC', grad=0.4, light=LT); L.poly(ell_pts(x, y - s * 0.46, s * 0.32, s * 0.1, 0, 24), '#D8D4CC', alpha=0.7); L.stroke([(x, y - s * 0.46), (x, y - s * 0.7)], '#C8C4BC', 3); L.tag('big white dish')
    L.poly([(x - s * 0.6, y + s * 0.35), (x + s * 0.6, y + s * 0.35), (x + s * 0.2, y - s * 0.3), (x - s * 0.2, y - s * 0.3)], FOIL, grad=0.5, light=LT, smooth=False); [L.stroke([(x - s * 0.5 + k * s * 0.2, y + s * 0.35), (x - s * 0.15 + k * s * 0.07, y - s * 0.3)], FOIL_D, 1, alpha=0.5) for k in range(6)]; L.tag('gold-foil body')
    L.stroke([(x + s * 0.45, y + s * 0.15), (x + s * 0.95, y + s * 0.35)], '#3A3A40', max(3, s * 0.03)); L.rect(x + s * 0.9, y + s * 0.25, x + s * 1.2, y + s * 0.45, '#1A1A1E', rough=0); [L.stroke([(x + s * 0.93 + k * s * 0.05, y + s * 0.25), (x + s * 0.93 + k * s * 0.05, y + s * 0.45)], '#4A4A50', 2) for k in range(6)]; L.tag('nuclear battery')
    L.rect(x - s * 0.4, y + s * 0.1, x - s * 0.22, y + s * 0.22, '#3A3A44', rough=0); L.poly(ell_pts(x - s * 0.31, y + s * 0.16, s * 0.04, s * 0.04, 0, 10), '#6A8AB0'); L.tag('cameras')
    for k in range(3): L.stroke([(x - s * 0.55, y + s * 0.35 + k * 6), (x + s * 0.55, y + s * 0.35 + k * 6)], '#5A4A20', 2, alpha=0.4)
    if glint: L.poly(ell_pts(x - s * 0.15, y - s * 0.45, s * 0.12 * glint, s * 0.06 * glint, 0, 10), '#FFFFFF', alpha=0.7)


def speed_lines(L, W, H, rng, n=30):
    for _ in range(n): y = rng.uniform(0, H); x = rng.uniform(0, W); L.stroke([(x, y), (x + rng.uniform(80, 240), y + rng.uniform(-10, 10))], '#BFD8FF', 2, alpha=0.5)
    L.tag('speed streaks')


def pluto(L, x, y, r, rng, heart=1.0):
    planet(L, x, y, r, PLUTO, rng)
    for _ in range(14): L.poly(ell_pts(x + rng.uniform(-r * 0.7, r * 0.7), y + rng.uniform(-r * 0.7, r * 0.7), r * rng.uniform(0.05, 0.15), r * rng.uniform(0.04, 0.1), rng.uniform(0, 3), 10, 0.3, rng), PLUTO_D, alpha=0.5)
    L.tag('Pluto')
    if heart:
        hx, hy, hr = x + r * 0.1, y + r * 0.15, r * 0.45 * heart
        L.poly(ell_pts(hx - hr * 0.32, hy - hr * 0.2, hr * 0.42, hr * 0.38, 0, 20), HEART, alpha=0.9); L.poly(ell_pts(hx + hr * 0.3, hy - hr * 0.15, hr * 0.36, hr * 0.34, 0, 20), '#E8D8C0', alpha=0.9)
        L.poly([(hx - hr * 0.72, hy - hr * 0.1), (hx + hr * 0.64, hy - hr * 0.05), (hx + hr * 0.05, hy + hr * 0.8)], HEART, alpha=0.9, smooth=False)
        L.tag('the bright heart, Tombaugh Regio')
    L.poly(ell_pts(x, y, r * 1.03, r * 1.03, 0, 40), '#8AB0E0', alpha=0.15); L.tag('a thin blue haze')


def charon(L, x, y, r, rng):
    planet(L, x, y, r, '#9A9A9E', rng); L.poly(ell_pts(x, y - r * 0.7, r * 0.5, r * 0.25, 0, 14), '#7A4A3A', alpha=0.6); L.tag('Charon, its big moon'); L.tag('Charon\'s red pole')


def vote_hall(L, W, H, rng):
    L.rect(0, 0, W, H * 0.62, '#2A3448', grad=0.25, light=LT, rough=0); L.tag('the Prague congress hall')
    L.rect(W * 0.1, H * 0.06, W * 0.9, H * 0.34, '#0E1424', rough=0); L.rect(W * 0.12, H * 0.08, W * 0.88, H * 0.32, '#1E3A6A', rough=0); L.tag('the big screen')
    for k in range(9): L.poly(ell_pts(W * (0.18 + k * 0.08), H * 0.2, W * (0.01 + 0.012 * (k % 4)), W * (0.01 + 0.012 * (k % 4)), 0, 14), rng.choice(['#E8C08A', '#C8603A', '#9AB4D8', '#E8E0C8']))
    L.tag('the planets on screen'); L.rect(W * 0.35, H * 0.4, W * 0.65, H * 0.48, '#5A6478', rough=0); L.tag('the speakers\' table')
    L.rect(0, H * 0.62, W, H, '#3A3438', rough=0); L.tag('tiered seating')


def kuiper(L, W, H, rng, n=30):
    for _ in range(n): x, y = rng.uniform(0, W), rng.uniform(0, H); L.poly(ell_pts(x, y, rng.uniform(4, 16), rng.uniform(3, 10), rng.uniform(0, 3), 10, 0.3, rng), rng.choice(['#8A6A5A', '#6A5A50', '#A08A7A']))
    L.tag('icy Kuiper belt worlds')
