"""First cryopreservation Short (12 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python cr12f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j12')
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
rng = np.random.default_rng(1967)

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



from env_cryo import *
from rig2 import figure
SUN_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF4D8', opacity=0.3), dict(kind='shafts', count=3, color='#FFF0C8', opacity=0.12)]
ROOM_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF8E8', opacity=0.3), dict(kind='shafts', count=3, color='#FFF8E0', opacity=0.14)]
COLD_AT = [dict(kind='dust', count=90, box=[0, 0, 1080, 1920], color='#E8F6FF', opacity=0.45), dict(kind='leaves', count=40, box=[0, 400, 1080, 1920], color='#FFFFFF', opacity=0.35)]
GRADE = dict(contrast=1.05, lift=0.02)
COLD_GRADE = dict(contrast=1.08, lift=0.03)


def room_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); hroom(b, BGW, BGH, r); return b


def fac_bg(seed=9, rows=True):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); facility(b, BGW, BGH, r)
    if rows:
        for j, (y, s) in enumerate(((BGH * 0.66, 300), (BGH * 0.72, 380))):
            for x in np.arange(60 + j * 70, BGW, 150 + j * 40): dewar(b, x, y, s, r, frost=0.2)
        b.tag('rows of steel dewars'); b.tag('dewar labels')
    return b


def room_mid(seed, name='room', bed=True):
    r = np.random.default_rng(seed); m = new_layer(1300, 900, name)
    if bed: hbed(m, 520, 760, 380, r)
    bedside(m, 1100, 760, 220, r); iv_stand(m, 120, 780, 520); m.tag('a get-well card'); m.rect(1000, 470, 1060, 520, '#F4C8D0', rough=0)
    return m


# ---- s01 wide: Glendale, California, January 1967
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Glendale, 1967')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); csky(b, BGW, 1300, r); hills(b, BGW, 1250, r); [palm(b, x, 1300, r.uniform(500, 700), r) for x in (80, 400, 980, 1250)]
    b.tag('telephone wires'); [b.stroke([(-20, 700 + k * 20), (BGW + 20, 760 + k * 20)], '#2A2A2E', 2) for k in range(3)]; b.tag('distant ranch houses'); [b.rect(x, 1180, x + 160, 1300, '#E8D8B8', rough=0) for x in (200, 650, 1050)]
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'home'); nursing_home(m, 60, 1240, 640, 360, r); street(m, 1300, 700, 1100, r); palm(m, 1180, 680, 640, r); palm(m, 70, 680, 560, r)
    car60(m, 300, 980, 220, '#C8D8D0'); car60(m, 1000, 1050, 240, '#E8C8A0', facing=-1); m.tag('mailbox'); m.rect(840, 580, 880, 640, '#3A5A8A', rough=0)
    s.layer('home', m, 'MID', 0.55, (-110, 600))
    walker_frames(s, 'cryotech', ['walk_a', 'walk_b'], (420, 1060), h=400, view='back', sched=walk_sched(D['s01']), path=[[0, 420, 1100], [D['s01'], 480, 1030]], depth=0.75, objects=['a doctor hurrying in'], key='doc')
    g = new_layer(1300, 700, 'fg'); [g.ellipse(x, 520, 140, 90, c) for x, c in ((80, '#3A6A2E'), (300, '#4A7A34'), (1150, '#3A6A2E'))]; g.tag('hedge, close'); g.stroke([(1240, 700), (1240, 0)], '#4A4A50', 14); g.tag('street lamp')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = SUN_AT; s.grade = GRADE; s.save()

# ---- s02 medium: James Bedford, 73, psychology professor
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'James Bedford')
    s.layer('bg', room_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'bedford', ['neutral', 'smile', 'neutral'], (1, 0.1), (20, 520), tag='James Bedford, 73')
    s.layer('room', room_mid(10, bed=False), 'MID', 0.5, (-110, 1140))
    g = new_layer(1300, 700, 'fg'); g.stroke([(-20, 400), (1320, 400)], STEEL, 26); g.tag('bed rail, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s03 wide: he had made an unusual plan
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.15), 'The plan')
    s.layer('bg', room_bg(11), 'BG', 0.3, BGP)
    m = room_mid(12); m.tag('a book on freezing the dead'); m.rect(860, 600, 980, 640, '#2E4A8A', rough=0); m.tag('reading glasses'); s.layer('room', m, 'MID', 0.6, (-110, 960))
    fr = []
    for k in range(3):
        L = new_layer(800, 800, f'plan{k}', krita=True); plan_doc(L, 400, 400, 560, np.random.default_rng(13), signed=k > 0)
        L.stroke([(560 + k * 30, 640), (700, 760)], '#1A1A1E', 12); L.tag('his signed plan'); fr.append(L)
    d = s.dur; s.frames(['plan0', 'plan1', 'plan2'], fr, 'HERO', 0.75, (140, 760), ['his signed plan'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.7, 2]])
    g = new_layer(1300, 700, 'fg'); g.stroke([(-20, 400), (1320, 400)], STEEL, 26); g.tag('bed rail, close'); g.rect(1000, 300, 1300, 700, '#F4F4F0', rough=0); g.tag('sheet')
    s.layer('fg', g, 'FG', 1.3, (-110, 1400), blur=4)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s04 medium: within about two hours
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Two hours')
    s.layer('bg', room_bg(14), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'cryotech', ['focus', 'worried', 'focus'], (-1, 0.2), (20, 520), tag='the team racing the clock',
                    props=lambda L, k: (L.ellipse(860, 180, 90, 90, '#F4F0E8'), outline(L, ell_pts(860, 180, 90, 90, 0, 24), 4, INK, 0.9), L.stroke([(860, 180), (860 + 60 * np.sin(k * 0.5), 180 - 60 * np.cos(k * 0.5))], INK, 5), L.stroke([(860, 180), (860 + 40 * np.sin(2 + k * 0.05), 180 - 40 * np.cos(2 + k * 0.05))], INK, 7)))
    r = np.random.default_rng(15); m = new_layer(1300, 800, 'kit'); m.rect(-20, 300, 1320, 800, '#5A6470', rough=0, grad=0.3); m.tag('steel trolley')
    for k, x in enumerate((150, 420, 700)): m.rect(x, 180, x + 160, 300, ['#D8E0E8', '#2E6A8A', '#E8E4D8'][k], rough=0)
    m.tag('a box of dry ice'); m.tag('ice packs'); m.tag('a heart-lung pump'); m.poly(ell_pts(230, 170, 90, 30, 0, 14), '#FFFFFF', alpha=0.5); m.tag('cold vapour')
    m.ellipse(950, 240, 50, 50, '#E8E4D8'); m.stroke([(950, 240), (950, 200)], INK, 4); m.tag('a stopwatch'); m.poly(ell_pts(1150, 280, 80, 22, 0, 12), '#E8C88A'); m.tag('rubber gloves'); m.rect(1080, 170, 1220, 250, '#F8F4E8', rough=0); m.tag('the protocol sheet')
    s.layer('kit', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A4048', rough=0, grad=0.3); g.tag('trolley edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s05 wide: the first person ever cryopreserved
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.2), 'Frozen')
    s.layer('bg', fac_bg(16, rows=False), 'BG', 0.3, BGP)
    r = np.random.default_rng(17); m = new_layer(1300, 900, 'lab'); m.rect(-20, 500, 1320, 900, '#6A747C', rough=0)
    for x in (120, 1180): m.rect(x - 70, 200, x + 70, 700, STEEL_D, grad=0.4, light=LT, rough=0)
    m.tag('nitrogen supply tanks'); m.tag('hoses'); m.stroke([(190, 400), (420, 560)], '#3A3A40', 10); m.stroke([(1110, 400), (880, 560)], '#3A3A40', 10)
    figure(m, 280, 760, 400, 'cryotech', 'stand', facing=1, rng=np.random.default_rng(3)); m.tag('a technician in white'); m.tag('a clipboard'); m.rect(1000, 560, 1060, 640, '#F8F4E8', rough=0); m.tag('a temperature readout'); m.rect(940, 440, 1060, 500, '#1A3A2A', rough=0)
    m.ellipse(160, 180, 40, 40, STEEL_HI); m.tag('pressure regulator'); m.ellipse(650, 820, 50, 14, '#3A3A40'); m.tag('floor drain'); m.rect(560, 560, 760, 600, '#F4D03A', rough=0); m.tag('warning stencil'); [m.ellipse(x, 650, 60, 60, '#2E2E34') for x in (120, 1180)]; m.tag('hose reels'); m.rect(820, 640, 900, 760, '#3A6AA0', rough=0); m.tag('a portable dewar')
    s.layer('lab', m, 'MID', 0.6, (-110, 1000))
    fr = []
    for k in range(3):
        L = new_layer(800, 1100, f'cap{k}', krita=True); capsule(L, 400, 1060, 900, 0.15 + k * 0.4, np.random.default_rng(18)); L.tag('the first cryocapsule'); fr.append(L)
    d = s.dur; s.frames(['cap0', 'cap1', 'cap2'], fr, 'HERO', 0.75, (140, 520), ['the first cryocapsule'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 520, 240, 90, 0, 14, 0.2, r), '#FFFFFF', alpha=0.5) for x in (100, 600, 1150)]; g.tag('nitrogen fog, close'); g.poly(ell_pts(950, 420, 200, 40, 0, 14), '#BFE0F4', alpha=0.6); g.tag('a puddle of boiling nitrogen')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=6)
    s.atmo = COLD_AT; s.grade = COLD_GRADE; s.save()

# ---- s06 medium: moved from facility to facility, Arizona and California
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'On the road')
    r = np.random.default_rng(19); b = new_layer(BGW, BGH, 'bg'); csky(b, BGW, 1200, r, dusk=True); desert(b, BGW, 1200, BGH, r); highway(b, BGW, 1200, BGH); [saguaro(b, x, 1300, 240) for x in (120, 1150)]
    s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'driver1970', ['neutral', 'talk', 'smile'], (1, 0.0), (20, 520), mouths=[None, 0.5, None], tag='a truck driver, 1970s')
    m = new_layer(1300, 800, 'cab'); m.rect(-20, 300, 1320, 800, '#2E6A8A', rough=0, grad=0.3); m.tag('truck door'); m.rect(60, 340, 260, 420, STEEL, rough=0); m.tag('wing mirror'); m.tag('road map'); m.rect(900, 330, 1150, 480, '#E8D8A8', rough=0); [m.stroke([(910, 360 + k * 30), (1140, 380 + k * 25)], '#C9302C', 3) for k in range(4)]; m.tag('coffee cup'); m.rect(700, 340, 760, 420, '#F4F0E8', rough=0)
    m.rect(300, 330, 560, 380, '#1E1E22', rough=0); [m.ellipse(340 + k * 60, 355, 18, 18, '#F4F0E8') for k in range(4)]; m.tag('dashboard gauges'); m.rect(600, 440, 700, 480, '#2A2A2E', rough=0); m.tag('CB radio'); m.rect(300, 300, 560, 320, '#5A4A3A', rough=0); m.tag('sun visor')
    s.layer('cab', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#1E4A6A', rough=0, grad=0.3); g.tag('cab window frame, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = SUN_AT; s.grade = GRADE; s.save()

# ---- s07 wide: 1982, a truck brings the capsule to a cryonics facility in California
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.1), '1982')
    r = np.random.default_rng(20); b = new_layer(BGW, BGH, 'bg'); csky(b, BGW, 1250, r); hills(b, BGW, 1220, r, '#B8A878'); [palm(b, x, 1260, r.uniform(420, 600), r) for x in (150, 1150)]
    b.tag('industrial units'); [b.rect(x, 1050, x + 260, 1260, '#D8D4CC', rough=0) for x in (0, 380, 900)]; b.tag('power lines'); b.stroke([(-20, 820), (BGW + 20, 880)], '#2A2A2E', 2)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'yard'); m.rect(-20, 560, 1320, 1000, '#9A9490', rough=0, grad=0.2); m.tag('loading yard')
    m.rect(500, 120, 1300, 560, '#E8E4DC', grad=0.25, light=LT, rough=0); m.rect(700, 260, 940, 560, '#5A6470', rough=0); [m.stroke([(700, 260 + k * 24), (940, 260 + k * 24)], '#4A545E', 3, smooth=False) for k in range(13)]; m.tag('roller door'); m.rect(1000, 160, 1250, 230, '#1E4A6A', rough=0); m.tag('facility sign'); m.tag('warehouse')
    m.rect(1000, 300, 1200, 400, '#4A6A7A', rough=0); m.tag('office window'); car60(m, 180, 900, 200, '#8A3A2A'); m.tag('parked car')
    figure(m, 980, 860, 360, 'driver1970', 'point', facing=-1, rng=np.random.default_rng(4)); figure(m, 560, 860, 360, 'cryotech', 'stand', facing=1, rng=np.random.default_rng(5)); m.tag('the receiving team')
    s.layer('yard', m, 'MID', 0.55, (-110, 700))
    h = new_layer(1000, 700, 'truck', krita=True); truck70(h, 560, 660, 360); capsule(h, 200, 660, 360, 0.5, np.random.default_rng(21)); h.tag('the capsule arriving by truck')
    s.layer('truck', h, 'HERO', 0.75, (40, 1060))
    g = new_layer(1300, 700, 'fg'); g.stroke([(-20, 450), (1320, 430)], '#4A4A50', 16); g.tag('chain-link fence rail, close'); [g.stroke([(x, 200), (x + 60, 700)], '#8A8A90', 3, alpha=0.7) for x in range(-20, 1300, 60)]; g.tag('chain-link mesh')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=4)
    s.atmo = SUN_AT; s.grade = GRADE; s.save()

# ---- s08 medium: 1991, they checked him
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), '1991 check')
    s.layer('bg', fac_bg(22), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'alcortech', ['focus', 'surprise', 'smile'], (1, 0.2), (20, 520), tag='a technician checking him, 1991',
                    props=lambda L, k: clipboard(L, 830, 1150, 300))
    r = np.random.default_rng(23); m = new_layer(1300, 800, 'chk'); m.rect(-20, 300, 1320, 800, STEEL_D, rough=0, grad=0.3); m.tag('steel work table')
    m.poly(ell_pts(300, 260, 220, 70, 0, 14, 0.2, r), '#FFFFFF', alpha=0.6); m.tag('nitrogen vapour'); m.rect(900, 200, 1120, 300, '#1A3A2A', rough=0); m.tag('temperature log'); m.tag('thick insulated gloves'); m.ellipse(700, 280, 70, 30, '#2E4A8A')
    m.rect(520, 250, 620, 290, '#1A1A1E', rough=0); m.ellipse(540, 270, 14, 14, '#FFF4C8'); m.tag('a flashlight'); m.rect(150, 240, 260, 300, '#2A2A2E', rough=0); m.ellipse(205, 270, 22, 22, '#5A7A9A'); m.tag('a camera for the record'); m.rect(1180, 220, 1280, 300, '#E8E4D8', rough=0); m.tag('sample jars')
    s.layer('chk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A4048', rough=0, grad=0.3); g.tag('table edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = COLD_AT; s.grade = COLD_GRADE; s.save()

# ---- s09 wide: still there, waiting
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Still frozen')
    s.layer('bg', fac_bg(24), 'BG', 0.3, BGP)
    r = np.random.default_rng(25); m = new_layer(1300, 1000, 'row'); m.rect(-20, 700, 1320, 1000, '#6A747C', rough=0)
    for x in (80, 300, 1000, 1220): dewar(m, x, 820, 520, r, frost=0.4)
    m.tag('near row of dewars'); m.tag('nitrogen fill hoses'); [m.stroke([(x, 820 - 560), (x + 40, 200)], '#3A6AA0', 6) for x in (80, 300, 1000, 1220)]; m.tag('a fill log on a hook'); m.rect(1120, 500, 1170, 570, '#F8F4E8', rough=0)
    m.rect(560, 760, 760, 800, '#C9502C', rough=0); m.stroke([(560, 780), (480, 640)], '#C9502C', 8); m.tag('pallet jack'); m.rect(420, 420, 480, 480, '#2E8A4A', rough=0); m.tag('oxygen monitor'); m.stroke([(860, 820), (900, 380)], '#C8A048', 8); m.stroke([(940, 820), (980, 380)], '#C8A048', 8); [m.stroke([(866 + k * 4, 780 - k * 44), (946 + k * 4, 780 - k * 44)], '#C8A048', 6) for k in range(10)]; m.tag('step ladder'); m.rect(620, 400, 720, 470, '#F4D03A', rough=0); m.tag('cold-burn warning sign'); m.tag('drip trays'); [m.rect(x - 70, 815, x + 70, 830, '#4A545E', rough=0) for x in (80, 300, 1000, 1220)]
    s.layer('row', m, 'MID', 0.6, (-110, 900))
    h = new_layer(700, 1100, 'bed', krita=True); dewar(h, 350, 1060, 900, np.random.default_rng(26), frost=1.0); h.tag('the dewar that holds Bedford')
    for k in range(10): h.poly(ell_pts(350 + np.random.default_rng(k).uniform(-260, 260), 1050, 70, 24, 0, 12), '#FFFFFF', alpha=0.4)
    s.layer('dew', h, 'HERO', 0.75, (190, 640))
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 520, 260, 90, 0, 14, 0.2, r), '#FFFFFF', alpha=0.5) for x in (100, 650, 1200)]; g.tag('nitrogen fog, close'); g.stroke([(-20, 640), (1320, 640)], '#F4D03A', 14); g.tag('yellow floor line')
    s.layer('fg', g, 'FG', 1.3, (-110, 1180), blur=5)
    s.atmo = COLD_AT; s.grade = COLD_GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
