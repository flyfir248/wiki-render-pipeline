"""First landing on a ship (18 Jan 1911) environment library, Level-2. San Francisco Bay on a January morning: pale
sky, the green hills of Marin and the Presidio, the grey bay full of ships; Eugene Ely's Curtiss pusher biplane with
its open frame, fabric wings and propeller behind the pilot; the armoured cruiser USS Pennsylvania, white hull and buff
funnels, with a wooden platform built over her stern; 21 ropes held taut by sandbags, a canvas crash barrier; and a
modern aircraft carrier catching a jet on its arresting wire. Palette: bay grey-blue, Marin green, navy white and buff,
fresh pine planks, sandbag tan, canvas, jet grey."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
BAY, BAY_D = '#5A7A8A', '#3A5664'
HILL = '#6A8A5A'
NAVY_W, BUFF = '#E8E8E0', '#C8A870'
PINE, PINE_D = '#D8B884', '#A8885A'
SAND = '#B89A6A'
CANVAS = '#E8DCC0'
JET = '#8A929A'


def bsky(L, W, y1, rng):
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix('#8AAAC8', '#E8ECEE', (k / 79) ** 1.2), rough=0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(200, 340)
        for j in range(4): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.24, w * 0.08, 0, 14, 0.15, rng), '#F4F4F0', alpha=0.65)
    L.tag('January morning sky'); L.tag('clouds')


def hills(L, W, y, rng):
    for k in range(2):
        pts = [(-20, y)] + [(x, y - 160 + k * 60 - 80 * np.sin(x / (180 + k * 60)) - rng.uniform(0, 30)) for x in np.linspace(0, W, 22)] + [(W + 20, y)]
        L.poly(pts, mix(HILL, '#9AAAB8', 0.6 - k * 0.4), grad=0.3, light=LT)
    L.tag('Marin hills'); L.tag('the Presidio')
    for _ in range(14): L.rect(*(lambda x: (x, y - rng.uniform(20, 40), x + 24, y))(rng.uniform(0, W)), '#E8E0D0', rough=0)
    L.tag('white houses on the shore')


def bay(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, BAY, rough=0, grad=0.3)
    for _ in range(140):
        wy = rng.uniform(y, H); sc = 0.3 + (wy - y) / max(1, H - y); wx = rng.uniform(0, W)
        L.stroke([(wx - 30 * sc, wy), (wx, wy - 4 * sc), (wx + 30 * sc, wy)], rng.choice(['#7A9AA8', '#E8F0F4', BAY_D]), max(2, 3 * sc), alpha=0.6)
    L.tag('San Francisco Bay'); L.tag('chop')


def biplane(L, x, y, s, rng, prop=0, bank=0.0):
    """A 1910 Curtiss pusher: two fabric wings on struts, a forward elevator on booms, the pilot in the open, a pusher
    propeller behind him, landing gear with three wheels."""
    c, sn = np.cos(bank), np.sin(bank)
    R = lambda a, b: (x + a * c - b * sn, y + a * sn + b * c)
    for wy in (-s * 0.22, s * 0.04):
        L.poly([R(-s, wy - s * 0.04), R(s, wy - s * 0.04), R(s, wy + s * 0.04), R(-s, wy + s * 0.04)], '#F2E8D0', grad=0.3, light=LT, smooth=False)
        [L.stroke([R(-s + k * s * 0.25, wy - s * 0.04), R(-s + k * s * 0.25, wy + s * 0.04)], '#C8B898', 1, alpha=0.6, smooth=False) for k in range(9)]
    L.tag('fabric wings')
    for k in range(7): L.stroke([R(-s * 0.9 + k * s * 0.3, -s * 0.18), R(-s * 0.9 + k * s * 0.3, s * 0.0)], '#3A3028', max(2, s * 0.012))
    L.stroke([R(-s * 0.9, -s * 0.18), R(-s * 0.6, s * 0.0)], '#3A3028', 1); L.stroke([R(s * 0.9, -s * 0.18), R(s * 0.6, s * 0.0)], '#3A3028', 1); L.tag('struts and wires')
    L.stroke([R(-s * 0.15, -s * 0.05), R(-s * 0.15, -s * 0.6)], '#3A3028', 2); L.stroke([R(s * 0.15, -s * 0.05), R(s * 0.15, -s * 0.6)], '#3A3028', 2)
    L.poly([R(-s * 0.35, -s * 0.62), R(s * 0.35, -s * 0.62), R(s * 0.35, -s * 0.58), R(-s * 0.35, -s * 0.58)], '#F2E8D0', smooth=False); L.tag('forward elevator')
    L.ellipse(*R(0, -s * 0.02), s * 0.05, s * 0.06, '#5A3A22'); L.ellipse(*R(0, -s * 0.1), s * 0.035, s * 0.035, '#C89A74'); L.tag('the pilot in the open')
    L.rect(*R(-s * 0.06, s * 0.04), *R(s * 0.06, s * 0.14), '#3A3A40', rough=0); L.tag('engine')
    pa = prop * 1.1
    L.stroke([R(np.cos(pa) * s * 0.18, s * 0.18 + np.sin(pa) * s * 0.03), R(-np.cos(pa) * s * 0.18, s * 0.18 - np.sin(pa) * s * 0.03)], '#7A5A3A', max(3, s * 0.03)); L.poly(ell_pts(*R(0, s * 0.18), s * 0.2, s * 0.05, bank, 14), '#C8C0B0', alpha=0.25); L.tag('pusher propeller')
    for wx in (-s * 0.25, s * 0.25, 0): L.ellipse(*R(wx, s * 0.24 if wx else s * 0.2), s * 0.04, s * 0.04, '#1A1A1E')
    L.stroke([R(-s * 0.1, s * 0.14), R(0, s * 0.28)], '#5A5A60', 2); L.stroke([R(s * 0.1, s * 0.14), R(0, s * 0.28)], '#5A5A60', 2); L.tag('tail hooks')


def cruiser(L, x, base, s, rng, platform=True):
    """USS Pennsylvania (ACR-4): white hull, buff upperworks, four funnels, two masts; a wooden platform over the stern."""
    L.poly([(x - s, base - s * 0.08), (x - s * 0.95, base - s * 0.2), (x + s * 1.05, base - s * 0.2), (x + s * 1.1, base - s * 0.08), (x + s, base)], NAVY_W, grad=0.3, light=LT, smooth=False)
    L.rect(x - s * 0.98, base - s * 0.05, x + s * 1.02, base, '#3A3A3E', rough=0); L.tag('white-painted hull')
    L.rect(x - s * 0.5, base - s * 0.3, x + s * 0.6, base - s * 0.2, BUFF, rough=0); L.tag('buff upperworks')
    for k in range(4): fx = x - s * 0.35 + k * s * 0.22; L.rect(fx - s * 0.04, base - s * 0.62, fx + s * 0.04, base - s * 0.3, BUFF, grad=0.4, light=LT, rough=0); L.rect(fx - s * 0.04, base - s * 0.66, fx + s * 0.04, base - s * 0.62, '#2A2A2E', rough=0)
    L.tag('four funnels')
    for mx in (x - s * 0.6, x + s * 0.75): L.stroke([(mx, base - s * 0.2), (mx, base - s * 0.95)], '#5A4A3A', max(2, s * 0.012)); L.stroke([(mx - s * 0.08, base - s * 0.75), (mx + s * 0.08, base - s * 0.75)], '#5A4A3A', 2)
    L.tag('masts'); L.stroke([(x - s * 0.6, base - s * 0.95), (x + s * 0.75, base - s * 0.95)], '#3A3A40', 1, alpha=0.6); L.tag('signal flags'); [L.rect(x - s * 0.5 + k * s * 0.12, base - s * 0.93, x - s * 0.44 + k * s * 0.12, base - s * 0.88, ['#C9302C', '#F4D03A', '#2A3A8A'][k % 3], rough=0) for k in range(10)]
    for k in range(3): L.rect(x + s * (0.1 + k * 0.2), base - s * 0.27, x + s * (0.2 + k * 0.2), base - s * 0.24, '#3A3A40', rough=0)
    L.tag('gun turrets')
    if platform:
        L.poly([(x - s * 1.35, base - s * 0.3), (x - s * 0.5, base - s * 0.3), (x - s * 0.5, base - s * 0.26), (x - s * 1.35, base - s * 0.24)], PINE, grad=0.3, light=LT, smooth=False)
        for k in range(8): L.stroke([(x - s * (1.3 - k * 0.1), base - s * 0.24), (x - s * (1.2 - k * 0.1), base - s * 0.1)], PINE_D, 2)
        L.tag('the wooden landing platform on the stern')
        L.rect(x - s * 0.58, base - s * 0.42, x - s * 0.5, base - s * 0.3, CANVAS, rough=0); L.tag('canvas crash barrier')


def platform(L, W, y, H, rng):
    for k in range(int(W / 22)): L.rect(k * 22, y, k * 22 + 20, H, mix(PINE, PINE_D, rng.uniform(0, 0.4)), rough=0)
    L.tag('new pine planks'); [L.ellipse(rng.uniform(0, W), rng.uniform(y, H), 3, 3, '#5A4A3A') for _ in range(60)]; L.tag('nail heads')
    L.rect(-20, y - 20, 20, H, '#E8E8E0', rough=0); L.rect(W - 20, y - 20, W + 20, H, '#E8E8E0', rough=0); L.tag('guard rails')


def ropes(L, W, y0, y1, rng, n=21, sag=0.0):
    for k in range(n):
        yy = y0 + (y1 - y0) * k / (n - 1); sc = 0.4 + 0.6 * k / (n - 1)
        L.stroke([(60, yy), (W / 2, yy + sag * 30 * sc), (W - 60, yy)], '#5A4A30', max(3, 7 * sc))
        for sx in (45, W - 45): L.poly(ell_pts(sx, yy + 10 * sc, 40 * sc, 24 * sc, 0, 10), '#8A6A3A', grad=0.4, light=LT); outline(L, ell_pts(sx, yy + 10 * sc, 40 * sc, 24 * sc, 0, 10), 2, '#3A2A1A', 0.6)
    L.tag('21 ropes across the deck'); L.tag('sandbags on each end')


def tailhook(L, x, y, s, rng, caught=0.0):
    L.stroke([(x, y - s), (x + s * 0.1, y)], '#5A5A60', max(4, s * 0.05)); L.poly([(x + s * 0.05, y), (x + s * 0.2, y + s * 0.1), (x + s * 0.12, y - s * 0.05)], '#3A3A40', smooth=False); L.tag('a steel hook')
    L.stroke([(x - s * 1.2, y + s * 0.1 - caught * s * 0.1), (x + s * 0.15, y + s * 0.05), (x + s * 1.4, y + s * 0.1 - caught * s * 0.1)], '#5A4A30', max(5, s * 0.06)); L.tag('a rope caught')


def carrier(L, W, y, H, rng):
    L.poly([(-20, y), (W + 20, y - 40), (W + 20, H), (-20, H)], '#4A5058', smooth=False); L.tag('the flight deck')
    L.stroke([(W * 0.5, y), (W * 0.45, H)], '#F4F0E8', 6); [L.stroke([(W * 0.47, y + k * 60), (W * 0.47, y + k * 60 + 30)], '#F4D03A', 6) for k in range(int((H - y) / 60))]; L.tag('deck markings')
    for k in range(4): wy = y + 140 + k * 70; L.stroke([(W * 0.1, wy), (W * 0.9, wy - 10)], '#1A1A1E', 6); L.tag('arresting wires')
    L.rect(W * 0.8, y - 400, W * 0.98, y, '#6A727A', grad=0.3, light=LT, rough=0); [L.rect(W * 0.82, y - 380 + k * 50, W * 0.96, y - 360 + k * 50, '#2A3A4A', rough=0) for k in range(5)]; L.tag('the island')
    L.stroke([(W * 0.9, y - 400), (W * 0.9, y - 560)], '#3A3A40', 6); L.tag('radar mast')


def jet(L, x, y, s, rng, hook=1.0):
    L.poly([(x - s, y), (x - s * 0.3, y - s * 0.12), (x + s * 0.9, y - s * 0.08), (x + s * 1.1, y), (x + s * 0.9, y + s * 0.06), (x - s * 0.3, y + s * 0.08)], JET, grad=0.4, light=LT); L.tag('a navy jet')
    L.poly([(x + s * 0.4, y - s * 0.1), (x + s * 0.65, y - s * 0.16), (x + s * 0.75, y - s * 0.08)], '#3A5A7A', alpha=0.85, smooth=False); L.tag('cockpit canopy')
    L.poly([(x - s * 0.2, y), (x - s * 0.5, y + s * 0.45), (x - s * 0.1, y + s * 0.45), (x + s * 0.3, y)], '#7A828A', grad=0.3, light=LT, smooth=False); L.poly([(x - s * 0.8, y - s * 0.05), (x - s * 1.0, y - s * 0.4), (x - s * 0.75, y - s * 0.4), (x - s * 0.6, y - s * 0.05)], '#7A828A', smooth=False); L.tag('wings and tail fins')
    L.stroke([(x - s * 0.85, y + s * 0.05), (x - s * 0.85 - s * 0.3 * hook, y + s * 0.3 * hook)], '#F4D03A', max(3, s * 0.03)); L.tag('the tailhook down')
    L.poly(ell_pts(x - s * 1.1, y, s * 0.12, s * 0.06, 0, 10), '#FFB060', alpha=0.7); L.tag('engine glow')
