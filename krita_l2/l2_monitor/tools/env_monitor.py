"""USS Monitor (launched 30 Jan 1862) environment library, Level-2. Continental Iron Works at Greenpoint, Brooklyn in a
winter thaw: a slipway, timber cradles, the East River and a crowd; Ericsson's drawing office; the Monitor (a low iron
raft with one round revolving turret and a little pilot house); CSS Virginia's sloped iron casemate at Hampton Roads;
the December storm off Cape Hatteras; the 2002 recovery barge lifting the turret. Palette: iron black and rust, river
grey-green, winter sky, gun-smoke white, brass, Navy blue."""
import numpy as np
from illus import *

LT = (0.6, -0.8)
IRON, IRON_L, RUST = '#2A2C30', '#5A5E66', '#8A4A2A'


def sky(L, W, y1, top='#8AA0B8', bot='#D8DCE0'):
    for k in range(60): L.rect(0, y1 * k / 60, W, y1 * (k + 1) / 60 + 3, mix(top, bot, k / 59), rough=0)


def water(L, W, y, H, rng, col='#4A5A5A', chop=1.0):
    L.rect(-20, y, W + 20, H, col, grad=0.3, rough=0)
    for _ in range(int(80 * chop)): x, yy = rng.uniform(0, W), rng.uniform(y, H); L.stroke([(x, yy), (x + rng.uniform(30, 90), yy)], '#8A9A9A', 2, alpha=0.6)
    L.tag('the river water')


def monitor(L, x, y, s, rng, turn=0.0, fire=0.0):
    """(x, y) = waterline centre; s = hull half-length."""
    L.poly([(x - s, y - s * 0.03), (x + s, y - s * 0.03), (x + s * 0.92, y + s * 0.05), (x - s * 0.9, y + s * 0.05)], IRON, grad=0.3, light=LT, smooth=False); L.tag('the flat iron raft deck, barely above water')
    L.rect(x - s * 0.95, y - s * 0.06, x + s * 0.95, y - s * 0.03, IRON_L, rough=0); [L.ellipse(x - s * 0.9 + k * s * 0.12, y - s * 0.045, 2, 2, '#8A8E96') for k in range(16)]; L.tag('rivets along the armour belt')
    tx, tr = x - s * 0.05, s * 0.22
    L.rect(tx - tr, y - s * 0.36, tx + tr, y - s * 0.06, IRON, grad=0.5, light=LT, rough=0); L.poly(ell_pts(tx, y - s * 0.36, tr, tr * 0.18, 0, 24), IRON_L); [L.stroke([(tx - tr, y - s * (0.1 + k * 0.05)), (tx + tr, y - s * (0.1 + k * 0.05))], '#1A1C20', 1, alpha=0.6) for k in range(4)]; L.tag('the round revolving turret')
    gx = tx + tr * 0.8 * np.sin(turn); L.poly(ell_pts(gx, y - s * 0.2, tr * 0.2 * max(0.2, np.cos(turn)), tr * 0.2, 0, 12), '#0A0A0C'); L.tag('a gun port')
    if fire: L.poly(ell_pts(gx + s * 0.25 * fire, y - s * 0.2, s * 0.3 * fire, s * 0.12 * fire, 0, 16, 0.3, rng), '#F4F2EC', alpha=0.8); L.poly(ell_pts(gx + s * 0.05, y - s * 0.18, s * 0.06, s * 0.04, 0, 10), '#FFB040'); L.tag('cannon fire')
    L.rect(x + s * 0.68, y - s * 0.14, x + s * 0.8, y - s * 0.03, IRON_L, grad=0.4, light=LT, rough=0); L.tag('the little pilot house at the bow')
    L.rect(x - s * 0.6, y - s * 0.1, x - s * 0.55, y - s * 0.03, IRON_L, rough=0); L.rect(x - s * 0.5, y - s * 0.1, x - s * 0.45, y - s * 0.03, IRON_L, rough=0); L.tag('two low smoke boxes')
    L.stroke([(tx, y - s * 0.36), (tx, y - s * 0.56)], '#3A3A40', 3); L.rect(tx + 2, y - s * 0.56, tx + s * 0.12, y - s * 0.49, '#E8E4DA', rough=0); L.rect(tx + 2, y - s * 0.56, tx + s * 0.05, y - s * 0.525, '#1E2A5A', rough=0); L.tag('the Union flag')


