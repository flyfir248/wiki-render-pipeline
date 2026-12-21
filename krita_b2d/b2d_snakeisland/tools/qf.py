"""Snake Island Short (2 Jan): 11 shots, Buffett method."""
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
P = os.environ.get('QPROJ', '/home/user/qproj')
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

from snake2 import *

def sea_bg(name='bg', horizon=1150, mood='day', coast=True):
    L = new_layer(BGW, BGH, name)
    top, low = {'day': ('#5AA8E0', '#D8EEF8'), 'dusk': ('#3A3A6A', '#F2A06A'), 'haze': ('#8ABAD8', '#E8F0F2')}[mood]
    L.rect(0, 0, BGW, horizon + 4, top, grad=0.4, light=(0, -1), rough=0); L.glow(BGW * 0.6, horizon, BGW * 0.8, low, 0.55); L.tag('tropical sky')
    L.glow(BGW * 0.75, horizon - (80 if mood == 'dusk' else 700), 260, '#FFF0C8', 0.6); L.tag('sun')
    [L.ellipse(rng.uniform(0, BGW), rng.uniform(200, horizon - 300), rng.uniform(140, 240), 40, '#FFFFFF' if mood != 'dusk' else '#E8A88A', alpha=0.7) for _ in range(5)]; L.tag('clouds')
    if not coast: steam = L.rect(150, horizon - 30, 260, horizon, '#E8E4DA'); L.rect(180, horizon - 60, 200, horizon - 30, '#3A3A3E'); L.tag('distant ship')
    if coast: L.poly([(0, horizon - 60), (200, horizon - 120), (420, horizon - 70), (600, horizon - 20), (0, horizon)], '#5A7A6A', grad=0.2); L.tag('distant Brazilian coast')
    L.rect(0, horizon, BGW, BGH, OCEAN, grad=0.3, light=(0, -1)); [L.stroke([(x := rng.uniform(0, BGW), y := rng.uniform(horizon + 30, BGH)), (x + rng.uniform(60, 160), y)], OCEAN2, 4, alpha=0.6) for _ in range(40)]; L.tag('Atlantic Ocean')
    return L
def sea_mid(name, y=300):
    m = new_layer(1300, 900, name); [m.stroke([(x, y + 600 + (x % 3) * 40), (x + 140, y + 590 + (x % 3) * 40)], '#E8F4F8', 6, alpha=0.8) for x in range(0, 1300, 120)]
    m.poly([(1000, y + 500), (1120, y + 420), (1180, y + 500)], '#E8E4DA', smooth=False); m.stroke([(1090, y + 420), (1090, y + 510)], '#3A3A3E', 3, smooth=False)
    m.ellipse(220, y + 700, 60, 18, '#3A3A3E'); m.stroke([(300, y + 200), (330, y + 190), (360, y + 200)], '#3A3A3E', 3); m.stroke([(600, y + 150), (630, y + 140), (660, y + 150)], '#3A3A3E', 3)
    for t in ('whitecaps', 'sailboat', 'seabirds', 'rocks breaking the surface', 'swell lines', 'foam', 'buoy', 'flying fish'): m.tag(t)
    m.ellipse(700, y + 760, 12, 18, '#E84A2A'); return m
def boat_fg(name='fg'):
    g = new_layer(1300, 500, name); g.poly([(-50, 500), (-50, 260), (300, 300), (420, 500)], '#E8E4DA', grad=0.2); g.stroke([(-50, 270), (300, 310)], '#2E6A8A', 14)
    g.poly([(1000, 500), (1100, 250), (1350, 230), (1350, 500)], '#E8E4DA', grad=0.2); g.stroke([(1100, 260), (1350, 240)], '#2E6A8A', 14); g.tag('boat bow, left'); g.tag('boat rail, right'); return g
