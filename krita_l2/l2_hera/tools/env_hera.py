"""Hera at Didymos (current event, Dec 2026) and DART (26 Sep 2022) environment library, Level-2. The rubble-pile asteroid
Didymos (730 m, spinning top with an equator ridge) and its moonlet Dimorphos (151 m, boulder-strewn, DART's crater);
the DART box spacecraft with its two long roll-out solar arrays; ESA's Hera with gold foil, two square wings and its
camera; two shoebox CubeSats; Earth with a deflected asteroid path. Palette: space navy, rubble grey-brown, impact
white and orange, foil gold, panel blue."""
import numpy as np
from illus import *
from env_nh import stars, planet, earth, SPACE, LT, FOIL, FOIL_D

ROCK, ROCK_D, ROCK_L = '#8A7E70', '#4A4238', '#B8AC9A'


def boulders(L, x, y, rx, ry, rng, n=30, smin=0.04, smax=0.12):
    for _ in range(n):
        a, rr = rng.uniform(0, 6.28), np.sqrt(rng.uniform(0, 1)) * 0.85
        bx, by = x + rx * rr * np.cos(a), y + ry * rr * np.sin(a); bs = rx * rng.uniform(smin, smax)
        L.poly(ell_pts(bx, by, bs, bs * 0.7, rng.uniform(0, 3), 9, 0.3, rng), rng.choice([ROCK_D, '#6A5E50', ROCK]), grad=0.4, light=LT)
        L.poly(ell_pts(bx - bs * 0.25, by - bs * 0.25, bs * 0.4, bs * 0.25, 0, 7), ROCK_L, alpha=0.5)


def didymos(L, x, y, r, rng):
    L.poly([(x - r, y), (x - r * 0.6, y - r * 0.7), (x, y - r * 0.85), (x + r * 0.6, y - r * 0.7), (x + r, y), (x + r * 0.6, y + r * 0.7), (x, y + r * 0.85), (x - r * 0.6, y + r * 0.7)], ROCK, grad=0.55, light=LT); L.tag('Didymos, 730 metres across')
    L.stroke([(x - r, y), (x + r, y)], ROCK_L, max(3, r * 0.04), alpha=0.7); L.tag('its sharp equator ridge')
    boulders(L, x, y, r * 0.9, r * 0.75, rng, 40); L.tag('rubble and boulders')
    for k in range(4): L.poly(ell_pts(x + r * (0.15 + k * 0.08), y + r * (0.1 + k * 0.05), r * (0.95 - k * 0.15), r * (0.8 - k * 0.12), 0, 30), '#000008', alpha=0.1)
    L.tag('shadowed side')


def dimorphos(L, x, y, r, rng, crater=0.0):
    L.poly(ell_pts(x, y, r, r * 0.75, 0.2, 26, 0.12, rng), ROCK, grad=0.55, light=LT); L.tag('Dimorphos, 151 metres across')
    boulders(L, x, y, r, r * 0.7, rng, 26, 0.06, 0.16); L.tag('big boulders')
    if crater: L.poly(ell_pts(x - r * 0.3, y, r * 0.38 * crater, r * 0.26 * crater, 0.2, 18), ROCK_D, alpha=0.85); L.poly(ell_pts(x - r * 0.34, y - r * 0.04, r * 0.26 * crater, r * 0.16 * crater, 0.2, 14), '#2A241E', alpha=0.7); L.tag("DART's crater")
    for k in range(3): L.poly(ell_pts(x + r * (0.2 + k * 0.08), y + r * 0.1, r * (0.9 - k * 0.2), r * (0.65 - k * 0.15), 0.2, 20), '#000008', alpha=0.1)


def dart(L, x, y, s, rng):
    L.rect(x - s * 0.2, y - s * 0.2, x + s * 0.2, y + s * 0.2, '#C8C4BC', grad=0.4, light=LT, rough=0); L.rect(x - s * 0.2, y - s * 0.2, x + s * 0.2, y - s * 0.12, FOIL, rough=0); L.tag('the DART spacecraft, a fridge-sized box')
    for sgn in (-1, 1):
        x0, x1 = sorted((x + sgn * s * 0.25, x + sgn * s * 1.5)); L.rect(x0, y - s * 0.12, x1, y + s * 0.12, '#2A3A7A', rough=0)
        [L.stroke([(x0 + (x1 - x0) * k / 8, y - s * 0.12), (x0 + (x1 - x0) * k / 8, y + s * 0.12)], '#8AA0D8', 2) for k in range(9)]
    L.tag('roll-out solar arrays'); L.poly(ell_pts(x, y - s * 0.3, s * 0.14, s * 0.06, 0, 12), '#E8E4DA'); L.tag('high-gain antenna'); L.rect(x - s * 0.05, y + s * 0.2, x + s * 0.05, y + s * 0.3, '#1A1A1E', rough=0); L.tag('its camera, DRACO')


