"""Ely lands on a ship Short (18 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python e18f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j18')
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
rng = np.random.default_rng(1911)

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



from env_ely import *
from rig2 import figure
from crowd2 import crowd2
import crowd2 as C2
BAY_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#F4F8FA', opacity=0.3), dict(kind='birds', count=6, box=[0, 100, 1080, 700], color='#F4F4F0', opacity=0.8)]
DECK_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFF4D8', opacity=0.3), dict(kind='shafts', count=3, color='#FFF0D0', opacity=0.12)]
GRADE = dict(contrast=1.05, lift=0.02)
SAILORS = ['#F4F2EC', '#E8E8E0', '#1E2A4A', '#F4F2EC']


def scrowd(L, r, *a, **k):
    o = C2.COATS; C2.COATS = SAILORS; crowd2(L, r, *a, **k); C2.COATS = o


def bay_bg(seed, ships=True):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, 1200, r); hills(b, BGW, 1200, r); bay(b, BGW, 1200, BGH, r)
    if ships: [cruiser(b, x, 1260, 70, r, platform=False) for x in (200, 1100)]; b.tag('the Pacific Fleet at anchor')
    return b


def deck_mid(seed, name='deck'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); platform(m, 1300, 300, 800, r); ropes(m, 1300, 340, 760, r, 8)
    m.tag('a coil of spare rope'); m.poly(ell_pts(1150, 300, 60, 20, 0, 12), '#C8B888'); m.tag('a fire bucket'); m.rect(150, 240, 210, 300, '#C9302C', rough=0)
    return m


# ---- s01 wide: 18 Jan 1911, Ely flies out over the bay
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'San Francisco Bay')
    s.layer('bg', bay_bg(2), 'BG', 0.3, BGP)
    r = np.random.default_rng(3); m = new_layer(1300, 1100, 'bay'); bay(m, 1300, 300, 1100, r); cruiser(m, 700, 700, 300, r); m.tag('tugs and launches'); [m.poly(ell_pts(x, 820, 40, 10, 0, 10), '#3A3A40') for x in (200, 1100)]; m.tag('steam from the funnels'); [m.poly(ell_pts(650 + k * 66, 480 - k * 10, 30, 20, 0, 10), '#E8E8E4', alpha=0.5) for k in range(4)]
    m.tag('spectator boats'); [m.poly([(x - 30, 900), (x + 30, 900), (x + 20, 920), (x - 20, 920)], '#8A5A34', smooth=False) for x in (350, 950, 1150)]; m.tag('gulls')
    s.layer('bay', m, 'MID', 0.55, (-110, 860))
    fr = []
    for k in range(3):
        L = new_layer(900, 500, f'pln{k}', krita=True); biplane(L, 450, 250, 380, np.random.default_rng(4), prop=k * 1.2, bank=0.05); L.tag('Eugene Ely\'s Curtiss biplane'); fr.append(L)
    d = s.dur; s.frames(['pln0', 'pln1', 'pln2'], fr, 'HERO', 0.75, (90, 400), ['Eugene Ely\'s Curtiss biplane'], schedule=[[round(t, 2), k % 3] for k, t in enumerate(np.arange(0, d, 0.12))], path=[[0, 40, 360], [d, 160, 460]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A6A44', rough=0, grad=0.3); g.tag('a pier, close'); [g.rect(x, 380, x + 30, 700, '#5A4228', rough=0) for x in (100, 1150)]; g.tag('pilings')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = BAY_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Eugene Ely, pilot
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Eugene Ely')
    r = np.random.default_rng(5); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, BGH, r); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(0, BGH), 200, 50, 0, 14), '#F4F4F0', alpha=0.4) for _ in range(6)]; b.tag('high cloud'); b.tag('the bay far below'); b.rect(0, BGH * 0.8, BGW, BGH, BAY, rough=0); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'ely', ['focus', 'focus', 'smile'], (1, 0.1), (20, 520), tag='pilot Eugene Ely, 24',
                    props=lambda L, k: ([L.ellipse(500 + d * 80, 300, 56, 40, '#3A3A40') for d in (-1, 1)], [L.ellipse(500 + d * 80, 300, 40, 28, '#8AB0C8', alpha=0.8) for d in (-1, 1)], L.stroke([(420, 300), (580, 300)], '#3A3A40', 10)))
    m = new_layer(1300, 800, 'wing'); m.rect(-20, 300, 1320, 380, '#F2E8D0', rough=0); m.tag('the lower wing'); [m.stroke([(x, 300), (x, 0)], '#3A3028', 6) for x in (100, 1200)]; m.tag('struts'); m.stroke([(100, 0), (1200, 300)], '#5A5A60', 2); m.tag('bracing wires'); m.rect(560, 380, 740, 520, '#3A3A40', rough=0); m.tag('the engine'); m.tag('bicycle inner tubes as a life vest'); [m.poly(ell_pts(300, 420 + k * 40, 80, 14, 0, 12), '#2A2A2E') for k in range(2)]; m.tag('control wheel'); m.ellipse(900, 450, 60, 60, '#2A2A2E')
    s.layer('wing', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(960, 700), (1060, 0)], '#3A3028', 14); g.tag('a strut, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=6)
    s.atmo = BAY_AT; s.grade = GRADE; s.save()

# ---- s03 wide: USS Pennsylvania with a platform on its stern
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], -0.4), 'USS Pennsylvania')
    s.layer('bg', bay_bg(6), 'BG', 0.3, BGP)
    r = np.random.default_rng(7); m = new_layer(1300, 1100, 'bay'); bay(m, 1300, 200, 1100, r); m.tag('a launch'); m.poly(ell_pts(200, 900, 60, 14, 0, 10), '#3A3A40'); m.tag('a second cruiser'); cruiser(m, 1150, 400, 120, r, platform=False); m.tag('gulls'); [m.stroke([(x - 14, 300), (x, 294), (x + 14, 300)], '#F4F4F0', 4) for x in (400, 460, 900)]; m.tag('buoys'); [m.ellipse(x, 800, 14, 14, '#C9302C') for x in (500, 1000)]; m.tag('wake')
    s.layer('bay', m, 'MID', 0.55, (-110, 860))
    h = new_layer(1100, 600, 'cru', krita=True); cruiser(h, 640, 500, 380, np.random.default_rng(8)); scrowd(h, np.random.default_rng(9), 200, 900, 400, 1, 30, 34, key='#F4F4F0', haze='#5A7A8A', hats=['none'], props=False); h.tag('USS Pennsylvania, sailors at the rails')
    s.layer('cru', h, 'HERO', 0.75, (-10, 900))
    g = new_layer(1300, 700, 'fg'); bay(g, 1300, 420, 700, r); g.tag('chop, close'); g.tag('spray')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = BAY_AT; s.grade = GRADE; s.save()

# ---- s04 medium: 130 feet long, 32 wide
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), '130 feet')
    s.layer('bg', bay_bg(10), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'pond', ['talk', 'focus', 'talk'], (-1, 0.1), (20, 520), mouths=[0.5, None, 0.6], tag='Captain Charles Pond of the Pennsylvania')
    s.layer('deck', deck_mid(11), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#E8E8E0', rough=0, grad=0.3); g.tag('guard rail, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = DECK_AT; s.grade = GRADE; s.save()

# ---- s05 wide: 21 ropes with sandbags
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('crane_down', D['s05'], 0.8), '21 ropes')
    s.layer('bg', bay_bg(12), 'BG', 0.3, BGP)
    r = np.random.default_rng(13); m = new_layer(1300, 1100, 'plat'); platform(m, 1300, 200, 1100, r); m.rect(300, 180, 1000, 300, CANVAS, rough=0); m.tag('the canvas crash barrier'); scrowd(m, r, 0, 1300, 150, 1, 70, 80, key='#F4F4F0', haze='#5A7A8A', hats=['none'], props=False); m.tag('sailors waiting'); m.tag('the funnels behind'); [m.rect(400 + k * 160, -200, 460 + k * 160, 120, BUFF, rough=0) for k in range(4)]; m.tag('a signal flag'); m.rect(100, 20, 160, 60, '#C9302C', rough=0); m.tag('a photographer with a tripod'); m.stroke([(1150, 300), (1120, 200), (1180, 200), (1150, 300)], '#3A3028', 4); m.rect(1130, 170, 1170, 200, '#1A1A1E', rough=0)
    s.layer('plat', m, 'MID', 0.6, (-110, 800))
    h = new_layer(1000, 900, 'ropes', krita=True); ropes(h, 1000, 60, 860, np.random.default_rng(14), 21); s.layer('ropes', h, 'HERO', 0.75, (40, 950))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, '#E8E8E0', rough=0); g.tag('stern rail, close'); g.poly(ell_pts(150, 450, 70, 40, 0, 12), SAND); g.tag('a sandbag, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = DECK_AT; s.grade = GRADE; s.save()

# ---- s06 medium: hooks caught the ropes
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.3), 'Caught')
    s.layer('bg', bay_bg(15), 'BG', 0.3, BGP, blur=5)
    fr = []
    for k in range(3):
        L = new_layer(900, 900, f'hook{k}', krita=True); tailhook(L, 450, 450 + k * 30, 380, np.random.default_rng(16), caught=k * 0.5); L.ellipse(450 - 300, 520, 70, 70, '#1A1A1E'); L.ellipse(450 - 300, 520, 26, 26, '#8A8A90'); L.tag('a hook catching a rope'); fr.append(L)
    d = s.dur; s.frames(['hook0', 'hook1', 'hook2'], fr, 'HERO', 0.75, (90, 420), ['a hook catching a rope'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.55, 2]])
    s.layer('deck', deck_mid(17), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, PINE_D, rough=0, grad=0.3); g.tag('planks, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = DECK_AT; s.grade = GRADE; s.save()

# ---- s07 wide: the first landing on a ship
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.1), 'First landing')
    s.layer('bg', bay_bg(18), 'BG', 0.3, BGP)
    r = np.random.default_rng(19); m = new_layer(1300, 1100, 'plat'); platform(m, 1300, 300, 1100, r); ropes(m, 1300, 320, 900, r, 10, sag=0.5); scrowd(m, r, 0, 1300, 260, 2, 90, 120, key='#F4F4F0', haze='#5A7A8A', hats=['none'], props=False); m.tag('sailors rushing to cheer'); m.tag('caps thrown in the air'); m.tag('a newsreel camera'); m.rect(1100, 220, 1180, 280, '#1A1A1E', rough=0); m.stroke([(1140, 280), (1120, 380)], '#3A3028', 4); [m.poly(ell_pts(r.uniform(0, 1300), r.uniform(0, 200), 20, 8, 0, 8), '#F4F4F0') for _ in range(6)]
    s.layer('plat', m, 'MID', 0.6, (-110, 800))
    h = new_layer(1000, 600, 'land', krita=True); biplane(h, 500, 300, 420, np.random.default_rng(20), prop=0.4); figure(h, 520, 300, 120, 'ely', 'point', facing=1, rng=np.random.default_rng(21)); h.tag('Ely\'s plane, stopped on the deck'); s.layer('land', h, 'HERO', 0.75, (40, 1040))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, '#E8E8E0', rough=0); g.tag('stern rail, close'); g.poly(ell_pts(1150, 450, 70, 40, 0, 12), SAND); g.tag('a sandbag, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = DECK_AT; s.grade = GRADE; s.save()

# ---- s08 medium: two months earlier, the first takeoff from a ship
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'First takeoff')
    r = np.random.default_rng(22); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, 1100, r); b.rect(0, 1100, BGW, BGH, '#4A5A60', rough=0); cruiser(b, BGW * 0.5, 1300, 300, r, platform=False); b.tag('USS Birmingham, Hampton Roads, November 1910'); b.poly([(BGW * 0.2, 1200), (BGW * 0.55, 1200), (BGW * 0.6, 1220), (BGW * 0.2, 1230)], PINE, smooth=False); b.tag('a ramp over her bow')
    s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'ely', ['grin', 'talk', 'grin'], (1, -0.1), (20, 520), mouths=[None, 0.6, None], tag='Ely, already famous')
    s.layer('deck', deck_mid(23), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#E8E8E0', rough=0, grad=0.3); g.tag('guard rail, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = BAY_AT; s.grade = GRADE; s.save()

# ---- s09 wide: carriers still use the same idea
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Carrier')
    r = np.random.default_rng(24); b = new_layer(BGW, BGH, 'bg'); bsky(b, BGW, 1000, r); b.rect(0, 1000, BGW, BGH, '#3A5A6A', rough=0); b.tag('open ocean'); b.tag('a destroyer escort'); cruiser(b, BGW * 0.2, 1040, 60, r, platform=False); b.tag('a helicopter'); b.poly(ell_pts(BGW * 0.7, 400, 30, 12, 0, 10), '#3A3A40')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'deck'); carrier(m, 1300, 300, 1100, r); m.tag('deck crew in coloured jerseys'); [figure(m, x, 520 + (k % 2) * 60, 140, 'sailor', 'point' if k % 2 else 'stand', facing=1, rng=np.random.default_rng(30 + k)) for k, x in enumerate((100, 220, 1000, 1150))]; m.tag('parked jets'); [jet(m, x, 360, 80, r, hook=0) for x in (900, 1100)]; m.tag('tie-down chains')
    s.layer('deck', m, 'MID', 0.6, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(900, 500, f'jet{k}', krita=True); jet(L, 450, 220 + k * 30, 300, np.random.default_rng(25)); L.stroke([(0, 400), (450 - 260 - 90 * k * 0.3, 300 + k * 30), (900, 400)], '#1A1A1E', 6); L.tag('a jet catching the wire'); fr.append(L)
    d = s.dur; s.frames(['jet0', 'jet1', 'jet2'], fr, 'HERO', 0.75, (90, 1000), ['a jet catching the wire'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 40, 980], [d, 160, 1020]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, '#3A4048', rough=0); g.tag('deck edge, close'); g.stroke([(-20, 470), (1320, 460)], '#F4D03A', 10); g.tag('safety line')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = DECK_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
