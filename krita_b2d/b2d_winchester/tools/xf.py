"""Winchester House Short (4 Jan): 11 shots, Buffett method."""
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
P = os.environ.get('XPROJ', '/home/user/xproj')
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
rng = np.random.default_rng(1886)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY

from win2 import *

def valley_bg(name='bg', horizon=1150, mood='day'):
    L = new_layer(BGW, BGH, name)
    top, low = {'day': ('#8AC0E8', '#F2EAD0'), 'night': ('#1E2440', '#4A4A6A'), 'dust': ('#C9B898', '#E8DCC0')}[mood]
    L.rect(0, 0, BGW, horizon + 4, top, grad=0.4, light=(0, -1), rough=0); L.glow(BGW * 0.5, horizon, BGW * 0.8, low, 0.5); L.tag('California sky')
    if mood == 'night': [L.ellipse(rng.uniform(0, BGW), rng.uniform(0, 900), 2.5, 2.5, '#FFFFFF') for _ in range(70)]; L.ellipse(1050, 300, 60, 60, '#F6F2E0'); L.tag('moon')
    else: L.glow(1050, 350, 260, '#FFF2C8', 0.6); L.tag('sun')
    [L.ellipse(rng.uniform(0, BGW), rng.uniform(200, horizon - 400), rng.uniform(140, 240), 40, '#FFFFFF' if mood == 'day' else '#8A8AA0', alpha=0.6) for _ in range(4)]; L.tag('clouds')
    L.poly([(0, horizon - 40), (250, horizon - 220), (500, horizon - 160), (800, horizon - 260), (1100, horizon - 180), (BGW, horizon - 120), (BGW, horizon + 10), (0, horizon + 10)], '#8A9A7A' if mood != 'night' else '#2A3040', grad=0.2); L.tag('Santa Cruz hills')
    L.rect(0, horizon, BGW, BGH, LAWN if mood != 'night' else '#2E3A2E', grad=0.3, light=(0, -1)); L.tag('Santa Clara valley')
    return L
def orchard_mid(name, y=300):
    m = new_layer(1300, 900, name)
    for k in range(9): x = 40 + k * 150; m.stroke([(x, y + 600), (x, y + 520)], '#6A5038', 14); m.ellipse(x, y + 480, 70, 60, ['#5A8A4A', '#6E9A52'][k % 2]); m.ellipse(x - 20, y + 470, 10, 10, '#F2A040'); m.ellipse(x + 25, y + 490, 10, 10, '#F2A040')
    m.rect(0, y + 600, 1300, y + 640, GRAVEL); m.stroke([(100, y + 560), (1200, y + 560)], '#F2ECE0', 4, alpha=0.8)
    for t in ('apricot orchard', 'picket fence', 'gravel drive', 'carriage', 'horse', 'water tower', 'palms', 'flower beds'): m.tag(t)
    m.rect(1000, y + 360, 1060, y + 600, '#8A6A4A'); m.ellipse(1030, y + 340, 50, 30, '#6A6A6A'); m.rect(200, y + 620, 320, y + 680, '#3A2A1E'); return m
def lawn_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.ellipse(x, 380, 200, 140, c) for x, c in ((40, '#4A7A3A'), (1260, '#5A8A44'))]; g.ellipse(80, 260, 30, 30, '#E86A8A'); g.ellipse(1200, 270, 30, 30, '#F2D04A'); g.tag('hedge, left'); g.tag('roses, right'); return g
def parlor_bg(name='bg', night=False):
    b = new_layer(BGW, BGH, name); b.rect(0, 0, BGW, BGH, '#7A4A4A' if not night else '#3A2630', grad=0.3, light=(1, -1), streak=0.05); b.tag('damask wallpaper')
    for r in range(10):
        for c in range(6): b.ellipse(100 + c * 220, 100 + r * 220, 30, 44, '#8A5A56' if not night else '#4A3240', alpha=0.7)
    b.rect(880, 380, 1200, 1000, '#C9D8E4' if not night else '#2A3050', grad=0.3); b.stroke([(1040, 380), (1040, 1000)], '#5A3A28', 10); b.stroke([(880, 690), (1200, 690)], '#5A3A28', 10); b.tag('stained-glass window')
    for k in range(4): b.rect(900 + k * 75, 400, 960 + k * 75, 460, ['#C9302C', '#2E6AB0', '#E8B83A', '#4A9A5A'][k], alpha=0.7)
    b.rect(0, 1150, BGW, 1200, '#5A3A28'); b.tag('wood panelling'); b.ellipse(300, 300, 120, 60, '#E8C86A', alpha=0.6); b.tag('gas chandelier'); b.rect(140, 1300, 400, 1600, '#C9A26A'); b.rect(170, 1330, 370, 1570, '#6A5A4A'); b.tag('portrait on the wall'); return b
