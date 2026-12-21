"""Christmas Island red crabs Short (24 Dec): 10 shots, Buffett method."""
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
P = os.environ.get('CPROJ', '/home/user/cproj')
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
rng = np.random.default_rng(2412)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY

from crab2 import *

def forest_bg(name='bg', rain=False):
    b = new_layer(BGW, BGH, name); b.rect(0, 0, BGW, BGH, '#3E7A46' if not rain else '#3A6A50', grad=0.35, light=(1, -1), rough=0); b.tag('rainforest shade')
    b.glow(950, 420, 320, '#F2F8C8', 0.35 if not rain else 0.15); b.tag('light through canopy')
    for k in range(9): x = rng.uniform(0, BGW); b.stroke([(x, BGH), (x + rng.uniform(-40, 40), 0)], '#8A6A4E', rng.uniform(30, 60), 22)
    b.tag('tall tree trunks')
    for _ in range(26):
        cx, cy = rng.uniform(-50, BGW + 50), rng.uniform(-50, BGH * 0.75); c = ['#2E7A3A', '#5AAA4A', '#86C45E', '#3E8A42'][rng.integers(4)]
        for j in range(5): a = -2.6 + j * 0.55; b.ellipse(cx + np.cos(a) * 90, cy + np.sin(a) * 50 + 40, 90, 30, c, grad=0.2, light=(1, -1))
    b.tag('broad leaves'); b.rect(0, 1500, BGW, BGH, '#6A5038', grad=0.2, light=(0, -1)); b.tag('forest floor')
    if rain: [b.stroke([(x := rng.uniform(0, BGW), y := rng.uniform(0, BGH)), (x - 20, y + 90)], '#D8E8F0', 3, alpha=0.6) for _ in range(60)]; b.tag('rain')
    return b
def floor_mid(name, y=300, n=36):
    m = new_layer(1300, 900, name); m.rect(0, y + 380, 1300, 900, '#7A5A3E', grad=0.2, streak=0.1)
    for _ in range(14): m.ellipse(rng.uniform(0, 1300), rng.uniform(y + 400, 880), rng.uniform(30, 60), 14, ['#A8783E', '#C9A04A', '#6A8A3A'][rng.integers(3)])
    m.ellipse(160, y + 420, 70, 40, '#2A1E16'); m.ellipse(1100, y + 450, 60, 34, '#2A1E16'); swarm(m, rng, n, 40, 1260, y + 430, 880, 26, 44)
    for t in ('fallen leaves', 'burrows', 'roots', 'red crabs everywhere', 'seed pods', 'ferns', 'stones', 'moss'): m.tag(t)
    m.stroke([(300, y + 400), (500, y + 380)], '#5A3A28', 18); return m
def leaf_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.ellipse(x, 300, 240, 120, c) for x, c in ((60, '#2E6A3A'), (1240, '#3E7A42'))]; g.tag('leaves, left'); g.tag('fern, right'); return g
def sea_bg(name='bg', horizon=1150, mood='day'):
    L = new_layer(BGW, BGH, name)
    top, low = {'day': ('#5AA8E0', '#D8EEF8'), 'night': ('#141E3A', '#3A4A7A'), 'dawn': ('#5A6A9A', '#F2B08A')}[mood]
    L.rect(0, 0, BGW, horizon + 4, top, grad=0.4, light=(0, -1), rough=0); L.glow(BGW * 0.6, horizon, BGW * 0.8, low, 0.55); L.tag('sky')
    if mood == 'night': [L.ellipse(rng.uniform(0, BGW), rng.uniform(0, 900), 2.5, 2.5, '#FFFFFF') for _ in range(70)]; L.ellipse(900, 380, 70, 70, '#F6F2E0'); L.ellipse(930, 370, 60, 66, '#141E3A'); L.tag('last-quarter moon'); L.tag('stars')
    else: L.glow(BGW * 0.75, horizon - (60 if mood == 'dawn' else 700), 260, '#FFF0C8', 0.6); L.tag('sun'); [L.ellipse(rng.uniform(0, BGW), rng.uniform(200, horizon - 300), rng.uniform(140, 240), 40, '#FFFFFF', alpha=0.7) for _ in range(4)]; L.tag('clouds')
    L.poly([(0, horizon - 30), (200, horizon - 60), (380, horizon - 20), (0, horizon)], '#6A8AA0' if mood != 'night' else '#1E2A4A'); L.tag('distant headland')
    L.rect(0, horizon, BGW, BGH, OCEAN if mood != 'night' else '#10284A', grad=0.3, light=(0, -1)); [L.stroke([(x := rng.uniform(0, BGW), y := rng.uniform(horizon + 30, BGH)), (x + rng.uniform(60, 160), y)], OCEAN2, 4, alpha=0.6) for _ in range(30)]; L.tag('Indian Ocean')
    return L
