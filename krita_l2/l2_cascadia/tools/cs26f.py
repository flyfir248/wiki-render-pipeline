"""Cascadia Short (26 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python cs26f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j26')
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
rng = np.random.default_rng(1700)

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



from env_cascadia import *
NIGHT_AT = [dict(kind='leaves', count=40, box=[0, 0, 1080, 1920], color='#3A5A3A', opacity=0.6), dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#C8D8F4', opacity=0.3)]
DAWN_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE8D0', opacity=0.3), dict(kind='birds', count=6, box=[0, 150, 1080, 700], color='#2A2A30', opacity=0.7)]
ROOM_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE8C8', opacity=0.3), dict(kind='shafts', count=3, color='#FFF0D8', opacity=0.12)]
GRADE = dict(contrast=1.07, lift=0.02)


def coast_bg(seed, mode='night'):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); nsky(b, BGW, 1300, r, mode); sea(b, BGW, 1300, BGH, r, mode)
    sea_stack(b, 250, 1320, 180, 300, r, mode == 'night'); sea_stack(b, 1050, 1320, 140, 220, r, mode == 'night'); b.tag('sea stacks'); b.tag('a distant headland'); b.poly([(BGW * 0.4, 1300), (BGW * 0.55, 1220), (BGW * 0.7, 1300)], '#141C24' if mode == 'night' else '#4A5A50', smooth=False); return b


def village_mid(seed, shake=0, night=True):
    r = np.random.default_rng(seed); m = new_layer(1300, 1100, 'village'); dx = shake * 8
    forest_wall(m, -20, 1320, 380, 360, r); m.tag('a wall of cedar and spruce'); beach(m, 1300, 380, 1100, r, night); surf(m, 1300, 820, r, 5, night)
    plank_house(m, 260 + dx, 420, 300, 170, r); plank_house(m, 800 - dx, 410, 260, 150, r); m.tag('cedar plank houses'); m.tag('firelight in a doorway'); m.tag('wood smoke')
    canoe(m, 400 + dx, 620, 160, night); canoe(m, 950 - dx, 650, 140, night); m.tag('canoes drawn up'); m.tag('drying racks'); [m.stroke([(x, 520), (x, 440)], '#3A2A1E', 4) for x in (1100, 1200)]; m.stroke([(1090, 450), (1210, 450)], '#3A2A1E', 3)
    return m


# ---- s01 wide: 26 Jan 1700, about 9 pm, the coast shook
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Night shaking')
    s.layer('bg', coast_bg(1), 'BG', 0.3, BGP)
    s.layer('village', village_mid(2, 0), 'MID', 0.55, (-110, 640)); d = s.dur
    hf = []
    for k in range(3):
        L = new_layer(1400, 900, f'cd{k}', krita=True); r = np.random.default_rng(3)
        for x in np.arange(0, 1400, 70):
            h = r.uniform(500, 800); tl = (k - 1) * 18 * (1 if int(x / 70) % 2 else -1)
            L.stroke([(x, 900), (x + tl, 900 - h)], '#4A2418', 10)
            for q, tt in enumerate(np.linspace(0.25, 0.95, 7)): w = 70 * (1 - tt) + 14; L.poly([(x + tl * tt - w, 900 - h * tt + 40), (x + tl * (tt + 0.1), 900 - h * (tt + 0.1)), (x + tl * tt + w, 900 - h * tt + 40)], SPRUCE if q % 2 else '#22382C', smooth=False)
        L.tag('giant cedars swaying'); hf.append(L)
    s.frames(['cd0', 'cd1', 'cd2', 'cd1'], hf + [hf[1]], 'HERO', 0.75, (-160, 420), ['giant cedars swaying'], schedule=[[round(t, 2), k % 4] for k, t in enumerate(np.arange(0, d, 0.1))])
    g = new_layer(1300, 700, 'fg'); r = np.random.default_rng(4); [g.poly(ell_pts(x, 640, 160, 60, 0, 12, 0.3, r), '#0E1410') for x in (100, 1200)]; g.tag('salal bushes, close'); g.stroke([(300, 700), (700, 540)], '#2A1E14', 26); g.tag('a driftwood log, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a plank house shaking
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'House')
    s.layer('bg', coast_bg(5), 'BG', 0.3, BGP, blur=4)
    r = np.random.default_rng(6); m = new_layer(1300, 800, 'yard'); beach(m, 1300, 300, 800, r); m.tag('the beach in front'); canoe(m, 300, 450, 200); m.tag('a canoe'); [m.poly(ell_pts(x, 420, 50, 16, 0, 10), '#2A2A34') for x in (800, 1100)]; m.tag('stones'); m.stroke([(900, 300), (920, 150)], '#3A2A1E', 6); m.tag('a fish-drying rack'); [m.poly(ell_pts(930 + j * 30, 200, 10, 24, 0, 10), '#8A8A94') for j in range(4)]; m.tag('baskets'); m.poly(ell_pts(150, 330, 50, 40, 0, 12), '#8A6A3A')
    s.layer('yard', m, 'MID', 0.5, (-110, 1240))
    fr = []
    for k in range(3):
        L = new_layer(1100, 900, f'ph{k}', krita=True); plank_house(L, 550 + (k - 1) * 14, 800, 800, 480, np.random.default_rng(7)); [L.poly(ell_pts(300 + j * 120, 330 - (k * 30) % 60, 10, 6, 0, 8), '#8A6A4A') for j in range(5)]; L.tag('a cedar plank house shaking'); fr.append(L)
    d = s.dur; s.frames(['ph0', 'ph1', 'ph2', 'ph1'], fr + [fr[1]], 'HERO', 0.75, (-10, 500), ['a cedar plank house shaking'], schedule=[[round(t, 2), k % 4] for k, t in enumerate(np.arange(0, d, 0.08))])
    g = new_layer(1300, 700, 'fg'); g.stroke([(0, 640), (1300, 560)], '#2A1E14', 40); g.tag('a driftwood log, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=6)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s03 wide: a 1,000 km fault slipped about 20 m
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.12), 'Fault')
    r = np.random.default_rng(8); b = new_layer(BGW, BGH, 'bg'); nsky(b, BGW, 700, r); b.rect(0, 700, BGW, BGH, '#0E1A2C', rough=0); b.tag('the ocean surface'); forest_wall(b, 700, BGW, 720, 120, r); b.tag('the coastline'); b.tag('the Cascade volcanoes'); [b.poly([(x - 80, 640), (x, 480), (x + 80, 640)], '#2A3448', smooth=False) for x in (900, 1150)]
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'labels'); m.tag('the ocean plate'); m.rect(50, 1150, 400, 1200, '#3A5A6A', rough=0); m.tag('the continent'); m.rect(850, 1150, 1250, 1200, '#7A6A50', rough=0); m.tag('subduction arrows'); [m.stroke([(100 + k * 120, 300), (180 + k * 120, 340)], '#F4F2EC', 6) for k in range(4)]; m.tag('a depth grid'); [m.stroke([(0, y), (1300, y)], '#2A3A4A', 2) for y in range(400, 1100, 100)]; m.tag('the 1,000 km line'); m.stroke([(100, 200), (1200, 200)], '#F4D03A', 6); m.tag('end ticks'); [m.stroke([(x, 180), (x, 220)], '#F4D03A', 6) for x in (100, 1200)]; m.tag('a tsunami arrow'); m.stroke([(300, 1000), (100, 1000)], '#8AC8F4', 8); m.tag('the epicentre star'); m.poly([(650 + np.cos(a) * (40 if j % 2 == 0 else 16), 700 + np.sin(a) * (40 if j % 2 == 0 else 16)) for j, a in enumerate(np.linspace(-np.pi / 2, 1.5 * np.pi, 11)[:10])], '#F4D03A', smooth=False)
    s.layer('labels', m, 'MID', 0.55, (-110, 400))
    fr = []
    for k in range(3):
        L = new_layer(1100, 800, f'f{k}', krita=True); fault_section(L, 50, 100, 1000, 600, np.random.default_rng(9), slip=k / 2); L.tag('the fault slipping'); fr.append(L)
    d = s.dur; s.frames(['f0', 'f1', 'f2'], fr, 'HERO', 0.75, (100, 900), ['the fault slipping'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.5, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 480, 1320, 700, '#1A1410', rough=0); g.tag('rock strata, close'); [g.stroke([(-20, y), (1320, y + 20)], '#3A2E24', 6) for y in (520, 580, 640)]; g.tag('layers')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s04 medium: around magnitude nine
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Magnitude')
    r = np.random.default_rng(10); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#3A4450', grad=0.3, light=LT, rough=0); b.tag('a seismology lab'); [b.rect(x, 300, x + 260, 600, '#1A2028', rough=0) for x in (60, 480, 900)]; b.tag('screens of seismograms'); [b.stroke([(x + t * 240, 450 + np.sin(t * 40) * 60 * np.exp(-((t - 0.5) * 4) ** 2)) for t in np.linspace(0, 1, 60)], '#3AE88A', 3) for x in (70, 490, 910)]; b.tag('a world map'); b.rect(300, 800, 1000, 1100, '#2A4A6A', rough=0)
    s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    def seismo(L, k):
        L.rect(620, 860, 1000, 1100, '#F2EAD6', rough=0); L.stroke([(630 + t * 360, 980 + np.sin(t * 50) * (20 + 80 * k) * np.exp(-((t - 0.5) * 3) ** 2)) for t in np.linspace(0, 1, 80)], '#1A1A1E', 3)
    portrait_frames(s, 'esasci', ['talk', 'surprise', 'talk'], (1, 0), (-40, 520), mouths=[0.5, None, 0.6], tag='a seismologist reading the size', props=seismo)
    m = new_layer(1300, 800, 'desk'); m.rect(-20, 300, 1320, 800, '#5A5A64', rough=0, grad=0.3); m.tag('a lab bench'); m.rect(80, 200, 300, 300, '#2A2A30', rough=0); m.tag('a seismometer'); m.rect(400, 240, 560, 300, '#E8E4D8', rough=0); m.tag('printouts'); m.rect(650, 240, 720, 300, '#C8C4BC', rough=0); m.tag('a mug'); m.poly(ell_pts(1000, 260, 80, 40, 0, 16), '#C8A070'); m.tag('a core sample'); m.rect(1150, 180, 1250, 300, '#3A6A8A', rough=0); m.tag('a binder')
    s.layer('desk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A3A44', rough=0, grad=0.3); g.tag('bench edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s05 wide: nobody there wrote it down
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('pull', D['s05'], 1.12), 'Unwritten')
    s.layer('bg', coast_bg(11, 'dawn'), 'BG', 0.3, BGP)
    m = village_mid(12, 0, night=False); r = np.random.default_rng(12); [m.stroke([(x, 700), (x + 120, 660)], '#6A5A44', 14) for x in (100, 600, 1000)]; m.tag('washed-up logs'); [m.poly(ell_pts(x, 760, 120, 20, 0, 12), '#6A8AA0', alpha=0.6) for x in (300, 900)]; m.tag('pools left by the sea')
    s.layer('village', m, 'MID', 0.55, (-110, 640))
    fr = []
    for k in range(3):
        L = new_layer(800, 400, f'cn{k}', krita=True); canoe(L, 400, 200 + k * 6, 320, night=False); L.tag('a canoe drifting in the dawn'); fr.append(L)
    d = s.dur; s.frames(['cn0', 'cn1', 'cn2', 'cn1'], fr + [fr[1]], 'HERO', 0.75, (200, 1400), ['a canoe drifting in the dawn'], schedule=[[round(t, 2), k % 4] for k, t in enumerate(np.arange(0, d, 0.4))])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 640, 160, 60, 0, 12, 0.3, r), '#2A3A2A') for x in (100, 1200)]; g.tag('salal, close'); g.stroke([(300, 700), (700, 560)], '#5A4A34', 26); g.tag('a log, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAWN_AT; s.grade = GRADE; s.save()

# ---- s06 wide: next day, waves hit towns in Japan
if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('push', D['s06'], 1.15), 'Japan')
    r = np.random.default_rng(13); b = new_layer(BGW, BGH, 'bg'); nsky(b, BGW, 1200, r, 'day'); b.poly([(-20, 1200), (200, 900), (400, 1000), (600, 850), (900, 980), (BGW + 20, 1100), (BGW + 20, 1200)], '#4A6A5A'); b.tag('green hills'); b.tag('a pine-covered ridge'); [b.poly([(x - 14, 1000), (x, 950), (x + 14, 1000)], '#2A4A3A', smooth=False) for x in r.uniform(0, BGW, 40)]; b.rect(BGW * 0.7, 820, BGW * 0.76, 900, '#C9302C', rough=0); b.tag('a temple gate')
    sea(b, BGW, 1200, BGH, r, 'day'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'town'); [jp_house(m, x, 420 + (k % 2) * 20, 180, 120, r, TILE if k % 3 else '#3A4048') for k, x in enumerate(range(80, 1300, 200))]; m.tag('tiled roofs of a harbour town'); m.tag('white plaster walls'); m.rect(-20, 440, 1320, 520, '#8A7A60', rough=0); m.tag('the stone quay'); jp_boat(m, 300, 560, 120); jp_boat(m, 800, 580, 140); m.tag('fishing boats'); m.tag('nets drying'); [m.stroke([(x, 440), (x + 40, 380)], '#5A4A3A', 3) for x in (600, 1100)]; m.tag('a stone lantern'); m.rect(1000, 380, 1030, 440, '#8A8A84', rough=0); m.tag('a torii gate'); m.stroke([(1200, 440), (1200, 340)], '#C9302C', 8); m.stroke([(1260, 440), (1260, 340)], '#C9302C', 8); m.stroke([(1180, 350), (1280, 350)], '#C9302C', 10); m.tag('people looking out'); [m.poly(ell_pts(x, 425, 8, 12, 0, 10), '#2A3A5A') for x in (450, 470, 900)]
    s.layer('town', m, 'MID', 0.55, (-110, 640))
    fr = []
    for k in range(3):
        L = new_layer(1300, 600, f'wv{k}', krita=True); wave(L, 1300, 200, 300, np.random.default_rng(14), crest=0.3 + 0.35 * k); L.tag('the tsunami arriving'); fr.append(L)
    d = s.dur; s.frames(['wv0', 'wv1', 'wv2'], fr, 'HERO', 0.75, (-110, 1150), ['the tsunami arriving'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.7, 2]], path=[[0, -110, 1250], [d, -110, 1120]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 480, 1320, 700, '#6A6A64', rough=0); g.tag('the sea wall, close'); [g.rect(x, 400, x + 40, 480, '#5A4A3A', rough=0) for x in (200, 1000)]; g.tag('mooring posts')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAWN_AT; s.grade = GRADE; s.save()

# ---- s07 medium: Japanese officials recorded the day and hour
if want('s07'):
    s = Shot('s07', D['s07'], 'medium', cam('push', D['s07'], 1.2), 'Record')
    r = np.random.default_rng(15); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#C8B898', grad=0.25, light=LT, rough=0); b.tag('an official\'s room'); [b.rect(x, 200, x + 300, 900, '#F2EAD6', rough=0) for x in (60, 440, 820)]; [b.stroke([(x, 200), (x, 900)], '#5A4A34', 6) for x in range(60, 1300, 100)]; b.tag('paper shoji screens'); b.rect(0, 1400, BGW, BGH, '#B8A870', rough=0); b.tag('tatami mats'); b.rect(BGW * 0.4, 960, BGW * 0.6, 1300, '#F2EAD6', rough=0); b.stroke([(BGW * 0.45, 1000), (BGW * 0.5, 1200)], '#1A1A1E', 8); b.tag('a hanging scroll')
    s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'official1700', ['focus', 'talk', 'focus'], (1, 0.3), (-40, 520), mouths=[None, 0.4, None], tag='an official recording the wave', props=lambda L, k: (scroll(L, 600, 860, 360, 240, np.random.default_rng(16), lines=2 + 2 * k), brush_set(L, 620, 1120, 200)))
    m = new_layer(1300, 800, 'desk'); m.rect(-20, 300, 1320, 800, '#4A3020', rough=0, grad=0.3, light=LT); m.tag('a low writing desk'); scroll(m, 100, 160, 300, 140, r, 4); m.tag('other reports'); m.rect(500, 240, 580, 300, '#1A1A1E', rough=0); m.tag('an ink stone'); m.rect(700, 220, 760, 300, '#C8B898', rough=0); m.tag('a brush pot'); [m.stroke([(705 + j * 12, 220), (700 + j * 14, 160)], '#8A6A3A', 3) for j in range(4)]; m.poly(ell_pts(1000, 260, 60, 30, 0, 14), '#E8DCC4'); m.tag('a tea bowl'); m.rect(1150, 220, 1250, 300, '#C9302C', rough=0); m.tag('a red seal box')
    s.layer('desk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2418', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s08 medium: tree rings show the trees died after 1699
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Tree rings')
    r = np.random.default_rng(17); b = new_layer(BGW, BGH, 'bg'); nsky(b, BGW, 1200, r, 'day'); forest_wall(b, -20, BGW, 1300, 500, r, ghost=True); b.tag('the ghost forest'); marsh(b, BGW, 1300, BGH, r)
    s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'dendro_now', ['focus', 'smile', 'talk'], (1, 0), (-40, 520), mouths=[None, None, 0.5], tag='a tree-ring scientist', props=lambda L, k: tree_ring(L, 820, 980, 150, np.random.default_rng(18), mark=[0, 0.6, 1.0][k]))
    m = new_layer(1300, 800, 'kit'); m.rect(-20, 300, 1320, 800, '#9A8A50', rough=0); m.tag('the marsh edge'); m.rect(100, 220, 300, 300, '#3A6A8A', rough=0); m.tag('a field case'); m.stroke([(400, 300), (520, 150)], '#8A8A90', 6); m.tag('a core borer'); [m.rect(600 + j * 40, 260, 620 + j * 40, 300, '#C8A070', rough=0) for j in range(4)]; m.tag('wood cores'); m.rect(900, 230, 1000, 300, '#F2EAD6', rough=0); m.tag('a notebook'); m.stroke([(1100, 300), (1150, 100)], GHOST, 20); m.tag('a dead cedar stump')
    s.layer('kit', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 440, 1320, 700, '#6A5A30', rough=0, grad=0.3); [g.stroke([(x, 460), (x + 6, 330)], '#8A7A40', 8) for x in range(0, 1300, 40)]; g.tag('the marsh bank, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = DAWN_AT; s.grade = GRADE; s.save()

# ---- s09 wide: the ghost forest, and the story kept by the coast's peoples
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Ghost forest')
    r = np.random.default_rng(19); b = new_layer(BGW, BGH, 'bg'); nsky(b, BGW, 1300, r, 'dawn'); forest_wall(b, -20, BGW, 1300, 300, r); b.tag('living forest beyond'); b.tag('dawn light'); b.rect(0, 1300, BGW, BGH, '#9A8A50', rough=0); b.tag('the marsh')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'marsh'); marsh(m, 1300, 500, 1100, r); forest_wall(m, -20, 1320, 520, 380, r, ghost=True); m.tag('grey ghost trees'); m.tag('a heron'); m.stroke([(900, 620), (900, 560)], '#5A6A7A', 4); m.poly(ell_pts(905, 545, 20, 12, 0, 10), '#8A9AAA'); m.tag('a canoe on the channel'); canoe(m, 400, 760, 120, night=False); m.tag('a cedar plank house across the water'); plank_house(m, 1150, 500, 160, 90, r, lit=True); m.tag('tide channel reflections'); m.poly(ell_pts(700, 900, 200, 20, 0, 14), '#8AA8C0', alpha=0.6); m.tag('a fallen snag'); m.stroke([(100, 820), (350, 860)], GHOST, 14)
    s.layer('marsh', m, 'MID', 0.55, (-110, 640))
    h = new_layer(600, 1200, 'gt', krita=True); h.stroke([(300, 1200), (310, 100)], GHOST, 46); [h.stroke([(305, y), (305 + d * rng_x, y - 60)], GHOST, 12) for y, d, rng_x in ((300, -1, 160), (420, 1, 140), (560, -1, 120), (700, 1, 100))]; h.stroke([(260, 1200), (360, 1200)], '#6A5A44', 30); h.tag('a drowned cedar killed in 1700'); s.layer('gt', h, 'HERO', 0.75, (600, 500))
    g = new_layer(1300, 700, 'fg'); [g.stroke([(x, 700), (x + 6, 420)], '#B8A860', 6) for x in range(0, 1300, 40)]; g.tag('marsh grass, close'); g.poly(ell_pts(1100, 640, 160, 30, 0, 12), '#6A8AA0', alpha=0.7); g.tag('a tidal pool, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAWN_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
