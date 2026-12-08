"""Silent Night kit: Joseph Mohr (young priest) and Franz Gruber (schoolmaster with guitar), stylised, not likenesses; snowy Oberndorf, church, river, organ, guitar."""
import numpy as np
from warren2 import AGE, Rig, bust, LINE
from kit2 import person, crowd
from props import hand
AGE['mohr'] = {**AGE['young'], 'hair': '#5A3A22', 'hair_hi': '#8A5A3A', 'brow': '#4A2E1A', 'glasses': None, 'suit': None, 'base': 'young', 'skin': '#F2C4A4', 'blush': '#F09A86', 'head_scale': (0.92, 1.02)}
AGE['gruber'] = {**AGE['young'], 'hair': '#2E2018', 'hair_hi': '#5A4030', 'brow': '#241812', 'glasses': None, 'suit': ('#3A4A3A', '#5A6A56', '#7A2E2A'), 'base': 'young', 'skin': '#EEB894', 'head_scale': (1.0, 0.98)}
CASSOCK = {'top': '#1E1E26', 'top_hi': '#3A3A46', 'shirt': '#F2F2EE'}
SNOW, SNOW2, NIGHT, NIGHT2, STONE, WOOD, GOLD, WARM = '#F2F6FA', '#D8E2EC', '#141E3A', '#2E3A6A', '#E8E2D6', '#7A5232', '#D8B04A', '#FFD88A'

def mohr(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    fm = bust(L, cx, cy, size, 'mohr', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, outfit=CASSOCK, body=body)
    if body:
        Rb = Rig(L, cx, cy, size, flip); Rb.poly([(470, 1000), (650, 1000), (640, 1060), (480, 1060)], '#F2F2EE', smooth=False)   # clerical collar
        for k in range(5): Rb.ell(560, 1150 + k * 80, 12, 12, '#3A3A46')
    return fm

def gruber(L, cx, cy, size, expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, body=True):
    fm = bust(L, cx, cy, size, 'gruber', expr=expr, look=look, blink=blink, mouth=mouth, flip=flip, body=body)
    R = Rig(L, cx, cy, size, flip); R.hx, R.hy = AGE['gruber']['head_scale']
    R.poly([(300, 600), (330, 780), (380, 860), (330, 700)], '#2E2018', rough=0.6)   # sideburn
    return fm

def guitar(L, x, y, s, ang=-0.5):
    dx, dy = np.cos(ang), np.sin(ang)
    L.ellipse(x, y, s * 0.32, s * 0.26, '#B87A3A', grad=0.3, light=(1, -1)); L.ellipse(x + dx * s * 0.3, y + dy * s * 0.3, s * 0.25, s * 0.2, '#B87A3A', grad=0.3, light=(1, -1))
    L.ellipse(x + dx * s * 0.18, y + dy * s * 0.18, s * 0.08, s * 0.08, '#2A1A10')
    L.stroke([(x + dx * s * 0.3, y + dy * s * 0.3), (x + dx * s * 1.0, y + dy * s * 1.0)], '#4A2E1A', s * 0.07, s * 0.06)
    L.rect(x + dx * s * 1.0 - s * 0.06, y + dy * s * 1.0 - s * 0.06, x + dx * s * 1.0 + s * 0.06, y + dy * s * 1.0 + s * 0.08, '#3A2414')
    for k in range(3): L.stroke([(x - dx * s * 0.1 + k * 3, y - dy * s * 0.1), (x + dx * s * 1.0 + k * 3, y + dy * s * 1.0)], '#E8E2D2', 1.5, alpha=0.7)

def church(L, x, base, s, lit=True):
    L.rect(x, base - s * 0.6, x + s, base, STONE, grad=0.2, light=(1, -1)); L.poly([(x - 20, base - s * 0.6), (x + s / 2, base - s * 0.95), (x + s + 20, base - s * 0.6)], '#5A3A30', grad=0.2, smooth=False)
    L.poly([(x - 20, base - s * 0.6), (x + s / 2, base - s * 0.95), (x + s + 20, base - s * 0.6), (x + s, base - s * 0.62), (x + s / 2, base - s * 0.9), (x, base - s * 0.62)], SNOW, smooth=False)
    tx = x + s * 0.05; L.rect(tx, base - s * 1.2, tx + s * 0.24, base - s * 0.55, STONE, grad=0.2, light=(1, -1))
    L.ellipse(tx + s * 0.12, base - s * 1.27, s * 0.13, s * 0.1, '#3A5A4A'); L.stroke([(tx + s * 0.12, base - s * 1.37), (tx + s * 0.12, base - s * 1.47)], GOLD, 5); L.stroke([(tx + s * 0.08, base - s * 1.43), (tx + s * 0.16, base - s * 1.43)], GOLD, 5)
    L.ellipse(tx + s * 0.12, base - s * 1.0, s * 0.06, s * 0.06, '#F2ECDC')
    for k in range(3): L.poly([(x + s * (0.38 + k * 0.2), base - s * 0.2), (x + s * (0.38 + k * 0.2), base - s * 0.42), (x + s * (0.43 + k * 0.2), base - s * 0.48), (x + s * (0.48 + k * 0.2), base - s * 0.42), (x + s * (0.48 + k * 0.2), base - s * 0.2)], WARM if lit else '#3A4A5A')
    if lit: L.glow(x + s * 0.6, base - s * 0.3, s * 0.5, WARM, 0.35)
    L.rect(x + s * 0.12, base - s * 0.25, x + s * 0.2, base, '#4A2E1A')

def cottage(L, x, base, w, h, lit=True):
    L.rect(x, base - h, x + w, base, '#E8DCC4', grad=0.2, light=(1, -1)); L.poly([(x - 15, base - h), (x + w / 2, base - h - w * 0.5), (x + w + 15, base - h)], SNOW, grad=0.1, smooth=False)
    L.rect(x + w * 0.2, base - h * 0.7, x + w * 0.42, base - h * 0.35, WARM if lit else '#3A4A5A'); L.rect(x + w * 0.58, base - h * 0.7, x + w * 0.8, base - h * 0.35, WARM if lit else '#3A4A5A')
    L.rect(x + w * 0.7, base - h - w * 0.45, x + w * 0.8, base - h - w * 0.2, '#6A5A4A')

def organ(L, x, base, s):
    L.rect(x, base - s * 0.5, x + s, base, WOOD, grad=0.2, light=(1, -1)); L.rect(x + s * 0.1, base - s * 0.45, x + s * 0.9, base - s * 0.3, '#F2ECDC')
    for k in range(14): L.stroke([(x + s * (0.12 + k * 0.055), base - s * 0.45), (x + s * (0.12 + k * 0.055), base - s * 0.32)], '#1A1A1A', 3)
    for k in range(11): h = s * (0.5 + 0.35 * np.sin(k / 10 * np.pi)); L.rect(x + s * (0.05 + k * 0.085), base - s * 0.5 - h, x + s * (0.11 + k * 0.085), base - s * 0.5, '#C9C2B0', grad=0.3, light=(1, -1))
