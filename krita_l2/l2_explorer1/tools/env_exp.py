"""Explorer 1 (launched the night of 31 Jan 1958) environment library, Level-2. Cape Canaveral at night: the Jupiter-C
(Juno I) rocket on its pad with the spinning top stage, a gantry, searchlights and palmettos; the blockhouse with
1950s consoles; the slim Explorer 1 with its striped body and four whip antennas; Sputnik's beeping sphere over a
1957 American street; Van Allen's lab with the cosmic-ray counter; Earth wrapped in glowing radiation belts.
Palette: night navy, searchlight white, rocket white and black, Explorer stripes, belt magenta and teal."""
import numpy as np
from illus import *
from env_nh import stars, planet, earth, SPACE, LT

NIGHT = '#0E1428'


def night_sky(L, W, H, rng, n=160):
    for k in range(60): L.rect(0, H * k / 60, W, H * (k + 1) / 60 + 3, mix('#06081A', '#1E2A4A', k / 59), rough=0)
    for _ in range(n): L.ellipse(rng.uniform(0, W), rng.uniform(0, H * 0.8), rng.uniform(1, 3), rng.uniform(1, 3), '#F4F0E8', alpha=rng.uniform(0.3, 1.0))
    L.tag('the night sky over the Cape')


def searchlights(L, x, y, rng, n=3):
    for k in range(n): a = -1.2 + k * 0.4; L.poly([(x + k * 60, y), (x + k * 60 + 1400 * np.cos(a) - 60, y + 1400 * np.sin(a)), (x + k * 60 + 1400 * np.cos(a) + 60, y + 1400 * np.sin(a))], '#E8F0FF', alpha=0.12, smooth=False)
    L.tag('searchlight beams')


def juno(L, x, base, s, rng, burn=0.0):
    L.rect(x - s * 0.09, base - s * 1.6, x + s * 0.09, base - s * 0.1, '#F4F2EC', grad=0.4, light=LT, rough=0); [L.rect(x - s * 0.09, base - s * (0.4 + k * 0.4), x + s * 0.09, base - s * (0.3 + k * 0.4), '#1A1A1E', rough=0) for k in range(3)]; L.tag('the Jupiter-C rocket, striped black and white')
    L.rect(x - s * 0.07, base - s * 2.0, x + s * 0.07, base - s * 1.6, '#C8C4BC', grad=0.4, light=LT, rough=0); L.tag('the spinning tub of small rockets'); L.rect(x - s * 0.015, base - s * 2.35, x + s * 0.015, base - s * 2.0, '#D8D4CC', rough=0); L.tag('Explorer 1 on top')
    for sx in (-1, 1): L.poly([(x + sx * s * 0.09, base - s * 0.3), (x + sx * s * 0.2, base - s * 0.1), (x + sx * s * 0.09, base - s * 0.1)], '#1A1A1E', smooth=False)
    L.tag('tail fins')
    if burn: L.poly([(x - s * 0.1, base - s * 0.1), (x + s * 0.1, base - s * 0.1), (x, base + s * 0.8 * burn)], '#FFB040', alpha=0.9, smooth=False); L.poly([(x - s * 0.05, base - s * 0.1), (x + s * 0.05, base - s * 0.1), (x, base + s * 0.45 * burn)], '#FFF4C8', smooth=False); L.tag('rocket flame')


def gantry(L, x, base, s):
    for tx in (x - s * 0.3, x + s * 0.3): L.stroke([(tx, base), (tx, base - s * 2.2)], '#C8302C', max(4, s * 0.03))
    [L.stroke([(x - s * 0.3, base - s * k * 0.2), (x + s * 0.3, base - s * (k + 1) * 0.2)], '#A82820', 3) for k in range(11)]; L.tag('the red service gantry')
    L.rect(x - s * 0.5, base - s * 0.06, x + s * 0.5, base, '#8A8A90', rough=0); L.tag('the launch stand')


