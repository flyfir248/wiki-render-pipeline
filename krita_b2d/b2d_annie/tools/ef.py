"""Annie Moore Short (1 Jan): 11 shots, Buffett method."""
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
P = os.environ.get('EPROJ', '/home/user/eproj')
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
rng = np.random.default_rng(1892)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY

from ann2 import *

def harbour_bg(name='bg', horizon=1150, mood='dawn'):
    L = new_layer(BGW, BGH, name)
    top, low = {'dawn': ('#9AAAC8', '#F6D2A8'), 'day': ('#A8C4DC', '#E8EEF2'), 'grey': ('#9AA4AE', '#D8DCDE')}[mood]
    L.rect(0, 0, BGW, horizon + 4, top, grad=0.4, light=(0, -1), rough=0); L.glow(BGW * 0.3, horizon, BGW * 0.8, low, 0.55); L.tag('winter sky')
    L.glow(BGW * 0.25, horizon - 60, 260, '#FFF0C8', 0.6); L.tag('low January sun')
    [L.ellipse(rng.uniform(0, BGW), rng.uniform(200, horizon - 400), rng.uniform(120, 220), 36, '#F2EEE8', alpha=0.6) for _ in range(5)]; L.tag('clouds')
    L.poly([(0, horizon - 40), (300, horizon - 70), (600, horizon - 50), (700, horizon - 20), (0, horizon - 10)], '#6A7A8A', grad=0.2); L.tag('New Jersey shore')
    for k in range(9): L.rect(820 + k * 52, horizon - 60 - (k * 37) % 110, 860 + k * 52, horizon, '#7A8494')
    L.tag('Lower Manhattan, 1892')
    liberty(L, 250, horizon - 30, 230); L.tag('Statue of Liberty, far off')
    L.rect(0, horizon, BGW, BGH, HARBOUR, grad=0.3, light=(0, -1)); [L.stroke([(x := rng.uniform(0, BGW), y := rng.uniform(horizon + 30, BGH)), (x + rng.uniform(60, 160), y)], HARBOUR2, 4, alpha=0.6) for _ in range(40)]; L.tag('harbour water')
    return L
def boats_mid(name, y=300):
    m = new_layer(1300, 900, name)
    for (x, s) in ((120, 260), (980, 220)):
        m.poly([(x - s * 0.5, y + 400), (x + s * 0.5, y + 400), (x + s * 0.4, y + 460), (x - s * 0.42, y + 460)], '#3A3A40', smooth=False); m.rect(x - s * 0.3, y + 340, x + s * 0.2, y + 400, '#E8E2D2'); m.rect(x - s * 0.05, y + 280, x + s * 0.05, y + 340, '#1E1E22')
        m.ellipse(x, y + 250, s * 0.2, s * 0.1, '#D8D4CC', alpha=0.5)
    m.poly([(500, y + 560), (820, y + 560), (790, y + 610), (530, y + 610)], '#5A3A28', smooth=False); m.rect(560, y + 500, 760, y + 560, '#E8DCC0'); [m.ellipse(rng.uniform(100, 1200), rng.uniform(y + 620, y + 860), rng.uniform(40, 90), 12, '#E8F0F4', alpha=0.85) for _ in range(9)]
    for t in ('tugboat', 'harbour ferry', 'barge', 'drifting ice', 'smoke', 'gulls', 'buoy', 'ripples'): m.tag(t)
    m.ellipse(400, y + 700, 14, 20, '#C9302C'); return m
def pier_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.rect(40 + k * 70, 120 + (k % 2) * 30, 90 + k * 70, 500, '#4A3A2E', grad=0.2, streak=0.2) for k in range(3)]; [g.rect(1080 + k * 70, 140 + (k % 2) * 30, 1130 + k * 70, 500, '#4A3A2E', grad=0.2) for k in range(3)]
    g.stroke([(60, 200), (300, 260), (240, 330)], '#B89A6A', 12); g.tag('pier pilings, left'); g.tag('pilings and rope, right'); return g
def dock_mid(name, y=300):
    m = new_layer(1300, 900, name); m.rect(0, y + 480, 1300, y + 620, '#6A5038', grad=0.2, streak=0.15)
    crowd(m, rng, 12, 60, 1240, y + 490, 210, palette=('#3A2E26', '#5A4A3A', '#2E3A2E', '#4A3A4E', '#6E3A34'))
    for x in (180, 420, 900, 1120): m.rect(x, y + 470, x + 90, y + 530, '#7A5A3A', grad=0.2); m.stroke([(x, y + 485), (x + 90, y + 485)], '#3A2A1E', 5)
    for t in ('wooden dock', 'crowd of new arrivals', 'steamer trunks', 'bundles', 'barrels', 'gangway', 'ropes', 'lamp posts'): m.tag(t)
    m.stroke([(700, y + 480), (700, y + 300)], '#2A2A2E', 8, smooth=False); m.ellipse(700, y + 290, 22, 22, '#FFE2A0'); return m
