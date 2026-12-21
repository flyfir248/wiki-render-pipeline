"""Twelve grapes Short (31 Dec): 10 shots, Buffett method."""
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
P = os.environ.get('UPROJ', '/home/user/uproj')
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
rng = np.random.default_rng(1909)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY

from grape2 import *

def plaza_bg(name='bg', horizon=1250):
    L = new_layer(BGW, BGH, name); L.rect(0, 0, BGW, horizon + 4, NIGHT, grad=0.4, light=(0, -1), rough=0); L.glow(BGW / 2, horizon, BGW, '#3A3A6A', 0.5); L.tag('New Year night sky')
    [L.ellipse(rng.uniform(0, BGW), rng.uniform(0, 800), 2.5, 2.5, '#FFFFFF') for _ in range(50)]; L.tag('stars')
    for k in range(6): x0 = k * 230; h = 500 + (k % 3) * 120; L.rect(x0, horizon - h, x0 + 220, horizon, ['#C9A07A', '#B8886A', '#D8B88A'][k % 3], grad=0.2); [L.rect(x0 + 30 + c * 60, horizon - h + 60 + r * 110, x0 + 60 + c * 60, horizon - h + 130 + r * 110, '#FFE2A0' if (r + c + k) % 3 else '#3A4A5A') for r in range(int(h // 130)) for c in range(3)]
    L.tag('apartment blocks with balconies'); [L.glow(rng.uniform(0, BGW), rng.uniform(200, 700), 60, c, 0.6) for c in ('#E84A6A', '#4AC4E8', '#E8C04A')]; L.tag('fireworks')
    L.rect(0, horizon, BGW, BGH, '#6A5E54', grad=0.2, light=(0, -1)); L.tag('the square'); return L
def crowd_mid(name, y=300):
    m = new_layer(1300, 900, name)
    for r in range(3): crowd(m, rng, 14, 0, 1300, y + 300 + r * 160, 170 + r * 25, palette=('#C9302C', '#2E3A5A', '#3A2E26', '#E8C04A', '#5A4A3A', '#2E5A4A'))
    for t in ('the crowd', 'party hats', 'confetti', 'bags of grapes', 'cava bottles', 'street lamps', 'balloons', 'bunting'): m.tag(t)
    [m.ellipse(rng.uniform(0, 1300), rng.uniform(0, y + 200), 6, 6, [GOLD, '#E84A6A', '#4AC4E8'][k % 3]) for k in range(20)]; return m
def table_mid(name='table', eaten=0):
    m = new_layer(1300, 800, name); m.rect(0, 280, 1300, 800, '#F2ECDC', grad=0.15); m.ellipse(520, 330, 230, 70, '#E8E2D6'); grapes_ring(m, 520, 320, 150, 26, eaten)
    m.rect(860, 120, 900, 300, '#E8F0D8', alpha=0.6); m.rect(960, 100, 1000, 300, '#E8F0D8', alpha=0.6); m.rect(1080, 60, 1150, 300, '#2E5A3A', grad=0.2); m.rect(1080, 40, 1150, 80, GOLD)
    for t in ('twelve grapes on a plate', 'cava glasses', 'cava bottle', 'tablecloth', 'turrón', 'party poppers'): m.tag(t)
    m.rect(150, 340, 300, 400, '#C9A06A'); return m
def street_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.ellipse(x, 470, 70, 80, '#1E1A22') for x in range(200, 1200, 110)]; g.tag('heads of the crowd, close')
    [g.stroke([(x, 500), (x, 80)], '#2A2A30', 20, smooth=False) for x in (230, 1080)]; [g.glow(x, 80, 60, '#FFE2A0', 0.8) for x in (230, 1080)]; [g.ellipse(x, 80, 26, 26, '#FFE6A0') for x in (230, 1080)]; g.tag('street lamps'); return g
def vineyard_bg(name='bg', horizon=1150):
    L = new_layer(BGW, BGH, name); L.rect(0, 0, BGW, horizon + 4, '#8AC0E8', grad=0.4, light=(0, -1), rough=0); L.glow(BGW / 2, horizon, BGW, '#F2E2B8', 0.5); L.tag('autumn sky'); L.glow(1050, 350, 260, '#FFF2C8', 0.6); L.tag('sun')
    L.poly([(0, horizon - 60), (300, horizon - 250), (650, horizon - 180), (1000, horizon - 300), (BGW, horizon - 200), (BGW, horizon + 10), (0, horizon + 10)], '#B89A6A', grad=0.2); L.tag('dry Alicante hills'); L.rect(560, horizon - 230, 640, horizon - 170, '#E8DCC4'); L.tag('hill-top castle')
    L.rect(0, horizon, BGW, BGH, '#C9A26A', grad=0.3, light=(0, -1)); [L.stroke([(0, horizon + 40 + k * 70), (BGW, horizon + 30 + k * 70)], VINE, 18, alpha=0.8) for k in range(8)]; L.tag('vine rows'); return L
def harvest_mid(name, y=300):
    m = new_layer(1300, 900, name); m.rect(0, y + 500, 1300, 900, '#B8945E', grad=0.2)
    for k in range(6): bunch(m, 120 + k * 210, y + 420, 140)
    m.rect(820, y + 360, 1220, y + 520, '#7A5232', grad=0.2); [bunch(m, 880 + k * 80, y + 380, 90) for k in range(5)]; m.ellipse(880, y + 540, 50, 50, '#4A3A2A'); m.ellipse(1160, y + 540, 50, 50, '#4A3A2A')
    crowd(m, rng, 4, 80, 700, y + 600, 200, palette=('#4A5A7A', '#E8DCC0', '#5A4A3A'))
    for t in ('vines heavy with grapes', 'ox cart full of grapes', 'pickers', 'baskets', 'dust road', 'farmhouse', 'olive tree', 'mule'): m.tag(t)
    return m
def vine_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.ellipse(x, 330, 220, 140, VINE) for x in (40, 1260)]; bunch(g, 120, 380, 120); bunch(g, 1180, 390, 120); g.tag('vine, left'); g.tag('vine, right'); return g
ATMO_P = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFE6A0', opacity=0.45), dict(kind='haze', y=1300, height=400, color='#6A5A8A', opacity=0.2)]
ATMO_V = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='birds', count=4, y=500)]