def explorer(L, x, y, s, rng, spin=0.0):
    """Slim body (about 2 m long) along a diagonal; spin moves the stripes and antenna."""
    a = -0.6; ux, uy = np.cos(a), np.sin(a); px, py = -uy, ux
    pts = [(x - ux * s - px * s * 0.08, y - uy * s - py * s * 0.08), (x + ux * s - px * s * 0.08, y + uy * s - py * s * 0.08), (x + ux * s + px * s * 0.08, y + uy * s + py * s * 0.08), (x - ux * s + px * s * 0.08, y - uy * s + py * s * 0.08)]
    L.poly(pts, '#D8D4CC', grad=0.4, light=LT, smooth=False); L.tag('Explorer 1, a slim 14 kg satellite')
    for k in range(6):
        t = -0.6 + k * 0.2 + (spin % 0.2); c = (x + ux * s * t, y + uy * s * t); L.stroke([(c[0] - px * s * 0.08, c[1] - py * s * 0.08), (c[0] + px * s * 0.08, c[1] + py * s * 0.08)], '#2A2A30', max(3, s * 0.03))
    L.tag('its black and white heat stripes')
    L.poly([(x + ux * s - px * s * 0.08, y + uy * s - py * s * 0.08), (x + ux * s * 1.25, y + uy * s * 1.25), (x + ux * s + px * s * 0.08, y + uy * s + py * s * 0.08)], '#E8E4DA', smooth=False); L.tag('the nose')
    for k in range(4): b = spin * 3 + k * np.pi / 2; L.stroke([(x - ux * s * 0.1, y - uy * s * 0.1), (x - ux * s * 0.1 + s * 0.6 * np.cos(b), y - uy * s * 0.1 + s * 0.25 * np.sin(b))], '#C8C4BC', 2)
    L.tag('four whip antennas')


def sputnik(L, x, y, r, rng, beep=0.0):
    L.poly(ell_pts(x, y, r, r, 0, 24), '#D8D8E0', grad=0.6, light=LT); [L.stroke([(x - r * 0.5, y + r * 0.3), (x - r * 0.5 - r * 3 * np.cos(t), y + r * 0.3 + r * 3 * np.sin(t))], '#C8C8D0', 2) for t in (0.3, 0.5, 0.9, 1.1)]; L.tag('Sputnik with its four antennas')
    if beep: [L.poly(ell_pts(x, y, r * (1.5 + k * 0.6) * beep, r * (1.5 + k * 0.6) * beep, 0, 24), '#BFD8FF', alpha=0.25 - k * 0.07) for k in range(3)]; L.tag('beep, beep')


def town1957(L, W, H, rng, y0=1300):
    night_sky(L, W, y0, rng)
    for x in np.arange(-30, W, 250):
        h = rng.uniform(220, 360); L.rect(x, y0 - h, x + 230, y0, rng.choice(['#3A3A50', '#4A4458', '#2E3448']), rough=0); L.poly([(x - 10, y0 - h), (x + 115, y0 - h - 100), (x + 240, y0 - h)], '#1E2030', smooth=False)
        [L.rect(x + 30 + j * 80, y0 - h * 0.6, x + 70 + j * 80, y0 - h * 0.35, '#FFD880', alpha=0.85, rough=0) for j in range(2)]
    L.tag('a 1957 American street of houses'); L.tag('lit windows')
    L.rect(0, y0, W, H, '#2A2A34', rough=0); L.tag('the street'); [L.stroke([(x, y0 - 10), (x, y0 - 300)], '#1A1A1E', 4) for x in (W * 0.2, W * 0.7)]; [L.poly(ell_pts(x, y0 - 300, 30, 16, 0, 10), '#FFE8A0', alpha=0.8) for x in (W * 0.2, W * 0.7)]; L.tag('street lamps')


def belts(L, x, y, r, rng, glow=1.0):
    for k, (rx, col) in enumerate(((2.2, '#C850A8'), (1.6, '#40B0B0'))):
        for j in range(4): L.poly(ell_pts(x, y, r * rx * (1 - j * 0.08), r * rx * 0.55 * (1 - j * 0.12), 0, 40), col, alpha=0.22 * glow)
    L.poly(ell_pts(x, y, r * 1.15, r * 0.6, 0, 30), SPACE, alpha=0.5); L.tag('the glowing Van Allen radiation belts')
