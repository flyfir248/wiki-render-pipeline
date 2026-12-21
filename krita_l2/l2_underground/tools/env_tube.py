"""First underground railway (10 Jan 1863) environment library, Level-2. Victorian London on a wet January day: yellow
stock-brick terraces with stucco ground floors, the New Road with omnibuses and hansoms, gas lamps, the cut-and-cover
trench (timber shoring, brick arch rings, navvies, cranes, spoil carts), the brick-walled open cutting and tunnel mouth,
the green condensing tank engine with copper dome and brass, gas-lit wooden four-wheel carriages, the platform with
its wooden canopy and crowds; and a modern deep tube for the finish. Palette: London stock-brick yellows and soots,
wet slate greys, engine green, brass and copper, gaslight amber, steam whites."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
STOCK, STOCK_D = '#C8B080', '#7A6A4A'
SOOT = '#3A3430'
ENG, ENG_L = '#2E5A3A', '#4A8A5A'
BRASS = '#D8B04A'
GAS = '#FFD88A'
CARR = '#7A3A2A'


def sky(L, W, y1, rng, mode='wet'):
    top, bot = {'wet': ('#7A8490', '#D8D8D4'), 'clear': ('#8AAAC8', '#EEEEE8')}[mode]
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix(top, bot, (k / 79) ** 1.2), rough=0, grad=0.0, mottle=0.0)
    for _ in range(8):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.6), rng.uniform(200, 380)
        for j in range(5): L.poly(ell_pts(cx + rng.uniform(-w * 0.4, w * 0.4), cy, w * 0.24, w * 0.09, 0, 14, 0.15, rng), '#B8BCC0', grad=0.3, light=LT, alpha=0.7)
    L.tag('wet January sky'); L.tag('low cloud')


def terrace(L, x0, x1, base, h, rng):
    """Georgian-Victorian London terrace: yellow stock brick, white stucco ground floor, black railings, chimney pots."""
    x = x0
    while x < x1:
        w = rng.uniform(150, 210); hh = h * rng.uniform(0.9, 1.08)
        L.rect(x, base - hh, x + w, base, mix(STOCK, SOOT, rng.uniform(0.05, 0.3)), grad=0.25, light=LT, rough=0)
        for k in range(int(hh / 12)): L.stroke([(x, base - k * 12), (x + w, base - k * 12)], STOCK_D, 1, alpha=0.2, smooth=False)
        L.rect(x, base - hh * 0.25, x + w, base, '#E8E4DA', rough=0)
        for j in range(3):
            for i in range(3):
                wx, wy = x + 20 + i * (w - 40) / 3, base - hh + 30 + j * hh * 0.24
                L.rect(wx, wy, wx + 28, wy + hh * 0.16, '#3A4048', rough=0); L.rect(wx - 3, wy - 5, wx + 31, wy, '#E8E4DA', rough=0)
                if rng.random() < 0.3: L.rect(wx + 2, wy + 2, wx + 26, wy + hh * 0.16 - 2, GAS, alpha=0.5, rough=0)
        L.rect(x + w * 0.4, base - hh * 0.22, x + w * 0.6, base, '#2A2A30', rough=0)
        L.rect(x + w * 0.7, base - hh - 50, x + w * 0.9, base - hh, STOCK_D, rough=0); [L.rect(x + w * 0.72 + k * 10, base - hh - 66, x + w * 0.72 + k * 10 + 7, base - hh - 50, '#B8603A', rough=0) for k in range(3)]
        L.rect(x - 2, base - hh - 6, x + w + 2, base - hh + 2, '#E8E4DA', rough=0)
        x += w
    L.tag('stock-brick terraces'); L.tag('stucco ground floors'); L.tag('chimney pots')
    L.stroke([(x0, base - 30), (x1, base - 30)], '#1A1A1E', 3); [L.stroke([(xx, base - 30), (xx, base)], '#1A1A1E', 2, smooth=False) for xx in np.arange(x0, x1, 14)]; L.tag('area railings')


def smoke(L, x, y, s, rng, n=10, col='#E8E8E4', dark=False):
    for k in range(n):
        t = k / max(1, n - 1); L.poly(ell_pts(x + rng.uniform(-s * 0.3, s * 0.3) + t * s * 0.8, y - t * s * 1.6, s * (0.25 + 0.35 * t), s * (0.2 + 0.3 * t), 0, 14, 0.2, rng), mix(col, '#6A6A6A', 0.4 * t) if dark else col, grad=0.3, light=LT, alpha=0.8 - 0.4 * t)


def gas_lamp(L, x, base, h):
    L.rect(x - 5, base - h, x + 5, base, '#1E2A22', rough=0); L.rect(x - 12, base - 30, x + 12, base, '#1E2A22', rough=0)
    L.poly([(x - 18, base - h), (x + 18, base - h), (x + 14, base - h - 44), (x - 14, base - h - 44)], GAS, smooth=False); L.poly([(x - 22, base - h - 44), (x + 22, base - h - 44), (x, base - h - 64)], '#1E2A22', smooth=False)
    L.glow(x, base - h - 22, h * 0.35, GAS, 0.4); L.stroke([(x - 20, base - h + 10), (x + 20, base - h + 10)], '#1E2A22', 3); L.tag('gas street lamp')


def omnibus(L, x, base, s, rng):
    L.rect(x - s, base - s * 0.9, x + s * 0.9, base - s * 0.25, '#8A2A22', grad=0.3, light=LT, rough=0)
    for k in range(5): L.rect(x - s * 0.9 + k * s * 0.34, base - s * 0.8, x - s * 0.7 + k * s * 0.34, base - s * 0.55, '#C8D0D4', rough=0)
    L.rect(x - s, base - s * 1.0, x + s * 0.9, base - s * 0.9, '#E8C870', rough=0); [L.ellipse(x - s * 0.8 + k * s * 0.3, base - s * 1.1, s * 0.07, s * 0.09, '#2A2A30') for k in range(6)]
    for wx in (x - s * 0.7, x + s * 0.6): L.stroke([(wx + np.cos(a) * s * 0.26, base - s * 0.26 + np.sin(a) * s * 0.26) for a in np.linspace(0, 6.3, 22)], '#C8A048', s * 0.04)
    L.ellipse(x + s * 1.4, base - s * 0.6, s * 0.4, s * 0.2, '#5A3A2A', grad=0.4, light=LT); [L.stroke([(x + s * (1.2 + k * 0.15), base - s * 0.5), (x + s * (1.2 + k * 0.15), base)], '#3A2A1A', s * 0.06) for k in range(4)]
    L.tag('horse omnibus with knifeboard riders')


def wet_road(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#4A4A50', rough=0, grad=0.25)
    for _ in range(18): L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y + 30, H), rng.uniform(40, 140), rng.uniform(6, 18), 0, 14), '#8A8A94', alpha=0.35)
    for _ in range(80): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(4, 12), rng.uniform(2, 4), '#3A2E22', alpha=0.6)
    L.tag('wet granite setts'); L.tag('puddles'); L.tag('horse dung')


def trench(L, W, y, H, rng, arch=0.6):
    """Cut-and-cover: a deep trench down the road, timber shoring, the brick arch rising in rings."""
    L.rect(-20, y, W + 20, H, '#6A5A44', rough=0, grad=0.3); L.tag('London clay')
    L.poly([(W * 0.15, y), (W * 0.85, y), (W * 0.8, H), (W * 0.2, H)], '#3A3026', smooth=False)
    for k in range(8):
        yy = y + (H - y) * k / 8; L.stroke([(W * 0.15 + k * 6, yy), (W * 0.85 - k * 6, yy)], '#8A6A40', 14, smooth=False)
        for x in (W * 0.18, W * 0.82): L.stroke([(x, y), (x, H)], '#6A4A28', 18, smooth=False)
    L.tag('timber shoring'); L.tag('struts across the cut')
    cx = W / 2; ar = W * 0.28; ay = H - 30
    for k in range(int(14 * arch)):
        a0 = np.pi - k * np.pi / 14; a1 = a0 - np.pi / 14
        L.poly([(cx + np.cos(a0) * ar, ay - np.sin(a0) * ar), (cx + np.cos(a1) * ar, ay - np.sin(a1) * ar), (cx + np.cos(a1) * ar * 0.85, ay - np.sin(a1) * ar * 0.85), (cx + np.cos(a0) * ar * 0.85, ay - np.sin(a0) * ar * 0.85)], mix(STOCK, '#B85A3A', 0.4 + 0.2 * (k % 2)), grad=0.3, light=LT, smooth=False)
    L.tag('brick arch rings'); L.tag('arch centring')
    L.stroke([(cx - ar, ay), (cx - ar, ay - ar), (cx, ay - ar * 1.05)], '#8A6A40', 6)


def crane(L, x, base, h):
    L.stroke([(x, base), (x, base - h)], '#5A4028', 14); L.stroke([(x, base - h), (x + h * 0.6, base - h * 0.75)], '#5A4028', 10); L.stroke([(x + h * 0.6, base - h * 0.75), (x + h * 0.6, base - h * 0.35)], '#3A3A3A', 2)
    L.rect(x + h * 0.55, base - h * 0.35, x + h * 0.65, base - h * 0.28, '#6A4A30', rough=0); L.stroke([(x, base - h * 0.8), (x - h * 0.3, base)], '#5A4028', 8); L.tag('timber crane')


def spoil_cart(L, x, base, s, rng):
    L.poly([(x - s, base - s * 0.6), (x + s, base - s * 0.6), (x + s * 0.8, base - s * 0.2), (x - s * 0.8, base - s * 0.2)], '#6A4A30', smooth=False); L.poly(ell_pts(x, base - s * 0.62, s * 0.9, s * 0.25, 0, 14), '#5A4A38')
    for wx in (x - s * 0.5, x + s * 0.5): L.stroke([(wx + np.cos(a) * s * 0.22, base - s * 0.22 + np.sin(a) * s * 0.22) for a in np.linspace(0, 6.3, 20)], '#3A2A1A', s * 0.05)
    L.ellipse(x + s * 1.5, base - s * 0.6, s * 0.45, s * 0.22, '#5A3A2A'); [L.stroke([(x + s * (1.3 + k * 0.15), base - s * 0.5), (x + s * (1.3 + k * 0.15), base)], '#3A2A1A', s * 0.06) for k in range(4)]
    L.tag('spoil cart')


def cutting(L, W, y, H, rng):
    """The open cutting with brick retaining walls and a tunnel mouth at the far end."""
    L.rect(-20, y, W + 20, H, '#5A4A3A', rough=0)
    for side in (-1, 1):
        x0 = 0 if side < 0 else W * 0.7; x1 = W * 0.3 if side < 0 else W
        L.poly([(x0, y), (x1, y), (W * 0.42 if side < 0 else W * 0.58, H * 0.55), (x0, H)] if side < 0 else [(x0, y), (x1, y), (x1, H), (W * 0.58, H * 0.55)], mix(STOCK, SOOT, 0.35), grad=0.3, light=LT, smooth=False)
        for k in range(16): yy = y + k * (H - y) / 16; L.stroke([(x0, yy), (x1, yy)], SOOT, 1.5, alpha=0.4, smooth=False)
    L.tag('brick retaining walls'); L.tag('soot streaks')
    tx, ty = W / 2, H * 0.5; L.poly([(tx - 120, ty + 80)] + [(tx + np.cos(a) * 120, ty - np.sin(a) * 120 + 80 - 120) for a in np.linspace(np.pi, 0, 20)] + [(tx + 120, ty + 80)], '#0E0C0A')
    for k in range(12): a0 = np.pi - k * np.pi / 12; L.stroke([(tx + np.cos(a0) * 125, ty - 40 - np.sin(a0) * 125), (tx + np.cos(a0) * 150, ty - 40 - np.sin(a0) * 150)], STOCK, 10)
    L.tag('tunnel mouth')
    L.poly([(W * 0.44, H * 0.58), (W * 0.56, H * 0.58), (W * 0.9, H), (W * 0.1, H)], '#4A4038', smooth=False)
    for k in range(14): yy = H * 0.58 + (H - H * 0.58) * (k / 14) ** 1.4; L.stroke([(W * (0.44 - 0.34 * (yy - H * 0.58) / (H * 0.42)), yy), (W * (0.56 + 0.34 * (yy - H * 0.58) / (H * 0.42)), yy)], '#6A4A30', 4 + k * 0.6, smooth=False)
    for d in (-1, 1): L.stroke([(W * (0.5 + d * 0.03), H * 0.58), (W * (0.5 + d * 0.25), H)], '#A8A8B0', 4)
    L.tag('broad and standard gauge rails'); L.tag('sleepers')


def locomotive(L, x, base, s, rng, steam=True, f=1):
    """A green condensing tank engine of 1863 seen three-quarter front: boiler, copper-capped chimney, brass dome,
    side tanks, condensing pipes, buffer beam, big driving wheels."""
    L.rect(x - s * 0.7, base - s * 1.15, x + s * 0.7, base - s * 0.35, ENG, grad=0.45, light=LT, rough=0)
    L.poly(ell_pts(x, base - s * 0.8, s * 0.5, s * 0.5, 0, 30), mix(ENG, '#1A1A1A', 0.3), grad=0.5, light=LT); L.poly(ell_pts(x, base - s * 0.8, s * 0.42, s * 0.42, 0, 30), '#1E2A22')
    L.ellipse(x, base - s * 0.8, s * 0.08, s * 0.08, BRASS); [L.ellipse(x + np.cos(a) * s * 0.36, base - s * 0.8 + np.sin(a) * s * 0.36, s * 0.025, s * 0.025, BRASS) for a in np.linspace(0, 6.3, 12)]
    L.rect(x - s * 0.12, base - s * 1.7, x + s * 0.12, base - s * 1.2, '#1A1A1A', rough=0); L.rect(x - s * 0.16, base - s * 1.78, x + s * 0.16, base - s * 1.68, '#C87A3A', rough=0); L.tag('copper-capped chimney')
    L.poly(ell_pts(x + s * 0.35, base - s * 1.3, s * 0.1, s * 0.12, 0, 12), BRASS, grad=0.5, light=LT); L.tag('brass dome')
    for d in (-1, 1): L.stroke([(x + d * s * 0.6, base - s * 1.1), (x + d * s * 0.65, base - s * 0.5)], BRASS, s * 0.03); L.tag('condensing pipes')
    L.rect(x - s * 0.9, base - s * 0.38, x + s * 0.9, base - s * 0.22, '#A8302C', rough=0); [L.poly(ell_pts(x + d * s * 0.72, base - s * 0.3, s * 0.1, s * 0.1, 0, 12), '#2A2A2E', grad=0.4, light=LT) for d in (-1, 1)]
    L.tag('red buffer beam'); L.tag('buffers')
    for d in (-1, 1): L.poly(ell_pts(x + d * s * 0.45, base - s * 0.85, s * 0.06, s * 0.08, 0, 10), GAS); L.glow(x + d * s * 0.45, base - s * 0.85, s * 0.3, GAS, 0.4)
    L.tag('head lamps')
    for d in (-1, 1): L.stroke([(x + d * s * 0.55 + np.cos(a) * s * 0.3, base - s * 0.25 + np.sin(a) * s * 0.3) for a in np.linspace(3.3, 6.1, 14)], '#1A1A1A', s * 0.06)
    if steam:
        smoke(L, x, base - s * 1.8, s * 0.9, rng, 9); L.tag('steam and smoke')


def carriage_interior(L, W, H, rng):
    """A first-day gas-lit wooden carriage: varnished teak, button-back seats, a single gas lamp, smoke at the window."""
    L.rect(0, 0, W, H, '#6A3A22', grad=0.3, light=LT, rough=0)
    for k in range(int(W / 60)): L.stroke([(k * 60, 0), (k * 60, H)], '#5A3020', 2, alpha=0.5, smooth=False)
    L.tag('varnished teak panels')
    L.poly(ell_pts(W / 2, H * 0.04, W * 0.55, H * 0.08, 0, 30), '#4A2A1A'); L.tag('curved roof')
    L.poly(ell_pts(W / 2, H * 0.1, 40, 50, 0, 16), GAS); L.glow(W / 2, H * 0.12, W * 0.6, GAS, 0.45); L.stroke([(W / 2, 0), (W / 2, H * 0.06)], BRASS, 6); L.tag('gas lamp in the roof')
    for d in (-1, 1):
        wx = W / 2 + d * W * 0.32; L.rect(wx - W * 0.12, H * 0.18, wx + W * 0.12, H * 0.42, '#1A1612', rough=0)
        smoke(L, wx, H * 0.38, W * 0.08, rng, 6, '#8A8A84', True); L.rect(wx - W * 0.13, H * 0.18, wx + W * 0.13, H * 0.2, BRASS, rough=0)
    L.tag('windows full of tunnel smoke'); L.tag('brass window rails')
    for d in (-1, 1):
        sx = W / 2 + d * W * 0.32
        L.rect(sx - W * 0.17, H * 0.45, sx + W * 0.17, H * 0.75, '#2A3A5A', grad=0.3, light=LT, rough=0)
        for i in range(5):
            for j in range(3): L.ellipse(sx - W * 0.14 + i * W * 0.07, H * (0.5 + j * 0.08), 4, 4, '#1A2440')
    L.tag('button-back cloth seats'); L.rect(0, H * 0.75, W, H, '#3A2A1E', rough=0); L.tag('plank floor'); L.tag('luggage rack')
    L.stroke([(W * 0.05, H * 0.16), (W * 0.95, H * 0.16)], BRASS, 5)


def platform(L, W, y, H, rng):
    L.rect(-20, y, W + 20, H, '#8A847A', rough=0, grad=0.3); L.rect(-20, y - 16, W + 20, y, '#E8E4DA', rough=0); L.tag('platform edge')
    for k in range(10): L.stroke([(W * k / 10, y), (W * k / 10 + (k - 5) * 30, H)], '#6A645A', 2, alpha=0.4)
    L.tag('flagged platform')
    L.poly([(-20, y - 520), (W + 20, y - 520), (W + 20, y - 470), (-20, y - 470)], '#6A4A30', smooth=False); [L.poly([(x, y - 470), (x + 24, y - 470), (x + 12, y - 440)], '#6A4A30', smooth=False) for x in np.arange(-20, W, 24)]
    L.tag('wooden canopy with valance'); [L.stroke([(x, y - 470), (x, y)], '#2A3A30', 8, smooth=False) for x in (150, 650, 1150)]; L.tag('iron columns')


def modern_tube(L, W, H, rng, t=0.0):
    """Today's deep tube: a round tunnel, cable runs, and a modern train's lit cab."""
    L.rect(0, 0, W, H, '#14141A', rough=0)
    for k in range(12):
        r = W * (0.7 - k * 0.05); L.stroke([(W / 2 + np.cos(a) * r, H * 0.48 + np.sin(a) * r) for a in np.linspace(0, 6.3, 50)], '#2A2A34' if k % 2 else '#22222A', 18)
    L.tag('round tube tunnel'); L.tag('tunnel segment rings')
    for k in range(4): L.stroke([(W / 2 + np.cos(a) * W * 0.62, H * 0.48 + np.sin(a) * W * 0.62 - k * 8) for a in np.linspace(3.6, 5.8, 20)], '#3A3A44', 4)
    L.tag('cable runs')
    s = 0.6 + t * 0.4; cx, cy = W / 2, H * 0.55
    L.poly([(cx - W * 0.3 * s, cy + W * 0.25 * s), (cx - W * 0.3 * s, cy - W * 0.2 * s), (cx - W * 0.2 * s, cy - W * 0.3 * s), (cx + W * 0.2 * s, cy - W * 0.3 * s), (cx + W * 0.3 * s, cy - W * 0.2 * s), (cx + W * 0.3 * s, cy + W * 0.25 * s)], '#D8DCE0', grad=0.4, light=LT, smooth=False)
    L.poly([(cx - W * 0.22 * s, cy - W * 0.18 * s), (cx + W * 0.22 * s, cy - W * 0.18 * s), (cx + W * 0.2 * s, cy + W * 0.02 * s), (cx - W * 0.2 * s, cy + W * 0.02 * s)], '#1E2A3A', smooth=False)
    L.rect(cx - W * 0.3 * s, cy + W * 0.1 * s, cx + W * 0.3 * s, cy + W * 0.16 * s, '#C8302C', rough=0)
    for d in (-1, 1): L.ellipse(cx + d * W * 0.22 * s, cy + W * 0.06 * s, W * 0.025 * s, W * 0.02 * s, '#FFFFFF'); L.glow(cx + d * W * 0.22 * s, cy + W * 0.06 * s, W * 0.2 * s, '#FFFFFF', 0.5)
    L.tag('a modern tube train')