def bust_shot(sid, who, exprs, look, bg, mid_fn, title, mouth=None, kw=None, atmo=None, kws=None):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    s.layer('bg', bg, 'BG', 0.3, BGP, blur=4)
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}'); who(L, 500, 480, 440, expr=e, blink=1.0 if k == 1 else 0, look=look, mouth=(mouth if e == 'talk' else None), **(kws[k] if kws else (kw or {}))); fr.append(L)
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (20, 560), ['the character'], schedule=[[0, 0], [D[sid] * 0.4, 1], [D[sid] * 0.46, 0], [D[sid] * 0.65, 2]])
    s.layer('mid', mid_fn(), 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#2A2430', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = atmo or ATMO_P
    return s
def home_bg(name='bg'):
    b = new_layer(BGW, BGH, name); b.rect(0, 0, BGW, BGH, '#E8C8A0', grad=0.3, light=(1, -1), streak=0.04); b.tag('living room wall')
    b.rect(840, 300, 1220, 900, NIGHT, grad=0.2); [b.glow(rng.uniform(880, 1180), rng.uniform(350, 800), 50, c, 0.6) for c in ('#E84A6A', '#4AC4E8', '#E8C04A')]; b.tag('window with fireworks')
    b.rect(100, 500, 600, 800, '#1A1A1E'); b.rect(120, 520, 580, 780, '#3A4A6A'); clock_tower(b, 250, 760, 200); b.tag('TV showing the clock')
    [b.ellipse(150 + k * 60, 300 + (k % 2) * 30, 14, 14, ['#E84A6A', GOLD, '#4AC4E8'][k % 3]) for k in range(10)]; b.tag('paper garland'); return b

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 'Midnight, 31 December')
    s.layer('bg', plaza_bg(), 'BG', 0.3, BGP)
    h = new_layer(1100, 1000, 'tower'); clock_tower(h, 150, 980, 800); h.tag('the clock tower'); s.layer('tower', h, 'HERO', 0.65, (-10, 300))
    s.layer('crowd', crowd_mid('crowd'), 'MID', 0.75, (-110, 1000))
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_P; s.save()