def plans_mid():
    m = new_layer(1300, 800, 'plans'); m.rect(0, 150, 1300, 800, '#5A3A28', grad=0.2, streak=0.1); m.poly([(200, 170), (800, 160), (820, 460), (220, 470)], '#3A5A8A', grad=0.1, smooth=False)
    [m.stroke([(260 + k * 90, 200), (260 + k * 90, 430)], '#C9D8E4', 3, alpha=0.8) for k in range(6)]; [m.stroke([(240, 230 + k * 60), (780, 220 + k * 60)], '#C9D8E4', 3, alpha=0.8) for k in range(4)]
    m.rect(920, 200, 1100, 340, '#F2ECDC'); m.stroke([(950, 380), (1150, 300)], '#3A2A1E', 6); m.ellipse(1180, 240, 40, 40, '#C9A24A')
    for t in ('house plans', 'ruler', 'pencil', 'letters', 'inkwell', 'bell'): m.tag(t)
    return m
def candle_mid():
    m = new_layer(1300, 800, 'candle'); m.rect(0, 250, 1300, 800, '#3A2418', grad=0.2, streak=0.1); m.rect(880, 120, 920, 260, '#F2ECDC'); m.ellipse(900, 105, 14, 24, '#FFD86A'); m.glow(900, 120, 160, '#FFD86A', 0.7)
    m.rect(840, 255, 960, 280, '#C9A24A'); m.poly([(200, 270), (600, 260), (610, 420), (210, 430)], '#3A5A8A', smooth=False); m.rect(680, 300, 780, 380, '#5A3A28')
    for t in ('candle', 'brass holder', 'house plans at night', 'small box', 'desk', 'shadows'): m.tag(t)
    return m
def steps_mid():
    m = new_layer(1300, 800, 'steps'); m.rect(0, 380, 1300, 800, '#5A3A28', grad=0.2); stairs(m, 560, 380, 0, 12, 18, 52)
    m.stroke([(540, 300), (1200, 100)], '#8A5A3A', 12); [m.stroke([(560 + k * 104, 360 - k * 36), (560 + k * 104, 300 - k * 36)], '#8A5A3A', 6) for k in range(6)]
    for t in ('tiny-step staircase', 'banister', 'balusters', 'runner carpet', 'newel post', 'floorboards'): m.tag(t)
    m.rect(60, 420, 300, 520, '#7A1E2A'); return m
ATMO_X = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.3), dict(kind='birds', count=4, y=500)]
ATMO_I = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.4), dict(kind='shafts', x=900, angle=-14, count=3, color='#FFF2C8', opacity=0.3)]