def hera(L, x, y, s, rng, flash=0.0):
    L.rect(x - s * 0.3, y - s * 0.3, x + s * 0.3, y + s * 0.3, FOIL, grad=0.5, light=LT, rough=0); [L.stroke([(x - s * 0.3 + k * s * 0.1, y - s * 0.3), (x - s * 0.25 + k * s * 0.1, y + s * 0.3)], FOIL_D, 1, alpha=0.5) for k in range(7)]; L.tag('Hera, wrapped in gold foil')
    for sgn in (-1, 1):
        x0, x1 = sorted((x + sgn * s * 0.35, x + sgn * s * 1.25))
        for j in range(2): xa, xb = x0 + (x1 - x0) * j / 2 + 4, x0 + (x1 - x0) * (j + 1) / 2 - 4; L.rect(xa, y - s * 0.28, xb, y + s * 0.28, '#1E2E6A', rough=0); [L.stroke([(xa, y - s * 0.28 + k * s * 0.14), (xb, y - s * 0.28 + k * s * 0.14)], '#6A8AD0', 2) for k in range(5)]
        L.stroke([(x + sgn * s * 0.3, y), (x + sgn * s * 0.36, y)], '#C8C4BC', 5)
    L.tag('two square solar wings'); L.poly(ell_pts(x, y - s * 0.45, s * 0.28, s * 0.1, 0, 20), '#F4F2EC', grad=0.4, light=LT); L.stroke([(x, y - s * 0.3), (x, y - s * 0.42)], '#C8C4BC', 4); L.tag('its dish antenna')
    L.rect(x + s * 0.1, y + s * 0.3, x + s * 0.24, y + s * 0.42, '#1A1A1E', rough=0); L.poly(ell_pts(x + s * 0.17, y + s * 0.42, s * 0.05, s * 0.03, 0, 10), '#4A6AA0'); L.tag('the Asteroid Framing Camera')
    if flash: L.poly(ell_pts(x + s * 0.17, y + s * 0.5, s * 0.25 * flash, s * 0.12 * flash, 0, 14), '#FFFFFF', alpha=0.5)


def cubesat(L, x, y, s, rng, col='#C8C4BC'):
    L.rect(x - s * 0.3, y - s * 0.5, x + s * 0.3, y + s * 0.5, col, grad=0.4, light=LT, rough=0); [L.rect(x - s * 0.26, y - s * 0.46 + k * s * 0.32, x + s * 0.26, y - s * 0.2 + k * s * 0.32, '#2A3A7A', rough=0) for k in range(3)]
    L.stroke([(x + s * 0.3, y - s * 0.4), (x + s * 0.6, y - s * 0.6)], '#D8D4CC', 2); L.tag('a shoebox-sized CubeSat')


def impact(L, x, y, s, rng, k=1.0):
    L.poly(ell_pts(x, y, s * k, s * k * 0.9, 0, 24, 0.2, rng), '#FFB040', alpha=0.85); L.poly(ell_pts(x, y, s * 0.6 * k, s * 0.55 * k, 0, 20, 0.2, rng), '#FFF4C8')
    for _ in range(int(16 * k)): a = rng.uniform(0, 6.28); L.stroke([(x, y), (x + np.cos(a) * s * 2 * k, y + np.sin(a) * s * 2 * k)], '#FFE8A0', 3, alpha=0.7)
    L.tag('the impact flash')
    for _ in range(int(30 * k)): a = rng.uniform(-1.2, 1.2) + np.pi; d = rng.uniform(1, 3) * s * k; L.poly(ell_pts(x + np.cos(a) * d, y + np.sin(a) * d, 6, 4, 0, 6), ROCK_L, alpha=0.8)
    L.tag('a plume of ejected rock')
