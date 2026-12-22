"""Benz Motorwagen Short (29 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python b29f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j29')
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
rng = np.random.default_rng(1886)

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



from env_benz import *
from crowd2 import crowd2
import crowd2 as C2
C2.COATS = ['#3A3028', '#2A2A30', '#5A4A3A', '#4A4038', '#6A5A44']
OUT_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF4D8', opacity=0.3), dict(kind='birds', count=5, box=[0, 200, 1080, 800], color='#2A2A30', opacity=0.7)]
SHOP_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFE0B0', opacity=0.35), dict(kind='shafts', count=3, color='#FFF0D0', opacity=0.14)]
GRADE = dict(contrast=1.06, lift=0.02)


def shop_bg(seed=3):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); workshop(b, BGW, BGH, r); return b


def bench_mid(seed, name='bench'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); m.rect(-20, 300, 1320, 800, WOOD, grad=0.3, light=LT, rough=0); m.tag('a workbench')
    m.rect(100, 200, 300, 300, CREAM, rough=0); [m.stroke([(120, 220 + k * 18), (280, 220 + k * 18)], '#5A4A3A', 2) for k in range(4)]; m.tag('engine drawings'); m.poly(ell_pts(500, 270, 60, 30, 0, 14), '#5A5A64', grad=0.4, light=LT); m.tag('a carburettor part'); [m.stroke([(700 + k * 40, 300), (720 + k * 40, 220)], '#8A8A90', 6) for k in range(4)]; m.tag('spanners'); m.rect(1000, 220, 1080, 300, BRASS, rough=0); m.tag('a brass oil can'); m.poly(ell_pts(1200, 280, 50, 24, 0, 12), '#2A2420'); m.tag('a spare wheel hub')
    return m


# ---- s01 wide: 29 Jan 1886, Mannheim, the patent
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.12), 'Patent')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); street(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'st'); crowd2(m, r, 0, 1300, 360, 2, 120, 200, key='#FFF4D8', haze='#8A847C', hats=['bowler', 'flatcap', 'none'], props=False); m.tag('townsfolk in winter coats')
    m.rect(60, 420, 120, 700, '#2A2420', rough=0); m.poly(ell_pts(90, 410, 40, 30, 0, 12), '#FFE8A0', alpha=0.9); m.tag('a gas street lamp'); m.rect(900, 450, 1200, 700, '#3A3028', grad=0.3, light=LT, rough=0); wheel(m, 950, 700, 60, r); wheel(m, 1150, 700, 60, r); m.tag('a horse-drawn cab'); m.poly(ell_pts(820, 560, 70, 50, 0, 14), '#6A4A30'); m.stroke([(780, 600), (780, 700)], '#6A4A30', 14); m.stroke([(860, 600), (860, 700)], '#6A4A30', 14); m.tag('its horse')
    m.rect(400, 600, 600, 640, '#E8E4DA', rough=0); m.tag('a newspaper kiosk'); m.rect(300, 640, 360, 700, '#5A3A24', rough=0); m.tag('a barrel'); [m.poly(ell_pts(x, 720, 30, 8, 0, 10), '#F4F2EC', alpha=0.7) for x in (200, 650, 1000)]; m.tag('patches of snow')
    m.rect(1220, 500, 1280, 700, '#4A3A2A', rough=0); m.tag('a shop doorway'); m.poly(ell_pts(700, 480, 40, 20, 0, 10), '#E8E4DA'); m.tag('a hanging sign')
    s.layer('st', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(700, 820, f'pt{k}', krita=True); L.rect(100, 60, 600, 760, CREAM, grad=0.2, light=LT, rough=0); L.rect(130, 90, 570, 160, '#2A2420', alpha=0.85, rough=0); [L.stroke([(150, 220 + j * 40), (550 - 80 * (j % 3 == 2), 220 + j * 40)], '#5A4A3A', 4, alpha=0.6) for j in range(10)]
        L.poly(ell_pts(300, 640, 70, 50, 0, 18), '#E8E0D0', alpha=0.6); L.stroke([(240, 640), (360, 640)], '#5A4A3A', 3); L.tag('patent No. 37435, a vehicle with gas engine')
        if k: L.poly(ell_pts(480, 640, 70 * min(1, k), 70 * min(1, k), 0, 20), '#B8282C', alpha=0.85); L.poly(ell_pts(480, 640, 50 * k / 2, 50 * k / 2, 0, 18), '#D8483C'); L.tag('the patent office seal')
        fr.append(L)
    d = s.dur; s.frames(['pt0', 'pt1', 'pt2'], fr, 'HERO', 0.8, (190, 1000), ['patent No. 37435, a vehicle with gas engine'], schedule=[[0, 0], [d * 0.5, 1], [d * 0.6, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 300, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('a clerk\'s desk edge, close'); g.rect(1000, 100, 1200, 300, '#2A2420', rough=0); g.tag('an inkwell, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=5)
    s.atmo = OUT_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Carl Benz
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Carl Benz')
    s.layer('bg', shop_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'benz1886', ['focus', 'smile', 'grin'], (1, -0.1), (20, 520), tag='Carl Benz')
    s.layer('bench', bench_mid(4), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('bench edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = SHOP_AT; s.grade = GRADE; s.save()

# ---- s03 wide: a motor carriage, driven by its own engine
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.5), 'Motor carriage')
    s.layer('bg', shop_bg(5), 'BG', 0.3, BGP)
    r = np.random.default_rng(6); m = new_layer(1300, 900, 'shop'); m.rect(-20, 500, 1320, 900, '#4A3E34', rough=0); m.tag('the workshop floor'); m.rect(40, 300, 260, 500, '#3A3A40', grad=0.3, light=LT, rough=0); m.tag('a lathe'); m.rect(1050, 250, 1250, 500, '#6A4A30', rough=0); m.tag('a wooden cabinet'); m.poly(ell_pts(1150, 220, 60, 30, 0, 12), BRASS); m.tag('a brass lamp'); m.rect(400, 420, 500, 500, '#5A3A24', rough=0); m.tag('a fuel can'); m.rect(560, 460, 900, 500, '#8A847C', rough=0); m.tag('wooden planks'); wheel(m, 980, 430, 70, r); m.tag('a spare wheel'); m.poly(ell_pts(300, 520, 90, 20, 0, 14), '#2A2420', alpha=0.6); m.tag('an oil stain'); m.rect(150, 100, 350, 180, CREAM, rough=0); m.tag('a pinned-up drawing')
    s.layer('shop', m, 'MID', 0.55, (-110, 900))
    fr = []
    for k in range(3):
        L = new_layer(1000, 640, f'mw{k}', krita=True); motorwagen(L, 300, 600, 220, np.random.default_rng(7), spin=k * 0.17, smoke=0.4 + 0.3 * k); L.tag('the Benz Patent-Motorwagen'); fr.append(L)
    d = s.dur; s.frames(['mw0', 'mw1', 'mw2'], fr, 'HERO', 0.75, (40, 1080), ['the Benz Patent-Motorwagen'], schedule=[[round(t, 2), j % 3] for j, t in enumerate(np.arange(0, d, 0.1))], path=[[0, -40, 1100], [d, 160, 1100]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0); g.tag('a workbench, close'); [g.stroke([(x, 420), (x + 30, 300)], '#8A8A90', 10) for x in (200, 260, 1100)]; g.tag('tools, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SHOP_AT; s.grade = GRADE; s.save()

# ---- s04 medium: three wheels and one cylinder
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), '3 wheels')
    s.layer('bg', shop_bg(8), 'BG', 0.3, BGP, blur=4)
    s.layer('bench', bench_mid(9), 'MID', 0.5, (-110, 1250))
    fr = []
    for k in range(3):
        L = new_layer(1100, 900, f'w3{k}', krita=True); rr = np.random.default_rng(10); wheel(L, 300, 380, 240, rr, spin=k * 0.17); L.tag('wheel one'); wheel(L, 640, 380, 240, rr, spin=k * 0.17 + 0.1); L.tag('wheel two'); wheel(L, 940, 520, 140, rr, spin=k * 0.29); L.tag('wheel three'); L.rect(420, 700, 560, 860, '#4A4440', grad=0.4, light=LT, rough=0); L.rect(460, 650, 520, 700, BRASS, rough=0); L.tag('one cylinder'); fr.append(L)
    d = s.dur; s.frames(['w30', 'w31', 'w32'], fr, 'HERO', 0.75, (-10, 420), ['three wheels and one cylinder'], schedule=[[round(t, 2), j % 3] for j, t in enumerate(np.arange(0, d, 0.12))])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('bench edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = SHOP_AT; s.grade = GRADE; s.save()

# ---- s05 wide: less than one horsepower
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Under 1 hp')
    r = np.random.default_rng(11); b = new_layer(BGW, BGH, 'bg'); street(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'st'); crowd2(m, r, 0, 1300, 400, 2, 120, 200, key='#FFF4D8', haze='#8A847C', hats=['bowler', 'flatcap', 'none'], props=False); m.tag('curious onlookers')
    m.rect(60, 420, 120, 700, '#2A2420', rough=0); m.poly(ell_pts(90, 410, 40, 30, 0, 12), '#FFE8A0', alpha=0.9); m.tag('a gas street lamp'); m.rect(400, 600, 600, 640, '#E8E4DA', rough=0); m.tag('a kiosk'); m.rect(300, 640, 360, 700, '#5A3A24', rough=0); m.tag('a barrel'); m.poly(ell_pts(1100, 600, 60, 40, 0, 14), '#6A4A30'); m.tag('a dog'); m.rect(700, 560, 820, 700, '#3A3028', rough=0); m.tag('a handcart'); m.tag('a shop sign'); m.rect(900, 200, 1150, 260, '#2A5A3A', rough=0)
    m.rect(1220, 500, 1280, 700, '#4A3A2A', rough=0); m.tag('a shop doorway'); m.poly(ell_pts(700, 480, 40, 20, 0, 10), '#E8E4DA'); m.tag('a hanging sign')
    s.layer('st', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(1100, 760, f'hp{k}', krita=True); rr = np.random.default_rng(12); motorwagen(L, 300, 700, 220, rr, spin=k * 0.12, smoke=0.6); L.poly(ell_pts(900, 520, 110, 80, 0, 16), '#8A6A4A', grad=0.4, light=LT); L.poly(ell_pts(1000, 440, 40, 50, 0.3, 12), '#8A6A4A'); [L.stroke([(860 + j * 30, 580), (860 + j * 30, 700)], '#6A4A30', 14) for j in range(4)]; L.tag('a horse, easily faster'); fr.append(L)
    d = s.dur; s.frames(['hp0', 'hp1', 'hp2'], fr, 'HERO', 0.75, (40, 1040), ['the Motorwagen next to a horse'], schedule=[[round(t, 2), j % 3] for j, t in enumerate(np.arange(0, d, 0.14))])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#6A645C', rough=0); [g.poly(ell_pts(x, 430, 50, 20, 0, 10), '#5A544C') for x in (100, 400, 900, 1200)]; g.tag('cobbles, close'); g.rect(1100, 100, 1160, 420, '#2A2420', rough=0); g.tag('a lamp post, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = OUT_AT; s.grade = GRADE; s.save()

# ---- s06 medium: Bertha, 1888
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Bertha')
    r = np.random.default_rng(13); b = new_layer(BGW, BGH, 'bg'); fields(b, BGW, 1100, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'bertha1888', ['focus', 'smile', 'grin'], (1, -0.1), (20, 520), tag='Bertha Benz')
    m = new_layer(1300, 800, 'rd'); m.rect(-20, 300, 1320, 800, '#C8B898', rough=0); m.tag('the road'); m.poly(ell_pts(150, 300, 120, 160, 0, 14, 0.3, r), '#4A6A3A'); m.tag('a hedge'); m.rect(1000, 160, 1040, 300, '#F0E8D8', rough=0); m.tag('a milestone: Pforzheim'); m.poly(ell_pts(700, 330, 60, 14, 0, 10), '#A89878'); m.tag('a rut'); [m.poly(ell_pts(x, 320, 14, 14, 0, 10), '#E8C040') for x in (300, 340, 380)]; m.tag('wildflowers'); m.rect(500, 250, 600, 300, '#8A7A5A', rough=0); m.tag('a hay bale')
    s.layer('rd', m, 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('the carriage bench, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = OUT_AT; s.grade = GRADE; s.save()

# ---- s07 wide: the fuel line, cleared with a hatpin
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Hatpin')
    r = np.random.default_rng(14); b = new_layer(BGW, BGH, 'bg'); fields(b, BGW, 1000, BGH, r); b.rect(BGW * 0.7, 820, BGW * 0.85, 990, '#F0E4CC', rough=0); b.poly([(BGW * 0.68, 820), (BGW * 0.775, 740), (BGW * 0.87, 820)], '#A8442C', smooth=False); b.tag('a farmhouse'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'road'); road(m, 1300, 300, 1100, r); motorwagen(m, 400, 900, 170, r); m.tag('the stalled Motorwagen'); m.rect(1000, 500, 1060, 560, '#F0E8D8', rough=0); m.tag('a milestone'); m.tag('a church spire far off'); m.poly([(1150, 300), (1170, 160), (1190, 300)], '#7A6A5A', smooth=False)
    s.layer('road', m, 'MID', 0.55, (-110, 700))
    fr = []
    for k in range(3):
        L = new_layer(800, 600, f'hpn{k}', krita=True); L.stroke([(60, 300), (740, 300)], '#5A5450', 40); L.stroke([(60, 300), (740, 300)], '#8A847C', 20); L.tag('the blocked fuel line')
        L.stroke([(200 + 120 * k, 220), (420 + 120 * k, 300)], '#C8C4BC', 8); L.poly(ell_pts(200 + 120 * k, 220, 26, 26, 0, 14), '#C9302C', grad=0.4, light=LT); L.tag('Bertha\'s hatpin')
        L.poly(ell_pts(250 + 120 * k, 160, 80, 50, 0.4, 14), '#F0C4A4', grad=0.3, light=LT); L.rect(160 + 120 * k, 60, 330 + 120 * k, 140, '#3A2A4A', rough=0); L.tag('her gloved hand'); fr.append(L)
    d = s.dur; s.frames(['hpn0', 'hpn1', 'hpn2'], fr, 'HERO', 0.75, (140, 1150), ['Bertha\'s hatpin'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 400, 140, 220, 0, 14, 0.3, r), '#4A6A3A') for x in (60, 1240)]; g.tag('roadside bushes, close'); g.rect(-20, 520, 1320, 720, '#C8A848', rough=0); g.tag('wheat, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = OUT_AT; s.grade = GRADE; s.save()

# ---- s08 medium: a garter fixes the ignition wire
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Garter')
    r = np.random.default_rng(15); b = new_layer(BGW, BGH, 'bg'); fields(b, BGW, 1100, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'bertha1888', ['focus', 'surprise', 'grin'], (1, 0.1), (20, 520), tag='Bertha fixing the wiring',
                    props=lambda L, k: (L.stroke([(620, 1000), (980, 1000)], '#2A2420', 12), L.stroke([(760, 1000), (800 + 10 * k, 1000)], '#E89AB0', 26 if k else 0.1)))
    m = new_layer(1300, 800, 'car'); motorwagen(m, 300, 760, 200, r); m.tag('the Motorwagen at the roadside'); m.rect(900, 500, 1000, 600, '#5A3A24', rough=0); m.tag('a picnic basket'); m.poly(ell_pts(1150, 600, 60, 20, 0, 12), '#C8B898'); m.tag('a dusty patch')
    s.layer('car', m, 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#C8A848', rough=0, grad=0.3); g.tag('wheat, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = OUT_AT; s.grade = GRADE; s.save()

# ---- s09 wide: arriving at Pforzheim, it could really go somewhere
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Pforzheim')
    r = np.random.default_rng(16); b = new_layer(BGW, BGH, 'bg'); street(b, BGW, BGH, r); b.tag('the Pforzheim church tower'); b.rect(BGW * 0.45, 200, BGW * 0.55, 700, '#B8A890', rough=0); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'tw'); crowd2(m, r, 0, 1300, 380, 2, 120, 200, key='#FFF4D8', haze='#8A847C', hats=['bowler', 'flatcap', 'none'], props=False); m.tag('astonished townsfolk')
    pharmacy(m, 900, 700, 260, r); m.rect(60, 420, 120, 700, '#2A2420', rough=0); m.tag('a lamp post'); m.poly(ell_pts(200, 700, 60, 30, 0, 12), '#6A4A30'); m.tag('a dog barking'); m.rect(400, 640, 460, 700, '#5A3A24', rough=0); m.tag('a barrel'); m.tag('bunting'); [m.poly([(x, 180), (x + 20, 220), (x + 40, 180)], c, smooth=False) for x, c in zip(range(0, 1300, 60), ['#C9302C', '#F4D03A'] * 12)]
    m.rect(1220, 500, 1280, 700, '#4A3A2A', rough=0); m.tag('a shop doorway'); m.poly(ell_pts(700, 480, 40, 20, 0, 10), '#E8E4DA'); m.tag('a hanging sign')
    s.layer('tw', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(1000, 700, f'ar{k}', krita=True); motorwagen(L, 300, 650, 200, np.random.default_rng(17), spin=k * 0.17, smoke=0.6); L.tag('the Motorwagen arriving'); fr.append(L)
    d = s.dur; s.frames(['ar0', 'ar1', 'ar2'], fr, 'HERO', 0.75, (-200, 1080), ['the Motorwagen arriving'], schedule=[[round(t, 2), j % 3] for j, t in enumerate(np.arange(0, d, 0.1))], path=[[0, -300, 1100], [d, 160, 1100]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#6A645C', rough=0); [g.poly(ell_pts(x, 430, 50, 20, 0, 10), '#5A544C') for x in (100, 400, 900, 1200)]; g.tag('cobbles, close'); g.rect(1100, 100, 1160, 420, '#2A2420', rough=0); g.tag('a lamp post, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = OUT_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