def beach_mid(name, y=300, babies=False, eggs=False, night=False):
    m = new_layer(1300, 900, name); m.poly([(0, y + 300), (1300, y + 260), (1300, 900), (0, 900)], SAND if not night else '#8A8070', grad=0.2, light=(0, -1))
    m.poly([(0, y + 300), (1300, y + 260), (1300, y + 330), (0, y + 370)], '#F2F8F8', alpha=0.8); m.ellipse(150, y + 420, 120, 60, '#6A6A66'); m.ellipse(1150, y + 440, 140, 70, '#5A5A56'); m.tag('surf line'); m.tag('rock shelf')
    if eggs: [m.ellipse(rng.uniform(0, 1300), rng.uniform(y + 240, y + 330), rng.uniform(40, 90), 14, '#C8D8E0', alpha=0.6) for _ in range(12)]; m.tag('egg clouds in the waves')
    if babies: [m.ellipse(rng.uniform(0, 1300), rng.uniform(y + 380, 880), 7, 5, [CRAB, CRAB2][k % 2]) for k in range(160)]; m.tag('baby crabs, millions')
    else: swarm(m, rng, 30, 40, 1260, y + 380, 880, 26, 42); m.tag('crabs at the waterline')
    for t in ('wet sand', 'shells', 'driftwood', 'tide pools', 'seabirds'): m.tag(t)
    m.stroke([(400, y + 600), (620, y + 580)], '#8A6A4A', 14); return m
def cliff_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.poly([(x, 500), (x + 60, 220), (x + 260, 180), (x + 320, 500)], '#4A4A46', grad=0.2) for x in (-120, 1000)]; g.tag('limestone, left'); g.tag('limestone, right'); return g
ATMO_F = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#F2F8DC', opacity=0.35), dict(kind='shafts', x=800, angle=-12, count=4, color='#F2F8DC', opacity=0.3)]
ATMO_S = [dict(kind='haze', y=1050, height=400, color='#E8F2F4', opacity=0.3), dict(kind='birds', count=5, y=500)]

def bust_shot(sid, who, exprs, look, bg, mid_fn, title, mouth=None, kw=None, atmo=None):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    s.layer('bg', bg, 'BG', 0.3, BGP, blur=4)
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}'); who(L, 500, 480, 440, expr=e, blink=1.0 if k == 1 else 0, look=look, mouth=(mouth if e == 'talk' else None), **(kw or {})); fr.append(L)
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (20, 560), ['the character'], schedule=[[0, 0], [D[sid] * 0.4, 1], [D[sid] * 0.46, 0], [D[sid] * 0.65, 2]])
    s.layer('mid', mid_fn(), 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#2E4A3A', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = atmo or ATMO_F
    return s
def hero_crab(name='crab', claw=0.0):
    h = new_layer(700, 600, name); crab(h, 350, 360, 420, claw_up=claw); h.tag('a red crab, close'); return h

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 'The forest floor moves')
    s.layer('bg', forest_bg(), 'BG', 0.3, BGP)
    s.layer('floor', floor_mid('floor'), 'MID', 0.75, (-110, 900))
    s.layer('crab', hero_crab(), 'HERO', 0.85, (190, 1150), path=[[0, 150, 1150], [D['s01'], 260, 1160]], bob=[4, 3.0])
    s.layer('fg', leaf_fg(), 'FG', 1.35, (-120, 1420), blur=5)
    s.atmo = ATMO_F; s.save()

