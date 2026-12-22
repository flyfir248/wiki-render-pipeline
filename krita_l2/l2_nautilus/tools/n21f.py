"""Nautilus Short (21 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python n21f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j21')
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
rng = np.random.default_rng(1954)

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



from env_naut import *
from crowd2 import crowd2
DAY_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.25), dict(kind='birds', count=6, box=[0, 150, 1080, 700], color='#2A2A30', opacity=0.7)]
NIGHT_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#C8D8FF', opacity=0.25), dict(kind='shafts', count=2, color='#FFF4C8', opacity=0.08)]
SEA_AT = [dict(kind='dust', count=120, box=[0, 0, 1080, 1920], color='#C8F0FF', opacity=0.35), dict(kind='shafts', count=4, color='#E8FCFF', opacity=0.14)]
ROOM_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFE8C8', opacity=0.25), dict(kind='shafts', count=2, color='#FFE8C8', opacity=0.08)]
GRADE = dict(contrast=1.06, lift=0.02)


def yard_bg(seed):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); csky(b, BGW, 1300, r); far_shore(b, BGW, 1300, r); river(b, BGW, 1300, BGH, r)
    crane(b, 160, 1300, 520, r); crane(b, 1150, 1300, 600, r); b.tag('hammerhead cranes'); return b


def control_bg(seed):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#4A5A5A', grad=0.3, light=LT, rough=0); b.tag('the control room')
    for x in range(40, BGW, 200):
        b.rect(x, 300, x + 170, 900, '#3A4444', rough=0)
        for k in range(6): b.poly(ell_pts(x + 50 + (k % 2) * 70, 380 + (k // 2) * 160, 28, 28, 0, 16), '#E8E4D8'); b.stroke([(x + 50 + (k % 2) * 70, 380 + (k // 2) * 160), (x + 62 + (k % 2) * 70, 370 + (k // 2) * 160)], '#1A1A1E', 3)
    b.tag('dial gauges'); [b.stroke([(0, y), (BGW, y)], '#8A9A9A', 10) for y in (200, 240)]; b.tag('pipe runs'); [b.ellipse(x, 1000, 10, 10, c) for x, c in ((300, '#C9302C'), (360, '#4AC84A'), (420, '#F4D03A'))]; b.tag('indicator lights'); b.rect(BGW * 0.7, 1000, BGW * 0.95, 1300, '#2A3434', rough=0); b.tag('a chart table'); b.rect(BGW * 0.5, 0, BGW * 0.54, 900, '#8A9A9A', rough=0); b.tag('the periscope well')
    return b


def control_mid(seed):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, 'desk'); m.rect(-20, 300, 1320, 800, '#5A6A6A', rough=0, grad=0.3, light=LT); m.tag('a console')
    m.rect(80, 200, 300, 300, '#2A3434', rough=0); m.poly(ell_pts(190, 250, 40, 40, 0, 20), '#3AE88A', alpha=0.7); m.tag('a sonar screen'); m.rect(400, 230, 560, 300, '#E8E4D8', rough=0); m.tag('a logbook'); m.rect(650, 240, 720, 300, '#C8C4BC', rough=0); m.tag('a coffee mug'); m.stroke([(800, 300), (820, 140)], '#1A1A1E', 6); m.rect(780, 120, 880, 160, '#1A1A1E', rough=0); m.tag('a microphone'); m.tag('switch panel'); [m.rect(950 + k * 40, 240, 975 + k * 40, 290, '#3A3A40', rough=0) for k in range(7)]
    return m


# ---- s01 wide: 21 Jan 1954, the launch into the Thames River
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Launch')
    s.layer('bg', yard_bg(1), 'BG', 0.3, BGP)
    r = np.random.default_rng(2); m = new_layer(1300, 1100, 'yard'); shed(m, -20, 360, 500, 300, r); m.tag('the Electric Boat shed'); ways(m, 200, 1300, 380, 700, r); stands(m, 760, 1300, 440, r); m.tag('grandstands'); m.tag('flag bunting'); bunting(m, 0, 700, 120, r)
    crowd2(m, r, 700, 1300, 260, 2, 60, 80, key='#FFF4D8', haze='#5A7A9A', hats=['none', 'cap'], props=False); m.tag('a crowd of 20,000'); m.tag('a tugboat'); m.poly([(1000, 900), (1200, 900), (1180, 960), (1020, 960)], '#C9302C', smooth=False); m.rect(1060, 860, 1120, 900, '#F4F2EC', rough=0); m.tag('a tugboat'); [m.poly(ell_pts(500 + j * 40, 760, 26, 16, 0, 10), '#E8F4F8', alpha=0.7) for j in range(5)]; m.tag('splash spray'); m.rect(420, 330, 520, 420, '#F4F2EC', rough=0); m.poly([(410, 330), (470, 300), (530, 330)], '#C9302C', smooth=False); m.tag('a press booth')
    s.layer('yard', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(1100, 600, f'sub{k}', krita=True); sub(L, 550, 300, 480, np.random.default_rng(3), f=-1, wet=k * 0.4); L.tag('USS Nautilus sliding down the ways')
        if k: [L.poly(ell_pts(120 + j * 30, 340 - j * 6 * k, 30, 20, 0, 10), '#E8F4F8', alpha=0.7) for j in range(6)]
        fr.append(L)
    d = s.dur; s.frames(['sub0', 'sub1', 'sub2'], fr, 'HERO', 0.75, (150, 1000), ['USS Nautilus sliding down the ways'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.7, 2]], path=[[0, 380, 900], [d, 40, 1080]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 480, 1320, 700, '#5A5A60', rough=0); g.tag('the pier edge, close'); [g.rect(x, 300, x + 30, 520, '#3A3A40', rough=0) for x in (100, 1150)]; g.tag('bollards'); g.stroke([(130, 330), (600, 700)], '#C8A878', 8); g.tag('a mooring rope')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a shipyard worker watches
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Yard')
    s.layer('bg', yard_bg(4), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'shipwright1954', ['focus', 'grin', 'grin'], (1, -0.1), (20, 520), tag='a shipyard worker watching the launch')
    r = np.random.default_rng(5); m = new_layer(1300, 800, 'rail'); m.rect(-20, 300, 1320, 800, '#5A5A60', rough=0); m.tag('the pier'); m.stroke([(-20, 260), (1320, 260)], '#C8C8D0', 8); [m.stroke([(x, 260), (x, 340)], '#C8C8D0', 6) for x in range(0, 1300, 120)]; m.tag('a railing'); m.rect(80, 200, 200, 260, '#C88A3A', rough=0); m.tag('a toolbox'); m.rect(900, 180, 1000, 260, '#F4F2EC', rough=0); m.tag('a hard hat'); m.poly(ell_pts(1100, 230, 50, 30, 0, 12), '#E8E4DA'); m.tag('a lunch pail'); m.rect(1050, 200, 1150, 260, '#5A6A74', rough=0); m.tag('a small flag'); m.stroke([(400, 260), (420, 120)], '#3A3A40', 3); m.rect(420, 120, 480, 160, '#2A4A8A', rough=0)
    s.layer('rail', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A3A40', rough=0, grad=0.3); g.tag('railing post, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s03 wide: the first nuclear submarine (cutaway)
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.15), 'Nuclear')
    r = np.random.default_rng(6); b = new_layer(BGW, BGH, 'bg'); arctic_water(b, BGW, BGH, r); b.tag('deep blue water'); b.tag('light from the surface'); [b.poly([(x, 0), (x + 80, 0), (x + 200, 900), (x + 120, 900)], '#8AD0E0', alpha=0.15, smooth=False) for x in (100, 500, 900)]; b.tag('distant fish'); [cod(b, r.uniform(0, BGW), r.uniform(600, 1800), 18) for _ in range(8)]; b.tag('plankton')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'sea'); m.tag('a shoal of fish'); [cod(m, 900 + r.uniform(-100, 200), 300 + r.uniform(-80, 80), 26) for _ in range(9)]; m.tag('a jellyfish'); jelly(m, 200, 300, 60); m.tag('bubbles'); [m.poly(ell_pts(r.uniform(0, 1300), r.uniform(0, 1300), 6, 6, 0, 8), '#E8FCFF', alpha=0.5) for _ in range(30)]; m.tag('a seabed'); m.poly([(-20, 1300), (-20, 1150)] + [(x, 1150 + r.uniform(-30, 30)) for x in range(0, 1320, 80)] + [(1320, 1300)], '#2A3A3A'); m.tag('kelp'); [m.stroke([(x, 1180), (x + 20, 980), (x - 10, 880)], '#3A6A3A', 8) for x in (150, 1100, 1200)]; m.tag('rocks'); [m.poly(ell_pts(x, 1180, 60, 30, 0, 12, 0.3, r), '#3A4444') for x in (400, 800)]; m.tag('rocks'); m.poly(ell_pts(650, 1160, 30, 12, 0, 10), '#C86A4A'); m.tag('a starfish'); m.poly(ell_pts(1000, 150, 80, 24, 0.1, 14), '#5A6A70'); m.tag('a passing whale shadow')
    s.layer('sea', m, 'MID', 0.55, (-110, 500))
    fr = []
    for k in range(3):
        L = new_layer(1200, 700, f'cut{k}', krita=True); sub(L, 600, 350, 540, np.random.default_rng(7), f=-1, cut=1.0, glow=0.8 + 0.2 * k, surfaced=False); L.tag('the reactor glowing inside Nautilus'); fr.append(L)
    d = s.dur; s.frames(['cut0', 'cut1', 'cut2'], fr, 'HERO', 0.75, (60, 760), ['the reactor glowing inside Nautilus'], schedule=[[round(t, 2), k % 3] for k, t in enumerate(np.arange(0, d, 0.3))])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(200, 700), 14, 14, 0, 10), '#E8FCFF', alpha=0.5) for _ in range(12)]; g.tag('bubbles, close'); g.stroke([(100, 700), (140, 300)], '#2A5A3A', 20); g.tag('kelp, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

# ---- s04 medium: Mamie Eisenhower christens it
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Christening')
    s.layer('bg', yard_bg(8), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'mamie1954', ['smile', 'surprise', 'grin'], (1, 0), (-40, 520), tag='Mamie Eisenhower christening the submarine',
                    props=lambda L, k: bottle(L, 860, 900 if k == 0 else 760, 260, k))
    r = np.random.default_rng(9); m = new_layer(1300, 800, 'stand'); m.rect(-20, 300, 1320, 800, '#F4F2EC', rough=0, grad=0.3, light=LT); m.tag('the christening platform'); bunting(m, -20, 1320, 300, r, 14, 20); m.tag('bunting'); m.rect(950, 0, 1300, 300, HULL, rough=0); m.tag('the bow of the hull'); m.rect(100, 200, 260, 300, '#C9302C', rough=0); m.tag('a bouquet'); [m.poly(ell_pts(140 + j * 30, 190, 18, 18, 0, 10), '#F4C8D8') for j in range(4)]; m.tag('microphones'); [m.stroke([(x, 300), (x, 160)], '#3A3A40', 5) for x in (400, 460)]; m.tag('navy officers'); m.rect(560, 150, 640, 300, '#1E2A4A', rough=0)
    s.layer('stand', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#E8E4DA', rough=0, grad=0.3); g.tag('platform rail, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s05 wide: Jan 1955, signal: underway on nuclear power
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.12), 'Signal')
    r = np.random.default_rng(10); b = new_layer(BGW, BGH, 'bg'); csky(b, BGW, 1300, r, 'night'); far_shore(b, BGW, 1300, r, night=True); river(b, BGW, 1300, BGH, r, night=True); b.tag('lit windows'); [b.rect(x, 1260, x + 10, 1270, '#FFD27A', rough=0) for x in r.uniform(0, BGW, 14)]
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'sea'); sub(m, 650, 400, 560, r, f=-1); m.tag('Nautilus on the river at night'); m.tag('a bow wave'); m.poly([(30, 400), (200, 420), (0, 470)], '#C8D8F0', alpha=0.6, smooth=False); m.tag('a wake'); [m.stroke([(1200 + k * 20, 410 + k * 8), (1320, 410 + k * 12)], '#8AA8C8', 3, alpha=0.6) for k in range(4)]; m.tag('an escort tug'); m.poly([(100, 700), (300, 700), (280, 750), (120, 750)], '#2A3040', smooth=False); m.rect(170, 660, 220, 700, '#3A4050', rough=0); m.ellipse(195, 650, 6, 6, '#C9302C'); m.tag('navigation lights'); m.ellipse(820, 230, 6, 6, '#4AE84A'); m.tag('reflections'); [m.stroke([(x, 500), (x, 620)], '#FFF4C8', 3, alpha=0.3) for x in (840, 860)]; m.tag('a buoy'); m.poly([(1050, 650), (1080, 600), (1110, 650)], '#C9302C', smooth=False); m.tag('a buoy'); m.stroke([(450, 250), (460, 150)], '#3A3A40', 3); m.tag('a radio mast')
    s.layer('sea', m, 'MID', 0.55, (-110, 900))
    fr = []
    for k, on in enumerate((1, 0, 1, 1, 0)):
        L = new_layer(700, 500, f'lamp{k}', krita=True); signal_lamp(L, 160, 250, 110, on); L.tag('a signal lamp flashing'); fr.append(L)
    d = s.dur; s.frames([f'lamp{k}' for k in range(5)], fr, 'HERO', 0.75, (300, 820), ['a signal lamp flashing'], schedule=[[round(t, 2), k % 5] for k, t in enumerate(np.arange(0, d, 0.25))])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 480, 1320, 700, '#141820', rough=0); g.tag('the dark pier, close'); g.stroke([(1000, 700), (1020, 300)], '#2A2E36', 16); g.tag('a lamp post'); g.ellipse(1020, 290, 20, 20, '#FFD27A')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s06 medium: it could stay under far longer
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Periscope')
    s.layer('bg', control_bg(11), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'signalman1955', ['focus', 'smile', 'focus'], (1, -0.1), (20, 520), tag='a crewman on watch')
    s.layer('desk', control_mid(12), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A4444', rough=0, grad=0.3); g.tag('console edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s07 wide: 3 Aug 1958, under the ice at the North Pole
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('track', D['s07'], 0.5), 'North Pole')
    r = np.random.default_rng(13); b = new_layer(BGW, BGH, 'bg'); arctic_water(b, BGW, BGH, r); ice_ceiling(b, BGW, 620, r, 3); b.tag('distant ice keels'); [b.poly([(x - 60, 600), (x, 900), (x + 60, 600)], '#4A8A9A', alpha=0.6, smooth=False) for x in (300, 1000)]
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'ice'); ice_ceiling(m, 1300, 260, r, 4); m.tag('a deep ice keel'); m.poly([(900, 260), (1000, 700), (1100, 260)], '#7AB8CC', smooth=False); m.tag('Arctic cod'); [cod(m, 300 + r.uniform(-80, 80), 800 + r.uniform(-60, 60), 22, -1) for _ in range(7)]; m.tag('a jellyfish'); jelly(m, 1100, 1000, 50); m.tag('ice algae'); [m.stroke([(x, 290), (x, 340)], '#8AA84A', 4, alpha=0.6) for x in r.uniform(0, 1300, 20)]; m.tag('a ringed seal'); m.poly(ell_pts(200, 420, 60, 22, 0.2, 14), '#5A5A5A')
    s.layer('ice', m, 'MID', 0.55, (-110, 300))
    fr = []
    for k in range(3):
        L = new_layer(1200, 600, f'sub{k}', krita=True); sub(L, 600, 300, 520, np.random.default_rng(14), f=-1, surfaced=False); [L.poly(ell_pts(1150 + j * 16, 300 + np.sin(j + k) * 10, 6, 6, 0, 8), '#E8FCFF', alpha=0.5) for j in range(4)]; L.tag('Nautilus under the North Pole'); fr.append(L)
    d = s.dur; s.frames(['sub0', 'sub1', 'sub2'], fr, 'HERO', 0.75, (60, 1000), ['Nautilus under the North Pole'], schedule=[[round(t, 2), k % 3] for k, t in enumerate(np.arange(0, d, 0.3))], path=[[0, 260, 1000], [d, -40, 980]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(200, 700), 12, 12, 0, 10), '#E8FCFF', alpha=0.5) for _ in range(14)]; g.tag('plankton, close'); g.poly(ell_pts(1050, 450, 150, 50, 0.15, 16), '#2A3A40'); g.poly([(1190, 450), (1260, 400), (1260, 500)], '#2A3A40', smooth=False); g.tag('a seal gliding past, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

# ---- s08 medium: 96 hours under the ice
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), '96 hours')
    s.layer('bg', control_bg(15), 'BG', 0.3, BGP, blur=5)
    def clock(L, k):
        L.poly(ell_pts(840, 940, 110, 110, 0, 30), '#E8E4D8', grad=0.3, light=LT); L.stroke([(840 + np.cos(a) * 110, 940 + np.sin(a) * 110) for a in np.linspace(0, 6.3, 40)], '#3A3A40', 10)
        a = -np.pi / 2 + k * 2.1; L.stroke([(840, 940), (840 + np.cos(a) * 80, 940 + np.sin(a) * 80)], '#1A1A1E', 6); L.stroke([(840, 940), (840 + np.cos(a * 0.3) * 50, 940 + np.sin(a * 0.3) * 50)], '#1A1A1E', 8)
    portrait_frames(s, 'officer1958', ['focus', 'smile', 'grin'], (1, 0), (-40, 520), tag='an officer counting the hours', props=clock)
    s.layer('desk', control_mid(16), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A4444', rough=0, grad=0.3); g.tag('console edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s09 wide: a museum in Groton today
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Museum')
    s.layer('bg', yard_bg(17), 'BG', 0.3, BGP)
    r = np.random.default_rng(18); m = new_layer(1300, 1100, 'dock'); m.rect(-20, 560, 1320, 1100, '#8A8A90', rough=0, grad=0.25); m.tag('the museum pier'); shed(m, 900, 1300, 560, 260, r); m.tag('the Submarine Force Museum'); m.stroke([(200, 560), (200, 200)], '#C8C8D0', 6); m.poly([(200, 200), (330, 220), (330, 290), (200, 280)], '#2A4A8A', smooth=False); m.tag('a flagpole'); m.tag('a gangway'); m.poly([(500, 560), (700, 430), (720, 440), (520, 570)], '#5A5A64', smooth=False); m.tag('visitors'); crowd2(m, r, 300, 900, 520, 1, 80, 100, key='#FFF4D8', haze='#8A8A90', hats=['none', 'cap'], props=False); m.tag('an anchor display'); m.stroke([(100, 700), (100, 900)], '#3A3A40', 10); m.stroke([(50, 880), (100, 920), (150, 880)], '#3A3A40', 10); m.tag('a sign: USS NAUTILUS'); m.rect(950, 640, 1250, 720, '#1E2A4A', rough=0); m.stroke([(980, 680), (1220, 680)], '#F4F2EC', 6); m.tag('a museum sign'); m.rect(700, 800, 820, 860, '#6A4A2A', rough=0); m.tag('a bench')
    s.layer('dock', m, 'MID', 0.55, (-110, 760))
    h = new_layer(1100, 600, 'msub', krita=True); sub(h, 550, 300, 480, np.random.default_rng(19), f=-1); h.stroke([(330, 120), (330, 60)], '#3A3A40', 3); h.poly([(330, 60), (390, 70), (330, 90)], '#C9302C', smooth=False); h.tag('Nautilus at its museum berth')
    s.layer('msub', h, 'HERO', 0.75, (150, 1060))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 480, 1320, 700, '#5A5A60', rough=0); g.tag('the pier edge, close'); [g.rect(x, 300, x + 30, 520, '#3A3A40', rough=0) for x in (100, 1150)]; g.tag('bollards')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
