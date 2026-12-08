"""Silent Night Short (25 Dec): 10 shots, Buffett method."""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from props import hand
import paint, record
def _wrap(cls):
    f = cls.stroke
    def st(self, *a, tag=None, **k):
        r = f(self, *a, **k)
        if tag: self.tag(tag)
        return r
    cls.stroke = st
_wrap(paint.Layer); _wrap(record.RecLayer)
P = os.environ.get('VPROJ', '/home/user/vproj')
S = json.load(open(f'{P}/spec.json')); TM = {x['line']: x for x in json.load(open(f'{P}/audio/timing.json'))}
def durations():
    out, by = {}, {}
    for s in S['shots']: by.setdefault(s['line'], []).append(s)
    for li, ss in by.items():
        x = TM[li]; nx = TM.get(li + 1); span = (nx['start'] if nx else x['end'] + S.get('tail', 0.6)) - x['start']
        tot = sum(s.get('share', 1) for s in ss); t0 = x['start']
        for s in ss: d = span * s.get('share', 1) / tot; out[s['id']] = round(d, 3); t0 += d
    return out
D = durations()
def _save(self):
    m = dict(name=f'{self.sid} {self.title}', size=[1080, 1920], fps=24, duration=self.dur, shot_size=self.size,
             camera=dict(keys=self.camera), layers=self.layers, atmo=self.atmo, grade=self.grade, vignette=self.vignette)
    json.dump(m, open(os.path.join(self.dir, 'shot.json'), 'w'), indent=1); return m
Shot.save = _save
CX, CY = 540, 960
def cam(kind, d, amt=1.0): return shotlib.cam(kind, d, amt, CX, CY)
rng = np.random.default_rng(1818)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY

from night2 import *

def village_bg(name='bg', horizon=1150):
    L = new_layer(BGW, BGH, name)
    L.rect(0, 0, BGW, horizon + 4, NIGHT, grad=0.4, light=(0, -1), rough=0); L.glow(BGW * 0.5, horizon, BGW * 0.8, NIGHT2, 0.5); L.tag('winter night sky')
    [L.ellipse(rng.uniform(0, BGW), rng.uniform(0, 900), 2.5, 2.5, '#FFFFFF') for _ in range(80)]; L.tag('stars'); L.ellipse(1050, 300, 60, 60, '#F6F2E0'); L.tag('moon')
    L.poly([(0, horizon - 80), (300, horizon - 420), (520, horizon - 300), (800, horizon - 520), (1100, horizon - 300), (BGW, horizon - 380), (BGW, horizon + 10), (0, horizon + 10)], '#3A4A6A', grad=0.2); L.poly([(260, horizon - 380), (300, horizon - 420), (340, horizon - 380)], SNOW, smooth=False); L.poly([(760, horizon - 480), (800, horizon - 520), (840, horizon - 480)], SNOW, smooth=False); L.tag('snowy Alps')
    L.rect(0, horizon, BGW, BGH, SNOW2, grad=0.3, light=(0, -1)); L.tag('snowfield')
    return L
def houses_mid(name, y=300):
    m = new_layer(1300, 900, name)
    for k, (x, w, h) in enumerate(((20, 220, 200), (280, 200, 170), (900, 230, 210), (1150, 160, 160))): cottage(m, x, y + 500, w, h, lit=k % 2 == 0)
    m.rect(0, y + 500, 1300, y + 900, SNOW, grad=0.2); [m.stroke([(x, y + 500), (x, y + 420)], '#4A3A2A', 8) for x in (560, 640)]; m.ellipse(600, y + 400, 80, 50, '#2E4A3A'); m.ellipse(600, y + 380, 60, 40, SNOW)
    for t in ('snowy cottages', 'lit windows', 'fir tree', 'fence', 'woodpile', 'chimney smoke', 'sledge', 'footprints'): m.tag(t)
    m.rect(450, y + 560, 520, y + 600, '#7A5232'); m.stroke([(700, y + 700), (900, y + 720)], SNOW2, 4); return m