if want('s02'):
    s = Shot('s02', D['s02'], 'wide', cam('crane_up', D['s02'], 1.0), 'Christmas Island')
    s.layer('bg', sea_bg(), 'BG', 0.3, BGP)
    h = new_layer(1300, 800, 'island'); h.poly([(0, 760), (80, 420), (400, 300), (900, 290), (1220, 420), (1300, 760)], '#8A8478', grad=0.3, light=(1, -1)); [h.ellipse(rng.uniform(100, 1200), rng.uniform(300, 460), 90, 50, [FOREST, FOREST2][k % 2]) for k in range(22)]
    h.tag('Christmas Island, cliffs and forest'); s.layer('island', h, 'HERO', 0.65, (-110, 700))
    m = new_layer(1300, 900, 'sea'); [m.stroke([(x, 620 + (x % 3) * 40), (x + 140, 610 + (x % 3) * 40)], '#E8F4F8', 6, alpha=0.8) for x in range(0, 1300, 120)]
    for t in ('surf on the cliffs', 'frigatebirds', 'boobies', 'swell lines', 'jetty', 'phosphate loader', 'boat', 'foam'): m.tag(t)
    m.rect(900, 420, 1100, 460, '#8A6A4A'); m.stroke([(300, 200), (330, 190), (360, 200)], '#3A3A3E', 3); s.layer('sea', m, 'MID', 0.75, (-110, 1000))
    s.layer('fg', cliff_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_S; s.save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('pull', D['s03'], 1.3), 'Tens of millions')
    b = forest_bg(); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'road'); m.poly([(450, 0), (850, 0), (1300, 1000), (0, 1000)], ROAD, grad=0.2, light=(0, -1)); m.stroke([(650, 0), (650, 1000)], '#F2E8C8', 8, alpha=0.6)
    swarm(m, rng, 70, 0, 1300, 80, 990, 14, 48); m.rect(100, 120, 140, 300, '#8A8A8A'); m.rect(60, 80, 180, 140, '#F2D04A')
    for t in ('the road', 'crabs covering the road', 'yellow crab-crossing sign', 'centre line', 'verge', 'parked car', 'kerb', 'leaf litter'): m.tag(t)
    m.rect(1050, 200, 1250, 300, '#E8E2D2'); s.layer('road', m, 'MID', 0.75, (-110, 820))
    s.layer('crab', hero_crab(claw=0.6), 'HERO', 0.85, (420, 1200))
    s.layer('fg', leaf_fg(), 'FG', 1.35, (-120, 1420), blur=5)
    s.atmo = ATMO_F; s.save()

