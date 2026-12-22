"""Benz Patent-Motorwagen (patent 29 Jan 1886; Bertha's drive Aug 1888) environment library, Level-2. Mannheim's
half-timbered streets and the patent office; Benz's workshop with lathes, belts and a forge; the three-wheeled
Motorwagen with wire wheels, a bench seat, a tiller and a big horizontal flywheel; Bertha's country road through the
Rhine plain to Pforzheim with a village pharmacy, fields and a church spire. Palette: varnished wood and brass,
carriage black, cobble grey, late-summer field gold, Baden red roofs."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
BLACK, BRASS, WOOD, CREAM = '#1E1A18', '#C8A048', '#7A5434', '#F2E8D0'


def wheel(L, x, y, r, rng, spin=0.0, col='#2A2420'):
    L.poly(ell_pts(x, y, r, r, 0, 36), col, alpha=0.95); L.poly(ell_pts(x, y, r * 0.9, r * 0.9, 0, 36), '#E8E0D0', alpha=0.18)
    for k in range(12): a = spin + k * np.pi / 6; L.stroke([(x, y), (x + r * 0.88 * np.cos(a), y + r * 0.88 * np.sin(a))], '#6A6058', max(1, r * 0.025))
    L.poly(ell_pts(x, y, r * 0.12, r * 0.12, 0, 12), BRASS, grad=0.4, light=LT)


def motorwagen(L, x, y, s, rng, spin=0.0, smoke=0.0, rider=None):
    """Side view; (x, y) = ground point under the rear axle; s = rear wheel radius."""
    wheel(L, x, y - s, s, rng, spin); L.tag('a big wire-spoked rear wheel')
    fx = x + s * 2.0; wheel(L, fx, y - s * 0.6, s * 0.6, rng, spin * 1.6); L.tag('the single front wheel')
    L.stroke([(x, y - s), (fx, y - s * 0.6)], BLACK, max(4, s * 0.08)); L.tag('the steel tube frame')
    L.rect(x - s * 0.7, y - s * 1.55, x + s * 1.1, y - s * 1.0, BLACK, grad=0.4, light=LT, rough=0); L.stroke([(x - s * 0.7, y - s * 1.3), (x + s * 1.1, y - s * 1.3)], BRASS, max(2, s * 0.02)); L.tag('the black carriage body')
    L.rect(x - s * 0.2, y - s * 2.0, x + s * 0.9, y - s * 1.55, '#6A2A24', grad=0.4, light=LT, rough=0); L.rect(x - s * 0.25, y - s * 2.5, x - s * 0.05, y - s * 1.55, '#6A2A24', grad=0.4, light=LT, rough=0); [L.ellipse(x + s * (0.05 + k * 0.2), y - s * 1.78, 3, 3, '#3A1410') for k in range(5)]; L.tag('a buttoned leather bench seat')
    L.poly(ell_pts(x - s * 0.75, y - s * 1.05, s * 0.5, s * 0.12, 0, 20), '#4A4440', grad=0.4, light=LT); L.tag('the horizontal flywheel')
    L.rect(x - s * 0.15, y - s * 1.45, x + s * 0.35, y - s * 1.05, '#4A4440', grad=0.4, light=LT, rough=0); L.rect(x - s * 0.05, y - s * 1.6, x + s * 0.1, y - s * 1.45, BRASS, rough=0); L.tag('the one-cylinder engine')
    L.stroke([(x + s * 0.2, y - s * 1.05), (x, y - s)], '#5A5450', 3); L.tag('the drive chain')
    L.stroke([(fx, y - s * 0.6), (x + s * 1.1, y - s * 1.3)], BLACK, max(4, s * 0.06)); L.stroke([(x + s * 1.05, y - s * 1.3), (x + s * 0.95, y - s * 2.2)], BLACK, max(3, s * 0.05)); L.stroke([(x + s * 0.8, y - s * 2.25), (x + s * 1.1, y - s * 2.15)], BLACK, max(3, s * 0.05)); L.tag('the steering tiller')
    L.poly(ell_pts(x + s * 1.2, y - s * 1.3, s * 0.18, s * 0.12, 0, 12), '#8A8A90', grad=0.4, light=LT); L.tag('the little fuel tank')
    if smoke:
        for k in range(int(6 * smoke)): L.poly(ell_pts(x - s * (0.8 + k * 0.35), y - s * (1.2 + k * 0.15), s * (0.15 + k * 0.05), s * (0.1 + k * 0.03), 0, 12, 0.2, rng), '#D8D4CC', alpha=0.6 - k * 0.07)
        L.tag('a puff of exhaust')


def street(L, W, H, rng, y0=1300):
    L.rect(0, 0, W, y0, '#BFD8EC', grad=0.3, rough=0); L.tag('a pale Mannheim sky')
    for k, x in enumerate(np.arange(-40, W, 260)):
        h = rng.uniform(600, 900); L.rect(x, y0 - h, x + 250, y0, rng.choice(['#E8DCC0', '#D8C8A8', '#F0E4CC']), grad=0.3, light=LT, rough=0)
        [L.stroke([(x + j * 62, y0 - h), (x + j * 62, y0)], '#5A3A24', 6) for j in range(5)]; L.stroke([(x, y0 - h * 0.5), (x + 250, y0 - h * 0.5)], '#5A3A24', 6); L.stroke([(x, y0 - h * 0.5), (x + 125, y0 - h)], '#5A3A24', 5)
        L.poly([(x - 10, y0 - h), (x + 125, y0 - h - 180), (x + 260, y0 - h)], '#A8442C', grad=0.3, light=LT, smooth=False)
        [L.rect(x + 30 + j * 80, y0 - h * 0.35, x + 80 + j * 80, y0 - h * 0.2, '#3A4A5A', rough=0) for j in range(3)]
    L.tag('half-timbered houses'); L.tag('red tile roofs'); L.tag('shuttered windows')
    L.rect(0, y0, W, H, '#8A847C', rough=0); [L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y0, H), 24, 10, 0, 8), '#6A645C', alpha=0.6) for _ in range(120)]; L.tag('cobbled street')


def workshop(L, W, H, rng):
    L.rect(0, 0, W, H, '#5A4A3A', grad=0.3, light=LT, rough=0); L.tag('the brick workshop wall')
    [L.rect(x, y, x + 60, y + 24, '#6A5242', alpha=0.4, rough=0) for x in np.arange(0, W, 66) for y in np.arange(0, H * 0.6, 60)]
    L.rect(W * 0.6, 200, W * 0.9, 700, '#BFD8EC', rough=0); [L.stroke([(W * 0.6, y), (W * 0.9, y)], '#3A2A1E', 6) for y in (360, 530)]; L.stroke([(W * 0.75, 200), (W * 0.75, 700)], '#3A2A1E', 6); L.tag('a tall workshop window')
    L.stroke([(0, 140), (W, 140)], '#3A3430', 10); [L.stroke([(x, 140), (x + 40, 900)], '#2A2420', 4) for x in (200, 500, 900)]; L.tag('overhead line shaft and belts')
    L.rect(0, H * 0.6, W, H, '#4A3E34', rough=0); L.tag('the packed-earth floor')
    for x in (60, 300): L.rect(x, H * 0.48, x + 200, H * 0.6, '#3A3A40', grad=0.3, light=LT, rough=0); L.rect(x + 20, H * 0.44, x + 180, H * 0.48, '#5A5A64', rough=0)
    L.tag('lathes and a drill press'); L.rect(W * 0.1, 400, W * 0.4, 460, WOOD, rough=0); [L.stroke([(W * 0.12 + k * 30, 400), (W * 0.12 + k * 30, 340)], '#8A8A90', 4) for k in range(9)]; L.tag('a tool rack')


def fields(L, W, y, H, rng):
    L.rect(0, 0, W, y, '#9AC8E8', grad=0.3, rough=0); [L.poly(ell_pts(rng.uniform(0, W), rng.uniform(100, y * 0.5), 140, 40, 0, 14, 0.2, rng), '#FFFFFF', alpha=0.7) for _ in range(5)]; L.tag('a summer sky'); L.tag('clouds')
    L.poly([(0, y), (W * 0.3, y - 80), (W * 0.7, y - 40), (W, y - 120), (W, y + 10), (0, y + 10)], '#6A8A5A'); L.tag('the Black Forest hills')
    for k in range(6): L.rect(0, y + k * (H - y) / 6, W, y + (k + 1) * (H - y) / 6 + 2, ['#D8B860', '#C8A848', '#9AAA5A', '#D8C070', '#A8B860', '#C8A050'][k], rough=0)
    L.tag('wheat and hay fields')


def road(L, W, y, H, rng):
    L.poly([(W * 0.42, y), (W * 0.58, y), (W * 1.1, H), (-W * 0.1, H)], '#C8B898'); [L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y, H), 14, 6, 0, 8), '#A89878', alpha=0.6) for _ in range(40)]; L.tag('a rutted dirt road')
    for k in range(7): yy = y + (H - y) * (k / 7) ** 1.5; xx = W * 0.4 - (W * 0.5) * (k / 7) ** 1.5; L.stroke([(xx, yy), (xx, yy - 40 - k * 30)], '#5A4A3A', 4 + k); L.poly(ell_pts(xx, yy - 50 - k * 40, 20 + k * 12, 26 + k * 16, 0, 12, 0.3, rng), '#4A6A3A')
    L.tag('poplars along the road')


def pharmacy(L, x, base, s, rng):
    L.rect(x, base - s, x + s * 1.2, base, '#F0E4CC', grad=0.3, light=LT, rough=0); L.poly([(x - 20, base - s), (x + s * 0.6, base - s * 1.4), (x + s * 1.2 + 20, base - s)], '#A8442C', smooth=False)
    L.rect(x + s * 0.4, base - s * 0.5, x + s * 0.8, base, '#5A3A24', rough=0); L.rect(x + s * 0.1, base - s * 0.85, x + s * 1.1, base - s * 0.68, '#2A5A3A', rough=0); L.stroke([(x + s * 0.2, base - s * 0.77), (x + s * 1.0, base - s * 0.77)], '#F4D03A', 4); L.tag('the town pharmacy in Wiesloch')
    L.rect(x + s * 0.1, base - s * 0.55, x + s * 0.3, base - s * 0.25, '#3A4A5A', rough=0); L.rect(x + s * 0.9, base - s * 0.55, x + s * 1.1, base - s * 0.25, '#3A4A5A', rough=0); L.tag('apothecary windows with glass jars')