def jungle_bg(name='bg', dusk=False):
    b = new_layer(BGW, BGH, name); b.rect(0, 0, BGW, BGH, '#3E7A46', grad=0.35, light=(1, -1), rough=0); b.tag('rainforest shade')
    b.glow(950, 420, 320, '#F2F8C8', 0.35); b.tag('light through canopy')
    for k in range(9): x = rng.uniform(0, BGW); b.stroke([(x, BGH), (x + rng.uniform(-40, 40), 0)], '#7A5A3E', rng.uniform(30, 60), 22)
    b.tag('tree trunks')
    for _ in range(30):
        cx, cy = rng.uniform(-50, BGW + 50), rng.uniform(-50, BGH * 0.85); c = ['#2E7A3A', '#5AAA4A', '#86C45E', '#3E8A42'][rng.integers(4)]
        for j in range(5): a = -2.6 + j * 0.55; b.ellipse(cx + np.cos(a) * 90, cy + np.sin(a) * 50 + 40, 90, 30, c, grad=0.2, light=(1, -1))
    b.tag('broad leaves'); [b.stroke([(x := rng.uniform(0, BGW), 0), (x + rng.uniform(-30, 30), rng.uniform(400, 1200))], '#2E5A2A', 7) for _ in range(10)]; b.tag('vines'); return b
def branch_mid(name, y=300):
    m = new_layer(1300, 900, name); m.stroke([(-20, y + 420), (400, y + 380), (800, y + 420), (1320, y + 360)], '#5A3A28', 46, 30); m.stroke([(600, y + 400), (760, y + 260), (900, y + 220)], '#5A3A28', 22, 10)
    for _ in range(26): m.ellipse(rng.uniform(0, 1300), y + rng.uniform(250, 760), rng.uniform(40, 90), rng.uniform(20, 40), [JUNGLE, JUNGLE2, '#6A9A4A'][rng.integers(3)])
    for t in ('mossy branch', 'bromeliads', 'ferns', 'leaf litter', 'twigs', 'orchid', 'lichens', 'beetle'): m.tag(t)
    m.ellipse(1050, y + 340, 40, 26, '#E84A8A'); return m
def leaf_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.ellipse(x, 300, 240, 120, c) for x, c in ((60, '#1E3A22'), (1240, '#2E4A2A'))]; g.tag('leaves, left'); g.tag('fern, right'); return g
def boatdeck_mid():
    m = new_layer(1300, 800, 'deck'); m.rect(0, 150, 1300, 800, '#E8E4DA', grad=0.2); m.stroke([(0, 170), (1300, 170)], '#2E6A8A', 16); m.rect(200, 260, 420, 400, '#3A6A8A', grad=0.2); m.rect(220, 230, 400, 260, '#E8E2D2')
    m.stroke([(560, 380), (900, 220)], '#7A6A4A', 12); m.stroke([(900, 220), (940, 200), (930, 240)], '#7A6A4A', 8); m.rect(980, 250, 1160, 380, '#F2ECDC'); [m.stroke([(1000, 280 + k * 22), (1140, 280 + k * 22)], '#8A8478', 2) for k in range(4)]
    for t in ('cool box', 'snake hook', 'field notebook', 'GPS unit', 'water bottle', 'boat deck'): m.tag(t)
    m.rect(700, 400, 760, 480, '#3A3A3E'); m.ellipse(120, 420, 40, 60, '#4A9AC8'); return m
ATMO_S = [dict(kind='haze', y=1050, height=400, color='#E8F2F4', opacity=0.3), dict(kind='birds', count=5, y=500)]

