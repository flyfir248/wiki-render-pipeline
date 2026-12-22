"""Hera at the DART asteroid Short (28 Jan, current event), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python h28f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j28')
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
rng = np.random.default_rng(2026)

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



from env_hera import *
from env_titan import control_room, console
SPACE_AT = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#F4F0E8', opacity=0.35), dict(kind='shafts', count=2, color='#FFF0D8', opacity=0.08)]
ROOM_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#DDE8FF', opacity=0.25), dict(kind='shafts', count=2, color='#E8F0FF', opacity=0.1)]
GRADE = dict(contrast=1.07, lift=0.02)
FG2 = lambda g: (g.rect(-20, 560, 1320, 720, '#2A2620', rough=0), g.tag('a dark boulder edge, close'))


def space_bg(seed, n=240):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); stars(b, BGW, BGH, r, n); b.ellipse(BGW * 0.12, BGH * 0.08, 14, 14, '#FFF4D8'); b.tag('the distant Sun'); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(0, BGH), 14, 5, r.uniform(0, 3), 10), '#BFC8F4', alpha=0.5) for _ in range(6)]; b.tag('distant galaxies'); b.poly(ell_pts(BGW * 0.3, BGH * 0.75, 300, 100, 0.3, 20), '#3A2A5A', alpha=0.3); b.tag('a nebula'); return b


def room_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); control_room(b, BGW, BGH, r); return b


def desk_mid(seed, name='desk', img=None):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); console(m, -20, 1320, 700, r, n=6)
    m.rect(200, 470, 300, 560, '#F4F0E8', rough=0); m.tag('coffee cups'); m.rect(700, 520, 860, 570, '#F8F4E8', rough=0); m.tag('printouts'); m.poly(ell_pts(1050, 540, 40, 30, 0.3, 12, 0.3, r), ROCK); m.tag('a 3D-printed asteroid model'); m.rect(420, 560, 560, 600, '#1E3A6A', rough=0); m.tag('an ESA mission badge')
    return m


def pair_mid(seed, big=(900, 700, 420), small=(250, 300, 110), crater=1.0, orbit=True):
    r = np.random.default_rng(seed); m = new_layer(1300, 1300, 'pair'); didymos(m, *big, r)
    if orbit: [m.ellipse(big[0] + 700 * np.cos(t), big[1] + 260 * np.sin(t), 3, 3, '#F4D03A', alpha=0.8) for t in np.linspace(0, 6.28, 50)]; m.tag("Dimorphos's orbit")
    dimorphos(m, *small, r, crater=crater); m.poly(ell_pts(small[0] + 160, small[1] + 260, 18, 12, 0.4, 9, 0.3, r), ROCK_D); m.tag('a drifting rock'); m.poly(ell_pts(1200, 1200, 26, 16, 0.3, 9, 0.3, r), '#6A5E50'); m.tag('a loose boulder')
    return m


# ---- s01 wide: 2022, DART closing in
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.12), 'DART')
    s.layer('bg', space_bg(2), 'BG', 0.3, BGP)
    s.layer('pair', pair_mid(3, crater=0.0), 'MID', 0.55, (-110, 300))
    fr = []
    for k in range(3):
        L = new_layer(900, 500, f'dt{k}', krita=True); dart(L, 450, 250, 280, np.random.default_rng(4)); L.poly(ell_pts(450 - 60 * k, 250, 30 + 10 * k, 8, 0, 10), '#BFD8FF', alpha=0.4); L.tag('DART on its way'); fr.append(L)
    d = s.dur; s.frames(['dt0', 'dt1', 'dt2'], fr, 'HERO', 0.75, (100, 1150), ['DART on its way'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 40, 1250], [d, 140, 1080]])
    r = np.random.default_rng(5); g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 600), 22, 14, 0, 10), '#5A5048') for _ in range(8)]; g.tag('space dust, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s02 medium: the team, on purpose
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'On purpose')
    s.layer('bg', room_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'apl_eng', ['focus', 'surprise', 'grin'], (1, -0.1), (20, 520), tag='a DART engineer watching the last images')
    s.layer('desk', desk_mid(10), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s03 wide: it hit Dimorphos at 6 km a second
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.2), 'Impact')
    s.layer('bg', space_bg(11), 'BG', 0.3, BGP)
    r = np.random.default_rng(12); m = new_layer(1300, 1300, 'tgt'); didymos(m, 1150, 1150, 300, r); m.poly(ell_pts(200, 200, 26, 16, 0.3, 9, 0.3, r), '#6A5E50'); m.tag('a loose boulder'); m.poly(ell_pts(300, 1100, 20, 14, 0.3, 9, 0.3, r), ROCK_D); m.tag('a drifting rock'); [m.ellipse(r.uniform(0, 1300), r.uniform(0, 1300), 3, 3, ROCK_L) for _ in range(20)]; m.tag('fine dust'); m.poly(ell_pts(1000, 300, 40, 40, 0, 18), '#2A6AC8', grad=0.5, light=LT); m.tag('Earth, 11 million km away'); m.poly(ell_pts(600, 200, 30, 20, 0.4, 9, 0.3, r), '#6A5E50'); m.tag('another boulder')
    s.layer('tgt', m, 'MID', 0.5, (-110, 400))
    fr = []
    for k in range(3):
        L = new_layer(900, 900, f'im{k}', krita=True); rr = np.random.default_rng(13); dimorphos(L, 450, 450, 320, rr, crater=0.0 if k == 0 else 1.0)
        if k == 0: dart(L, 120, 300, 90, rr); L.tag('DART, seconds away')
        else: impact(L, 330, 450, 120, np.random.default_rng(14), k=0.6 + 0.4 * (k - 1)); L.tag('the moment of impact')
        fr.append(L)
    d = s.dur; s.frames(['im0', 'im1', 'im2'], fr, 'HERO', 0.75, (90, 560), ['Dimorphos, struck at 6 km a second'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.38, 2]])
    g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 600), 24, 14, 0, 10), '#6A5E50') for _ in range(10)]; g.tag('flying debris, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s04 medium: could we push an asteroid off course?
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'The question')
    s.layer('bg', room_bg(15), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'esa_sci', ['focus', 'talk', 'smile'], (1, 0.1), (20, 520), mouths=[None, 0.6, None], tag='a planetary defence scientist',
                    props=lambda L, k: (L.rect(640, 820, 980, 1080, '#1A1E26', rough=0), L.rect(655, 835, 965, 1065, SPACE, rough=0), earth(L, 900, 1000, 50, np.random.default_rng(16)), L.poly(ell_pts(700, 880, 16, 12, 0.3, 9), ROCK), L.stroke([(716, 890), (760 + 30 * k, 920 - 30 * k)], '#F4D03A', 4)))
    s.layer('desk', desk_mid(17), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s05 wide: orbit 33 minutes shorter
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('pull', D['s05'], 1.12), '33 minutes')
    s.layer('bg', space_bg(18), 'BG', 0.3, BGP)
    r = np.random.default_rng(19); m = new_layer(1300, 1300, 'orb'); didymos(m, 650, 650, 300, r)
    [m.ellipse(650 + 560 * np.cos(t), 650 + 230 * np.sin(t), 3, 3, '#8A8A90', alpha=0.7) for t in np.linspace(0, 6.28, 60)]; m.tag('the old orbit, 11 h 55 min')
    [m.ellipse(650 + 500 * np.cos(t), 650 + 205 * np.sin(t), 4, 4, '#F4D03A') for t in np.linspace(0, 6.28, 60)]; m.tag('the new orbit, 11 h 22 min')
    m.poly(ell_pts(200, 200, 22, 14, 0.3, 9, 0.3, r), '#6A5E50'); m.tag('a loose boulder'); m.poly(ell_pts(1150, 1150, 18, 12, 0.3, 9, 0.3, r), ROCK_D); m.tag('a drifting rock')
    s.layer('orb', m, 'MID', 0.55, (-110, 300))
    fr = []
    for k in range(2):
        L = new_layer(400, 400, f'dm{k}', krita=True); dimorphos(L, 200, 200, 110 + 4 * k, np.random.default_rng(20), crater=1.0); L.tag('Dimorphos, orbiting faster'); fr.append(L)
    d = s.dur; pth = [[round(d * j / 12, 2), round(-110 + 650 + 500 * np.cos(2.6 - j * 0.45) - 200 + 120, 1), round(300 + 650 + 205 * np.sin(2.6 - j * 0.45) - 200 - 190, 1)] for j in range(13)]
    s.frames(['dm0', 'dm1'], fr, 'HERO', 0.75, (pth[0][1], pth[0][2]), ['Dimorphos, orbiting faster'], schedule=[[0, 0], [d * 0.5, 1]], path=pth)
    g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 600), 22, 14, 0, 10), '#5A5048') for _ in range(8)]; g.tag('dust, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s06 medium: Hera arrives
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Hera')
    s.layer('bg', space_bg(21), 'BG', 0.3, BGP, blur=3)
    r = np.random.default_rng(22); m = new_layer(1300, 800, 'ast'); didymos(m, 950, 700, 380, r); dimorphos(m, 200, 260, 90, r, crater=1.0); m.poly(ell_pts(600, 200, 16, 10, 0.3, 9, 0.3, r), ROCK_D); m.tag('a drifting rock')
    s.layer('ast', m, 'MID', 0.5, (-110, 1150))
    fr = []
    for k in range(3):
        L = new_layer(900, 600, f'hr{k}', krita=True); hera(L, 450, 300, 320, np.random.default_rng(23), flash=[0, 0.6, 0][k]); L.tag("ESA's Hera arriving"); fr.append(L)
    d = s.dur; s.frames(['hr0', 'hr1', 'hr2'], fr, 'HERO', 0.75, (90, 480), ["ESA's Hera arriving"], schedule=[[0, 0], [d * 0.45, 1], [d * 0.55, 2]], path=[[0, 40, 420], [d, 110, 500]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(r.uniform(100, 1200), r.uniform(300, 700), 18, 12, 0, 10), '#5A5048') for _ in range(8)]; g.tag('dust grains, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=5)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s07 wide: as close as 13 km, photographing the crater
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Crater')
    s.layer('bg', space_bg(24), 'BG', 0.3, BGP)
    r = np.random.default_rng(25); m = new_layer(1300, 1300, 'dm'); dimorphos(m, 650, 950, 560, r, crater=1.0); m.tag('the crater rim'); m.poly(ell_pts(480, 950, 230, 30, 0.2, 16), ROCK_L, alpha=0.5); m.tag('Didymos behind'); didymos(m, 1150, 200, 160, r); m.tag('a 13 km flyby arc'); [m.ellipse(100 + t * 1100, 500 - 260 * np.sin(t * 3.14), 3, 3, '#F4D03A') for t in np.linspace(0, 1, 30)]
    s.layer('dm', m, 'MID', 0.55, (-110, 700))
    fr = []
    for k in range(3):
        L = new_layer(800, 560, f'hc{k}', krita=True); hera(L, 400, 280, 220, np.random.default_rng(26), flash=[0, 1, 0.3][k]); L.tag('Hera photographing the crater'); fr.append(L)
    d = s.dur; s.frames(['hc0', 'hc1', 'hc2'], fr, 'HERO', 0.75, (140, 300), ['Hera photographing the crater'], schedule=[[round(t, 2), [0, 1, 2, 0][j % 4]] for j, t in enumerate(np.arange(0, d, 0.5))], path=[[0, 60, 320], [d, 300, 260]])
    g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 600), 30, 18, 0, 10), '#4A4238') for _ in range(8)]; g.tag('boulders, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s08 medium: two shoebox satellites, one will try to land
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'CubeSats')
    s.layer('bg', space_bg(27), 'BG', 0.3, BGP, blur=3)
    r = np.random.default_rng(28); m = new_layer(1300, 800, 'dm'); dimorphos(m, 650, 900, 600, r, crater=1.0); m.tag('the landing zone'); m.poly(ell_pts(1150, 300, 30, 20, 0.4, 9, 0.3, r), ROCK_D); m.tag('a drifting rock'); m.poly(ell_pts(150, 250, 60, 40, 0.3, 12, 0.3, r), '#6A5E50'); m.tag('a boulder on the rim'); m.poly(ell_pts(900, 200, 24, 16, 0, 10), '#2A6AC8'); m.tag('distant Earth')
    s.layer('dm', m, 'MID', 0.5, (-110, 820))
    fr = []
    for k in range(3):
        L = new_layer(1000, 700, f'cs{k}', krita=True); rr = np.random.default_rng(29); hera(L, 220, 200, 200, rr); cubesat(L, 380 + 180 * k, 300 + 80 * k, 90, rr); L.tag('Milani, a CubeSat'); cubesat(L, 360 + 140 * k, 160 + 120 * k, 90, rr, '#E8C860'); L.tag('Juventas, the would-be lander'); fr.append(L)
    d = s.dur; s.frames(['cs0', 'cs1', 'cs2'], fr, 'HERO', 0.75, (40, 400), ['two CubeSats heading out'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#3A342C', rough=0); [g.poly(ell_pts(x, 400, 150, 60, 0, 14), '#4A4238') for x in (150, 650, 1150)]; g.tag('rubble, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=5)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s09 wide: practice for a real asteroid
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Practice')
    s.layer('bg', space_bg(30, 280), 'BG', 0.3, BGP)
    r = np.random.default_rng(31); m = new_layer(1300, 1300, 'e'); earth(m, 650, 1150, 380, r); m.poly(ell_pts(650, 1150, 400, 400, 0, 40), '#8AB0E0', alpha=0.2); m.tag('the thin blue atmosphere'); planet(m, 1150, 300, 50, '#C8C4BC', r); m.tag('the Moon'); [m.ellipse(150 + t * 600, 150 + t * 500, 3, 3, '#C9302C', alpha=0.7) for t in np.linspace(0, 1, 20)]; m.tag('the old, dangerous path'); [m.ellipse(750 + t * 500, 650 - t * 500, 3, 3, '#F4D03A') for t in np.linspace(0, 1, 20)]; m.tag('the nudged path, a safe miss'); m.rect(300, 900, 340, 930, '#E8E4DA', rough=0); m.tag('satellites in orbit'); m.poly(ell_pts(150, 300, 40, 28, 0.4, 10, 0.3, r), '#6A5E50'); m.tag('another asteroid'); m.rect(900, 1000, 940, 1030, '#E8E4DA', rough=0); m.tag('a space telescope watching'); m.poly(ell_pts(1150, 700, 20, 20, 0, 10), '#C8603A'); m.tag('Mars, far off')
    s.layer('e', m, 'MID', 0.55, (-110, 500))
    fr = []
    for k in range(3):
        L = new_layer(500, 500, f'as{k}', krita=True); rr = np.random.default_rng(32); L.poly(ell_pts(250, 250, 150, 110, 0.4 + 0.2 * k, 18, 0.15, rr), ROCK, grad=0.55, light=LT); boulders(L, 250, 250, 140, 100, rr, 18); L.tag('an asteroid, nudged aside'); fr.append(L)
    d = s.dur; s.frames(['as0', 'as1', 'as2'], fr, 'HERO', 0.75, (520, 600), ['an asteroid, nudged aside'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 420, 700], [d, 760, 260]])
    g = new_layer(1300, 700, 'fg'); FG2(g); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 600), 22, 14, 0, 10), '#5A5048') for _ in range(8)]; g.tag('space dust, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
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