if want('s02'): bust_shot('s02', lucia, ('smile', 'smile', 'focus'), (0.5, 0.7), home_bg(), table_mid, 'Ready with 12 grapes').save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.3), 'One per chime')
    s.layer('bg', plaza_bg(), 'BG', 0.3, BGP, blur=3)
    fr = []
    for k, e in enumerate((0, 4, 8, 12)):
        L = new_layer(1000, 1000, f'clock{k}'); big_clock(L, 500, 500, 330, hour_hand=0.0); grapes_ring(L, 500, 500, 430, 40, e); fr.append(L)
    s.frames([f'clock{k}' for k in range(4)], fr, 'HERO', 0.75, (40, 520), ['the clock ringed by grapes'], schedule=[[0, 0], [D['s03'] * 0.25, 1], [D['s03'] * 0.5, 2], [D['s03'] * 0.75, 3]])
    s.layer('crowd', crowd_mid('crowd', y=400), 'MID', 0.8, (-110, 1150))
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_P; s.save()

if want('s04'):
    s = Shot('s04', D['s04'], 'wide', cam('crane_up', D['s04'], 1.0), 'Alicante, 1909')
    s.layer('bg', vineyard_bg(), 'BG', 0.3, BGP)
    s.layer('harvest', harvest_mid('harvest'), 'MID', 0.75, (-110, 950))
    h = new_layer(700, 600, 'bunch'); bunch(h, 350, 520, 520); h.tag('a huge bunch of grapes'); s.layer('bunch', h, 'HERO', 0.85, (190, 1000))
    s.layer('fg', vine_fg(), 'FG', 1.35, (-120, 1350), blur=4)
    s.atmo = ATMO_V; s.grade = {'contrast': 1.02, 'saturation': 0.9}; s.save()