def bust_shot(sid, who, exprs, look, bg, mid_fn, title, mouth=None, kw=None):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    s.layer('bg', bg, 'BG', 0.3, BGP, blur=4)
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}'); who(L, 500, 480, 440, expr=e, blink=1.0 if k == 1 else 0, look=look, mouth=(mouth if e == 'talk' else None), **(kw or {})); fr.append(L)
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (20, 560), ['the character'], schedule=[[0, 0], [D[sid] * 0.4, 1], [D[sid] * 0.46, 0], [D[sid] * 0.65, 2]])
    s.layer('mid', mid_fn(), 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#2E4A5A', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.3), dict(kind='shafts', x=900, angle=-14, count=3, color='#FFF2C8', opacity=0.3)]
    return s

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 'Off the coast of Brazil')
    s.layer('bg', sea_bg(), 'BG', 0.3, BGP)
    h = new_layer(1100, 600, 'island'); island(h, 620, 580, 760, 420, rng); h.tag('Queimada Grande, far off'); s.layer('island', h, 'HERO', 0.6, (-10, 640))
    s.layer('sea', sea_mid('sea'), 'MID', 0.75, (-110, 950))
    s.layer('fg', boat_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_S; s.save()

if want('s02'):
    s = Shot('s02', D['s02'], 'wide', cam('crane_up', D['s02'], 1.2), 'Closed to the public')
    s.layer('bg', sea_bg(coast=False), 'BG', 0.3, BGP)
    h = new_layer(1300, 1000, 'island'); island(h, 650, 960, 1200, 760, rng); h.tag('the island up close'); s.layer('island', h, 'HERO', 0.65, (-110, 380))
    m = sea_mid('sea'); m.rect(500, 560, 800, 640, '#F2ECDC'); m.rect(530, 640, 560, 760, '#5A3A28'); m.tag('warning sign, no words'); s.layer('sea', m, 'MID', 0.75, (-110, 1000))
    s.layer('fg', boat_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_S; s.save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.2), 'Snake Island')
    s.layer('bg', jungle_bg(), 'BG', 0.3, BGP)
    s.layer('branch', branch_mid('branch'), 'MID', 0.75, (-110, 800))
    h = new_layer(1100, 700, 'snake'); lancehead(h, [(820, 300), (700, 340), (560, 320), (420, 360), (300, 330), (180, 370)], 40); h.tag('a golden lancehead, resting')
    s.layer('snake', h, 'HERO', 0.8, (-10, 1020), bob=[2, 3.0])
    s.layer('fg', leaf_fg(), 'FG', 1.35, (-120, 1420), blur=5)
    s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#F2F8DC', opacity=0.35), dict(kind='shafts', x=800, angle=-12, count=4, color='#F2F8DC', opacity=0.3)]; s.save()