def virginia(L, x, y, s, rng, fire=0.0):
    L.poly([(x - s, y), (x - s * 0.7, y - s * 0.28), (x + s * 0.7, y - s * 0.28), (x + s, y)], '#3A3830', grad=0.4, light=LT, smooth=False); L.tag('CSS Virginia\'s sloped iron casemate')
    [L.stroke([(x - s * 0.9 + k * s * 0.1, y - 2), (x - s * 0.62 + k * s * 0.07, y - s * 0.27)], '#2A2820', 2, alpha=0.6) for k in range(19)]; L.tag('iron rail armour')
    L.rect(x - s * 0.05, y - s * 0.5, x + s * 0.07, y - s * 0.28, '#2A2A2A', rough=0); L.tag('her stubby funnel'); [L.poly(ell_pts(x + s * (k * 0.3 - 0.45), y - s * 0.12, s * 0.04, s * 0.03, 0, 8), '#0A0A0A') for k in range(4)]; L.tag('gun ports')
    if fire: [L.poly(ell_pts(x + s * (k * 0.3 - 0.45) - s * 0.2 * fire, y - s * 0.12, s * 0.25 * fire, s * 0.1 * fire, 0, 14, 0.3, rng), '#F4F2EC', alpha=0.75) for k in range(2)]; L.tag('a broadside')
    L.rect(x - s * 0.06, y - s * 0.58, x + s * 0.12, y - s * 0.52, '#8A1A1A', rough=0); L.tag('her flag')


def shipyard(L, W, H, rng, y0=1150):
    sky(L, W, y0, '#9AAAB8', '#E0E2E4'); L.tag('a grey January sky')
    for x in np.arange(-40, W, 230): h = rng.uniform(280, 520); L.rect(x, y0 - h, x + 210, y0, rng.choice(['#6A4A3A', '#7A5A44', '#5A4A40']), grad=0.3, light=LT, rough=0); L.poly([(x - 10, y0 - h), (x + 105, y0 - h - 90), (x + 220, y0 - h)], '#3A3430', smooth=False); [L.rect(x + 30 + j * 60, y0 - h * 0.6, x + 60 + j * 60, y0 - h * 0.4, '#2A3A4A', rough=0) for j in range(3)]
    L.tag('brick foundry sheds'); [L.rect(x, y0 - 700, x + 30, y0 - 300, '#4A3A30', rough=0) for x in (W * 0.2, W * 0.7)]; [L.poly(ell_pts(x + 15 + k * 30, y0 - 740 - k * 40, 40 + k * 10, 24, 0, 12), '#C8C4BC', alpha=0.6) for x in (W * 0.2, W * 0.7) for k in range(3)]; L.tag('smoking chimneys')
    L.rect(0, y0, W, H, '#5A6A68', rough=0); L.tag('the East River'); L.rect(0, y0 - 40, W, y0, '#3A4040', rough=0); L.tag('the far wharf')
    [L.poly(ell_pts(rng.uniform(0, W), rng.uniform(y0 - 120, y0 - 40), 50, 10, 0, 10), '#F4F2EC', alpha=0.7) for _ in range(6)]; L.tag('patches of snow')


def storm(L, W, H, rng):
    sky(L, W, H * 0.55, '#1A2028', '#4A5460'); [L.poly(ell_pts(rng.uniform(0, W), rng.uniform(0, H * 0.4), rng.uniform(200, 400), rng.uniform(60, 120), 0, 16, 0.3, rng), '#2A3038', alpha=0.8) for _ in range(10)]; L.tag('storm clouds')
    L.stroke([(W * 0.7, 0), (W * 0.66, H * 0.15), (W * 0.72, H * 0.2), (W * 0.65, H * 0.4)], '#E8F0FF', 6); L.tag('lightning')
    L.rect(0, H * 0.55, W, H, '#1E2E34', rough=0); L.tag('a heaving sea')


def waves(L, W, y, rng, n=8, h=120, col='#2E4048'):
    for k in range(n):
        x0 = rng.uniform(-200, W); L.poly([(x0, y), (x0 + 120, y - h * rng.uniform(0.6, 1.2)), (x0 + 260, y - h * 0.2), (x0 + 320, y)], col, smooth=True); L.poly(ell_pts(x0 + 130, y - h * 0.9, 50, 14, 0.3, 10), '#C8D8DC', alpha=0.7)
    L.tag('breaking waves and foam')


def barge(L, x, y, s, rng):
    L.rect(x - s, y - s * 0.12, x + s, y + s * 0.05, '#C8A040', grad=0.3, light=LT, rough=0); L.tag('the recovery barge')
    L.stroke([(x - s * 0.5, y - s * 0.12), (x + s * 0.3, y - s * 1.3)], '#E8C040', max(6, s * 0.05)); L.stroke([(x - s * 0.3, y - s * 0.12), (x + s * 0.4, y - s * 1.2)], '#C8A030', max(4, s * 0.03)); L.tag('a giant crane jib')
    L.rect(x - s * 0.9, y - s * 0.3, x - s * 0.6, y - s * 0.12, '#E8E4DA', rough=0); L.tag('the crane cab'); [L.rect(xx, y - s * 0.2, xx + s * 0.06, y - s * 0.12, '#E87A2A', rough=0) for xx in (x + s * 0.4, x + s * 0.55)]; L.tag('divers\' gear')