def snow_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.ellipse(x, 400, 260, 140, SNOW, grad=0.2, light=(0, -1)) for x in (40, 1260)]; g.stroke([(1180, 500), (1200, 200)], '#4A3A2A', 14); g.ellipse(1200, 220, 80, 120, '#2E4A3A')
    g.tag('snowbank, left'); g.tag('fir, right'); return g
def nave_bg(name='bg', night=True):
    b = new_layer(BGW, BGH, name); b.rect(0, 0, BGW, BGH, '#E8DCC4' if not night else '#8A7A64', grad=0.35, light=(1, -1), streak=0.05); b.tag('whitewashed nave')
    for k in range(3): b.poly([(180 + k * 400, 1000), (180 + k * 400, 500), (260 + k * 400, 420), (340 + k * 400, 500), (340 + k * 400, 1000)], '#2A3050' if night else '#C9D8E4')
    b.tag('arched windows'); b.rect(500, 1100, 820, 1500, GOLD, grad=0.3); b.rect(560, 1150, 760, 1450, '#8A4A3A'); b.tag('altar piece'); b.glow(660, 1200, 300, WARM, 0.5); b.tag('candle glow')
    [b.ellipse(x, 1060, 10, 22, WARM) for x in (480, 540, 780, 840)]; b.tag('candles'); return b
def pews_mid(name, y=300):
    m = new_layer(1300, 900, name)
    for r in range(3): m.rect(0, y + 150 + r * 140, 1300, y + 360 + r * 160, WOOD, grad=0.2); crowd(m, rng, 8, 40, 1260, y + 150 + r * 140, 150, palette=('#3A2E26', '#5A4A3A', '#2E3A4A', '#6E3A34'))
    for t in ('wooden pews', 'villagers in coats', 'candles', 'hymn books', 'stone floor', 'shawls', 'children', 'boatmen'): m.tag(t)
    m.rect(0, y + 590, 1300, 900, '#8A8478', alpha=0.0); m.rect(0, 860, 1300, 900, '#8A8478'); return m
def desk_mid():
    m = new_layer(1300, 800, 'desk'); m.rect(0, 250, 1300, 800, '#5A3A28', grad=0.2, streak=0.1); m.rect(300, 180, 700, 420, '#F2E8D0', grad=0.1); [m.stroke([(340, 220 + k * 30), (660, 220 + k * 30)], '#5A4A3A', 3, alpha=0.7) for k in range(6)]
    m.stroke([(760, 380), (900, 200)], '#F2F2EE', 6); m.rect(980, 180, 1020, 320, '#F2ECDC'); m.ellipse(1000, 165, 12, 22, WARM); m.glow(1000, 175, 120, WARM, 0.6)
    for t in ('the poem, handwritten', 'quill', 'candle', 'inkwell', 'prayer book', 'desk'): m.tag(t)
    m.ellipse(820, 400, 40, 30, '#2A2A30'); return m
def organ_mid():
    m = new_layer(1300, 800, 'organ'); m.rect(0, 400, 1300, 800, '#7A6A54', grad=0.2); organ(m, 600, 640, 560); m.rect(100, 560, 400, 640, '#5A3A28'); [m.ellipse(rng.uniform(0, 1300), rng.uniform(660, 780), 50, 10, '#8AAAC8', alpha=0.6) for _ in range(6)]
    for t in ('the old organ', 'pipes', 'keyboard', 'damp floor', 'puddles', 'bench'): m.tag(t)
    return m
