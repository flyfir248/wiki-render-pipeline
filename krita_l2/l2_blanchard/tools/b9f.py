"""Blanchard balloon Short (9 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python b9f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j09')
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
rng = np.random.default_rng(1793)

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


from env_ball import *
from env_ball import sky as bsky
from rig2 import figure
from crowd2 import crowd2
DAY_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.3), dict(kind='haze', y=1100, height=500, color='#E8F0F4', opacity=0.25)]
HIGH_AT = [dict(kind='birds', count=6, color='#2A2A30'), dict(kind='haze', y=900, height=800, color='#E8F0F4', opacity=0.3)]
GRADE = dict(contrast=1.05, lift=0.02)


def philly_bg(seed=7, sy=1250, jail_on=True):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, sy, r)
    georgian_row(b, -40, BGW + 40, sy, 420, r); steeple(b, BGW * 0.82, sy - 300, 600)
    if jail_on: jail(b, 200, 1100, sy + 60, 360, r)
    return b


def yard(seed=2, crowd=True):
    r = np.random.default_rng(seed); m = new_layer(1300, 1000, 'yard'); yard_wall(m, -20, 1320, 380, 220, r)
    m.rect(-20, 380, 1320, 1000, '#B8A88A', rough=0, grad=0.3); [m.ellipse(r.uniform(0, 1300), r.uniform(400, 1000), r.uniform(20, 50), r.uniform(5, 10), '#F0F4F6', alpha=0.7) for _ in range(40)]; m.tag('frozen jail yard'); m.tag('snow patches')
    if crowd: crowd2(m, r, 0, 1300, 520, 3, 120, 190, key='#FFF4E0', haze='#B8A88A', hats=['none', 'cap', 'fedora'], props=True); m.tag('the crowd'); m.tag('raised arms')
    for x in (150, 1150): m.rect(x - 40, 560, x + 40, 640, '#6A4A30', rough=0); [m.stroke([(x - 40, 560 + k * 20), (x + 40, 560 + k * 20)], '#3A2A1A', 2) for k in range(4)]
    m.tag('barrels of iron filings and acid'); m.stroke([(200, 600), (560, 500)], '#5A4A3A', 6); m.tag('filling hose'); m.tag('militia drummer'); m.rect(1000, 520, 1040, 600, '#C8302C', rough=0)
    return m


# ---- s01 wide: 9 Jan 1793, the yellow balloon filling in the Walnut Street Jail yard
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Philadelphia, 1793')
    s.layer('bg', philly_bg(), 'BG', 0.3, BGP)
    s.layer('yard', yard(), 'MID', 0.55, (-110, 900))
    h = new_layer(900, 1200, 'balloon', krita=True); balloon(h, 450, 420, 330, np.random.default_rng(3), pilot=None, slack=0.2); [h.stroke([(450 + d * 120, 1000), (450 + d * 260, 1180)], '#6A5A3A', 3) for d in (-1, 1)]; h.tag('the balloon on its tethers')
    s.layer('balloon', h, 'HERO', 0.75, (90, 380), bob=[4, 3])
    g = new_layer(1300, 700, 'fg'); crowd2(g, np.random.default_rng(4), 0, 1300, 520, 1, 280, 320, key='#FFF4E0', haze='#B8A88A', hats=['none', 'cap'], props=False); g.tag('heads, close'); g.tag('shoulders'); s.layer('fg', g, 'FG', 1.3, (-110, 1400), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a Philadelphian in the crowd, looking up
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'The crowd')
    s.layer('bg', philly_bg(9), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'philly1793', ['surprise', 'smile', 'smile'], (0.6, -0.8), (20, 520), tag='a Philadelphian in the crowd')
    m = yard(10); s.layer('yard', m, 'MID', 0.5, (-110, 1200))
    g = new_layer(1300, 700, 'fg'); crowd2(g, np.random.default_rng(11), 0, 1300, 520, 1, 280, 320, key='#FFF4E0', haze='#B8A88A', hats=['cap'], props=False); g.tag('heads, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s03 wide: Blanchard lifts off over the yard wall
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('crane_up', D['s03'], 1.2), 'Lift off')
    s.layer('bg', philly_bg(12), 'BG', 0.3, BGP)
    s.layer('yard', yard(13), 'MID', 0.55, (-110, 1000))
    h = new_layer(900, 1300, 'ascent', krita=True); balloon(h, 450, 420, 300, np.random.default_rng(14), pilot=blanchard_tiny); h.tag('Blanchard rising in his car')
    d = s.dur; s.layer('ascent', h, 'HERO', 0.75, (90, 500), path=[[0, 90, 560], [d, 90, 260]])
    g = new_layer(1300, 700, 'fg'); crowd2(g, np.random.default_rng(15), 0, 1300, 520, 1, 280, 320, key='#FFF4E0', haze='#B8A88A', hats=['none', 'cap'], props=True); g.tag('heads, close'); g.tag('waving hats'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s04 medium: Jean-Pierre Blanchard waves his hat from the car
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Blanchard')
    r = np.random.default_rng(16); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, BGH, r, 'high'); georgian_row(b, -40, BGW + 40, BGH + 100, 300, r, crowd=False); b.tag('rooftops far below'); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    portrait_frames(s, 'blanchard', ['smile', 'talk', 'smile'], (-1, 0.3), (20, 480), mouths=[None, 0.6, None], tag='Jean-Pierre Blanchard, 39')
    m = new_layer(1300, 800, 'car'); m.poly([(-20, 300), (1320, 300), (1250, 800), (50, 800)], CAR, grad=0.4, light=LT, smooth=False); m.stroke([(-20, 300), (1320, 300)], '#E8C04A', 16); [m.ellipse(x, 380, 14, 14, '#E8C04A') for x in range(80, 1300, 160)]
    for t in ('car rim, gilt', 'gilt studs', 'ballast sandbags', 'cords to the net', 'a bottle of wine', 'barometer'): m.tag(t)
    [m.poly(ell_pts(x, 290, 40, 26, 0, 12), '#C8B48A', grad=0.4, light=LT) for x in (200, 300)]; [m.stroke([(x, 300), (x + (x - 650) * 0.2, -200)], '#6A5A3A', 4) for x in (100, 1200)]; m.rect(1000, 220, 1030, 300, '#3A5A3A', rough=0); m.rect(800, 200, 840, 300, '#C8A048', rough=0)
    s.layer('car', m, 'MID', 0.5, (-110, 1280))
    g = new_layer(1300, 700, 'fg'); g.stroke([(1100, 0), (1200, 700)], '#6A5A3A', 10); g.stroke([(150, 0), (60, 700)], '#6A5A3A', 10); g.tag('net cords, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=6)
    s.atmo = HIGH_AT; s.grade = GRADE; s.save()

# ---- s05 wide: Washington and four future presidents watch from the yard
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Five presidents')
    s.layer('bg', philly_bg(17), 'BG', 0.3, BGP)
    r = np.random.default_rng(18); m = yard(19); s.layer('yard', m, 'MID', 0.55, (-110, 900))
    h = new_layer(1100, 800, 'presidents', krita=True)
    for k, (who, x) in enumerate((('adams', 150), ('jefferson', 340), ('washington', 550), ('madison', 750), ('monroe', 940))):
        figure(h, x, 780, 560 if who == 'washington' else 520, who, 'shade' if who == 'washington' else 'stand', facing=1 if x < 550 else -1, rng=np.random.default_rng(k))
    h.tag('Washington with Adams, Jefferson, Madison and Monroe'); s.layer('presidents', h, 'HERO', 0.75, (-10, 1000))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#A8987C', rough=0, grad=0.3); g.tag('yard paving, close'); [g.ellipse(r.uniform(0, 1300), r.uniform(440, 700), 40, 10, '#F0F4F6', alpha=0.8) for _ in range(10)]; g.tag('snow')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s06 medium: President Washington, shading his eyes
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'The President')
    s.layer('bg', philly_bg(20), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'washington', ['focus', 'neutral', 'smile'], (0.5, -0.9), (20, 520), tag='President George Washington, 60')
    m = yard(21); s.layer('yard', m, 'MID', 0.5, (-110, 1200))
    g = new_layer(1300, 700, 'fg'); crowd2(g, np.random.default_rng(22), 0, 1300, 520, 1, 280, 320, key='#FFF4E0', haze='#B8A88A', hats=['none'], props=False); g.tag('heads, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s07 wide: drifting east over the frozen Delaware
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('track', D['s07'], 0.4), 'Over the Delaware')
    r = np.random.default_rng(23); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, 1500, r, 'high'); b.poly([(-20, 1500), (BGW + 20, 1480), (BGW + 20, 1520), (-20, 1520)], '#6A7A5A'); b.tag('New Jersey shore'); b.tag('far woods'); b.tag('distant farms'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'river'); delaware(m, 1300, 0, 900, r); georgian_row(m, -20, 500, 120, 160, r, crowd=False)
    for t in ('wharves', 'a sloop frozen in', 'skaters on the ice'): m.tag(t)
    [m.rect(x, 120, x + 30, 160, '#5A4A3A', rough=0) for x in range(520, 900, 60)]; m.poly([(700, 260), (820, 260), (800, 280), (720, 280)], '#5A3A22', smooth=False); m.stroke([(760, 260), (760, 150)], '#3A2A1A', 3); [m.ellipse(r.uniform(300, 1200), r.uniform(400, 800), 5, 9, '#2A2A30') for _ in range(5)]
    s.layer('river', m, 'MID', 0.6, (-110, 1100))
    h = new_layer(700, 900, 'drift', krita=True); balloon(h, 350, 300, 200, np.random.default_rng(24), pilot=blanchard_tiny); h.tag('the balloon drifting east')
    d = s.dur; s.layer('drift', h, 'HERO', 0.7, (100, 300), path=[[0, -40, 340], [d, 420, 280]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(200, 600), 220, 70, 0, 14, 0.2, r), '#FFFFFF', alpha=0.8) for _ in range(5)]; g.tag('cloud wisps, close'); g.tag('mist')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=6)
    s.atmo = HIGH_AT; s.grade = GRADE; s.save()

# ---- s08 medium: down by an oak in Deptford, New Jersey
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Deptford')
    r = np.random.default_rng(25); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, 1300, r); nj_fields(b, BGW, 1300, BGH, r); farmhouse(b, 1000, 1320, 120, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1300, 1100, 'field'); nj_fields(m, 1300, 600, 1100, r); oak(m, 1050, 700, 700, r); m.tag('a farmer running over'); figure(m, 300, 760, 180, 'philly1793', 'stand', facing=1, rng=np.random.default_rng(1))
    s.layer('field', m, 'MID', 0.55, (-110, 900))
    h = new_layer(800, 900, 'landed', krita=True); balloon(h, 400, 300, 230, np.random.default_rng(26), pilot=blanchard_tiny, slack=0.7); h.tag('the balloon landed, deflating')
    s.layer('landed', h, 'HERO', 0.75, (90, 980))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#8A7A50', rough=0, grad=0.3); [g.stroke([(x, 420), (x + 6, 380)], '#C8B070', 3) for x in range(0, 1300, 14)]; g.tag('stubble, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=5)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s09 wide: eight years earlier, over the English Channel
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'The Channel, 1785')
    r = np.random.default_rng(27); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, 1100, r, 'sea'); cliffs(b, BGW, 1100, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'sea'); [m.poly([(x, 500), (x + 60, 500), (x + 50, 520), (x + 10, 520)], '#5A3A22', smooth=False) for x in (200, 900)]; [m.poly([(x + 30, 500), (x + 30, 420), (x + 70, 490)], '#F4F0E8', smooth=False) for x in (200, 900)]
    for t in ('fishing luggers', 'white sails', 'swell', 'gulls', 'foam', 'Dover castle on the cliff', 'sea spray', 'a far French coast'): m.tag(t)
    [m.stroke([(r.uniform(0, 1300), r.uniform(550, 880)), (r.uniform(0, 1300), r.uniform(550, 880))], '#FFFFFF', 2, alpha=0.4) for _ in range(20)]; [m.stroke([(x, 200), (x + 10, 192), (x + 20, 200)], '#2A2A30', 2) for x in (500, 540, 1100)]
    s.layer('sea', m, 'MID', 0.6, (-110, 1150))
    h = new_layer(800, 1000, 'channel', krita=True); balloon(h, 400, 360, 260, np.random.default_rng(28), pilot=blanchard_tiny); h.tag('Blanchard over the Channel, 1785')
    s.layer('channel', h, 'HERO', 0.75, (140, 300), bob=[6, 3])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(200, 600), 220, 70, 0, 14, 0.2, r), '#FFFFFF', alpha=0.8) for _ in range(5)]; g.tag('cloud wisps, close'); g.tag('mist')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=6)
    s.atmo = HIGH_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