if want('s04'): bust_shot('s04', herp, ('focus', 'focus', 'smile'), (1, 0.3), sea_bg(), boatdeck_mid, 'A herpetologist').save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('pull', D['s05'], 1.3), 'Only here')
    s.layer('bg', jungle_bg(), 'BG', 0.3, BGP)
    s.layer('branch', branch_mid('branch', y=200), 'MID', 0.75, (-110, 900))
    h = new_layer(1100, 900, 'snake'); lancehead(h, [(560, 260), (640, 380), (520, 480), (380, 540), (520, 640), (720, 660), (880, 720)], 64, tongue=True); h.tag('golden lancehead, close')
    s.layer('snake', h, 'HERO', 0.8, (-10, 760))
    s.layer('fg', leaf_fg(), 'FG', 1.35, (-120, 1420), blur=5)
    s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#F2F8DC', opacity=0.35), dict(kind='shafts', x=800, angle=-12, count=4, color='#F2F8DC', opacity=0.3)]; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('crane_up', D['s06'], 1.0), 'Rising seas')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, 900, '#C9D8E4', grad=0.3, rough=0); b.tag('pale sky'); b.glow(1000, 600, 300, '#FFF2C8', 0.5); b.tag('sun')
    b.poly([(0, 900), (500, 820), (BGW, 880), (BGW, 1100), (0, 1100)], '#5A7A5A'); b.tag('mainland forest'); b.rect(0, 1100, BGW, BGH, '#3A7AA8', grad=0.3, light=(0, -1)); b.tag('the sea, ages ago'); [b.ellipse(rng.uniform(0, BGW), rng.uniform(800, 900), 50, 60, JUNGLE) for _ in range(14)]; b.tag('hills'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'land'); m.poly([(0, 300), (1300, 280), (1300, 520), (0, 560)], '#8A9A6A', grad=0.2); m.rect(0, 420, 1300, 900, '#2E6A9A', alpha=0.75, grad=0.2)
    for t in ('old land bridge', 'flooding shoreline', 'waves', 'drowned valleys', 'sand bars', 'reeds', 'rocks', 'gulls'): m.tag(t)
    [m.ellipse(rng.uniform(0, 1300), rng.uniform(440, 880), 60, 10, '#E8F4F8', alpha=0.7) for _ in range(12)]; s.layer('land', m, 'MID', 0.75, (-110, 1000))
    h = new_layer(1100, 600, 'island'); island(h, 560, 580, 700, 380, rng); h.tag('the island, cut off'); s.layer('island', h, 'HERO', 0.65, (-10, 800))
    g = new_layer(1300, 500, 'fg'); [g.poly([(x, 500), (x + 160, 300), (x + 320, 500)], '#1E4A6A') for x in (-120, 1000)]; g.tag('wave, left'); g.tag('wave, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_S; s.grade = {'contrast': 1.0, 'saturation': 0.85}; s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('track', D['s07'], 0.4), 'Birds stop to rest')
    s.layer('bg', jungle_bg(), 'BG', 0.3, BGP)
    m = branch_mid('branch', y=100); bird(m, 1000, 420, 70, '#8A6A4A'); bird(m, 300, 410, 60, '#7A8A5A'); m.tag('small birds resting'); s.layer('branch', m, 'MID', 0.75, (-110, 780))
    h = new_layer(1100, 600, 'snake'); lancehead(h, [(320, 200), (420, 260), (560, 240), (700, 280), (840, 250), (960, 290)], 38); h.tag('a lancehead, watching')
    s.layer('snake', h, 'HERO', 0.8, (-10, 1080), path=[[0, -10, 1080], [D['s07'], -40, 1080]])
    s.layer('fg', leaf_fg(), 'FG', 1.35, (-120, 1420), blur=5)
    s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#F2F8DC', opacity=0.35), dict(kind='shafts', x=800, angle=-12, count=4, color='#F2F8DC', opacity=0.3)]; s.save()

if want('s08'): bust_shot('s08', herp, ('surprise', 'surprise', 'focus'), (0.5, -0.6), jungle_bg(), lambda: branch_mid('mid', y=-100), 'Watching the birds').save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('crane_up', D['s09'], 1.2), 'The lighthouse')
    s.layer('bg', sea_bg(mood='dusk', coast=True), 'BG', 0.3, BGP)
    h = new_layer(1100, 1300, 'light'); h.poly([(0, 1300), (100, 900), (500, 820), (900, 880), (1100, 1300)], ROCK, grad=0.3, light=(1, -1)); [h.ellipse(rng.uniform(80, 1000), rng.uniform(900, 1100), 90, 50, JUNGLE) for _ in range(18)]
    lighthouse(h, 560, 880, 700, lit=True); h.poly([(560, 150), (1100, 40), (1100, 260)], '#FFE6A0', alpha=0.35); h.tag('the lighthouse, running alone'); s.layer('light', h, 'HERO', 0.65, (-10, 300))
    m = sea_mid('sea'); s.layer('sea', m, 'MID', 0.75, (-110, 1050))
    g = new_layer(1300, 500, 'fg'); [g.ellipse(x, 380, 260, 150, '#3A3A3E') for x in (60, 1240)]; g.tag('rocks, left'); g.tag('rocks, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = [dict(kind='haze', y=1050, height=400, color='#F2C8A0', opacity=0.3), dict(kind='birds', count=4, y=600)]; s.save()

if want('s10'):
    def navy_mid():
        m = new_layer(1300, 800, 'navy'); m.rect(0, 300, 1300, 800, OCEAN, grad=0.2); navyboat(m, 900, 360, 520); m.rect(0, 560, 1300, 800, '#5A4A3A', grad=0.2)
        for t in ('navy patrol boat', 'jetty', 'mooring rope', 'crates of equipment', 'life ring', 'flag'): m.tag(t)
        m.ellipse(200, 520, 50, 50, '#E84A2A'); m.ellipse(200, 520, 28, 28, '#5A4A3A'); m.rect(400, 480, 560, 560, '#7A6A4A'); return m
    bust_shot('s10', herp, ('smile', 'smile', 'talk'), (1, 0.1), sea_bg(), navy_mid, 'Scientists only', mouth='A').save()

if want('s11'):
    s = Shot('s11', D['s11'], 'wide', [[0, 540, 1030, 1.1], [D['s11'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
