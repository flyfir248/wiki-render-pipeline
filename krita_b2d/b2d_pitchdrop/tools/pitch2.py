"""Pitch drop kit: a 1920s physics professor and a later custodian (both stylised, not likenesses) on the Buffett rig, bell jar + funnel, lab bench, chalkboard, hammer, camera."""
import numpy as np
from warren2 import AGE, Rig, bust, LINE
from kit2 import person, crowd
from props import hand, books
AGE['prof'] = {**AGE['middle'], 'hair': '#5A4A3E', 'hair_hi': '#7A6A5E', 'brow': '#4A3A2E', 'glasses': 'round', 'suit': ('#4A3E34', '#6A5A4C', '#7A2E2A'), 'base': 'middle', 'skin': '#EEB494', 'head_scale': (1.02, 1.0)}
AGE['keeper'] = {**AGE['elder'], 'hair': '#D8D4CC', 'hair_hi': '#F2EEE6', 'brow': '#B8B2A8', 'glasses': 'big', 'suit': None, 'base': 'elder', 'skin': '#EEB898', 'head_scale': (1.06, 0.98)}
CARDIGAN = {'top': '#7A6A4A', 'top_hi': '#9A8A66', 'shirt': '#DCE4EC'}
PITCH, PITCH_HI, GLASS, WOOD, WOOD2, BOARD = '#141210', '#3A3632', '#CFE4EE', '#6A4A30', '#8A6444', '#2E3E36'

