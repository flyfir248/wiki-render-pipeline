"""Explorer 1 Short (31 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python x31f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j31')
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
rng = np.random.default_rng(1958)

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



from env_exp import *
from env_titan import console
from crowd2 import crowd2
import crowd2 as C2
C2.COATS = ['#2A2A30', '#3A3A44', '#1E2A4A', '#4A4038', '#5A4A3A']
NIGHT_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#DDE8FF', opacity=0.3), dict(kind='shafts', count=2, color='#E8F0FF', opacity=0.1)]
SPACE_AT = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#F4F0E8', opacity=0.35), dict(kind='shafts', count=2, color='#FFF0D8', opacity=0.08)]
LAB_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF0D8', opacity=0.3), dict(kind='shafts', count=2, color='#FFF0D8', opacity=0.12)]
GRADE = dict(contrast=1.07, lift=0.02)
FG2 = lambda g: (g.rect(-20, 560, 1320, 720, '#141820', rough=0), g.tag('a dark ridge, close'))


def space_bg(seed, n=240):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); stars(b, BGW, BGH, r, n); b.ellipse(BGW * 0.12, BGH * 0.08, 14, 14, '#FFF4D8'); b.tag('the distant Sun'); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(0, BGH), 14, 5, r.uniform(0, 3), 10), '#BFC8F4', alpha=0.5) for _ in range(6)]; b.tag('distant galaxies'); b.poly(ell_pts(BGW * 0.3, BGH * 0.75, 300, 100, 0.3, 20), '#3A2A5A', alpha=0.3); b.tag('a nebula'); return b


def block_bg(seed=3):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#4A5048', grad=0.3, light=LT, rough=0); b.tag('the concrete blockhouse')
    [b.rect(x, 300, x + 240, 700, '#2A3028', rough=0) for x in (60, 380, 700, 1020)]; [b.ellipse(x + 40 + j * 50, 400 + (j % 2) * 80, 14, 14, c) for x in (60, 380, 700, 1020) for j, c in enumerate(['#E8402C', '#F4D03A', '#40C060', '#F4F2EC'])]; b.tag('banks of dials and lamps')
    b.rect(BGW * 0.35, 800, BGW * 0.65, 900, '#1A2A3A', rough=0); b.poly(ell_pts(BGW * 0.5, 850, 120, 30, 0, 14), '#FFB040', alpha=0.5); b.tag('a periscope window on the pad'); b.rect(0, BGH * 0.6, BGW, BGH, '#3A3E38', rough=0); b.tag('the floor'); return b


def lab_bg(seed=4):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#6A6050', grad=0.3, light=LT, rough=0); b.tag('a University of Iowa physics lab')
    b.rect(BGW * 0.6, 200, BGW * 0.9, 700, '#9AB4C8', rough=0); [b.stroke([(BGW * 0.6, y), (BGW * 0.9, y)], '#3A3028', 6) for y in (360, 530)]; b.tag('a winter window'); [b.rect(60, 250 + k * 120, 600, 270 + k * 120, '#5A4A3A', rough=0) for k in range(4)]; [b.rect(80 + j * 60, 200 + k * 120, 120 + j * 60, 250 + k * 120, r.choice(['#3A5A8A', '#8A3A2A', '#E8E0D0', '#4A6A3A'])) for k in range(4) for j in range(8)]; b.tag('shelves of journals')
    b.rect(BGW * 0.65, 800, BGW * 0.95, 1100, '#1A1A1E', rough=0); [b.stroke([(BGW * 0.67, 840 + k * 50), (BGW * 0.93, 840 + k * 50)], '#E8E0D0', 2) for k in range(5)]; b.tag('a chalkboard of orbit sums'); b.rect(0, BGH * 0.6, BGW, BGH, '#4A3E34', rough=0); b.tag('the floor'); return b


def bench_mid(seed, name='bench'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); m.rect(-20, 300, 1320, 800, '#6A4A30', grad=0.3, light=LT, rough=0); m.tag('a lab bench')
    m.rect(80, 160, 320, 300, '#3A3A40', grad=0.3, light=LT, rough=0); m.poly(ell_pts(200, 220, 50, 50, 0, 18), '#E8E4DA'); m.stroke([(200, 220), (240, 190)], '#C9302C', 4); m.tag('a Geiger counter'); m.rect(400, 200, 640, 300, '#E8E0D0', rough=0); [m.stroke([(410, 220 + k * 16), (630, 210 + k * 18 + (k % 2) * 10)], '#3A5A8A', 2) for k in range(5)]; m.tag('a paper tape of counts'); m.rect(720, 180, 760, 300, '#C8C4BC', rough=0); m.tag('a test tube rack'); m.rect(850, 220, 1050, 300, '#2A2A30', rough=0); m.tag('a tape recorder'); m.poly(ell_pts(1180, 270, 50, 30, 0, 14), '#F4F2EC'); m.tag('a coffee mug')
    return m


# ---- s01 wide: the night launch
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.12), 'Launch')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); night_sky(b, BGW, BGH, r); b.rect(0, 1250, BGW, BGH, '#0A0E1A', rough=0); b.tag('the dark Atlantic'); b.poly(ell_pts(BGW * 0.8, 300, 40, 40, 0, 18), '#F4F0E0'); b.tag('the Moon'); b.rect(BGW * 0.1, 1100, BGW * 0.13, 1250, '#2A2A34', rough=0); b.tag('a distant tracking tower'); b.rect(BGW * 0.6, 1180, BGW * 0.7, 1250, '#2A2A34', rough=0); b.tag('a hangar'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'pad'); searchlights(m, 100, 1000, r); gantry(m, 650, 800, 300); m.rect(-20, 800, 1320, 1100, '#1A2018', rough=0); m.tag('the pad apron'); [m.poly(ell_pts(x, 820, 90, 40, 0, 12, 0.3, r), '#1E2A1A') for x in (80, 300, 1050, 1250)]; m.tag('palmetto scrub'); crowd2(m, r, 900, 1300, 760, 1, 60, 70, key='#DDE8FF', haze='#0E1428', hats=['cap', 'none'], props=False); m.tag('engineers by a truck'); m.rect(1100, 700, 1250, 780, '#3A3A40', rough=0); m.tag('a fuel truck'); [m.poly(ell_pts(650 + dx, 830, 160, 60, 0, 14, 0.3, r), '#C8C4BC', alpha=0.6) for dx in (-200, 0, 200)]; m.tag('steam and smoke')
    s.layer('pad', m, 'MID', 0.55, (-110, 600))
    fr = []
    for k in range(3):
        L = new_layer(400, 1100, f'jn{k}', krita=True); juno(L, 200, 900, 330, np.random.default_rng(4), burn=0.7 + 0.15 * k); L.tag('Jupiter-C lifting off with Explorer 1'); fr.append(L)
    d = s.dur; s.frames(['jn0', 'jn1', 'jn2'], fr, 'HERO', 0.75, (340, 300), ['Jupiter-C lifting off with Explorer 1'], schedule=[[round(t, 2), j % 3] for j, t in enumerate(np.arange(0, d, 0.12))], path=[[0, 340, 420], [d, 340, 180]])
    g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(x, 420, 160, 80, 0, 12, 0.3, r), '#0E1810') for x in (80, 1200)]; g.tag('palmettos, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s02 medium: in the blockhouse
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Blockhouse')
    s.layer('bg', block_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'eng1958', ['focus', 'surprise', 'grin'], (1, -0.1), (20, 520), tag='a launch engineer in the blockhouse')
    r = np.random.default_rng(5); m = new_layer(1300, 800, 'cn'); console(m, -20, 1320, 700, r, n=6); m.rect(200, 470, 300, 560, '#F4F0E8', rough=0); m.tag('coffee cups'); m.rect(700, 520, 860, 570, '#F8F4E8', rough=0); m.tag('a countdown checklist'); m.rect(1000, 500, 1060, 570, '#1A1A1E', rough=0); m.tag('a headset')
    s.layer('cn', m, 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

# ---- s03 wide: Explorer 1 in orbit
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.5), 'Explorer 1')
    s.layer('bg', space_bg(6), 'BG', 0.3, BGP)
    r = np.random.default_rng(7); m = new_layer(1300, 1300, 'e'); earth(m, 650, 1250, 520, r); m.poly(ell_pts(650, 1250, 540, 540, 0, 40), '#8AB0E0', alpha=0.25); m.tag('the thin atmosphere'); m.tag('city lights of Florida'); [m.ellipse(r.uniform(300, 900), r.uniform(800, 1000), 4, 4, '#FFE8A0') for _ in range(20)]; m.tag('the spent rocket stage'); m.rect(200, 400, 240, 470, '#C8C4BC', rough=0); m.tag('the Moon'); planet(m, 1150, 200, 70, '#C8C4BC', r); m.tag('a dotted orbit'); [m.ellipse(650 + 640 * np.cos(t), 760 + 200 * np.sin(t), 3, 3, '#F4D03A') for t in np.linspace(3.3, 6.1, 26)]; m.tag('Sputnik 2, far off'); m.poly(ell_pts(1000, 500, 10, 10, 0, 10), '#D8D8E0'); m.poly(ell_pts(400, 900, 120, 40, 0.2, 14), '#FFFFFF', alpha=0.5); m.tag('clouds over the Atlantic'); m.poly(ell_pts(150, 600, 20, 20, 0, 10), '#C8603A'); m.tag('Mars, far off')
    s.layer('e', m, 'MID', 0.55, (-110, 400))
    fr = []
    for k in range(3):
        L = new_layer(700, 600, f'ex{k}', krita=True); explorer(L, 350, 300, 220, np.random.default_rng(8), spin=k * 0.07); L.tag('Explorer 1 spinning in orbit'); fr.append(L)
    d = s.dur; s.frames(['ex0', 'ex1', 'ex2'], fr, 'HERO', 0.75, (190, 500), ['Explorer 1 spinning in orbit'], schedule=[[round(t, 2), j % 3] for j, t in enumerate(np.arange(0, d, 0.15))], path=[[0, 100, 560], [d, 320, 480]])
    g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 600), 18, 10, 0, 10), '#5A5048') for _ in range(8)]; g.tag('space dust, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s04 medium: just under 14 kg
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), '14 kg')
    s.layer('bg', lab_bg(9), 'BG', 0.3, BGP, blur=5)
    s.layer('bench', bench_mid(10), 'MID', 0.5, (-110, 1250))
    fr = []
    for k in range(3):
        L = new_layer(1000, 900, f'sc{k}', krita=True); rr = np.random.default_rng(11); L.rect(250, 700, 750, 760, '#3A3A40', grad=0.3, light=LT, rough=0); L.stroke([(500, 700), (500, 560)], '#5A5A64', 20); L.rect(200, 520, 800, 560, '#8A8A90', grad=0.3, light=LT, rough=0); L.tag('a 1950s weighing scale')
        L.poly(ell_pts(500, 820, 90, 60, 0, 20), '#F4F2EC'); L.stroke([(500, 830), (500 + 80 * np.cos(-2.6 + 1.3 * k / 2), 830 + 60 * np.sin(-2.6 + 1.3 * k / 2))], '#C9302C', 5); L.tag('its dial creeping to 14 kg')
        explorer(L, 500, 350, 280, rr); fr.append(L)
    d = s.dur; s.frames(['sc0', 'sc1', 'sc2'], fr, 'HERO', 0.75, (40, 380), ['Explorer 1 on the scale'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.65, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('bench edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

# ---- s05 wide: Sputnik four months earlier
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Sputnik')
    r = np.random.default_rng(12); b = new_layer(BGW, BGH, 'bg'); town1957(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'st'); crowd2(m, r, 0, 1300, 420, 2, 120, 200, key='#DDE8FF', haze='#1E2030', hats=['fedora', 'none', 'cap'], props=False); m.tag('neighbours looking up')
    m.rect(100, 560, 400, 660, '#8AA0B8', grad=0.3, light=LT, rough=0); [m.poly(ell_pts(x, 670, 34, 34, 0, 12), '#1A1A1E') for x in (160, 340)]; m.tag('a 1950s car'); m.rect(800, 520, 860, 700, '#5A3A24', rough=0); m.tag('a mailbox'); m.rect(1000, 600, 1200, 640, '#E8E4DA', rough=0); m.tag('a white picket fence'); [m.stroke([(x, 600), (x, 560)], '#E8E4DA', 6) for x in range(1000, 1200, 25)]; m.tag('a newspaper: SPUTNIK'); m.rect(560, 640, 700, 700, '#F4F0E8', rough=0); m.stroke([(580, 660), (680, 660)], '#1A1A1E', 6); m.tag('a radio playing the beeps'); m.rect(900, 640, 960, 680, '#8A3A2A', rough=0); m.tag('a TV aerial'); m.stroke([(300, 0), (300, 100)], '#1A1A1E', 3); m.stroke([(250, 30), (350, 30)], '#1A1A1E', 3); m.rect(600, 400, 760, 520, '#3A3A50', rough=0); m.tag('a garage'); m.poly(ell_pts(1150, 520, 40, 30, 0, 12), '#6A4A30'); m.tag('a dog')
    s.layer('st', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(500, 400, f'sp{k}', krita=True); sputnik(L, 300, 150, 60, np.random.default_rng(13), beep=[0, 1, 0.5][k]); L.tag('Sputnik crossing the sky'); fr.append(L)
    d = s.dur; s.frames(['sp0', 'sp1', 'sp2'], fr, 'HERO', 0.75, (100, 300), ['Sputnik crossing the sky'], schedule=[[round(t, 2), [0, 1, 2, 0][j % 4]] for j, t in enumerate(np.arange(0, d, 0.4))], path=[[0, 40, 400], [d, 600, 220]])
    g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(x, 420, 140, 90, 0, 12, 0.3, r), '#141A14') for x in (80, 1220)]; g.tag('hedges, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s06 medium: James Van Allen's counter
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Van Allen')
    s.layer('bg', lab_bg(14), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'vanallen1958', ['focus', 'talk', 'smile'], (1, -0.1), (20, 520), mouths=[None, 0.6, None], tag='James Van Allen')
    s.layer('bench', bench_mid(15), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('bench edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

# ---- s07 wide: the counter flooded
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Flooded')
    s.layer('bg', lab_bg(16), 'BG', 0.3, BGP)
    r = np.random.default_rng(17); m = new_layer(1300, 1000, 'lab'); m.rect(-20, 560, 1320, 1000, '#6A4A30', grad=0.3, light=LT, rough=0); m.tag('a long lab bench'); crowd2(m, r, 0, 1300, 440, 1, 120, 170, key='#FFF0D8', haze='#6A6050', hats=['none'], props=False); m.tag('graduate students'); m.rect(60, 420, 300, 560, '#3A3A40', grad=0.3, light=LT, rough=0); m.tag('a receiver'); m.rect(900, 440, 1200, 560, '#E8E0D0', rough=0); [m.stroke([(910, 460 + k * 16), (1190, 460 + k * 16)], '#3A5A8A', 2) for k in range(6)]; m.tag('tracking-station tapes'); m.rect(400, 480, 460, 560, '#C8C4BC', rough=0); m.tag('a desk lamp'); m.poly(ell_pts(430, 470, 40, 16, 0, 10), '#FFE8A0'); m.tag('an oscilloscope'); m.rect(600, 460, 760, 560, '#2A3A2A', rough=0); m.poly(ell_pts(680, 510, 50, 30, 0, 14), '#40C060', alpha=0.7); m.tag('an orbit map'); m.rect(800, 420, 880, 560, '#3A3A40', rough=0); m.tag('a power supply'); m.rect(300, 640, 380, 700, '#F4F2EC', rough=0); m.tag('a notebook')
    s.layer('lab', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(800, 640, f'ct{k}', krita=True); L.rect(100, 60, 700, 600, '#3A3A40', grad=0.3, light=LT, rough=0); L.poly(ell_pts(400, 300, 230, 200, 0, 30), '#F4F2EC'); [L.stroke([(400 + 200 * np.cos(t), 300 + 180 * np.sin(t)), (400 + 220 * np.cos(t), 300 + 195 * np.sin(t))], '#1A1A1E', 3) for t in np.linspace(3.4, 6.0, 10)]
        a = 3.6 + 2.4 * min(1, k / 1.5); L.stroke([(400, 300), (400 + 200 * np.cos(a), 300 + 180 * np.sin(a))], '#C9302C', 8); L.rect(250, 500, 550, 570, '#1A1A1E', rough=0); L.tag('the cosmic-ray counter, needle off the scale')
        if k == 2: L.poly(ell_pts(620, 120, 50, 50, 0, 16), '#E8402C'); L.tag('a warning lamp')
        fr.append(L)
    d = s.dur; s.frames(['ct0', 'ct1', 'ct2'], fr, 'HERO', 0.8, (140, 1120), ['the cosmic-ray counter, needle off the scale'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.5, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 380, 1320, 700, '#3A2A1E', rough=0); g.tag('bench edge, close'); g.rect(1000, 200, 1200, 380, '#E8E0D0', rough=0); g.tag('a pile of printouts, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

# ---- s08 medium: the Van Allen belt
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'The belt')
    s.layer('bg', space_bg(18), 'BG', 0.3, BGP, blur=3)
    r = np.random.default_rng(19); m = new_layer(1300, 800, 'ex'); explorer(m, 1050, 200, 90, r); m.tag('Explorer 1 passing through'); planet(m, 150, 150, 50, '#C8C4BC', r); m.tag('the Moon'); [m.ellipse(r.uniform(0, 1300), r.uniform(0, 800), 3, 3, '#F4D03A') for _ in range(20)]; m.tag('trapped particles'); m.tag('a dotted orbit'); [m.ellipse(650 + 600 * np.cos(t), 400 + 260 * np.sin(t), 3, 3, '#F4F0E8') for t in np.linspace(0, 6.28, 40)]; m.tag('the solar wind'); [m.stroke([(0, y), (200, y + 10)], '#FFE8A0', 2, alpha=0.4) for y in (100, 300, 500)]
    s.layer('ex', m, 'MID', 0.5, (-110, 1150))
    fr = []
    for k in range(3):
        L = new_layer(1000, 800, f'bl{k}', krita=True); rr = np.random.default_rng(20); belts(L, 500, 400, 210, rr, glow=0.6 + 0.2 * k); earth(L, 500, 400, 190, rr); L.tag('Earth inside its radiation belts'); fr.append(L)
    d = s.dur; s.frames(['bl0', 'bl1', 'bl2'], fr, 'HERO', 0.75, (40, 400), ['Earth inside its radiation belts'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(r.uniform(100, 1200), r.uniform(300, 700), 18, 10, 0, 10), '#5A5048') for _ in range(8)]; g.tag('dust grains, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=5)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s09 wide: in orbit for over 12 years
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), '12 years')
    s.layer('bg', space_bg(21, 280), 'BG', 0.3, BGP)
    r = np.random.default_rng(22); m = new_layer(1300, 1300, 'orb'); earth(m, 650, 750, 300, r); m.poly(ell_pts(650, 750, 320, 320, 0, 40), '#8AB0E0', alpha=0.2); m.tag('the atmosphere'); [m.ellipse(650 + 600 * np.cos(t), 750 + 380 * np.sin(t), 3, 3, '#F4D03A') for t in np.linspace(0, 6.28, 60)]; m.tag('its long oval orbit'); planet(m, 1150, 150, 60, '#C8C4BC', r); m.tag('the Moon'); m.tag('years ticking: 1958 to 1970'); [m.rect(80 + k * 95, 1200, 150 + k * 95, 1240, '#2A3A6A', rough=0) for k in range(12)]; m.tag('other satellites, later'); [m.rect(x, y, x + 20, y + 10, '#E8E4DA', rough=0) for x, y in ((300, 300), (1000, 1000), (200, 1000))]; m.tag('a fiery re-entry trail'); m.stroke([(900, 500), (980, 560)], '#FFB040', 6); m.poly(ell_pts(300, 1000, 60, 20, 0, 12), '#FFFFFF', alpha=0.5); m.tag('a cloud band'); m.poly(ell_pts(1100, 1150, 14, 14, 0, 10), '#C8603A'); m.tag('Mars, far off')
    s.layer('orb', m, 'MID', 0.55, (-110, 300))
    fr = []
    for k in range(3):
        L = new_layer(500, 400, f'eo{k}', krita=True); explorer(L, 250, 200, 140, np.random.default_rng(23), spin=k * 0.07); L.tag('Explorer 1 still circling'); fr.append(L)
    d = s.dur; pth = [[round(d * j / 12, 2), round(-110 + 650 + 600 * np.cos(3.6 + j * 0.12) - 250 + 120, 1), round(300 + 750 + 380 * np.sin(3.6 + j * 0.12) - 200 - 190, 1)] for j in range(13)]
    s.frames(['eo0', 'eo1', 'eo2'], fr, 'HERO', 0.75, (pth[0][1], pth[0][2]), ['Explorer 1 still circling'], schedule=[[round(t, 2), j % 3] for j, t in enumerate(np.arange(0, d, 0.15))], path=pth)
    g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 600), 18, 10, 0, 10), '#5A5048') for _ in range(8)]; g.tag('space dust, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