def bust_shot(sid, who, exprs, look, bg, mid_fn, title, mouth=None, kw=None, atmo=None):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    s.layer('bg', bg, 'BG', 0.3, BGP, blur=4)
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}'); who(L, 500, 480, 440, expr=e, blink=1.0 if k == 1 else 0, look=look, mouth=(mouth if e == 'talk' else None), **(kw or {})); fr.append(L)
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (20, 560), ['the character'], schedule=[[0, 0], [D[sid] * 0.4, 1], [D[sid] * 0.46, 0], [D[sid] * 0.65, 2]])
    s.layer('mid', mid_fn(), 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#3A2E26', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = atmo or ATMO_I
    return s
def house_shot(sid, title, camk, wings, towers, s_, pos, scaffold=False, mood='day', broken=False, extra=None):
    s = Shot(sid, D[sid], 'wide', camk, title)
    s.layer('bg', valley_bg(mood=mood), 'BG', 0.3, BGP)
    h = new_layer(1300, 1100, 'house'); h.poly([(650 - s_ * 0.1, 1080), (650 + s_ * 0.1, 1080), (650 + s_ * 0.5, 1100), (650 - s_ * 0.5, 1100)], GRAVEL, smooth=False); house(h, 650 - s_ / 2, 1080, s_, wings, towers, rng, lit=mood == 'night', scaffold=scaffold, broken=broken); h.tag('the house'); s.layer('house', h, 'HERO', 0.65, pos)
    m = orchard_mid('orchard')
    if extra: extra(m)
    s.layer('orchard', m, 'MID', 0.75, (-110, 1000))
    s.layer('fg', lawn_fg(), 'FG', 1.35, (-120, 1150 if camk[-1][2] < 900 else 1420), blur=4)
    s.atmo = ATMO_X; return s

if want('s01'): house_shot('s01', 'A farmhouse, 1886', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 0, 0, 420, (-110, 300)).save()
if want('s02'): bust_shot('s02', sarah, ('focus', 'focus', 'smile'), (0.7, 0.6), parlor_bg(), plans_mid, 'Sarah Winchester').save()
if want('s03'):
    def workers(m): crowd(m, rng, 5, 700, 1250, 560, 200, palette=('#5A4A3A', '#3E4A5A', '#7A6A58')); m.tag('carpenters'); m.rect(300, 520, 520, 560, '#C9A26A'); m.tag('lumber stack')
    house_shot('s03', 'She kept building', cam('track', D['s03'], 0.4), 2, 1, 380, (-110, 300), scaffold=True, extra=workers).save()
if want('s04'): house_shot('s04', '160 rooms', cam('crane_up', D['s04'], 1.4), 6, 4, 300, (-110, 300)).save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.4), 'A door to nowhere')
    s.layer('bg', valley_bg(), 'BG', 0.3, BGP)
    h = new_layer(1100, 1300, 'wall'); h.rect(0, 0, 1100, 1300, PAINT, grad=0.25, light=(1, -1), streak=0.08); [h.stroke([(0, y), (1100, y)], PAINT2, 4) for y in range(40, 1300, 60)]
    door(h, 420, 240, 220, 420); h.rect(100, 900, 300, 1150, '#4A5A6A'); h.rect(800, 900, 1000, 1150, '#4A5A6A'); h.rect(80, 1240, 1100, 1300, TRIM); h.tag('a door opening onto thin air'); s.layer('wall', h, 'HERO', 0.7, (-10, 380))
    m = orchard_mid('orchard'); s.layer('orchard', m, 'MID', 0.75, (-110, 1150))
    s.layer('fg', lawn_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_X; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('crane_up', D['s06'], 1.2), 'Stairs into the ceiling')
    s.layer('bg', parlor_bg(), 'BG', 0.3, BGP)
    h = new_layer(1100, 1100, 'stairs'); stairs(h, 120, 1080, 0, 11, 80, 75, ceiling=220); h.tag('stairs that end at the ceiling'); s.layer('stairs', h, 'HERO', 0.7, (-10, 560))
    m = new_layer(1300, 900, 'hall'); m.rect(0, 760, 1300, 900, '#6A4A30', grad=0.2, streak=0.15); m.rect(60, 500, 240, 760, '#5A3A28'); m.rect(1000, 560, 1200, 760, '#7A1E2A'); m.ellipse(1100, 520, 60, 60, '#E8C86A', alpha=0.7)
    for t in ('parquet floor', 'side table', 'velvet chair', 'oil lamp', 'rug', 'portrait frame', 'umbrella stand', 'skirting'): m.tag(t)
    m.rect(500, 780, 900, 880, '#8A2E2E', alpha=0.8); s.layer('hall', m, 'MID', 0.75, (-110, 900))
    g = new_layer(1300, 500, 'fg'); g.rect(-40, 0, 140, 500, '#5A3A28', grad=0.2); g.rect(1160, 0, 1340, 500, '#5A3A28', grad=0.2); g.tag('door frame, left'); g.tag('door frame, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_I; s.save()

if want('s07'): bust_shot('s07', sarah, ('neutral', 'neutral', 'focus'), (-0.6, 0.2), parlor_bg(night=True), candle_mid, 'The ghost legend', atmo=[dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFE6A0', opacity=0.3), dict(kind='haze', y=1300, height=500, color='#4A4A6A', opacity=0.25)]).save()

if want('s08'):
    def rubble(m): [m.poly([(x, 560), (x + 40, 520), (x + 90, 560)], '#B8A890', smooth=False) for x in range(300, 900, 70)]; m.tag('fallen bricks'); m.tag('dust cloud')
    s = house_shot('s08', '1906', cam('shake', D['s08'], 1.0) if hasattr(shotlib, 'cam') and False else cam('push', D['s08'], 1.2), 4, 2, 320, (-110, 300), mood='dust', broken=True, extra=rubble)
    s.atmo = [dict(kind='haze', y=1100, height=600, color='#D8C8A8', opacity=0.4), dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#E8DCC0', opacity=0.5)]; s.save()

if want('s09'): house_shot('s09', 'Rooms added onto rooms', cam('pull', D['s09'], 1.3), 8, 3, 260, (-110, 300)).save()
if want('s10'): bust_shot('s10', sarah, ('smile', 'smile', 'smile'), (1, 0.3), parlor_bg(), steps_mid, 'Tiny steps').save()

if want('s11'):
    s = Shot('s11', D['s11'], 'wide', [[0, 540, 1030, 1.1], [D['s11'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