if want('s04'):
    def gauge_mid():
        m = new_layer(1300, 800, 'gauge'); m.rect(0, 250, 1300, 800, '#5A4030', grad=0.2, streak=0.1); m.rect(250, 80, 330, 330, '#C9D8E4', alpha=0.7); m.rect(255, 200, 325, 325, '#4A9AD0')
        for k in range(5): m.ellipse(560 + k * 120, 220, 40, 40, '#F2ECDC'); m.ellipse(560 + k * 120 + (k - 2) * 12, 220, 36, 40, '#2A2A30')
        for t in ('rain gauge', 'moon phase chart', 'clipboard', 'torch', 'two-way radio', 'ranger table'): m.tag(t)
        m.rect(1000, 280, 1200, 420, '#F2ECDC'); return m
    bust_shot('s04', ranger, ('focus', 'focus', 'smile'), (0.5, -0.6), forest_bg(rain=True), gauge_mid, 'Waiting for rain').save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('crane_up', D['s05'], 1.0), 'By the moon')
    s.layer('bg', sea_bg(mood='night'), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'cliff'); m.poly([(0, 300), (1300, 360), (1300, 900), (0, 900)], '#4A4A52', grad=0.2, light=(1, -1)); swarm(m, rng, 40, 40, 1260, 340, 880, 20, 40, col='#B8281A')
    for t in ('cliff top', 'crabs on the move', 'pandanus', 'rocks', 'spray', 'moonlit path', 'grass', 'burrows'): m.tag(t)
    m.ellipse(1150, 300, 80, 60, FOREST); s.layer('cliff', m, 'MID', 0.75, (-110, 1000))
    s.layer('crab', hero_crab(), 'HERO', 0.85, (220, 1250))
    s.layer('fg', cliff_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = [dict(kind='haze', y=1050, height=400, color='#3A4A7A', opacity=0.3), dict(kind='dust', count=30, box=[0, 0, 1080, 1920], color='#E8F0FF', opacity=0.3)]; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('track', D['s06'], 0.4), 'A bridge for crabs')
    s.layer('bg', forest_bg(), 'BG', 0.3, BGP)
    h = new_layer(1300, 700, 'bridge'); crab_bridge(h, 200, 1100, 220, 420); swarm(h, rng, 18, 160, 1140, 160, 215, 16, 20); h.tag('the crab bridge'); s.layer('bridge', h, 'HERO', 0.7, (-110, 700))
    m = new_layer(1300, 900, 'road'); m.rect(0, 500, 1300, 800, ROAD, grad=0.2); m.stroke([(0, 650), (1300, 650)], '#F2E8C8', 8, alpha=0.6); m.rect(0, 440, 1300, 500, '#8A8A86')
    for t in ('road', 'crab fence', 'tunnel mouth', 'ranger car', 'road sign', 'verge', 'leaf litter', 'drain'): m.tag(t)
    m.ellipse(150, 760, 90, 60, '#2A2A30'); m.rect(900, 520, 1200, 640, '#E8E4DA'); m.rect(940, 480, 1140, 530, '#4A6A4A'); s.layer('road', m, 'MID', 0.75, (-110, 950))
    s.layer('fg', leaf_fg(), 'FG', 1.35, (-120, 1420), blur=5)
    s.atmo = ATMO_F; s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.2), 'Eggs into the sea')
    s.layer('bg', sea_bg(mood='dawn'), 'BG', 0.3, BGP)
    s.layer('beach', beach_mid('beach', eggs=True), 'MID', 0.75, (-110, 1000))
    s.layer('crab', hero_crab(claw=0.3), 'HERO', 0.85, (420, 1180))
    s.layer('fg', cliff_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = [dict(kind='haze', y=1050, height=400, color='#F2C8A8', opacity=0.3), dict(kind='birds', count=3, y=600)]; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('crane_up', D['s08'], 1.0), 'Babies march home')
    s.layer('bg', sea_bg(), 'BG', 0.3, BGP)
    s.layer('beach', beach_mid('beach', babies=True), 'MID', 0.75, (-110, 1000))
    h = new_layer(700, 400, 'baby'); [crab(h, 150 + k * 200, 250 + (k % 2) * 40, 90) for k in range(3)]; h.tag('baby crabs, close'); s.layer('baby', h, 'HERO', 0.85, (190, 1250))
    s.layer('fg', cliff_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_S; s.save()

if want('s09'):
    def palm_mid():
        m = new_layer(1300, 800, 'palm'); m.rect(0, 300, 1300, 800, SAND, grad=0.2); hand(m, 640, 260, 300, '#D89A74', '#B07050', angle=180, flip=True, grip=False); [m.ellipse(560 + k * 40, 250 + (k % 2) * 20, 9, 6, CRAB) for k in range(5)]
        for t in ('baby crabs on a hand', 'sand', 'shells', 'water bottle', 'notebook', 'footprints'): m.tag(t)
        m.rect(1000, 380, 1200, 480, '#F2ECDC'); m.ellipse(200, 420, 60, 30, '#E8E2D6'); return m
    bust_shot('s09', ranger, ('smile', 'smile', 'smile'), (0.6, 0.6), sea_bg(), palm_mid, 'Tiny crabs', atmo=ATMO_S).save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
