"""Huygens on Titan Short (14 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python t14f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j14')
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
rng = np.random.default_rng(2005)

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



from env_titan import *
from crowd2 import crowd2
SPACE_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#F4F0E8', opacity=0.35), dict(kind='shafts', count=2, color='#FFE8C8', opacity=0.08)]
HAZE_AT = [dict(kind='dust', count=90, box=[0, 0, 1080, 1920], color='#FFE0B0', opacity=0.4), dict(kind='leaves', count=40, box=[0, 0, 1080, 1920], color='#F4D8A8', opacity=0.3)]
ROOM_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#DDE8FF', opacity=0.25), dict(kind='shafts', count=2, color='#E8F0FF', opacity=0.1)]
GRADE = dict(contrast=1.06, lift=0.02)


def room_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); control_room(b, BGW, BGH, r); return b


def desk_mid(seed, name='desk'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); console(m, -20, 1320, 700, r, n=6)
    m.rect(200, 470, 300, 560, '#F4F0E8', rough=0); m.tag('coffee cups'); m.rect(700, 520, 860, 570, '#F8F4E8', rough=0); m.tag('printouts'); m.stroke([(1000, 560), (1100, 470)], '#1A1A1E', 4); m.tag('headset')
    return m


def descent_bg(seed, saturn_on=True):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); stars(b, BGW, BGH * 0.4, r)
    if saturn_on: saturn(b, BGW * 0.75, BGH * 0.18, 120, r)
    haze_layers(b, BGW, BGH * 0.35, BGH, r); return b


# ---- s01 wide: 14 Jan 2005, Huygens falls into Titan's haze
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Titan')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); stars(b, BGW, BGH, r); saturn(b, BGW * 0.78, BGH * 0.16, 150, r); b.tag('distant Sun'); b.ellipse(BGW * 0.1, BGH * 0.08, 14, 14, '#FFF4D8')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'titan'); titan_globe(m, 650, 1500, 1100, r); haze_layers(m, 1300, 900, 1300, r, n=4); m.tag('Titan\'s limb glowing'); m.tag('upper haze shell'); m.tag('Cassini, far above'); m.ellipse(150, 120, 10, 6, FOIL)
    m.tag('a tiny moon'); m.ellipse(1150, 250, 12, 12, '#C8C4BC'); m.tag('terminator shadow')
    s.layer('titan', m, 'MID', 0.55, (-110, 500))
    fr = []
    for k in range(3):
        L = new_layer(600, 600, f'huy{k}', krita=True); huygens(L, 300, 260, 150, np.random.default_rng(5), shield=True, glow=0.6 + 0.2 * k); L.tag('the Huygens probe, entering'); fr.append(L)
    d = s.dur; s.frames(['huy0', 'huy1', 'huy2'], fr, 'HERO', 0.75, (300, 500), ['the Huygens probe, entering'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 300, 560], [d, 330, 800]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 520, 260, 80, 0, 14, 0.2, r), HAZE_L, alpha=0.55) for x in (100, 650, 1200)]; g.tag('haze, close'); g.tag('glowing entry trail'); g.stroke([(560, 0), (600, 300)], '#FFC880', 10, alpha=0.4)
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=5)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a mission scientist watching, ESA Darmstadt
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Mission control')
    s.layer('bg', room_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'esasci', ['focus', 'worried', 'focus'], (1, 0.1), (20, 520), tag='a mission scientist watching')
    s.layer('desk', desk_mid(10), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s03 wide: seven years riding on Cassini
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('pan', D['s03'], 0.6), 'Seven years')
    r = np.random.default_rng(11); b = new_layer(BGW, BGH, 'bg'); stars(b, BGW, BGH, r, 260); saturn(b, BGW * 0.85, BGH * 0.1, 50, r); b.tag('a nebula'); b.poly(ell_pts(BGW * 0.2, BGH * 0.7, 300, 120, 0.3, 20), '#4A2A5A', alpha=0.3); b.tag('distant galaxies'); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(0, BGH), 14, 5, r.uniform(0, 3), 10), '#BFC8F4', alpha=0.5) for _ in range(6)]; s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'route'); m.poly(ell_pts(150, 1150, 60, 60, 0, 24), '#3A6AC8', grad=0.5, light=LT); m.tag('Earth'); m.poly(ell_pts(420, 1000, 40, 40, 0, 20), '#E8D8A8', grad=0.5, light=LT); m.tag('Venus')
    m.poly(ell_pts(900, 300, 110, 110, 0, 30), '#D8B08A', grad=0.5, light=LT); [m.poly(ell_pts(900, 260 + k * 30, 104, 8, 0, 18), '#B8805A', alpha=0.6) for k in range(3)]; m.tag('Jupiter flyby')
    [m.ellipse(150 + t * 1000, 1150 - t * 1000 + 300 * np.sin(t * 3.14), 4, 4, '#F4F0E8', alpha=0.7) for t in np.linspace(0, 1, 40)]; m.tag('the looping route'); m.tag('asteroid belt'); [m.ellipse(r.uniform(500, 1300), r.uniform(500, 800), 3, 3, '#8A8070') for _ in range(40)]
    m.tag('the Sun\'s glare'); m.poly(ell_pts(-40, 1300, 200, 200, 0, 20), '#FFF0C8', alpha=0.4); m.tag('a comet'); m.stroke([(1100, 1000), (1250, 900)], '#BFE0F4', 4, alpha=0.6); m.tag('Mars'); m.poly(ell_pts(600, 1100, 26, 26, 0, 16), '#C8603A', grad=0.5, light=LT); m.tag('the Moon'); m.ellipse(230, 1100, 14, 14, '#C8C4BC')
    s.layer('route', m, 'MID', 0.5, (-110, 400))
    h = new_layer(900, 900, 'cas', krita=True); cassini(h, 450, 300, 360, r); h.tag('Cassini carrying Huygens'); s.layer('cas', h, 'HERO', 0.75, (90, 700))
    g = new_layer(1300, 700, 'fg'); [g.ellipse(r.uniform(0, 1300), r.uniform(300, 700), r.uniform(10, 30), r.uniform(8, 20), '#5A5048') for _ in range(10)]; g.tag('passing rocks, close'); g.tag('dust grains')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=5)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s04 medium: two and a half hours under parachutes
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('crane_down', D['s04'], 0.6), 'Parachutes')
    s.layer('bg', descent_bg(12, saturn_on=False), 'BG', 0.3, BGP, blur=4)
    fr = []
    for k in range(3):
        L = new_layer(900, 1200, f'chu{k}', krita=True); parachute(L, 450, 300, 300, np.random.default_rng(13), sway=(k - 1) * 0.08); huygens(L, 450 + (k - 1) * 10, 850, 160, np.random.default_rng(14), shield=False); L.tag('Huygens under its parachute'); fr.append(L)
    d = s.dur; s.frames(['chu0', 'chu1', 'chu2', 'chu1'], fr + [fr[1]], 'HERO', 0.75, (90, 420), ['Huygens under its parachute'], schedule=[[0, 0], [d * 0.25, 1], [d * 0.5, 2], [d * 0.75, 1]])
    r = np.random.default_rng(15); m = new_layer(1300, 800, 'cloud'); haze_layers(m, 1300, 0, 800, r, n=4); m.tag('wind shear'); [m.stroke([(r.uniform(0, 1300), y), (r.uniform(0, 1300), y + 6)], '#FFF0D0', 3, alpha=0.5) for y in range(50, 800, 90)]; m.tag('methane cloud deck'); m.tag('falling haze particles'); m.ellipse(1100, 200, 60, 20, '#C8BCA8', alpha=0.8); m.tag('the falling heat shield'); m.stroke([(200, 300), (260, 120)], '#F4F0E8', 3, alpha=0.6); m.tag('the spent drogue chute')
    s.layer('cloud', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 420, 260, 90, 0, 14, 0.2, r), HAZE_D, alpha=0.8) for x in (200, 1100)]; g.tag('haze, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1120), blur=6)
    s.atmo = HAZE_AT; s.grade = GRADE; s.save()

# ---- s05 wide: touchdown, the farthest landing ever
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Touchdown')
    r = np.random.default_rng(16); b = new_layer(BGW, BGH, 'bg'); haze_layers(b, BGW, 0, BGH * 0.5, r, n=6); b.tag('low orange sky'); b.tag('distant hills of ice'); b.poly([(0, BGH * 0.5), (BGW * 0.3, BGH * 0.43), (BGW * 0.6, BGH * 0.47), (BGW, BGH * 0.42), (BGW, BGH * 0.5)], '#9A5A2A', alpha=0.7, smooth=False); b.tag('dim sunlight')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'plain'); titan_ground(m, 1300, 0, 1100, r); pebbles(m, 1300, 20, 1100, r, 50); m.tag('the parachute lying flat'); m.poly([(900, 200), (1250, 180), (1280, 260), (880, 280)], '#F4F0E8', alpha=0.85, smooth=False); m.tag('a dark lake shore'); m.rect(-20, 0, 400, 40, '#5A3418', rough=0); m.tag('scuff marks'); m.tag('drifting dust')
    s.layer('plain', m, 'MID', 0.6, (-110, 960))
    fr = []
    for k in range(3):
        L = new_layer(700, 600, f'land{k}', krita=True); huygens(L, 350, 400, 200, np.random.default_rng(17), shield=False)
        if k < 2: [L.poly(ell_pts(350 + dx, 470, 120 - k * 30, 40 - k * 10, 0, 12), '#E8B880', alpha=0.5 - k * 0.2) for dx in (-140, 140)]
        L.tag('Huygens, touched down'); fr.append(L)
    d = s.dur; s.frames(['land0', 'land1', 'land2'], fr, 'HERO', 0.75, (190, 820), ['Huygens, touched down'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.6, 2]])
    g = new_layer(1300, 700, 'fg'); pebbles(g, 1300, 400, 700, r, 12, big=True); g.tag('ice pebbles, close'); g.tag('orange grit')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = HAZE_AT; s.grade = GRADE; s.save()

# ---- s06 medium: its pictures: pebbles of water ice
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Pebbles')
    s.layer('bg', room_bg(18), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'esasci2', ['surprise', 'grin', 'smile'], (1, 0.1), (20, 520), tag='a scientist seeing the first picture',
                    props=lambda L, k: (L.rect(640, 820, 980, 1080, '#1A1E26', rough=0), L.rect(655, 835, 965, 1065, '#B8703A', rough=0), pebbles(L, 940, 900, 1050, np.random.default_rng(19), 10, x0=680)))
    s.layer('desk', desk_mid(20), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s07 wide: half the pictures never received
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.1), 'Half lost')
    s.layer('bg', room_bg(21), 'BG', 0.3, BGP)
    r = np.random.default_rng(22); m = new_layer(1300, 1000, 'room'); console(m, -20, 1320, 900, r, n=6); crowd2(m, r, 0, 1300, 700, 2, 120, 160, key='#BFD8FF', haze='#2A3448', hats=['none'], props=False)
    m.tag('the team at their desks'); m.tag('coffee cups'); m.rect(300, 760, 340, 790, '#F4F0E8', rough=0); m.tag('a phone'); m.rect(1000, 760, 1080, 790, '#1A1A1E', rough=0); m.tag('ring binders'); [m.rect(600 + k * 30, 740, 625 + k * 30, 790, c, rough=0) for k, c in enumerate(('#C9302C', '#1E4A8A', '#F4D03A'))]; m.tag('desk lamps'); [m.stroke([(x, 790), (x + 30, 700), (x + 60, 710)], '#3A3A44', 5) for x in (150, 850)]
    s.layer('room', m, 'MID', 0.6, (-110, 900))
    fr = []
    for k in range(3):
        L = new_layer(1000, 700, f'grid{k}', krita=True); image_grid(L, 40, 40, 960, 660, np.random.default_rng(23), lost=0.15 + k * 0.17); L.tag('half the pictures missing'); fr.append(L)
    d = s.dur; s.frames(['grid0', 'grid1', 'grid2'], fr, 'HERO', 0.75, (40, 280), ['half the pictures missing'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); g.rect(100, 300, 400, 420, '#1A1E26', rough=0); g.tag('a monitor, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=4)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s08 medium: only 350 of 700
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), '350 of 700')
    s.layer('bg', room_bg(24), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'esasci', ['worried', 'talk', 'worried'], (1, 0.1), (20, 520), mouths=[None, 0.5, None], tag='the scientist, disappointed')
    s.layer('desk', desk_mid(25), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s09 wide: still sitting there, on Titan
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Still there')
    r = np.random.default_rng(26); b = new_layer(BGW, BGH, 'bg'); haze_layers(b, BGW, 0, BGH * 0.5, r, n=6); b.tag('low orange sky'); b.tag('distant hills of ice'); b.poly([(0, BGH * 0.5), (BGW * 0.4, BGH * 0.44), (BGW, BGH * 0.46), (BGW, BGH * 0.5)], '#9A5A2A', alpha=0.7, smooth=False); b.tag('a faint glow of the Sun')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'plain'); titan_ground(m, 1300, 0, 1100, r); pebbles(m, 1300, 20, 1100, r, 60); drizzle(m, 1300, 600, r); m.tag('the old parachute, half buried'); m.poly([(100, 200), (420, 180), (440, 240), (80, 260)], '#D8CCB8', alpha=0.7, smooth=False); m.tag('a methane puddle'); m.poly(ell_pts(1000, 400, 160, 30, 0, 16), '#5A3A2A', alpha=0.7); m.tag('dust on the foil')
    s.layer('plain', m, 'MID', 0.6, (-110, 960))
    h = new_layer(700, 600, 'still', krita=True); huygens(h, 350, 400, 200, np.random.default_rng(27), shield=False); h.rect(150, 330, 550, 400, '#B8703A', alpha=0.25, rough=0); h.tag('Huygens, still on Titan'); s.layer('still', h, 'HERO', 0.75, (190, 820))
    g = new_layer(1300, 700, 'fg'); pebbles(g, 1300, 400, 700, r, 12, big=True); g.tag('ice pebbles, close'); g.tag('orange grit')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
    s.atmo = HAZE_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
