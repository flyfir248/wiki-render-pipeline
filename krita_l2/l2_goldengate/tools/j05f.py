"""Golden Gate Short (5 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python j05f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j05')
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
rng = np.random.default_rng(1937)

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



from env_gg import *
from env_gg import sky as gsky
from rig2 import figure
SEA_AT = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.25), dict(kind='haze', y=1000, height=360, color=FOG, opacity=0.3)]
FOG_AT = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.25), dict(kind='haze', y=800, height=700, color=FOG, opacity=0.45)]
SUN_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFE0B0', opacity=0.35), dict(kind='haze', y=1000, height=360, color='#F8C8A0', opacity=0.25)]
GRADE = dict(contrast=1.05, lift=0.02)


def strait_bg(mode='day', hy=1150, seed=7, towers=0.0, bridge=False, fogy=None):
    """The Golden Gate looking north-west: Marin on the right, the city shore on the left, the open Pacific between."""
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg')
    gsky(b, BGW, hy + 10, r, mode)
    headlands(b, BGW, hy, r, 'right', mode, 430); headlands(b, BGW, hy, r, 'left', mode, 200); city_shore(b, BGW, hy, r, mode, 0, BGW * 0.32)
    sea(b, BGW, hy, BGH, r, mode)
    if towers > 0:
        tower(b, BGW * 0.28, hy + 40, 520, r, min(1.0, towers)); tower(b, BGW * 0.78, hy + 20, 560, r, min(1.0, towers))
        b.tag('the two towers')
    if bridge:
        dy = lambda x: hy - 90 + 10 * np.sin(x / BGW * np.pi)
        main_cable(b, -40, hy - 360, BGW * 0.28, hy + 40 - 520, 30, 6, deck_y=dy); main_cable(b, BGW * 0.28, hy + 40 - 520, BGW * 0.78, hy + 20 - 560, 300, 6, deck_y=dy); main_cable(b, BGW * 0.78, hy + 20 - 560, BGW + 40, hy - 300, 40, 6, deck_y=dy)
        deck(b, -40, BGW + 40, hy - 90, 26, r); b.tag('main cables and suspenders'); b.tag('the deck')
    if fogy is not None: fog_bank(b, BGW, fogy, r, 14, 0.75, 110)
    gulls(b, r, 6, 0, BGW, 200, hy - 300)
    return b


def water_mid(name='water', seed=3, mode='day', barges=True):
    r = np.random.default_rng(seed); m = new_layer(1300, 700, name)
    sea(m, 1300, 0, 700, r, mode)
    if barges: barge(m, 300, 420, 200, r); tug(m, 1000, 360, 110, r); m.tag('work barge with a derrick'); m.tag('materials on deck')
    for x in (620, 760): m.poly(ell_pts(x, 300, 14, 20, 0, 10), '#C8302C', grad=0.4, light=LT); m.stroke([(x, 280), (x, 250)], '#2A2A2E', 2)
    m.tag('marker buoys'); m.poly(ell_pts(760, 560, 130, 16, 0, 14), '#FFFFFF', alpha=0.4); m.tag('foam lines'); gulls(m, r, 4, 0, 1300, 60, 240, 1.6)
    return m


def rail_fg(name='fg', seed=5, kind='rail'):
    r = np.random.default_rng(seed); g = new_layer(1300, 700, name)
    if kind == 'rail':   # the pier rail and a coil of rope on the dock in the foreground
        g.rect(-20, 360, 1320, 700, '#7A5A3A', grad=0.35, light=LT, rough=0); [g.stroke([(x, 360), (x + 4, 700)], '#5A3E28', 3, alpha=0.6, smooth=False) for x in range(0, 1300, 60)]
        for x in (60, 1220): g.rect(x - 24, 120, x + 24, 400, '#5A4028', grad=0.35, light=LT, rough=0); g.poly(ell_pts(x, 120, 30, 12, 0, 12), '#6A4A30', grad=0.3, light=LT)
        g.stroke([(36, 220), (1244, 210)], '#C8B898', 10, 10); g.poly(ell_pts(1080, 420, 90, 34, 0, 18), '#C8B898', grad=0.4, light=LT); [g.stroke([(1080 + np.cos(a) * 60, 420 + np.sin(a) * 22) for a in np.linspace(0, 6.3, 20)], '#A8987A', 4) for _ in range(1)]
        g.tag('dock planks'); g.tag('mooring bollards'); g.tag('coil of rope')
    else:   # steel girder and rivets close to the camera
        g.rect(-20, 400, 1320, 520, ORANGE if kind == 'orange' else PRIMER, grad=0.4, light=LT, rough=0); [g.ellipse(x, 430, 7, 7, light(ORANGE, 0.3)) for x in range(20, 1300, 60)]; [g.ellipse(x, 490, 7, 7, light(ORANGE, 0.3)) for x in range(50, 1300, 60)]
        g.rect(-20, 520, 1320, 700, shade(ORANGE if kind == 'orange' else PRIMER, 0.3), rough=0); g.tag('girder flange, close'); g.tag('rivet heads')
    return g


# ---- s01 wide: 5 Jan 1933, fog in the strait, the first footings going in
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'The strait, 1933')
    s.layer('bg', strait_bg('fog', fogy=1050), 'BG', 0.3, BGP)
    s.layer('water', water_mid(), 'MID', 0.6, (-110, 1020))
    r = np.random.default_rng(2); h = new_layer(800, 900, 'footing', krita=True); tower(h, 400, 860, 760, r, 0.18, PRIMER, scaffold=True); h.tag('the first tower rising from its pier')
    s.layer('footing', h, 'HERO', 0.75, (140, 380))
    s.layer('fg', rail_fg(), 'FG', 1.3, (-110, 1380), blur=3)
    s.atmo = FOG_AT; s.grade = GRADE; s.save()

# ---- s02 medium: an ironworker high on the tower top in his hard hat
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'The ironworker')
    s.layer('bg', strait_bg('day', towers=0.6), 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'ironworker', ['focus', 'focus', 'smile'], (1, 0.3), (20, 520), tag='an ironworker in a hard hat')
    r = np.random.default_rng(9); m = new_layer(1300, 800, 'towertop')
    m.rect(-20, 200, 1320, 800, PRIMER, grad=0.35, light=LT, rough=0); [m.stroke([(x, 200), (x, 800)], shade(PRIMER, 0.3), 3, alpha=0.6, smooth=False) for x in range(0, 1300, 120)]
    [m.ellipse(x, y, 6, 6, light(PRIMER, 0.3)) for x in range(40, 1300, 60) for y in (230, 290)]
    m.stroke([(900, 200), (980, -200)], STEEL_D, 12, smooth=False); m.stroke([(980, -200), (1300, -80)], STEEL_D, 8, smooth=False); m.rect(1000, 120, 1100, 200, '#8A6A4A', grad=0.3, light=LT, rough=0)
    m.ellipse(200, 180, 40, 26, '#C8582A', grad=0.3, light=LT); m.stroke([(250, 190), (320, 150)], '#3A3A40', 8)
    for t in ('tower-top plating', 'rivet rows', 'creeper derrick', 'timber deck boards', 'rivet forge', 'rivet tongs'): m.tag(t)
    s.layer('towertop', m, 'MID', 0.5, (-110, 1240))
    g = rail_fg('fg', 6, 'primer'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=5)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

# ---- s03 wide: crane up the two towers, 746 feet above the water
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('crane_up', D['s03'], 1.3), 'Two towers')
    s.layer('bg', strait_bg('day', fogy=1150), 'BG', 0.3, BGP)
    r = np.random.default_rng(4); m = water_mid('water', 4); s.layer('water', m, 'MID', 0.6, (-110, 1120))
    h = new_layer(1000, 1700, 'tower', krita=True); tower(h, 500, 1650, 1550, r, 1.0, ORANGE); h.tag('a finished tower, 746 feet tall')
    for k in range(3): figure(h, 380 + k * 70, 120 - 2, 40, 'ironworker', 'stand', facing=1 if k % 2 else -1, rng=np.random.default_rng(k))
    h.tag('ironworkers on top')
    s.layer('tower', h, 'HERO', 0.75, (40, -40))
    s.layer('fg', rail_fg('fg', 7), 'FG', 1.3, (-110, 1420), blur=3)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

# ---- s04 medium: the spinning wheel racing along the catwalk, laying wire
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('track', D['s04'], 0.4), 'Spinning the cables')
    b = strait_bg('day', towers=1.0, fogy=1250); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    r = np.random.default_rng(10); m = new_layer(1300, 1100, 'catwalk')
    catwalk(m, -40, 760, 1340, 560, r, 46)
    for k in range(12): m.stroke([(-40, 700 - k * 6), (1340, 500 - k * 6)], '#D8DCE0', 3, alpha=0.8)
    m.tag('bundled wire strands'); m.stroke([(-40, 300), (1340, 120)], '#D8DCE0', 3, alpha=0.6); m.tag('return wire')
    for x in (200, 1100): figure(m, x, 760 - (x + 40) / 1380 * 200 - 20, 150, 'ironworker', 'stand', facing=1, rng=np.random.default_rng(int(x)))
    m.tag('spinners on the catwalk'); m.rect(560, 640, 640, 700, '#C8B898', rough=0); m.stroke([(560, 640), (640, 700)], '#8A7A5A', 2); m.tag('wire reel crate'); [m.stroke([(x, 760 - (x + 40) / 1380 * 200), (x, 1100)], STEEL_D, 3, smooth=False) for x in (100, 700, 1250)]; m.tag('storm cables')
    s.layer('catwalk', m, 'MID', 0.6, (-110, 640))
    fr = []
    for k in range(3):
        L = new_layer(700, 700, f'wh{k}', krita=True); spinning_wheel(L, 350, 400, 170 + 0, np.random.default_rng(k)); L.tag('the spinning wheel'); fr.append(L)
    d = s.dur; s.frames(['wh0', 'wh1', 'wh2'], fr, 'HERO', 0.75, (180, 560), ['the spinning wheel'], schedule=[[round(t, 2), i % 3] for i, t in enumerate(np.arange(0, d, 0.12))], path=[[0, 60, 600], [d, 420, 540]])
    s.layer('fg', rail_fg('fg', 8, 'primer'), 'FG', 1.3, (-120, 1400), blur=5)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

# ---- s05 wide: the deck creeping out, the big net slung beneath it
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'The net')
    s.layer('bg', strait_bg('day', fogy=1200), 'BG', 0.3, BGP)
    r = np.random.default_rng(11); m = new_layer(1300, 1200, 'deck')
    main_cable(m, -40, 0, 1340, 120, 260, 18, deck_y=lambda x: 520)
    deck(m, -40, 1340, 520, 80, r, built=0.75); m.tag('the deck reaching out'); m.tag('main cable'); m.tag('suspender ropes')
    safety_net(m, -40, 1180, 640, 60, r, 50)
    for x in (150, 420, 700): figure(m, x, 516, 110, 'ironworker', 'stand', facing=1, rng=np.random.default_rng(int(x)))
    m.tag('ironworkers on the deck'); m.rect(860, 470, 960, 516, '#8A6A4A', rough=0); m.tag('steel stacked on the deck'); m.stroke([(1000, 520), (1060, 300), (1120, 520)], STEEL_D, 6, smooth=False); m.stroke([(1060, 300), (1180, 360)], STEEL_D, 4, smooth=False); m.tag('traveller derrick'); m.tag('outrigger beams'); [m.stroke([(x, 600), (x, 640)], STEEL_D, 3, smooth=False) for x in range(0, 1180, 120)]
    s.layer('deck', m, 'MID', 0.6, (-110, 500))
    h = new_layer(900, 700, 'netclose', krita=True); safety_net(h, 20, 880, 200, 160, np.random.default_rng(3), 120, '#F0E8D0'); h.tag('the safety net, close')
    s.layer('netclose', h, 'HERO', 0.8, (90, 980))
    s.layer('fg', rail_fg('fg', 12, 'orange'), 'FG', 1.3, (-120, 1400), blur=4)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

# ---- s06 medium: a worker lands in the net and lives
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Half Way to Hell')
    s.layer('bg', strait_bg('day'), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'ironworker', ['surprise', 'surprise', 'smile'], (1, -0.5), (20, 560), tag='a worker caught by the net')
    r = np.random.default_rng(13); m = new_layer(1300, 800, 'netbed'); net_close(m, 1300, 800, r)
    m.rect(-20, -40, 1320, 60, ORANGE, grad=0.3, light=LT, rough=0); m.tag('deck edge above'); m.tag('outrigger beams'); m.tag('a dropped wrench'); m.stroke([(900, 300), (1000, 340)], STEEL_D, 10)
    m.tag('net border rope'); m.tag('falling rivets'); [m.ellipse(r.uniform(0, 1300), r.uniform(100, 700), 6, 6, PRIMER) for _ in range(6)]
    s.layer('netbed', m, 'MID', 0.5, (-110, 1200))
    g = new_layer(1300, 2200, 'fg'); net_close(g, 1300, 2200, r, '#F0E4C8', 0.55); g.tag('net, close'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=6)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

# ---- s07 wide: a painter in a bosun's chair, International Orange in the fog
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'International Orange')
    s.layer('bg', strait_bg('fog', towers=1.0, bridge=True, fogy=900), 'BG', 0.3, BGP)
    r = np.random.default_rng(14); m = new_layer(1300, 1500, 'tower')
    tower(m, 650, 1500, 2600, r, 0.6, ORANGE); m.poly([(0, 1100), (1300, 1000), (1300, 1500), (0, 1500)], FOG, alpha=0.5)
    for t in ('tower leg in orange', 'portal strut', 'rivet rows', 'fog wrapping the tower', 'paint drips', 'hanging ropes'): m.tag(t)
    [m.stroke([(x, 300), (x, 700)], '#C8B898', 3) for x in (200, 1100)]; m.rect(1060, 700, 1140, 760, '#8A6A4A', rough=0); m.tag('paint scaffold plank'); [m.ellipse(r.uniform(400, 900), r.uniform(800, 1400), 5, 9, ORANGE) for _ in range(8)]; m.tag('orange drips falling')
    s.layer('tower', m, 'MID', 0.6, (-110, 300))
    h = new_layer(600, 900, 'painter', krita=True); bosun_chair(h, 300, 620, 150, r); figure(h, 300, 760, 260, 'painter1937', 'sit', facing=1, expr='focus', rng=np.random.default_rng(2)); h.tag('a painter in a bosun chair')
    s.layer('painter', h, 'HERO', 0.8, (380, 360), bob=[6, 2.5])
    g = new_layer(1300, 700, 'fg'); fog_bank(g, 1300, 400, r, 8, 0.8, 140); g.tag('fog, close'); g.tag('fog wisps'); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=6)
    s.atmo = FOG_AT; s.grade = GRADE; s.save()

# ---- s08 medium: 27 May 1937, opening day, a girl with a pennant on the new deck
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Opening day')
    s.layer('bg', strait_bg('day', towers=1.0, bridge=True), 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'girl1937', ['smile', 'smile', 'talk'], (1, -0.2), (20, 540), mouths=[None, None, 0.6], tag='a girl on opening day',
                    props=lambda L, k: (L.stroke([(860, 1300), (900, 600 - k * 10)], '#6A4A30', 10), L.poly([(900, 600 - k * 10), (1000, 640 - k * 6), (900, 680 - k * 10)], '#2E5AA8', smooth=False)))
    r = np.random.default_rng(15); m = new_layer(1300, 800, 'crowd'); crowd2(m, r, 0, 1300, 160, 2, 120, 170, key='#FFF0D0', haze='#9AB0C0', hats=['fedora', 'cap', 'none'], props=False)
    m.rect(-20, 520, 1320, 800, '#8A8E96', rough=0, grad=0.2); m.stroke([(0, 300), (1300, 280)], ORANGE, 12, smooth=False); [m.stroke([(x, 300 - x * 0.015), (x, 520)], ORANGE, 6, smooth=False) for x in range(40, 1300, 120)]
    for t in ('opening-day crowd', 'roadway', 'orange railing', 'flags', 'hats waving', 'balloons'): m.tag(t)
    [m.ellipse(r.uniform(0, 1300), r.uniform(0, 150), 20, 26, r.choice(['#C9302C', '#E8B83A', '#2E6AB0'])) for _ in range(6)]
    s.layer('crowd', m, 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 2200, 'fg'); g.rect(1150, 0, 1320, 2200, ORANGE, grad=0.35, light=LT, rough=0); [g.ellipse(1200, y, 9, 9, light(ORANGE, 0.3)) for y in range(40, 2200, 80)]; g.rect(-20, 1750, 1320, 2200, '#7A7E86', rough=0)
    g.tag('suspender cable, close'); g.tag('roadway, close'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=6)
    s.atmo = SEA_AT + [dict(kind='leaves', count=40, color='#E8B83A', drift=120, life=4)]; s.grade = GRADE; s.save()

# ---- s09 wide: the finished bridge at sunset, under budget
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Sunset')
    s.layer('bg', strait_bg('sunset', towers=1.0, bridge=True, fogy=1260), 'BG', 0.3, BGP)
    r = np.random.default_rng(16); m = water_mid('water', 16, 'sunset', barges=False); tug(m, 300, 420, 90, r); m.tag('evening ferry')
    m.poly([(900, 330), (1100, 330), (1080, 360), (920, 360)], '#F4F0E8', grad=0.3, light=LT, smooth=False); m.rect(950, 300, 1040, 330, '#F4F0E8', rough=0); [m.ellipse(960 + k * 16, 314, 4, 4, '#FFD88A') for k in range(5)]; m.tag('bay ferry with lit windows')
    s.layer('water', m, 'MID', 0.6, (-110, 1120))
    h = new_layer(1300, 900, 'span', krita=True); dy = lambda x: 620
    main_cable(h, -40, 80, 1340, 60, 420, 14, deck_y=dy); deck(h, -40, 1340, 620, 50, r); h.tag('the finished span at sunset')
    s.layer('span', h, 'HERO', 0.75, (-110, 520))
    s.layer('fg', rail_fg('fg', 17), 'FG', 1.3, (-110, 1420), blur=3)
    s.atmo = SUN_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
