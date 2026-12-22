"""Spearfish, South Dakota (22 Jan 1943) environment library, Level-2. A frozen small western town at dawn under the
pine-black Black Hills: brick and false-front stores on Main Street, a water tower, frosted windows, icicles, snow on
the road; then the chinook, a warm wind that clears the frost, drips the icicles and steams the snow; a 1940s sedan with
a frosted windscreen; a war-bond poster; and a big porch thermometer whose red line jumps. A 'warm' parameter, 0 to 1,
moves every helper from deep frost to thaw. Palette: dawn rose and steel blue, Black Hills pine, brick red, frost white,
chinook gold."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
BRICK, PINE, FROST = '#A85A40', '#1E3A2E', '#EEF6FA'


def dsky(L, W, y1, rng, warm=0.0):
    top, bot = mix('#3A5A8A', '#6A9AD0', warm), mix('#F0C8C0', '#F8E8C0', warm)
    for k in range(80): L.rect(0, y1 * k / 80, W, y1 * (k + 1) / 80 + 3, mix(top, bot, (k / 79) ** 1.1), rough=0)
    for _ in range(5):
        cx, cy, w = rng.uniform(0, W), rng.uniform(60, y1 * 0.5), rng.uniform(220, 380)
        L.poly(ell_pts(cx, cy, w * 0.5, w * 0.06, -0.08, 16, 0.15, rng), mix('#F4D8D0', '#FFF4E0', warm), alpha=0.7)
    L.tag('dawn sky'); L.tag('chinook arch clouds')


def hills(L, W, y, rng, warm=0.0):
    L.poly([(-20, y)] + [(x, y - 260 - 120 * np.sin(x / W * 3 + 1) - rng.uniform(0, 30)) for x in np.linspace(0, W, 30)] + [(W + 20, y)], '#3A5A6A')
    L.poly([(-20, y)] + [(x, y - 150 - 80 * np.sin(x / W * 5) - rng.uniform(0, 20)) for x in np.linspace(0, W, 40)] + [(W + 20, y)], PINE)
    for _ in range(80): x = rng.uniform(0, W); yy = y - rng.uniform(10, 160); L.poly([(x - 10, yy), (x, yy - 30), (x + 10, yy)], '#2A4A3A', smooth=False)
    for _ in range(int(40 * (1 - warm))): x = rng.uniform(0, W); yy = y - rng.uniform(10, 200); L.ellipse(x, yy, 12, 4, FROST, alpha=0.7)
    L.tag('the Black Hills'); L.tag('ponderosa pines'); L.tag('Lookout Mountain')


def storefront(L, x, base, w, h, rng, sign='DRUG', col=BRICK, warm=0.0, lit=True):
    L.rect(x, base - h, x + w, base, col, grad=0.35, light=LT, mottle=0.08)
    L.rect(x - 6, base - h - 30, x + w + 6, base - h, shade(col, 0.2), rough=0)   # false-front parapet
    L.rect(x + w * 0.1, base - h + 16, x + w * 0.9, base - h + 56, '#F4F0E0', rough=0); L.stroke([(x + w * 0.2, base - h + 36), (x + w * 0.8, base - h + 36)], '#2A2A30', 8)
    for k in range(3): L.rect(x + w * (0.1 + k * 0.28), base - h * 0.75, x + w * (0.3 + k * 0.28), base - h * 0.5, '#2A3A50', rough=0)
    L.rect(x + w * 0.06, base - h * 0.4, x + w * 0.94, base - 10, '#FFD890' if lit else '#3A4A5A', rough=0)
    if (1 - warm) > 0.05:
        for _ in range(int(30 * (1 - warm))): L.poly(ell_pts(x + rng.uniform(w * 0.08, w * 0.92), base - rng.uniform(16, h * 0.38), rng.uniform(8, 24), rng.uniform(6, 16), 0, 10), FROST, alpha=0.75 * (1 - warm))
    L.rect(x + w * 0.45, base - h * 0.4, x + w * 0.55, base, '#3A2A20', rough=0)
    L.rect(x - 10, base - h * 0.42, x + w + 10, base - h * 0.38, '#3A4048', rough=0)   # awning beam
    icicles(L, x - 10, x + w + 10, base - h * 0.38, rng, 1 - warm)
    L.rect(x - 10, base - h - 34, x + w + 10, base - h - 28, '#F4FAFF', alpha=1 - warm, rough=0)


def icicles(L, x0, x1, y, rng, length=1.0, drip=0.0):
    for x in np.arange(x0 + 6, x1, 14):
        l = rng.uniform(10, 46) * length
        if l > 3: L.poly([(x - 4, y), (x + 4, y), (x, y + l)], '#E0F2FA', alpha=0.9, smooth=False)
        if drip: L.ellipse(x, y + l + 6 + rng.uniform(0, 20), 2, 4, '#BFE4F4', alpha=drip)


def water_tower(L, x, base, s):
    for dx in (-0.35, 0.35): L.stroke([(x + dx * s, base), (x + dx * s * 0.7, base - s * 1.2)], '#5A5A64', 5)
    L.stroke([(x - s * 0.3, base - s * 0.5), (x + s * 0.3, base - s * 0.8)], '#5A5A64', 2); L.stroke([(x + s * 0.3, base - s * 0.5), (x - s * 0.3, base - s * 0.8)], '#5A5A64', 2)
    L.rect(x - s * 0.4, base - s * 1.65, x + s * 0.4, base - s * 1.2, '#C8C8D0', grad=0.4, light=LT, rough=0); L.poly([(x - s * 0.44, base - s * 1.65), (x, base - s * 1.9), (x + s * 0.44, base - s * 1.65)], '#8A8A94', smooth=False)


def road(L, W, y, H, rng, warm=0.0):
    L.rect(-20, y, W + 20, H, mix('#E8EEF4', '#6A5A4A', warm), rough=0, grad=0.25)
    for _ in range(80): L.ellipse(rng.uniform(0, W), rng.uniform(y, H), rng.uniform(10, 40), rng.uniform(3, 9), mix('#FFFFFF', '#8A9AA8', warm), alpha=0.6)
    L.stroke([(W * 0.4, y), (W * 0.2, H)], mix('#B8C0C8', '#4A3A2E', warm), 10, alpha=0.6); L.stroke([(W * 0.6, y), (W * 0.8, H)], mix('#B8C0C8', '#4A3A2E', warm), 10, alpha=0.6)
    if warm > 0.3: [L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y + 20, H), rng.uniform(40, 90), rng.uniform(8, 16), 0, 12), '#8AB0C8', alpha=0.5 * warm) for _ in range(8)]


def sedan(L, x, base, s, rng, col='#2A3A2A', frost=1.0):
    L.poly([(x - s, base - s * 0.15), (x - s * 0.95, base - s * 0.4), (x - s * 0.5, base - s * 0.45), (x - s * 0.35, base - s * 0.75), (x + s * 0.35, base - s * 0.75), (x + s * 0.55, base - s * 0.45), (x + s, base - s * 0.38), (x + s * 1.02, base - s * 0.15)], col, grad=0.45, light=LT)
    L.poly([(x - s * 0.3, base - s * 0.7), (x + s * 0.3, base - s * 0.7), (x + s * 0.45, base - s * 0.47), (x - s * 0.42, base - s * 0.47)], mix('#4A6A8A', FROST, frost * 0.9), smooth=False)
    L.stroke([(x, base - s * 0.7), (x, base - s * 0.47)], col, 4)
    for wx in (x - s * 0.62, x + s * 0.62): L.poly(ell_pts(wx, base - s * 0.12, s * 0.18, s * 0.18, 0, 20), '#141416'); L.poly(ell_pts(wx, base - s * 0.12, s * 0.08, s * 0.08, 0, 14), '#C8C8D0')
    L.rect(x + s * 0.92, base - s * 0.3, x + s * 1.02, base - s * 0.22, '#FFF4C8', rough=0); L.stroke([(x - s, base - s * 0.15), (x + s, base - s * 0.15)], '#C8C8D0', 3)
    if frost: L.rect(x - s * 0.95, base - s * 0.43, x + s * 0.95, base - s * 0.4, FROST, alpha=frost, rough=0)


def poster(L, x, y, w, h):
    L.rect(x, y, x + w, y + h, '#F4ECD8', rough=0); L.rect(x + w * 0.08, y + h * 0.06, x + w * 0.92, y + h * 0.5, '#2A4A8A', rough=0)
    L.poly([(x + w * 0.5 + np.cos(a) * w * (0.2 if k % 2 == 0 else 0.09), y + h * 0.28 + np.sin(a) * w * (0.2 if k % 2 == 0 else 0.09)) for k, a in enumerate(np.linspace(-np.pi / 2, 1.5 * np.pi, 11)[:10])], '#F4F2EC', smooth=False)
    L.rect(x + w * 0.08, y + h * 0.58, x + w * 0.92, y + h * 0.72, '#C9302C', rough=0); L.rect(x + w * 0.15, y + h * 0.78, x + w * 0.85, y + h * 0.86, '#2A2A30', rough=0)


def thermometer(L, x, y, s, val, rng):
    """A big enamel porch thermometer, -40 to 60 F; val in F."""
    L.rect(x - s * 0.2, y - s * 1.6, x + s * 0.2, y + s * 0.3, '#F4F0E4', grad=0.3, light=LT, rough=0); outline(L, [(x - s * 0.2, y - s * 1.6), (x + s * 0.2, y - s * 1.6), (x + s * 0.2, y + s * 0.3), (x - s * 0.2, y + s * 0.3)], 3, alpha=0.6)
    L.rect(x - s * 0.18, y - s * 1.58, x + s * 0.18, y - s * 1.4, '#C9302C', rough=0)
    for k in range(11):
        ty = y - s * (0.0 + k * 0.12); L.stroke([(x - s * 0.13, ty), (x - s * 0.05, ty)], '#2A2A30', 3)
        if k == 4: L.rect(x - s * 0.17, ty - 3, x - s * 0.13, ty + 3, '#2A6AC8', rough=0)   # 0 C / 32 F mark
    L.rect(x - s * 0.025, y - s * 1.35, x + s * 0.025, y, '#E8E8EC', rough=0)
    top = y - s * 1.2 * (val + 40) / 100.0; L.rect(x - s * 0.025, top, x + s * 0.025, y, '#D8202C', rough=0)
    L.poly(ell_pts(x, y + s * 0.08, s * 0.07, s * 0.07, 0, 16), '#D8202C', grad=0.4, light=LT)


def wind(L, W, H, rng, n=30, col='#FFE8B0'):
    for _ in range(n):
        x, y = rng.uniform(-100, W), rng.uniform(0, H); l = rng.uniform(120, 360)
        L.stroke([(x + t * l, y + np.sin(t * 3) * 20) for t in np.linspace(0, 1, 10)], col, 3, alpha=0.45)