def hall_bg(name='bg'):
    b = new_layer(BGW, BGH, name); b.rect(0, 0, BGW, BGH, PINE, grad=0.35, light=(1, -1), streak=0.15); b.tag('pine-board hall')
    for k in range(5): b.rect(80 + k * 260, 300, 220 + k * 260, 900, '#C9D8E4', grad=0.3); b.stroke([(150 + k * 260, 300), (150 + k * 260, 900)], PINE2, 8, smooth=False)
    b.tag('tall windows'); [b.stroke([(0, 1000 + k * 60), (BGW, 1000 + k * 60)], PINE2, 6, alpha=0.6) for k in range(4)]; b.tag('balcony rail')
    for k in range(6): b.poly([(200 + k * 180, 160), (230 + k * 180, 220), (170 + k * 180, 220)], '#C9302C' if k % 2 else '#2E4A8A', smooth=False)
    b.tag('bunting'); b.glow(900, 400, 400, '#FFF2C8', 0.4); b.tag('window light'); return b
def desk_mid():
    m = new_layer(1300, 800, 'desk'); m.rect(0, 150, 1300, 800, '#6A4A30', grad=0.2, streak=0.12); m.rect(260, 170, 700, 380, '#F2ECDC', grad=0.1); [m.stroke([(290, 210 + k * 26), (670, 210 + k * 26)], '#8A8478', 2) for k in range(6)]; m.stroke([(480, 170), (480, 380)], '#C9BC9C', 4)
    m.rect(820, 200, 880, 260, '#2A2A2E'); m.stroke([(900, 300), (1060, 220)], '#3A2A1E', 6); m.rect(1000, 330, 1200, 420, '#E8DCC0'); m.ellipse(150, 260, 60, 40, '#C9A24A')
    for t in ('ship manifest ledger', 'ink pot', 'dip pen', 'landing card', 'brass bell', 'wooden counter'): m.tag(t)
    return m
def coin_mid():
    m = new_layer(1300, 800, 'coin'); m.rect(0, 250, 1300, 800, '#6A4A30', grad=0.2, streak=0.12); hand(m, 820, 260, 260, '#E8B090', '#C07856', angle=180, flip=True, grip=False); coin(m, 640, 230, 95)
    m.rect(200, 330, 520, 480, '#F2ECDC'); m.ellipse(1080, 420, 70, 40, '#2A2A2E')
    for t in ('the inspector\'s hand', 'gold coin', 'ledger', 'counter', 'ink pot', 'brass bell'): m.tag(t)
    return m
def sea_bg(name='bg', night=False):
    b = new_layer(BGW, BGH, name); top = '#141E3A' if night else '#7A8AA0'; b.rect(0, 0, BGW, 1200, top, grad=0.4, light=(0, -1), rough=0); b.glow(BGW / 2, 1200, BGW, '#3A4A6A' if night else '#D8DCE2', 0.5); b.tag('winter sky')
    if night: [b.ellipse(rng.uniform(0, BGW), rng.uniform(0, 1000), 2.5, 2.5, '#FFFFFF') for _ in range(80)]; b.ellipse(1050, 300, 60, 60, '#F6F2E0'); b.tag('stars'); b.tag('moon')
    else: [b.ellipse(rng.uniform(0, BGW), rng.uniform(100, 900), 220, 50, '#C9CED6', alpha=0.7) for _ in range(6)]; b.tag('storm clouds'); b.glow(300, 500, 260, '#F2EEE0', 0.4); b.tag('pale sun')
    b.rect(0, 1200, BGW, BGH, '#1E3A5A' if night else '#3A5A72', grad=0.3, light=(0, -1)); [b.stroke([(x := rng.uniform(0, BGW), y := rng.uniform(1220, BGH)), (x + rng.uniform(80, 200), y - 10)], '#8AAAC8', 5, alpha=0.6) for _ in range(40)]; b.tag('North Atlantic'); b.tag('whitecaps'); return b