def prof(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    fm = bust(L, cx, cy, size, 'prof', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['prof']['head_scale']
    R.poly([(720, 650), (780, 628), (850, 634), (876, 668), (830, 684), (770, 678), (726, 688)], '#5A4A3E', rough=0.8)   # moustache
    return fm

def keeper(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    fm = bust(L, cx, cy, size, 'keeper', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=CARDIGAN, body=body)
    if body:
        Rb = Rig(L, cx, cy, size, flip)
        for k in range(4): Rb.ell(560, 1220 + k * 90, 16, 16, '#4A3E2E')   # cardigan buttons
    return fm

def belljar(L, cx, base, h, drop=0.5, drops=9, lit=False):
    """Stand, funnel full of pitch, a hanging drop (0..1), a beaker of old drops, under a glass dome."""
    w = h * 0.5
    if lit: L.ellipse(cx, base - h * 0.5, w * 0.9, h * 0.5, '#FFF2C8', alpha=0.12)   # soft backlight, drawn first so the pitch stays black
    L.rect(cx - w * 0.7, base - h * 0.04, cx + w * 0.7, base, WOOD, grad=0.2, light=(1, -1))
    L.rect(cx - w * 0.38, base - h * 0.24, cx + w * 0.38, base - h * 0.04, GLASS, alpha=0.5)   # beaker
    L.rect(cx - w * 0.36, base - h * 0.12, cx + w * 0.36, base - h * 0.05, PITCH, grad=0.2)
    for k in range(min(drops, 9) - 1): L.ellipse(cx - w * 0.28 + k * w * 0.07, base - h * 0.125, w * 0.05, h * 0.02, PITCH_HI)
    L.stroke([(cx - w * 0.5, base - h * 0.04), (cx - w * 0.5, base - h * 0.72)], '#8A8A8A', h * 0.012, smooth=False); L.stroke([(cx - w * 0.5, base - h * 0.62), (cx - w * 0.2, base - h * 0.62)], '#8A8A8A', h * 0.012, smooth=False)
    L.poly([(cx - w * 0.32, base - h * 0.78), (cx + w * 0.32, base - h * 0.78), (cx + w * 0.05, base - h * 0.55), (cx + w * 0.05, base - h * 0.48), (cx - w * 0.05, base - h * 0.48), (cx - w * 0.05, base - h * 0.55)], GLASS, alpha=0.55, smooth=False)
    L.poly([(cx - w * 0.3, base - h * 0.77), (cx + w * 0.3, base - h * 0.77), (cx + w * 0.04, base - h * 0.56), (cx - w * 0.04, base - h * 0.56)], PITCH, grad=0.3, light=(1, -1), smooth=False)
    dl = h * (0.04 + 0.16 * drop); L.stroke([(cx, base - h * 0.48), (cx, base - h * 0.48 + dl * 0.7)], PITCH, w * 0.06, w * 0.04)
    L.ellipse(cx, base - h * 0.48 + dl, w * (0.05 + 0.06 * drop), h * (0.02 + 0.05 * drop), PITCH, grad=0.3, light=(1, -1)); L.ellipse(cx - w * 0.03, base - h * 0.48 + dl - h * 0.02, w * 0.015, h * 0.01, '#8A8A8A', alpha=0.7)
    L.poly([(cx - w * 0.62, base - h * 0.04), (cx - w * 0.62, base - h * 0.8), (cx - w * 0.4, base - h * 0.97), (cx + w * 0.4, base - h * 0.97), (cx + w * 0.62, base - h * 0.8), (cx + w * 0.62, base - h * 0.04)], GLASS, alpha=0.08)
    L.stroke([(cx - w * 0.62, base - h * 0.04), (cx - w * 0.62, base - h * 0.8), (cx - w * 0.4, base - h * 0.97), (cx + w * 0.4, base - h * 0.97), (cx + w * 0.62, base - h * 0.8), (cx + w * 0.62, base - h * 0.04)], '#E8F2F6', h * 0.006, alpha=0.7, smooth=False)
    L.stroke([(cx - w * 0.5, base - h * 0.85), (cx - w * 0.48, base - h * 0.3)], '#FFFFFF', h * 0.012, alpha=0.55)
    L.ellipse(cx, base - h * 0.99, w * 0.06, h * 0.02, '#B8B8B8')

def chalkboard(L, x0, y0, x1, y1, rng):
    L.rect(x0 - 20, y0 - 20, x1 + 20, y1 + 20, WOOD, grad=0.2); L.rect(x0, y0, x1, y1, BOARD, grad=0.2, streak=0.1)
    L.poly([(x0 + 80, y0 + 80), (x0 + 300, y0 + 80), (x0 + 200, y0 + 260)], '#E8E4D8', alpha=0.0)
    L.stroke([(x0 + 80, y0 + 80), (x0 + 300, y0 + 80), (x0 + 200, y0 + 260), (x0 + 80, y0 + 80)], '#E8E4D8', 6, alpha=0.8, smooth=False)
    L.stroke([(x0 + 200, y0 + 260), (x0 + 200, y0 + 330)], '#E8E4D8', 6, alpha=0.8); L.ellipse(x0 + 200, y0 + 360, 18, 26, '#E8E4D8', alpha=0.8)
    for k in range(6): L.stroke([(x0 + 420, y0 + 90 + k * 60), (x0 + 420 + rng.uniform(150, 400), y0 + 90 + k * 60)], '#E8E4D8', 5, alpha=0.6)   # chalk scribbles, not words

def clock(L, cx, cy, r):
    L.ellipse(cx, cy, r, r, WOOD, grad=0.2); L.ellipse(cx, cy, r * 0.86, r * 0.86, '#F2ECDC')
    for k in range(12): a = k * 0.5236; L.ellipse(cx + np.cos(a) * r * 0.72, cy + np.sin(a) * r * 0.72, r * 0.04, r * 0.04, '#3A3A3E')
    L.stroke([(cx, cy), (cx + r * 0.4, cy - r * 0.3)], '#1A1A1E', r * 0.06); L.stroke([(cx, cy), (cx - r * 0.1, cy - r * 0.65)], '#1A1A1E', r * 0.04)

def hammer(L, x, y, s, ang=-0.6):
    dx, dy = np.cos(ang), np.sin(ang)
    L.stroke([(x, y), (x + dx * s, y + dy * s)], '#8A6444', s * 0.07, s * 0.06)
    hx, hy = x + dx * s, y + dy * s; px, py = -dy, dx
    L.poly([(hx + px * s * 0.25, hy + py * s * 0.25), (hx - px * s * 0.25, hy - py * s * 0.25), (hx - px * s * 0.25 + dx * s * 0.14, hy - py * s * 0.25 + dy * s * 0.14), (hx + px * s * 0.25 + dx * s * 0.14, hy + py * s * 0.25 + dy * s * 0.14)], '#5A5A60', grad=0.3, light=(1, -1), smooth=False)

def camera(L, x, base, s, broken=False):
    for a in (-0.35, 0, 0.35): L.stroke([(x, base - s * 0.6), (x + np.sin(a) * s * 0.5, base)], '#3A3A3E', s * 0.03, smooth=False)
    L.rect(x - s * 0.25, base - s * 0.85, x + s * 0.2, base - s * 0.6, '#2A2A2E', grad=0.2); L.ellipse(x + s * 0.26, base - s * 0.72, s * 0.1, s * 0.1, '#4A5A6A'); L.ellipse(x + s * 0.26, base - s * 0.72, s * 0.05, s * 0.05, '#1A1A1E')
    L.ellipse(x - s * 0.18, base - s * 0.8, s * 0.025, s * 0.025, '#C9302C' if broken else '#4AC84A')
