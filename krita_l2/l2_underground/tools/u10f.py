"""First underground railway Short (10 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python u10f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import CAST
from bust2 import portrait
from figure2 import hand
P = os.environ.get('JPROJ', '/home/user/j10')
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
rng = np.random.default_rng(1863)

def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Annie', props=None, blinks=(1,)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k in blinks else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])

def walker_frames(s, who, poses, pos, h=520, view='back', facing=1, sched=None, path=None, depth=0.85, objects=None, hold=None, tint=None, W=520, H=760, fps=None, key=None):
    Ls = []; key = key or who[:3]
    for k, p in enumerate(poses):
        L = new_layer(W, H, f'{key}{k}', krita=True); figure(L, W / 2, H - 30, h, who, p, facing=facing, view=view, hold=hold, tint=tint, rng=np.random.default_rng(40 + k))
        L.tag(objects[0] if objects else who); Ls.append(L)
    extra = {}
    if sched: extra['schedule'] = sched
    if path: extra['path'] = path
    if fps: extra['fps'] = fps
    s.frames([f'{key}{k}' for k in range(len(Ls))], Ls, 'HERO', depth, pos, objects or [who], **extra)


def walk_sched(d, step=0.42, n=2):
    return [[round(t, 2), k % n] for k, t in enumerate(np.arange(0, d, step))]


def walk_sched(d, step=0.42, n=2):
    return [[round(t, 2), k % n] for k, t in enumerate(np.arange(0, d, step))]


from env_tube import *
from env_tube import sky as tsky
from rig2 import figure
from crowd2 import crowd2
WET_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#E8E8EC', opacity=0.3), dict(kind='haze', y=1000, height=600, color='#C8C8C4', opacity=0.3)]
SMOKE_AT = [dict(kind='dust', count=90, box=[0, 0, 1080, 1920], color='#FFF0D0', opacity=0.35), dict(kind='haze', y=300, height=1200, color='#8A8478', opacity=0.3)]
TUBE_AT = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.2), dict(kind='shafts', count=2, color='#FFFFFF', opacity=0.1)]
GRADE = dict(contrast=1.05, lift=0.02)


def street_bg(seed=7, sy=1250):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); tsky(b, BGW, sy, r); terrace(b, -40, BGW + 40, sy, 600, r); return b


# ---- s01 wide: 10 Jan 1863, the first train bursts out of the tunnel into the cutting
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'London, 1863')
    s.layer('bg', street_bg(), 'BG', 0.3, BGP)
    r = np.random.default_rng(2); m = new_layer(1300, 1300, 'cutting'); cutting(m, 1300, 200, 1300, r)
    for x in (100, 1200): gas_lamp(m, x, 220, 200)
    crowd2(m, r, 0, 400, 200, 1, 80, 100, key='#FFF0D0', haze='#9A9A98', hats=['bowler', 'none'], props=True); crowd2(m, r, 900, 1300, 200, 1, 80, 100, key='#FFF0D0', haze='#9A9A98', hats=['bowler', 'none'], props=True); m.tag('crowds on the parapets')
    s.layer('cutting', m, 'MID', 0.55, (-110, 760))
    h = new_layer(900, 1000, 'engine', krita=True); locomotive(h, 450, 940, 420, np.random.default_rng(3)); h.tag('the first train, steam engine')
    d = s.dur; s.layer('engine', h, 'HERO', 0.75, (90, 760), path=[[0, 90, 700], [d, 90, 820]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, mix(STOCK, SOOT, 0.4), rough=0, grad=0.3); [g.stroke([(0, 400 + k * 24), (1300, 400 + k * 24)], SOOT, 2, alpha=0.4, smooth=False) for k in range(12)]; g.tag('parapet wall, close'); g.tag('iron railing'); g.stroke([(-20, 380), (1320, 380)], '#1A1A1E', 8)
    s.layer('fg', g, 'FG', 1.3, (-110, 1400), blur=3)
    s.atmo = WET_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a gentleman passenger, first day
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Opening day')
    r = np.random.default_rng(9); b = new_layer(BGW, BGH, 'bg'); tsky(b, BGW, 600, r); platform(b, BGW, 1500, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'gent1863', ['smile', 'talk', 'smile'], (1, 0.0), (20, 520), mouths=[None, 0.5, None], tag='a passenger on opening day')
    m = new_layer(1300, 800, 'plat'); platform(m, 1300, 300, 800, r); crowd2(m, r, 0, 1300, 300, 2, 120, 160, key='#FFF0D0', haze='#8A847A', hats=['bowler', 'none'], props=False); m.tag('the crowd'); m.tag('station clock'); m.ellipse(1100, 120, 40, 40, '#F4F0E8')
    s.layer('plat', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(1150, 0), (1150, 700)], '#2A3A30', 40); g.tag('canopy column, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = WET_AT; s.grade = GRADE; s.save()

# ---- s03 wide: Paddington to Farringdon, 3.75 miles under the New Road
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.4), 'Paddington to Farringdon')
    s.layer('bg', street_bg(10), 'BG', 0.3, BGP)
    r = np.random.default_rng(11); m = new_layer(1300, 900, 'road'); wet_road(m, 1300, 200, 900, r); omnibus(m, 400, 520, 140, r); gas_lamp(m, 1150, 300, 260)
    figure(m, 900, 620, 260, 'gent1863', 'walk_a', facing=-1, rng=np.random.default_rng(4)); figure(m, 1000, 640, 250, 'lady1863', 'walk_b', facing=-1, rng=np.random.default_rng(5)); m.tag('pedestrians'); m.tag('crossing sweeper'); m.tag('hansom cab'); m.rect(1180, 480, 1260, 560, '#2A2A30', rough=0)
    s.layer('road', m, 'MID', 0.6, (-110, 1150))
    h = new_layer(1000, 700, 'route', krita=True); h.rect(40, 40, 960, 660, '#F4ECD8', grad=0.2, rough=0); outline(h, [(40, 40), (960, 40), (960, 660), (40, 660)], 4, INK, 0.7)
    h.rect(100, 80, 900, 130, '#2A2A30', rough=0); h.stroke([(120, 420), (300, 400), (500, 380), (700, 390), (880, 440)], '#A8302C', 14)
    for k, x in enumerate((120, 230, 340, 450, 560, 670, 780, 880)): h.ellipse(x, 420 - (40 if 300 < x < 700 else 10), 16, 16, '#FFFFFF'); outline(h, ell_pts(x, 420 - (40 if 300 < x < 700 else 10), 16, 16, 0, 12), 3, INK, 0.9)
    [h.rect(80 + k * 110, 520, 160 + k * 110, 540, '#5A4A3A', rough=0) for k in range(8)]; h.tag('railway poster with the route')
    s.layer('route', h, 'HERO', 0.75, (40, 400))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#3A3A40', rough=0); g.tag('kerb, close'); g.stroke([(-20, 380), (1320, 380)], '#1A1A1E', 6); g.tag('railings')
    s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=3)
    s.atmo = WET_AT; s.grade = GRADE; s.save()

# ---- s04 medium: a navvy in the cut-and-cover trench
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Cut and cover')
    s.layer('bg', street_bg(12), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'navvy', ['focus', 'neutral', 'smile'], (1, 0.2), (20, 520), tag='a navvy in the trench',
                    props=lambda L, k: (L.stroke([(860, 1300), (930, 700)], '#6A4A30', 14), L.poly([(900, 700), (990, 690), (980, 620), (910, 630)], '#8A8A90', smooth=False)))
    r = np.random.default_rng(13); m = new_layer(1300, 800, 'trench'); trench(m, 1300, 0, 800, r, 0.5); m.tag('picks and shovels'); m.tag('wheelbarrow'); m.poly([(100, 700), (260, 700), (240, 760), (120, 760)], '#6A4A30', smooth=False)
    s.layer('trench', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(-20, 300), (1320, 340)], '#8A6A40', 40); g.tag('shoring strut, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = WET_AT; s.grade = GRADE; s.save()

# ---- s05 wide: steam engines, pulling trains underground
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.2), 'Steam')
    s.layer('bg', street_bg(14), 'BG', 0.3, BGP)
    r = np.random.default_rng(15); m = new_layer(1300, 1100, 'works'); trench(m, 1300, 100, 1100, r, 1.0); crane(m, 200, 300, 400); crane(m, 1000, 300, 360); spoil_cart(m, 1050, 320, 90, r)
    [figure(m, x, 700, 160, 'navvy', 'carry', facing=1, rng=np.random.default_rng(int(x))) for x in (420, 860)]; m.tag('navvies at work')
    s.layer('works', m, 'MID', 0.55, (-110, 760))
    h = new_layer(900, 1000, 'engine', krita=True); locomotive(h, 450, 940, 380, np.random.default_rng(16)); h.tag('a condensing steam engine')
    s.layer('engine', h, 'HERO', 0.75, (90, 880))
    g = new_layer(1300, 700, 'fg'); smoke(g, 300, 600, 400, r, 7); smoke(g, 1000, 650, 360, r, 6); g.tag('steam, close'); g.tag('smoke'); s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=6)
    s.atmo = SMOKE_AT; s.grade = GRADE; s.save()

# ---- s06 medium: the driver on the footplate, underground
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Underground')
    r = np.random.default_rng(17); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#14100C', rough=0); [b.stroke([(BGW / 2 + np.cos(a) * rr, BGH * 0.4 - np.sin(a) * rr) for a in np.linspace(0, np.pi, 30)], mix(STOCK, '#000000', 0.6), 20) for rr in (600, 640)]
    b.tag('brick tunnel vault'); b.tag('smoke-black walls'); b.tag('signal lamp'); b.ellipse(300, 900, 20, 20, '#C8302C'); b.glow(300, 900, 120, '#C8302C', 0.4); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'driver1863', ['focus', 'focus', 'neutral'], (1, 0.0), (20, 520), tag='the engine driver, sooty')
    m = new_layer(1300, 800, 'cab'); m.rect(-20, 200, 1320, 800, '#1E2A22', rough=0, grad=0.3); m.rect(400, 300, 800, 600, '#2A1E14', rough=0); m.poly(ell_pts(600, 470, 150, 110, 0, 20), '#FF8A2A'); m.glow(600, 470, 400, '#FF8A2A', 0.6)
    for t in ('firebox door, open', 'coal on the shovel', 'brass gauges', 'regulator handle', 'oil can', 'water gauge glass'): m.tag(t)
    [m.ellipse(200 + k * 100, 260, 30, 30, BRASS) for k in range(2)]; m.stroke([(1000, 200), (1100, 500)], BRASS, 10); m.rect(1150, 350, 1200, 420, '#3A3A40', rough=0); m.rect(150, 400, 170, 560, '#C8E0E8', alpha=0.6, rough=0)
    s.layer('cab', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); smoke(g, 600, 600, 400, r, 7, '#8A8A84', True); g.tag('smoke, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=6)
    s.atmo = SMOKE_AT; s.grade = GRADE; s.save()

# ---- s07 wide: inside a gas-lit wooden carriage, the tunnel smoke at the windows
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Smoke and gaslight')
    r = np.random.default_rng(18); b = new_layer(BGW, BGH, 'bg'); carriage_interior(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'pass'); crowd2(m, r, 0, 1300, 380, 2, 140, 190, key=GAS, haze='#3A2A1E', hats=['bowler', 'none'], props=False); m.rect(-20, -20, 1320, 920, '#2A1A10', alpha=0.45, rough=0)
    for t in ('seated passengers', 'top hats', 'handkerchiefs to noses', 'a newspaper', 'umbrellas', 'a carpet bag', 'gaslit faces', 'coughing'): m.tag(t)
    m.rect(500, 300, 640, 400, '#E8E0D0', rough=0); m.stroke([(1100, 300), (1150, 600)], '#1A1A1E', 6); m.rect(200, 560, 320, 640, '#7A3A2A', rough=0)
    s.layer('pass', m, 'MID', 0.6, (-110, 1100))
    h = new_layer(900, 900, 'lady', krita=True); figure(h, 450, 880, 700, 'lady1863', 'sit', facing=1, expr='worried', rng=np.random.default_rng(19)); h.tag('a passenger in the smoky carriage')
    s.layer('lady', h, 'HERO', 0.75, (90, 900))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 380, 1320, 700, '#3A2A1E', rough=0); g.tag('seat edge, close'); smoke(g, 1100, 400, 300, r, 5, '#8A8A84', True); g.tag('smoke drifting in'); s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=4)
    s.atmo = SMOKE_AT; s.grade = GRADE; s.save()

# ---- s08 medium: 38,000 riders on day one
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), '38,000')
    r = np.random.default_rng(20); b = new_layer(BGW, BGH, 'bg'); tsky(b, BGW, 600, r); platform(b, BGW, 1500, BGH, r); crowd2(b, r, 0, BGW, 1500, 3, 120, 180, key='#FFF0D0', haze='#8A847A', hats=['bowler', 'none'], props=True); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'lady1863', ['smile', 'talk', 'smile'], (-1, 0.1), (20, 520), mouths=[None, 0.5, None], tag='a passenger with her ticket',
                    props=lambda L, k: (L.rect(780, 1010 - k * 6, 880, 1060 - k * 6, '#E8D8A0', rough=0), hand(L, 800, 1080 - k * 6, 30, -1.2, col='#F2CDB4')))
    m = new_layer(1300, 800, 'queue'); crowd2(m, r, 0, 1300, 300, 2, 140, 190, key='#FFF0D0', haze='#8A847A', hats=['bowler', 'none'], props=True); m.tag('the queue'); m.tag('booking office'); m.rect(900, 100, 1250, 300, '#6A4A30', rough=0); m.rect(950, 150, 1200, 250, GAS, alpha=0.7, rough=0); m.tag('ticket window'); m.tag('porters'); m.tag('railway policeman'); m.tag('timetable board'); m.rect(100, 100, 400, 260, '#F4ECD8', rough=0)
    s.layer('queue', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(150, 0), (150, 700)], '#2A3A30', 40); g.tag('canopy column, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = WET_AT; s.grade = GRADE; s.save()

# ---- s09 wide: today's deep tube
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('push', D['s09'], 1.2), 'The London Underground')
    r = np.random.default_rng(21); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#101016', rough=0); [b.glow(r.uniform(0, BGW), r.uniform(0, BGH), 200, '#3A3A6A', 0.2) for _ in range(5)]; b.tag('dark'); b.tag('tunnel haze'); b.tag('distant lights'); b.tag('cable glints'); b.tag('signal'); b.ellipse(200, 1200, 10, 10, '#3AC86A'); s.layer('bg', b, 'BG', 0.3, BGP)
    fr = []
    for k in range(3):
        L = new_layer(1300, 1300, f'tube{k}', krita=True); modern_tube(L, 1300, 1300, np.random.default_rng(22), t=k / 2); fr.append(L)
    d = s.dur; s.frames(['tube0', 'tube1', 'tube2'], fr, 'HERO', 0.75, (-110, 320), ['a modern tube train'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    m = new_layer(1300, 600, 'track'); m.rect(-20, 0, 1320, 600, '#2A2A30', rough=0); [m.stroke([(650 + d2 * 40, 0), (650 + d2 * 500, 600)], '#A8A8B0', 6) for d2 in (-1, 1)]; [m.stroke([(650 - 40 - k * 40, k * 50), (650 + 40 + k * 40, k * 50)], '#3A3A40', 6 + k) for k in range(12)]
    for t in ('rails', 'sleepers', 'conductor rail', 'drainage channel', 'ballast', 'walkway', 'marker boards', 'cable trough'): m.tag(t)
    m.stroke([(650, 0), (650, 600)], '#C8C8D0', 4); s.layer('track', m, 'MID', 0.6, (-110, 1350))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 500, 1320, 700, '#1A1A1E', rough=0); g.tag('platform edge, close'); g.rect(-20, 480, 1320, 500, '#E8C84A', rough=0); g.tag('yellow line')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = TUBE_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