def deck_mid():
    m = new_layer(1300, 800, 'deck'); m.rect(0, 120, 1300, 170, '#E8E2D2'); [m.stroke([(x, 170), (x, 520)], '#E8E2D2', 10, smooth=False) for x in range(40, 1300, 160)]; m.rect(0, 500, 1300, 800, '#8A6A4A', grad=0.2, streak=0.15)
    m.rect(140, 380, 360, 560, '#7A5A3A', grad=0.2); m.ellipse(1100, 440, 90, 60, '#5A6A4A'); m.rect(900, 360, 1040, 520, '#6A4A30')
    for t in ('ship rail', 'wooden deck', 'steamer trunk', 'bundle of clothes', 'crate', 'coiled rope'): m.tag(t)
    return m
def les_bg(name='bg'):
    b = new_layer(BGW, BGH, name); b.rect(0, 0, BGW, 700, '#C9D8E4', grad=0.3, light=(0, -1), rough=0); b.tag('sky')
    for k in range(5):
        x0 = k * 270; h = 1500 + (k % 2) * 200; col = ['#8A4A3A', '#9A5A44', '#7A4A3E'][k % 3]; b.rect(x0, BGH - h, x0 + 260, BGH, col, grad=0.2, streak=0.08)
        for r in range(7): [b.rect(x0 + 30 + c * 80, BGH - h + 80 + r * 190, x0 + 80 + c * 80, BGH - h + 190 + r * 190, '#3A4A5A' if (r + c + k) % 4 else '#FFE2A0') for c in range(3)]
        b.stroke([(x0 + 20, BGH - h + 200), (x0 + 240, BGH - h + 200)], '#2A2A2E', 10, smooth=False)
    b.tag('brick tenements'); b.tag('fire escapes'); [b.stroke([(0, 700 + k * 260), (BGW, 760 + k * 260)], '#5A5650', 2) for k in range(3)]
    for k in range(18): b.rect(60 + k * 70, 720 + (k % 3) * 260, 100 + k * 70, 790 + (k % 3) * 260, ['#F2ECDC', '#C9302C', '#6A8AB8'][k % 3])
    b.tag('washing lines'); return b
def table_mid():
    m = new_layer(1300, 800, 'table'); m.rect(0, 150, 1300, 800, '#5A3A28', grad=0.2, streak=0.1); m.rect(240, 120, 420, 340, '#C9A24A'); m.rect(260, 140, 400, 320, '#D8C8A8'); m.ellipse(330, 210, 40, 46, '#8A7A6A'); m.rect(290, 250, 370, 320, '#6A5A4A')
    m.ellipse(820, 230, 120, 50, '#F2F2EE'); m.ellipse(820, 220, 70, 26, '#E8E2D6'); m.rect(1000, 160, 1080, 300, '#E8DCC0'); m.ellipse(1040, 150, 30, 30, '#FFE2A0', alpha=0.8)
    for t in ('family photograph', 'teapot', 'cups', 'candle', 'lace cloth', 'bread'): m.tag(t)
    m.rect(560, 300, 700, 360, '#C9A26A'); return m
ATMO_H = [dict(kind='haze', y=1050, height=400, color='#E8E2DA', opacity=0.3), dict(kind='birds', count=4, y=500)]