if want('s05'): bust_shot('s05', grower, ('focus', 'smile', 'smile'), (1, 0.3), vineyard_bg(), lambda: harvest_mid('mid', y=-100), 'Too many grapes', atmo=ATMO_V).save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('push', D['s06'], 1.2), 'Already in the 1890s')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#7A4A3A', grad=0.3, light=(1, -1), streak=0.05); b.tag('1890s dining room'); b.rect(860, 300, 1200, 900, NIGHT); b.tag('night window'); b.ellipse(300, 300, 140, 70, '#E8C86A', alpha=0.6); b.tag('gas lamp')
    b.rect(120, 500, 420, 800, '#C9A26A'); b.rect(150, 530, 390, 770, '#6A5A4A'); b.tag('family portrait'); big_clock(b, 660, 500, 120); b.tag('mantel clock'); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    h = new_layer(1100, 700, 'table'); crowd(h, rng, 6, 100, 1000, 640, 360, palette=('#2A2430', '#5A3A2A', '#3A4A3A', '#6A2E2A')); h.rect(0, 420, 1100, 700, '#F2ECDC', grad=0.15); [grapes_ring(h, 200 + k * 230, 470, 50, 10) for k in range(4)]
    h.tag('a family at the table, grapes ready'); s.layer('table', h, 'HERO', 0.8, (-10, 1000))
    m = new_layer(1300, 900, 'room'); m.rect(0, 0, 160, 900, '#5A3A28'); m.rect(1140, 0, 1300, 900, '#5A3A28'); m.ellipse(650, 80, 200, 60, '#E8C86A', alpha=0.4)
    for t in ('curtains', 'chandelier', 'sideboard', 'candles', 'silver dishes', 'bread', 'wine jug', 'lace'): m.tag(t)
    m.rect(200, 600, 400, 700, '#7A5232'); s.layer('room', m, 'MID', 0.75, (-110, 700))
    g = new_layer(1300, 500, 'fg'); [g.rect(x, 200, x + 220, 500, '#5A3A28', grad=0.2) for x in (60, 1020)]; g.tag('chair back, left'); g.tag('chair back, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=5)
    s.atmo = ATMO_P; s.grade = {'contrast': 1.0, 'saturation': 0.8}; s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('crane_up', D['s07'], 1.0), 'Puerta del Sol')
    s.layer('bg', plaza_bg(), 'BG', 0.3, BGP)
    h = new_layer(1100, 1000, 'tower'); clock_tower(h, 250, 980, 600); h.tag('the clock everyone watches'); s.layer('tower', h, 'HERO', 0.65, (-10, 400))
    m = crowd_mid('crowd'); m.rect(1000, 100, 1250, 260, '#2A2A30'); m.ellipse(1080, 180, 40, 40, '#3A3A3E'); m.tag('TV cameras'); s.layer('crowd', m, 'MID', 0.75, (-110, 1000))
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1350), blur=4)
    s.atmo = ATMO_P; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('pull', D['s08'], 1.2), 'From Mexico to the Philippines')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, NIGHT, grad=0.4, rough=0); [b.ellipse(rng.uniform(0, BGW), rng.uniform(0, BGH), 2.5, 2.5, '#FFFFFF') for _ in range(100)]; b.tag('night sky'); b.tag('stars')
    [b.glow(rng.uniform(0, BGW), rng.uniform(100, 1800), 90, c, 0.5) for c in ('#E84A6A', '#4AC4E8', '#E8C04A', '#8AE84A')]; b.tag('fireworks'); b.ellipse(1100, 300, 50, 50, '#F6F2E0'); b.tag('moon'); [b.rect(k * 110, 2000 - (k % 4) * 60, k * 110 + 100, BGH, '#1E2440') for k in range(13)]; b.tag('city skylines'); s.layer('bg', b, 'BG', 0.3, BGP)
    h = new_layer(1000, 1000, 'globe'); h.ellipse(500, 500, 400, 400, '#2E5A8A', grad=0.4, light=(1, -1)); [h.ellipse(500 + dx * 400, 500 + dy * 400, rx * 400, ry * 400, '#5A8A4A', grad=0.2) for dx, dy, rx, ry in ((-0.5, -0.1, 0.28, 0.45), (0.3, -0.35, 0.3, 0.2), (0.55, 0.25, 0.12, 0.2))]
    grapes_ring(h, 500, 500, 460, 30); h.tag('a globe ringed with grapes'); s.layer('globe', h, 'HERO', 0.7, (40, 520))
    m = new_layer(1300, 900, 'confetti'); [m.rect(x := rng.uniform(0, 1300), y := rng.uniform(0, 880), x + 14, y + 8, [GOLD, '#E84A6A', '#4AC4E8'][k % 3]) for k in range(40)]
    for t in ('confetti', 'streamers', 'party poppers', 'sparklers', 'balloons', 'paper lanterns', 'bells', 'stars'): m.tag(t)
    s.layer('confetti', m, 'MID', 0.75, (-110, 700))
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_P; s.save()

if want('s09'): bust_shot('s09', lucia, ('surprise', 'smile', 'smile'), (1, 0.2), home_bg(), lambda: table_mid('mid', eaten=12), 'Mouth full', kws=[{'cheeks': True}, {'cheeks': True}, {}]).save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
