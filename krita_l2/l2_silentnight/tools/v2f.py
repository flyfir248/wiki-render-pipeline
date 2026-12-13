"""Silent Night Short (25 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots V2PROJ=<proj> python v2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('V2PROJ', '/home/user/v2proj')
S = json.load(open(f'{P}/spec.json')); TM = {x['line']: x for x in json.load(open(f'{P}/audio/timing.json'))}
def durations():
    out, by = {}, {}
    for s in S['shots']: by.setdefault(s['line'], []).append(s)
    for li, ss in by.items():
        x = TM[li]; nx = TM.get(li + 1); span = (nx['start'] if nx else x['end'] + S.get('tail', 0.6)) - x['start']
        tot = sum(s.get('share', 1) for s in ss)
        for s in ss: out[s['id']] = round(span * s.get('share', 1) / tot, 3)
    return out
D = durations()
def _save(self):
    m = dict(name=f'{self.sid} {self.title}', size=[1080, 1920], fps=24, duration=self.dur, shot_size=self.size,
             camera=dict(keys=self.camera), layers=self.layers, atmo=self.atmo, grade=self.grade, vignette=self.vignette)
    json.dump(m, open(os.path.join(self.dir, 'shot.json'), 'w'), indent=1); return m
Shot.save = _save
CX, CY = 540, 960
def cam(kind, d, amt=1.0): return shotlib.cam(kind, d, amt, CX, CY)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
OX, OY = 120, 190   # frame origin on the BG canvas
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY
rng = np.random.default_rng(2512)



from env_silent import *
ATMO_SNOW = [dict(kind='leaves', count=140, color='#EEF2FF', drift=60, life=7), dict(kind='haze', y=1150, height=420, color='#6A7AB0', opacity=0.22)]
ATMO_CHURCH = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE6A0', opacity=0.35), dict(kind='shafts', x=640, angle=-8, count=3, color='#FFE6A0', opacity=0.2)]
GROUND = 1260 + OY


def village_bg(name='bg', church=True, river=True):
    b = new_layer(BGW, BGH, name); night_sky(b, BGW, 1000, rng, moon=(1060, 330)); alps(b, BGW, 1060, rng)
    if river: salzach(b, BGW, 1060, 1160, rng, lights=(300, 520, 900))
    snow_ground(b, BGW, 1150, BGH, rng)
    for k, x in enumerate((80, 230, 1000, 1180)): cottage(b, x, 1170 + (k % 2) * 8, 110, 80, rng, balcony=False)
    for x in (380, 620, 820, 1250): fir(b, x, 1172, rng.uniform(110, 160), rng, dark=True)
    b.tag('distant cottages'); return b


def villagers_layer(name, n, x0, x1, base, h0, h1, lanterns=True, seed=7):
    import crowd2 as _c2
    keep = _c2.COATS; _c2.COATS = ['#2E3A5A', '#3A2E26', '#2E4A3E', '#4A3A2E', '#5A2E2A', '#3A3440', '#6A5A4A', '#2A2A30']   # 1818 village wool: dark, muted
    L = new_layer(1300, 700, name, krita=True); r = np.random.default_rng(seed)
    xs = np.linspace(x0, x1, n) + r.uniform(-30, 30, n)
    for k, x in enumerate(xs):
        h = h0 + (h1 - h0) * r.uniform(); b = base + r.uniform(-20, 20)
        person_back(L, x, b, h, r, rim=1, key='#FFD27A', raise_arm=False, hat=r.choice(['none', 'cap']))
        if lanterns and k % 2 == 0: lantern(L, x + h * 0.55, b - h * 0.2, h * 0.22)
    _c2.COATS = keep
    L.tag('villagers in winter coats')
    if lanterns: L.tag('lanterns')
    return L


def portrait_frames(s, who, exprs, look, pos, extra=None, seed=31, mouth=None):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:2]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k == 1 else 0.0, mouth=(mouth if k == 2 else None), rng=np.random.default_rng(seed))
        if extra: extra(L)
        L.tag('Joseph Mohr' if who == 'mohr' else 'Franz Gruber'); fr.append(L)
    d = s.dur; s.frames([f'{who[:2]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['Joseph Mohr' if who == 'mohr' else 'Franz Gruber'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]])


def candle_fg(name='fg'):
    g = new_layer(1300, 2200, name)
    for x, h in ((230, 300), (1080, 260)): candle(g, x, 2100, h, 70)
    g.tag('altar candle, close, left'); g.tag('altar candle, close, right')
    for _ in range(30): g.ellipse(rng.uniform(0, 1300), rng.uniform(0, 2200), rng.uniform(6, 20), rng.uniform(6, 20), WARM, alpha=0.18)
    g.tag('candle bokeh'); return g


if want('s01') or want('s10'):
    for sid in [x for x in ('s01', 's10') if want(x)]:
        cam1 = [[0, 540, 1000, 1.0], [D[sid], 540, 1030, 1.1]] if sid == 's01' else [[0, 540, 1030, 1.1], [D[sid], 540, 1000, 1.0]]
        s = Shot(sid, D[sid], 'wide', cam1, 'Christmas Eve, 1818' if sid == 's01' else 'Loop')
        s.layer('bg', village_bg(), 'BG', 0.3, BGP)
        h = new_layer(1100, 1100, 'church'); church_nicholas(h, 560, 1060, 560, rng); s.layer('church', h, 'HERO', 0.55, (-20, 300))
        m = new_layer(1300, 900, 'village')
        snow_ground(m, 1300, 380, 900, rng, path=((640, 900), (430, 400)))
        cottage(m, 120, 420, 220, 170, rng); cottage(m, 1150, 430, 240, 180, rng); m.tag('snowy cottages'); m.tag('lit windows'); m.tag('chimney smoke'); m.tag('carved balconies')
        fir(m, 330, 430, 260, rng); fir(m, 960, 440, 230, rng); fence(m, 300, 900, 520, rng); woodpile(m, 1000, 470, 150, rng); sledge(m, 820, 600, 90)
        lantern(m, 520, 300, 30); m.stroke([(520, 268), (520, 520)], '#2A2A2A', 6); m.tag('lantern post')
        s.layer('village', m, 'MID', 0.75, (-110, 1080))
        s.layer('villagers', villagers_layer('villagers', 3, 380, 640, 640, 120, 150, seed=11), 'MID', 0.8, (-110, 1080), path=[[0, -110, 1080], [D[sid], -90, 1060]])
        g = new_layer(1300, 2200, 'fg'); fir(g, 1220, 2200, 900, rng); g.poly([(-20, 2200), (-20, 1800), (200, 1760), (420, 1900), (520, 2200)], SNOW, grad=0.3, light=LT); g.poly([(0, 1820), (200, 1780), (380, 1880)], SNOW_L, alpha=0.8)
        g.tag('snowy fir, close'); g.tag('snowbank, left'); s.layer('fg', g, 'FG', 1.35, (-120, -100), blur=3)
        s.atmo = ATMO_SNOW; s.save()


def nave_shot_bg(name='bg'):
    b = new_layer(BGW, BGH, name); nave_interior(b, BGW, BGH, rng, floor_y=1700); return b


if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.15), 'A problem')
    s.layer('bg', nave_shot_bg(), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1300, 800, 'organ_loft'); organ(m, 1020, 620, 380, 480, rng)
    m.rect(0, 620, 1300, 680, '#4A2E1E', grad=0.3, light=LT, rough=0); [m.rect(40 + k * 60, 560, 56 + k * 60, 620, '#5A3A26', rough=0) for k in range(10)]; m.tag('loft balustrade')
    for _ in range(6): x = rng.uniform(700, 1250); m.poly(ell_pts(x, 720, rng.uniform(30, 70), 8, 0, 12), '#2A3A5A', alpha=0.7); m.stroke([(x - 20, 716), (x + 10, 716)], '#8AA0C8', 2, alpha=0.6)
    m.tag('puddles under the organ'); candle(m, 200, 560, 120, 18); m.tag('loft candle')
    s.layer('organ_loft', m, 'MID', 0.6, (-110, 1000))
    portrait_frames(s, 'mohr', ('surprise', 'surprise', 'focus'), (0.6, 0.3), (-60, 520))
    s.layer('fg', candle_fg(), 'FG', 1.3, (-120, -100), blur=5)
    s.atmo = ATMO_CHURCH; s.save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.4), 'The flooded river')
    b = new_layer(BGW, BGH, 'bg'); night_sky(b, BGW, 900, rng, moon=(300, 260)); alps(b, BGW, 960, rng); snow_ground(b, BGW, 950, 1100, rng)
    church_nicholas(b, 900, 1020, 260, rng, glow=0.7); [cottage(b, x, 1030, 90, 64, rng, balcony=False) for x in (200, 360, 1180)]; b.tag('Oberndorf on the far bank')
    salzach(b, BGW, 1080, BGH, rng, flood=True, lights=(330, 820, 1150)); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'flood')
    for x in np.arange(0, 1300, 70): m.rect(x, 200 + 30 * np.sin(x / 200), x + 8, 300, WOOD, rough=0)
    m.tag('drowned fence'); m.poly([(500, 340), (760, 330), (740, 380), (520, 384)], WOOD_D, grad=0.3, light=LT); m.stroke([(500, 336), (760, 326)], SNOW, 4); m.stroke([(640, 330), (600, 140)], WOOD, 6); m.tag('boat moored')
    m.stroke([(640, 330), (380, 420)], '#8A7A60', 2); m.tag('mooring rope')
    for _ in range(40): x = rng.uniform(0, 1300); m.stroke([(x, 520), (x + rng.uniform(-10, 10), 520 - rng.uniform(40, 100))], '#8A8460', 3, 1)
    m.tag('reeds in the water')
    for _ in range(10): x, y = rng.uniform(0, 1300), rng.uniform(380, 800); m.poly(ell_pts(x, y, rng.uniform(20, 50), 6, rng.uniform(-0.3, 0.3), 8), WOOD_D, alpha=0.8)
    m.tag('floating debris'); [m.stroke([(x, y), (x + 60, y + 4), (x + 120, y)], '#C8D4EC', 3, alpha=0.6) for x, y in zip(rng.uniform(0, 1300, 30), rng.uniform(300, 900, 30))]; m.tag('waves')
    m.poly([(-20, 900), (-20, 600), (260, 560), (420, 900)], SNOW, grad=0.3, light=LT); m.tag('snowy bank'); m.poly(ell_pts(1000, 620, 60, 14, 0, 12), '#C8D4EC', grad=0.3, light=LT); m.tag('ice floe, near')
    s.layer('flood', m, 'MID', 0.75, (-110, 1050))
    h = new_layer(500, 300, 'tree'); h.stroke([(60, 260), (300, 150), (460, 120)], WOOD_D, 30, 10); [h.stroke([(200 + k * 60, 180 - k * 12), (240 + k * 60, 80 - k * 10)], WOOD_D, 8, 2) for k in range(4)]; h.stroke([(60, 248), (300, 138), (460, 110)], SNOW, 8, 3, alpha=0.9)
    h.tag('uprooted tree in the current'); s.layer('tree', h, 'HERO', 0.8, (260, 1350), path=[[0, 160, 1350], [D['s03'], 420, 1370]])
    g = new_layer(1300, 600, 'fg'); [g.stroke([(x, 600), (x + rng.uniform(-30, 30), 600 - rng.uniform(200, 420))], '#5A5A3A', 6, 2) for x in rng.uniform(0, 1300, 50)]; g.tag('frozen reeds, close'); g.poly([(-20, 600), (-20, 420), (300, 480), (500, 600)], SNOW); g.tag('snow, close')
    s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=4)
    s.atmo = ATMO_SNOW; s.save()


def desk_mid(name='desk'):
    m = new_layer(1300, 700, name)
    m.rect(-20, 300, 1320, 700, '#5A3A26', grad=0.35, light=LT, rough=0); [m.stroke([(-20, 320 + k * 40), (1320, 316 + k * 40)], shade('#5A3A26', 0.25), 2, alpha=0.5) for k in range(10)]; m.tag('oak desk')
    poem_sheet(m, 760, 330, 300, 240, rng); m.tag('the poem, handwritten 1816'); quill_inkwell(m, 1150, 520, 130); m.tag('quill and inkwell')
    candle(m, 200, 470, 170, 26); m.tag('desk candle'); m.rect(120, 470, 280, 490, '#B8963A', rough=0); m.tag('brass candlestick')
    m.poly([(330, 560), (600, 540), (610, 600), (340, 620)], '#3A1E1A', grad=0.3, light=LT); m.rect(330, 552, 600, 562, '#E8D8B0', rough=0); m.stroke([(460, 548), (470, 610)], '#C8A24A', 3); m.tag('prayer book')
    return m

if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.15), 'A poem from 1816')
    s.layer('bg', nave_shot_bg(), 'BG', 0.3, BGP, blur=4)
    s.layer('desk', desk_mid(), 'MID', 0.85, (-110, 1280))
    portrait_frames(s, 'mohr', ('focus', 'smile', 'smile'), (0.6, 0.7), (-40, 500))
    s.layer('fg', candle_fg(), 'FG', 1.3, (-120, -100), blur=5)
    s.atmo = ATMO_CHURCH; s.save()


def guitar_mid(name='guitar_table'):
    m = new_layer(1300, 700, name)
    m.rect(-20, 340, 1320, 700, '#4A2E1E', grad=0.35, light=LT, rough=0); m.tag('table')
    guitar(m, 820, 360, 300, ang=-0.35); m.tag('guitar')
    poem_sheet(m, 120, 380, 260, 200, rng, ang=0.05); m.tag('sheet of music, no notes readable')
    candle(m, 520, 470, 160, 24); m.tag('candle'); m.poly([(1000, 600), (1220, 580), (1230, 640), (1010, 660)], '#3A1E1A'); m.tag('hymn book')
    for k in range(6): m.ellipse(1150 + k * 22, 420, 6, 6, SNOW_L, alpha=0.6)
    m.tag('snow at the window')
    return m

if want('s05'):
    s = Shot('s05', D['s05'], 'medium', cam('push', D['s05'], 1.15), 'The organist')
    s.layer('bg', nave_shot_bg(), 'BG', 0.3, BGP, blur=4)
    s.layer('guitar_table', guitar_mid(), 'MID', 0.85, (-110, 1260))
    portrait_frames(s, 'gruber', ('focus', 'focus', 'smile'), (0.5, 0.7), (-40, 500), seed=41)
    s.layer('fg', candle_fg(), 'FG', 1.3, (-120, -100), blur=5)
    s.atmo = ATMO_CHURCH; s.save()


def duo(L, x, base, h):
    """Mohr (cassock) and Gruber (blue coat, guitar) singing at the altar step: full portrait heads on standing bodies."""
    size = h * 0.17
    for k, (dx, who, coat) in enumerate(((-0.42, 'mohr', '#1E1E26'), (0.42, 'gruber', '#2E3A4E'))):
        cx = x + dx * h; cy = base - h + size * 0.9
        top = cy + size * 1.25
        body = [(cx - size * 1.0, top), (cx + size * 1.05, top), (cx + size * 1.15, base), (cx - size * 1.1, base)]
        if who == 'mohr':
            L.poly(body, coat, grad=0.4, light=LT)
            for j in range(4): L.stroke([(cx - size * 0.6 + j * size * 0.4, top), (cx - size * 0.75 + j * size * 0.5, base - 4)], light(coat, 0.15), size * 0.04, alpha=0.4)   # cassock folds
            for j in range(8): L.ellipse(cx + size * 0.03, top + j * (base - top) / 9, size * 0.03, size * 0.03, shade(coat, 0.5))
            L.poly([(cx + size * 0.2, top + size * 0.2), (cx + size * 1.1, top + size * 0.05), (cx + size * 1.15, top + size * 0.75), (cx + size * 0.25, top + size * 0.85)], '#F2E8CE', grad=0.3, light=LT)   # the text in his hands
            for j in range(5): L.stroke([(cx + size * 0.32, top + size * (0.25 + j * 0.11)), (cx + size * 1.0, top + size * (0.12 + j * 0.11))], '#5A4A3A', 1.2, alpha=0.6)
            for d in (0.25, 1.1): L.ellipse(cx + size * d, top + size * 0.5, size * 0.14, size * 0.12, '#EEC0A0')
        else:
            L.poly([(cx - size * 1.0, top), (cx + size * 1.05, top), (cx + size * 1.0, top + (base - top) * 0.55), (cx - size * 0.95, top + (base - top) * 0.55)], coat, grad=0.4, light=LT)
            L.poly([(cx - size * 0.95, top + (base - top) * 0.5), (cx - size * 0.3, top + (base - top) * 0.5), (cx - size * 0.6, top + (base - top) * 0.95)], shade(coat, 0.2))   # coat tail
            for d in (-0.45, 0.2): L.rect(cx + size * d, top + (base - top) * 0.55, cx + size * (d + 0.35), base - size * 0.1, '#2A2A2E', grad=0.3, light=LT, rough=0); L.rect(cx + size * d, base - size * 0.12, cx + size * (d + 0.45), base, '#141414', rough=0)   # breeches, shoes
            guitar(L, cx + size * 0.2, top + size * 0.9, size * 1.5, ang=-0.4)
            L.ellipse(cx + size * 0.5, top + size * 1.0, size * 0.15, size * 0.13, '#E8B494'); L.ellipse(cx - size * 1.45, top + size * 1.55, size * 0.14, size * 0.12, '#E8B494')   # strumming and fretting hands
        portrait(L, cx, cy, size, who, 'talk', look=(1 if k == 0 else -1, -0.3), mouth=0.6, flip=(k == 1), rng=np.random.default_rng(51 + k))
    L.tag('Mohr and Gruber singing')

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('push', D['s06'], 1.3), 'Midnight mass')
    s.layer('bg', nave_shot_bg(), 'BG', 0.3, BGP)
    h = new_layer(700, 700, 'duo', krita=True); duo(h, 350, 690, 640); s.layer('duo', h, 'HERO', 0.6, (170, 700))
    m = new_layer(1300, 900, 'pews'); pews(m, 260, 1040, 120, 6, rng)
    for x in (100, 1200): candle(m, x, 300, 220, 30); m.rect(x - 30, 300, x + 30, 900, '#B8963A', grad=0.3, light=LT, rough=0)
    m.tag('standing candelabra'); m.rect(560, 40, 740, 70, '#8A7A68', rough=0); m.tag('altar step'); [m.poly(ell_pts(rng.uniform(300, 1000), rng.uniform(700, 880), 30, 8, 0, 10), '#2A2420', alpha=0.4) for _ in range(5)]; m.tag('hymn books on the pews')
    m.poly([(600, 80), (700, 80), (760, 900), (540, 900)], '#7A2E2A', alpha=0.6); m.tag('aisle runner')
    cx, cy = 150, 120   # Christmas crib by the altar step
    m.poly([(cx - 90, cy), (cx - 100, cy - 70), (cx, cy - 130), (cx + 100, cy - 70), (cx + 90, cy)], WOOD_D, grad=0.3, light=LT, smooth=False); m.rect(cx - 80, cy - 70, cx + 80, cy, '#3A2418', rough=0)
    m.poly([(cx - 40, cy), (cx + 40, cy), (cx + 30, cy - 18), (cx - 30, cy - 18)], '#C8A060'); m.ellipse(cx, cy - 22, 14, 9, '#F2E8D8'); [m.ellipse(cx + d, cy - 34, 10, 22, c) for d, c in ((-44, '#2E4A8A'), (44, '#6A4A32'))]
    m.glow(cx, cy - 30, 90, WARM, 0.4); m.tag('Christmas crib')
    px, py = 1150, 60   # carved baroque pulpit on the right pillar
    m.poly([(px - 70, py), (px + 70, py), (px + 50, py + 110), (px, py + 150), (px - 50, py + 110)], '#5A3A26', grad=0.35, light=LT); m.rect(px - 80, py - 12, px + 80, py + 4, GOLD, rough=0)
    for d in (-40, 0, 40): m.rect(px + d - 12, py + 20, px + d + 12, py + 90, shade('#5A3A26', 0.25), rough=0); m.ellipse(px + d, py + 30, 8, 8, GOLD)
    m.poly([(px - 90, py - 160), (px + 90, py - 160), (px + 60, py - 190), (px - 60, py - 190)], '#5A3A26', grad=0.3, light=LT); m.rect(px - 90, py - 164, px + 90, py - 156, GOLD, rough=0); m.tag('carved pulpit')
    s.layer('pews', m, 'MID', 0.7, (-110, 1150))
    s.layer('congregation', villagers_layer('congregation', 7, 140, 1160, 560, 150, 200, lanterns=False, seed=23), 'MID', 0.8, (-110, 1250))
    g = new_layer(1300, 2200, 'fg'); [g.rect(x, 0, x + 170, 2200, '#8A7A68', grad=0.4, light=(1 if x < 600 else -1, 0), rough=0) for x in (-40, 1170)]
    g.tag('pillar, left'); g.tag('pillar, right'); [candle(g, x, 2150, 260, 60) for x in (300, 1000)]; g.tag('pew candles, close'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=4)
    s.atmo = ATMO_CHURCH; s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'medium', cam('push', D['s07'], 1.12), 'Stille Nacht')
    s.layer('bg', nave_shot_bg(), 'BG', 0.3, BGP, blur=4)
    m = guitar_mid('guitar_table'); music_notes(m, [(300, 150), (420, 90), (560, 140), (1000, 120)], 40); s.layer('guitar_table', m, 'MID', 0.85, (-110, 1260))
    portrait_frames(s, 'mohr', ('talk', 'talk', 'smile'), (0.8, -0.2), (-40, 500), mouth=0.7)
    s.layer('fg', candle_fg(), 'FG', 1.3, (-120, -100), blur=5)
    s.atmo = ATMO_CHURCH; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('crane_up', D['s08'], 1.0), 'Walking home')
    s.layer('bg', village_bg(), 'BG', 0.3, BGP)
    h = new_layer(1100, 1100, 'church'); church_nicholas(h, 560, 1060, 480, rng, glow=1.2); s.layer('church', h, 'MID', 0.55, (300, 260))
    m = new_layer(1300, 900, 'lane'); snow_ground(m, 1300, 300, 900, rng, path=((620, 900), (760, 320)))
    cottage(m, 140, 360, 260, 190, rng); cottage(m, 1160, 380, 220, 170, rng); fir(m, 380, 380, 240, rng); fence(m, 820, 1050, 470, rng); m.tag('snowy cottages'); m.tag('lit windows'); m.tag('lane')
    lantern(m, 980, 260, 28); m.stroke([(980, 230), (980, 470)], '#2A2A2A', 6); m.tag('street lantern')
    s.layer('lane', m, 'MID', 0.75, (-110, 1050))
    s.layer('villagers', villagers_layer('villagers', 6, 300, 1000, 600, 140, 190, seed=31), 'HERO', 0.8, (-110, 1150), path=[[0, -110, 1170], [D['s08'], -110, 1110]])
    g = new_layer(1300, 2200, 'fg'); fir(g, 80, 2200, 800, rng); g.poly([(1320, 2200), (1320, 1800), (1100, 1780), (900, 2200)], SNOW, grad=0.3, light=LT); g.tag('snowy fir, close'); g.tag('snowbank, right')
    s.layer('fg', g, 'FG', 1.35, (-120, -100), blur=3)
    s.atmo = ATMO_SNOW; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Around the world')
    b = new_layer(BGW, BGH, 'bg'); night_sky(b, BGW, BGH, rng, moon=None, stars=600); b.tag('deep night')
    b.poly([(-20, 1900)] + [(x, 1800 + 60 * np.sin(x / 180)) for x in np.linspace(0, BGW, 30)] + [(BGW + 20, BGH), (-20, BGH)], '#2A3A66', grad=0.3, light=LT); b.poly([(x, 1800 + 60 * np.sin(x / 180)) for x in np.linspace(0, BGW, 30)] + [(BGW, 1830), (0, 1830)], SNOW_S, alpha=0.6)
    for _ in range(60): b.ellipse(rng.uniform(0, BGW), rng.uniform(1840, 2050), 2.5, 2.5, WARM, alpha=0.9)
    b.tag('snowy hills'); b.tag('distant lit villages'); s.layer('bg', b, 'BG', 0.3, BGP)
    h = new_layer(1000, 1000, 'globe'); globe_night(h, 500, 500, 400, rng); s.layer('globe', h, 'HERO', 0.6, (40, 520))
    m = new_layer(1300, 1400, 'song')
    pts = [(x, 700 + 360 * np.sin(x / 210)) for x in np.linspace(-20, 1320, 50)]; m.stroke(pts, WARM, 10, 4, alpha=0.7); m.stroke(pts, '#FFF4D0', 3, 1, alpha=0.8); m.tag('ribbon of song')
    music_notes(m, [pts[k] for k in range(3, 48, 5)], 46)
    for _ in range(60): x, y = rng.uniform(0, 1300), rng.uniform(0, 1400); m.stroke([(x - 8, y), (x + 8, y)], '#FFFFFF', 2, alpha=0.7); m.stroke([(x, y - 8), (x, y + 8)], '#FFFFFF', 2, alpha=0.7)
    m.tag('snowflakes')
    for x, y in ((180, 200), (1120, 260)):
        m.poly([(x - 50, y + 60), (x - 40, y - 10), (x, y - 40), (x + 40, y - 10), (x + 50, y + 60)], GOLD, grad=0.4, light=LT); m.ellipse(x, y + 66, 12, 12, shade(GOLD, 0.3)); m.stroke([(x - 60, y + 60), (x + 60, y + 60)], shade(GOLD, 0.3), 6)
    m.tag('church bells'); [candle(m, x, 1340, 110, 18) for x in (120, 340, 960, 1180)]; m.tag('candle lights')
    for x, y in ((420, 120), (900, 80), (640, 1230), (260, 980), (1040, 1000)):
        st = [(x + np.cos(a) * (34 if k % 2 == 0 else 14), y + np.sin(a) * (34 if k % 2 == 0 else 14)) for k, a in enumerate(np.linspace(-np.pi / 2, 1.5 * np.pi, 11)[:-1])]
        m.stroke([(x, y - 34), (x, y - 120)], '#C8A060', 1.5, alpha=0.6); m.poly(st, '#FFE6A0', grad=0.3, light=LT, smooth=False); m.glow(x, y, 60, WARM, 0.35)
    m.tag('paper stars')
    s.layer('song', m, 'MID', 0.7, (-110, 380))
    s.layer('carollers', villagers_layer('carollers', 6, 150, 1150, 640, 150, 190, seed=41), 'MID', 0.8, (-110, 1240))
    g = new_layer(1300, 2200, 'fg'); [fir(g, x, 2200, 700, rng) for x in (40, 1260)]; g.tag('snowy fir, left'); g.tag('snowy fir, right'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=3)
    s.atmo = ATMO_SNOW; s.save()

if __name__ == '__main__': print(json.dumps(D))