def guitar_mid():
    m = new_layer(1300, 800, 'guitar'); m.rect(0, 350, 1300, 800, '#5A3A28', grad=0.2, streak=0.1); guitar(m, 520, 330, 520, ang=-0.45); m.rect(900, 280, 1180, 420, '#F2E8D0'); [m.stroke([(920, 310 + k * 22), (1160, 310 + k * 22)], '#5A4A3A', 3, alpha=0.7) for k in range(5)]
    for t in ('guitar', 'sheet of music, no notes readable', 'candle', 'chair', 'table', 'snow at the window'): m.tag(t)
    m.rect(150, 260, 180, 380, '#F2ECDC'); m.ellipse(165, 250, 10, 18, WARM); return m
ATMO_N = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.55), dict(kind='haze', y=1100, height=400, color='#8A9AC8', opacity=0.25)]
ATMO_C = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFE6A0', opacity=0.35), dict(kind='shafts', x=700, angle=-10, count=3, color='#FFE6A0', opacity=0.25)]

def bust_shot(sid, who, exprs, look, bg, mid_fn, title, mouth=None, kw=None, atmo=None):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    s.layer('bg', bg, 'BG', 0.3, BGP, blur=4)
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}'); who(L, 500, 480, 440, expr=e, blink=1.0 if k == 1 else 0, look=look, mouth=(mouth if e == 'talk' else None), **(kw or {})); fr.append(L)
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (20, 560), ['the character'], schedule=[[0, 0], [D[sid] * 0.4, 1], [D[sid] * 0.46, 0], [D[sid] * 0.65, 2]])
    s.layer('mid', mid_fn(), 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#2A2430', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = atmo or ATMO_C
    return s
def church_layer(name='church', s_=700):
    h = new_layer(1100, 1100, name); church(h, 550 - s_ / 2, 1060, s_); h.tag('St Nicholas church, Oberndorf'); return h

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 'Christmas Eve, 1818')
    s.layer('bg', village_bg(), 'BG', 0.3, BGP)
    s.layer('church', church_layer(), 'HERO', 0.65, (-10, 420))
    s.layer('houses', houses_mid('houses'), 'MID', 0.75, (-110, 950))
    s.layer('fg', snow_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_N; s.save()

if want('s02'): bust_shot('s02', mohr, ('surprise', 'surprise', 'focus'), (0.6, 0.3), nave_bg(), organ_mid, 'A problem').save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.4), 'The flooded river')
    s.layer('bg', village_bg(), 'BG', 0.3, BGP)
    h = church_layer(s_=520); s.layer('church', h, 'HERO', 0.65, (200, 500))
    m = new_layer(1300, 900, 'river'); m.poly([(0, 400), (1300, 360), (1300, 900), (0, 900)], '#3A5A7A', grad=0.3, light=(0, -1)); [m.stroke([(x := rng.uniform(0, 1300), y := rng.uniform(420, 880)), (x + rng.uniform(60, 160), y)], '#8AAAC8', 5, alpha=0.7) for _ in range(30)]
    [m.poly([(x, y), (x + 80, y - 10), (x + 100, y + 20), (x + 10, y + 30)], '#E8F0F4', smooth=False) for x, y in ((200, 560), (700, 640), (1000, 500))]
    for t in ('the Salzach, in flood', 'ice floes', 'drowned fence', 'boat moored', 'reeds', 'debris', 'waves', 'bank'): m.tag(t)
    m.rect(400, 380, 560, 420, '#6A4A30'); s.layer('river', m, 'MID', 0.75, (-110, 1000))
    s.layer('fg', snow_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_N; s.save()

if want('s04'): bust_shot('s04', mohr, ('focus', 'smile', 'smile'), (0.6, 0.7), nave_bg(), desk_mid, 'A poem from 1816').save()
if want('s05'): bust_shot('s05', gruber, ('focus', 'focus', 'smile'), (0.5, 0.7), nave_bg(), guitar_mid, 'The organist').save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('push', D['s06'], 1.3), 'Midnight mass')
    s.layer('bg', nave_bg(), 'BG', 0.3, BGP)
    h = new_layer(600, 500, 'duo'); person(h, 200, 480, 380, '#1E1E26', skin='#F2C4A4', hair='#5A3A22'); person(h, 400, 480, 380, '#3A4A3A', skin='#EEB894', hair='#2E2018'); guitar(h, 400, 360, 150, ang=-0.6); h.tag('Mohr and Gruber singing')
    s.layer('duo', h, 'HERO', 0.8, (240, 1050))
    s.layer('pews', pews_mid('pews'), 'MID', 0.85, (-110, 1050))
    g = new_layer(1300, 500, 'fg'); [g.rect(x, 0, x + 160, 500, '#C9C0AC', grad=0.2) for x in (90, 1050)]; g.tag('pillar, left'); g.tag('pillar, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_C; s.save()

if want('s07'): bust_shot('s07', mohr, ('talk', 'talk', 'smile'), (0.8, -0.2), nave_bg(), guitar_mid, 'Stille Nacht', mouth='O').save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('crane_up', D['s08'], 1.0), 'Walking home')
    s.layer('bg', village_bg(), 'BG', 0.3, BGP)
    m = houses_mid('houses'); crowd(m, rng, 6, 300, 1000, 820, 180, palette=('#3A2E26', '#5A4A3A', '#2E3A4A', '#6E3A34')); m.tag('villagers walking home'); s.layer('houses', m, 'MID', 0.75, (-110, 950))
    s.layer('church', church_layer(s_=560), 'HERO', 0.65, (-10, 500))
    s.layer('fg', snow_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_N; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Around the world')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, NIGHT, grad=0.4, rough=0); [b.ellipse(rng.uniform(0, BGW), rng.uniform(0, BGH), 2.5, 2.5, '#FFFFFF') for _ in range(120)]; b.tag('night sky'); b.tag('stars'); b.glow(660, 1100, 600, NIGHT2, 0.5); b.tag('aurora glow'); b.stroke([(0, 500), (300, 380), (700, 460), (1000, 330), (BGW, 380)], '#4AC48A', 70, 20, alpha=0.2); b.tag('northern lights'); b.ellipse(200, 300, 50, 50, '#F6F2E0'); b.tag('moon')
    s.layer('bg', b, 'BG', 0.3, BGP)
    h = new_layer(1000, 1000, 'globe'); h.ellipse(500, 500, 440, 440, '#2E5A8A', grad=0.4, light=(1, -1)); [h.ellipse(500 + dx * 440, 500 + dy * 440, rx * 440, ry * 440, '#5A8A4A', grad=0.2) for dx, dy, rx, ry in ((-0.45, -0.2, 0.3, 0.42), (0.35, -0.35, 0.35, 0.22), (0.45, 0.3, 0.2, 0.3))]
    [h.glow(500 + rng.uniform(-350, 350), 500 + rng.uniform(-350, 350), 20, WARM, 0.9) for _ in range(40)]; h.tag('a globe of lit windows'); s.layer('globe', h, 'HERO', 0.7, (40, 520))
    m = new_layer(1300, 900, 'notes'); [m.ellipse(rng.uniform(0, 1300), rng.uniform(0, 800), 14, 10, '#F2ECDC', alpha=0.8) for _ in range(16)]; [m.stroke([(x, y), (x + 4, y - 40)], '#F2ECDC', 4, alpha=0.8) for x, y in [(rng.uniform(0, 1300), rng.uniform(40, 800)) for _ in range(8)]]
    for t in ('music notes drifting', 'snowflakes', 'candle lights', 'stars', 'ribbon of song', 'church bells', 'carollers', 'lanterns'): m.tag(t)
    s.layer('notes', m, 'MID', 0.75, (-110, 600))
    g = new_layer(1300, 500, 'fg'); [g.ellipse(x, 400, 260, 140, SNOW, grad=0.2, light=(0, -1)) for x in (40, 1260)]; g.tag('snow, left'); g.tag('snow, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_N; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
