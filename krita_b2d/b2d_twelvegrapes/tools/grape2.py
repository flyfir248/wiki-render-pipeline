"""Twelve grapes kit: a fictional Spanish teen (today) and a 1909 Alicante grape grower on the Buffett rig, grape bunches, clock tower, vineyard, plaza."""
import numpy as np
from warren2 import AGE, Rig, bust, LINE
from kit2 import person, crowd
from props import hand
AGE['lucia'] = {**AGE['teen'], 'hair': '#2A1A12', 'hair_hi': '#5A3A28', 'brow': '#24160E', 'glasses': None, 'suit': None, 'base': 'teen', 'skin': '#E8B08A', 'blush': '#F0907A', 'long': True, 'head_scale': (0.95, 0.98)}
AGE['grower'] = {**AGE['middle'], 'hair': '#3A2A20', 'hair_hi': '#6A5040', 'brow': '#2E2018', 'glasses': None, 'suit': None, 'base': 'middle', 'skin': '#D0946A', 'head_scale': (1.06, 0.96)}
PARTY = {'top': '#C9302C', 'top_hi': '#E8504A', 'shirt': '#F2E8D0'}
SMOCK = {'top': '#4A5A7A', 'top_hi': '#6A7A9A', 'shirt': '#E8DCC0'}
GRAPE, GRAPE2, VINE, VINE2, STONE, BRICK, NIGHT, GOLD = '#B8C85A', '#D8E07A', '#4A7A3A', '#6A9A4A', '#E8DCC4', '#B8604A', '#141E3A', '#E8C04A'

def lucia(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True, cheeks=False):
    R0 = Rig(L, cx, cy, size, flip); R0.hx, R0.hy = AGE['lucia']['head_scale']
    R0.poly([(300, 220), (210, 520), (200, 900), (260, 1080), (420, 1100), (470, 900), (460, 500), (420, 240)], '#2A1A12', grad=0.2, light=(1, -1), streak=0.15)
    fm = bust(L, cx, cy, size, 'lucia', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=PARTY, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['lucia']['head_scale']
    R.poly([(330, 170), (420, 120), (470, 160), (380, 220)], GOLD, smooth=False)   # party hair clip
    if cheeks: R.ell(720, 640, 80, 70, AGE['lucia']['skin'], grad=0.3, light=(1, -1)); R.ell(735, 640, 40, 30, '#F0907A', alpha=0.5)   # mouth full of grapes
    return fm

def grower(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    fm = bust(L, cx, cy, size, 'grower', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=SMOCK, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['grower']['head_scale']
    R.poly([(720, 650), (780, 630), (850, 636), (876, 670), (830, 686), (770, 680), (726, 690)], '#3A2A20', rough=0.8)
    R.poly([(120, 320), (400, 270), (700, 270), (980, 320), (900, 360), (560, 340), (200, 360)], '#D8C08A', grad=0.2, light=(1, -1))   # straw hat
    R.poly([(320, 300), (360, 160), (470, 110), (640, 110), (740, 160), (780, 300)], '#E8D09A', grad=0.25, light=(1, -1), streak=0.12)
    R.stroke([(330, 270), (770, 270)], '#3A2A20', 20, 20)
    if body:
        Rb = Rig(L, cx, cy, size, flip); Rb.poly([(150, 1400), (970, 1400), (960, 1480), (160, 1480)], '#C9302C', smooth=False)   # sash
    return fm

def bunch(L, x, y, s, col=GRAPE):
    L.stroke([(x, y - s * 0.55), (x + s * 0.05, y - s * 0.75)], '#6A5038', s * 0.06)
    L.poly([(x + s * 0.05, y - s * 0.65), (x + s * 0.45, y - s * 0.75), (x + s * 0.3, y - s * 0.5)], VINE2, smooth=True)
    for r in range(5):
        for c in range(5 - r):
            gx = x + (c - (4 - r) / 2) * s * 0.18; gy = y - s * 0.45 + r * s * 0.17
            L.ellipse(gx, gy, s * 0.1, s * 0.1, col, grad=0.35, light=(1, -1))
    L.ellipse(x - s * 0.1, y - s * 0.42, s * 0.03, s * 0.03, '#FFFFFF', alpha=0.6)

def grapes_ring(L, cx, cy, r, s, eaten=0, col=GRAPE):
    for k in range(12):
        a = -np.pi / 2 + k * np.pi / 6
        if k < eaten: L.ellipse(cx + np.cos(a) * r, cy + np.sin(a) * r, s * 0.4, s * 0.4, '#E8E2D6', alpha=0.4); continue
        L.ellipse(cx + np.cos(a) * r, cy + np.sin(a) * r, s, s, col, grad=0.35, light=(1, -1))

def clock_tower(L, x, base, s, lit=True):
    L.rect(x, base - s * 0.55, x + s, base, BRICK, grad=0.2, light=(1, -1), streak=0.06)
    for r in range(2):
        for c in range(5): L.rect(x + s * (0.08 + c * 0.18), base - s * (0.48 - r * 0.22), x + s * (0.17 + c * 0.18), base - s * (0.33 - r * 0.22), '#FFE2A0' if lit and (r + c) % 2 else '#3A4A5A')
    L.rect(x + s * 0.35, base - s * 0.9, x + s * 0.65, base - s * 0.55, STONE, grad=0.2, light=(1, -1))
    L.ellipse(x + s * 0.5, base - s * 0.73, s * 0.11, s * 0.11, '#F6F2E0'); L.stroke([(x + s * 0.5, base - s * 0.73), (x + s * 0.5, base - s * 0.81)], '#1A1A1E', 4); L.stroke([(x + s * 0.5, base - s * 0.73), (x + s * 0.5, base - s * 0.79)], '#1A1A1E', 6)
    L.stroke([(x + s * 0.5, base - s * 0.9), (x + s * 0.5, base - s * 1.05)], '#3A3A3E', 5); L.ellipse(x + s * 0.5, base - s * 1.07, s * 0.035, s * 0.035, GOLD)   # time ball
    L.rect(x - 10, base - s * 0.57, x + s + 10, base - s * 0.55, STONE)
    if lit: L.glow(x + s * 0.5, base - s * 0.73, s * 0.3, '#FFF2C8', 0.35)

def big_clock(L, cx, cy, r, hour_hand=0.0):
    L.ellipse(cx, cy, r * 1.08, r * 1.08, '#3A3A3E'); L.ellipse(cx, cy, r, r, '#F6F2E0', grad=0.2, light=(1, -1))
    for k in range(12): a = k * np.pi / 6; L.stroke([(cx + np.cos(a) * r * 0.8, cy + np.sin(a) * r * 0.8), (cx + np.cos(a) * r * 0.92, cy + np.sin(a) * r * 0.92)], '#1A1A1E', r * 0.04, smooth=False)
    L.stroke([(cx, cy), (cx, cy - r * 0.55)], '#1A1A1E', r * 0.06); L.stroke([(cx, cy), (cx + np.sin(hour_hand) * r * 0.75, cy - np.cos(hour_hand) * r * 0.75)], '#1A1A1E', r * 0.035)
    L.ellipse(cx, cy, r * 0.05, r * 0.05, GOLD)