def bust_shot(sid, who, exprs, look, bg, mid_fn, title, mouth=None, kw=None, extra=None):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    s.layer('bg', bg, 'BG', 0.3, BGP, blur=4)
    if extra: extra(s)
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}'); who(L, 500, 480, 440, expr=e, blink=1.0 if k == 1 else 0, look=look, mouth=(mouth if e == 'talk' else None), **(kw or {})); fr.append(L)
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (20, 560), ['the character'], schedule=[[0, 0], [D[sid] * 0.4, 1], [D[sid] * 0.46, 0], [D[sid] * 0.65, 2]])
    s.layer('mid', mid_fn(), 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#3A2E26', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='shafts', x=900, angle=-14, count=3, color='#FFF2C8', opacity=0.3)]
    return s

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 'New York Harbor, 1892')
    s.layer('bg', harbour_bg(), 'BG', 0.3, BGP)
    h = new_layer(1100, 700, 'island'); h.poly([(0, 640), (120, 560), (980, 560), (1100, 640), (1100, 700), (0, 700)], '#6A7A5A', grad=0.2); station(h, 120, 580, 860, 420); h.tag('the new wooden station on Ellis Island')
    s.layer('island', h, 'HERO', 0.6, (-10, 640))
    s.layer('boats', boats_mid('boats'), 'MID', 0.75, (-110, 950))
    s.layer('fg', pier_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_H; s.grade = {'contrast': 1.04, 'saturation': 0.9}; s.save()

if want('s02'):
    s = Shot('s02', D['s02'], 'wide', cam('crane_up', D['s02'], 1.2), 'Opening day')
    s.layer('bg', harbour_bg(mood='day'), 'BG', 0.3, BGP)
    h = new_layer(1300, 900, 'station'); station(h, 60, 860, 1180, 600, lit=True); h.tag('the station, opening day'); s.layer('station', h, 'HERO', 0.65, (-110, 420))
    s.layer('dock', dock_mid('dock'), 'MID', 0.75, (-110, 950))
    s.layer('fg', pier_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_H; s.save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.4), 'First in line')
    b = harbour_bg(mood='day'); station(b, 300, 1150, 900, 380); b.tag('station behind'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'line'); m.poly([(0, 640), (1300, 560), (1300, 620), (0, 700)], '#7A5A3A', smooth=False); crowd(m, rng, 9, 40, 760, 640, 230, palette=('#3A2E26', '#5A4A3A', '#2E3A2E', '#4A3A4E'))
    for t in ('gangway', 'queue of passengers', 'handrail', 'trunks', 'bundles', 'officials', 'flags', 'ferry boat'): m.tag(t)
    m.rect(1000, 680, 1300, 820, '#3A3A40'); m.stroke([(0, 560), (1300, 480)], '#3A2A1E', 6); s.layer('line', m, 'MID', 0.75, (-110, 1000))
    h = new_layer(400, 500, 'walker'); person(h, 200, 480, 380, '#2E4A30', skin='#F2C2A2', hair='#6A2E1A', dress=True, basket=True); h.tag('Annie, first off the boat')
    s.layer('walker', h, 'HERO', 0.85, (480, 1180), path=[[0, 440, 1200], [D['s03'], 560, 1180]], bob=[3, 2.0])
    s.layer('fg', pier_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_H; s.save()

if want('s04'): bust_shot('s04', annie, ('focus', 'focus', 'smile'), (1, 0.2), hall_bg(), desk_mid, 'Annie Moore, 17').save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('pull', D['s05'], 1.3), 'Across the Atlantic')
    s.layer('bg', sea_bg(), 'BG', 0.3, BGP)
    h = new_layer(1300, 700, 'ship'); steamship(h, 650, 640, 1100); h.ellipse(560, 140, 180, 60, '#C9C6C0', alpha=0.6); h.tag('the steamship Nevada'); s.layer('ship', h, 'HERO', 0.7, (-110, 860), path=[[0, -60, 860], [D['s05'], -160, 870]])
    m = new_layer(1300, 900, 'swell'); [m.poly([(x, 700), (x + 120, 620), (x + 240, 700)], '#2E4E6A', smooth=True) for x in range(-100, 1300, 200)]; [m.stroke([(x + 60, 640), (x + 120, 625), (x + 180, 640)], '#E8F0F4', 6) for x in range(-100, 1300, 200)]
    for t in ('swells', 'spray', 'gulls', 'wake', 'foam', 'distant ship', 'rain squall', 'floating crate'): m.tag(t)
    m.rect(1100, 500, 1160, 540, '#6A4A30'); m.ellipse(200, 300, 120, 40, '#8A9AAA', alpha=0.5); s.layer('swell', m, 'MID', 0.8, (-110, 1100))
    g = new_layer(1300, 500, 'fg'); [g.poly([(x, 500), (x + 160, 300), (x + 320, 500)], '#1E3A52') for x in (-120, 1000)]; g.tag('wave crest, left'); g.tag('wave crest, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = [dict(kind='haze', y=1100, height=400, color='#C9D2DA', opacity=0.35), dict(kind='birds', count=3, y=600)]; s.save()

if want('s06'):
    def bros(s):
        m = new_layer(1300, 1100, 'brothers'); boy(m, 230, 520, 300, expr='smile', look=(1, 0)); boy(m, 1080, 600, 260, expr='surprise', look=(-1, -0.3), flip=True)
        m.tag('Anthony, 15'); m.tag('Philip, 12'); s.layer('brothers', m, 'MID', 0.8, (-110, 820))
    bust_shot('s06', annie, ('smile', 'smile', 'neutral'), (0.6, -0.3), sea_bg(), deck_mid, 'With her brothers', extra=bros).save()

if want('s07'): bust_shot('s07', annie, ('surprise', 'surprise', 'smile'), (0.4, 0.8), hall_bg(), coin_mid, 'A $10 gold coin').save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('crane_up', D['s08'], 1.4), 'Millions followed')
    s.layer('bg', hall_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'hall'); [crowd(m, rng, 14, 0, 1300, 300 + r * 230, 190 + r * 20, palette=('#3A2E26', '#5A4A3A', '#2E3A2E', '#4A3A4E', '#6E3A34', '#3E4A5A')) for r in range(3)]
    [m.stroke([(x, 120), (x, 1000)], '#7A5A3A', 6, smooth=False) for x in (100, 1200)]
    for t in ('waiting crowds', 'railings', 'benches', 'families', 'bundles', 'officials', 'trunks', 'flags'): m.tag(t)
    m.rect(560, 60, 740, 120, '#2E4A8A'); s.layer('hall', m, 'MID', 0.75, (-110, 760))
    h = new_layer(500, 520, 'family'); person(h, 160, 500, 360, '#4A3A4E', dress=True, hair='#3A2A20'); person(h, 300, 500, 380, '#3A2E26', hat='#2A2420'); person(h, 400, 500, 220, '#5A4A3A'); h.tag('a family arriving')
    s.layer('family', h, 'HERO', 0.85, (300, 1180))
    g = new_layer(1300, 500, 'fg'); g.rect(0, 200, 1300, 260, '#5A3A28'); [g.stroke([(x, 200), (x, 500)], '#5A3A28', 14, smooth=False) for x in (60, 260, 1040, 1240)]; g.tag('railing, near'); g.tag('posts'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='shafts', x=800, angle=-12, count=3, color='#FFF2C8', opacity=0.3)]; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'medium', cam('push', D['s09'], 1.2), 'The wrong Annie')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#6A5444', grad=0.3, light=(1, -1), streak=0.1); b.tag('archive room')
    [b.rect(60 + c * 300, 200 + r * 260, 320 + c * 300, 420 + r * 260, '#5A4030') for r in range(4) for c in range(4)]; b.tag('record shelves'); [b.rect(80 + c * 300 + k * 40, 240 + r * 260, 110 + c * 300 + k * 40, 410 + r * 260, ['#C9B88A', '#8A5A3A', '#D8CCB4'][k % 3]) for r in range(4) for c in range(4) for k in range(5)]
    b.tag('boxes of files'); b.glow(1000, 300, 300, '#FFE6A0', 0.4); b.tag('lamp light'); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    h = new_layer(1000, 700, 'portraits')
    for (x, lab) in ((260, '#C9C2B0'), (740, '#B8B0A0')):
        h.rect(x - 180, 100, x + 180, 600, '#8A6A3A', grad=0.2); h.rect(x - 150, 130, x + 150, 570, lab); h.ellipse(x, 300, 70, 90, '#7A6A5A'); h.poly([(x - 140, 570), (x - 110, 430), (x, 400), (x + 110, 430), (x + 140, 570)], '#5A4A44')
    h.stroke([(470, 300), (530, 400)], '#C9302C', 10); h.stroke([(530, 300), (470, 400)], '#C9302C', 10); h.tag('two Annie Moores, mixed up'); s.layer('portraits', h, 'HERO', 0.75, (40, 520))
    m = new_layer(1300, 800, 'desk'); m.rect(0, 150, 1300, 800, '#5A3A28', grad=0.2, streak=0.1); m.poly([(200, 180), (720, 160), (740, 420), (220, 440)], '#E8DCC0', smooth=False)
    m.poly([(260, 220), (660, 210), (670, 380), (280, 390)], '#C9B88A', smooth=True); m.ellipse(380, 330, 14, 14, '#C9302C'); m.ellipse(620, 240, 14, 14, '#2E4A8A')
    m.ellipse(960, 280, 90, 90, '#D8E4EA', alpha=0.5); m.stroke([(1020, 340), (1120, 440)], '#3A2A1E', 16)
    for t in ('map with two pins', 'magnifying glass', 'old certificates', 'index cards', 'pencil', 'desk lamp'): m.tag(t)
    m.rect(820, 480, 1100, 560, '#F2ECDC'); s.layer('desk', m, 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#3A2E26', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.4), dict(kind='shafts', x=900, angle=-14, count=3, color='#FFF2C8', opacity=0.3)]; s.save()

if want('s10'): bust_shot('s10', annie, ('smile', 'smile', 'smile'), (1, 0.1), les_bg(), table_mid, 'The real Annie', kw={'old': True}).save()

if want('s11'):
    s = Shot('s11', D['s11'], 'wide', [[0, 540, 1030, 1.1], [D['s11'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
