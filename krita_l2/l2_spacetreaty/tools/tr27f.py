"""Outer Space Treaty Short (27 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python tr27f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j27')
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



from env_treaty import *
from crowd2 import crowd2
import crowd2 as C2
C2.COATS = ['#2A2E3A', '#3A3A44', '#1E2230', '#4A4038', '#2A2A30']
HALL_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE8C0', opacity=0.3), dict(kind='shafts', count=3, color='#FFF0D0', opacity=0.12)]
SPACE_AT = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#F4F0E8', opacity=0.35), dict(kind='shafts', count=2, color='#FFF0D8', opacity=0.08)]
GRADE = dict(contrast=1.06, lift=0.02)


def space_bg(seed, n=240):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); stars(b, BGW, BGH, r, n); b.ellipse(BGW * 0.1, BGH * 0.1, 12, 12, '#FFF4D8'); b.tag('the distant Sun'); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(0, BGH), 14, 5, r.uniform(0, 3), 10), '#BFC8F4', alpha=0.5) for _ in range(6)]; b.tag('distant galaxies'); b.poly(ell_pts(BGW * 0.3, BGH * 0.75, 300, 100, 0.3, 20), '#4A2A5A', alpha=0.3); b.tag('a nebula'); return b


def hall_bg(seed=3):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); hall(b, BGW, BGH, r); return b


# ---- s01 wide: 27 Jan 1967, the signing (three cities at once)
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.12), 'Signing')
    s.layer('bg', hall_bg(), 'BG', 0.3, BGP)
    r = np.random.default_rng(4); m = new_layer(1300, 1100, 'tbl'); crowd2(m, r, 0, 1300, 380, 3, 110, 190, key='#FFE8C0', haze='#5A3A24', hats=['none'], props=False); m.tag('diplomats and officials watching')
    table(m, 60, 1240, 560, r); m.tag('press cameras'); [m.rect(x, 380, x + 70, 440, '#1A1A1E', rough=0) for x in (40, 1180)]; [m.stroke([(x + 35, 440), (x + 35, 560)], '#3A3A40', 4) for x in (40, 1180)]; m.tag('a newsreel camera on a tripod'); m.rect(600, 500, 700, 540, '#3A3A44', rough=0); m.tag('microphones'); [m.stroke([(x, 560), (x, 500)], '#2A2A30', 3) for x in (500, 800)]
    m.tag('three clocks: Washington, London, Moscow'); [(m.poly(ell_pts(x, 120, 44, 44, 0, 20), '#F4F2EC'), m.stroke([(x, 120), (x, 92)], '#1A1A1E', 3), m.stroke([(x, 120), (x + 20, 120)], '#1A1A1E', 3)) for x in (350, 650, 950)]
    s.layer('tbl', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(800, 640, f'doc{k}', krita=True); document(L, 150, 60, 500, 520, np.random.default_rng(5), ink=0.25 + 0.375 * k); L.stroke([(150 + 75 + 300 * (0.25 + 0.375 * k), 520), (150 + 75 + 300 * (0.25 + 0.375 * k) + 90, 380)], '#1A1A1E', 14); L.poly(ell_pts(150 + 75 + 300 * (0.25 + 0.375 * k) + 110, 360, 50, 34, 0.6, 14), '#ECBC9C', grad=0.3, light=LT); L.rect(150 + 75 + 300 * (0.25 + 0.375 * k) + 130, 300, 150 + 75 + 300 * (0.25 + 0.375 * k) + 260, 400, '#2A2E3A', rough=0); L.tag('the treaty being signed'); fr.append(L)
    d = s.dur; s.frames(['doc0', 'doc1', 'doc2'], fr, 'HERO', 0.8, (140, 1150), ['the treaty being signed'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.7, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 300, 1320, 700, '#2A1A10', rough=0, grad=0.3); g.tag('table edge, close'); g.poly(ell_pts(150, 260, 90, 120, 0, 16), '#1E2230'); g.tag('a shoulder, close'); g.rect(1050, 160, 1250, 320, '#1A1A1E', rough=0); g.tag('a press camera, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=5)
    s.atmo = HALL_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a diplomat
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Diplomat')
    s.layer('bg', hall_bg(6), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'diplomat1967', ['focus', 'smile', 'grin'], (1, -0.1), (20, 520), tag='a diplomat signing')
    r = np.random.default_rng(7); m = new_layer(1300, 800, 'desk'); table(m, -20, 1320, 300, r); m.tag('a name card'); m.rect(900, 220, 1100, 290, CREAM, rough=0); m.stroke([(930, 255), (1070, 255)], '#1A1A1E', 4); m.tag('blotting paper'); m.rect(200, 250, 400, 300, '#2A4A3A', rough=0)
    s.layer('desk', m, 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A1A10', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = HALL_AT; s.grade = GRADE; s.save()

# ---- s03 wide: two years before anyone walked on the Moon
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.5), 'Moon 1967')
    s.layer('bg', space_bg(8), 'BG', 0.3, BGP)
    r = np.random.default_rng(9); m = new_layer(1300, 1300, 'sys'); earth(m, 160, 1150, 170, r); m.tag('a Saturn rocket being readied'); m.stroke([(260, 1000), (300, 960)], '#F4F2EC', 6); m.tag('satellites in orbit'); [m.ellipse(x, y, 4, 4, '#F4F0E8') for x, y in ((300, 900), (120, 950), (350, 1060))]; m.tag('the Earth-Moon distance'); [m.ellipse(160 + t * 900, 1150 - t * 800, 3, 3, '#F4D03A') for t in np.linspace(0, 1, 30)]; m.tag('a 1966 robot lander on the Moon'); m.tag('comets'); m.stroke([(1100, 1000), (1250, 900)], '#BFD8FF', 3, alpha=0.6); m.poly(ell_pts(1100, 1000, 10, 10, 0, 10), '#F4F0E8')
    s.layer('sys', m, 'MID', 0.5, (-110, 400))
    m.poly(ell_pts(700, 300, 40, 40, 0, 18), '#C8603A', grad=0.5, light=LT); m.tag('Mars'); m.rect(420, 860, 470, 900, '#E8E4DA', rough=0); m.tag('a space station sketch'); m.poly(ell_pts(1000, 600, 30, 18, 0.5, 10), '#7A6A5A'); m.tag('an asteroid')
    fr = []
    for k in range(3):
        L = new_layer(800, 800, f'mn{k}', krita=True); moon(L, 400, 400, 340, np.random.default_rng(10), phase=0.45 - 0.2 * k); L.tag('the Moon, not yet visited'); fr.append(L)
    d = s.dur; s.frames(['mn0', 'mn1', 'mn2'], fr, 'HERO', 0.75, (240, 260), ['the Moon, not yet visited'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 560, 1320, 720, '#2A2620', rough=0); g.tag('a dark rock ledge, close'); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 700), 18, 10, 0, 10), '#5A5048') for _ in range(8)]; g.tag('space dust, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s04 medium: no country can claim the Moon
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'No claims')
    s.layer('bg', space_bg(11), 'BG', 0.3, BGP, blur=3)
    r = np.random.default_rng(12); m = new_layer(1300, 800, 'mn'); moon(m, 650, 900, 620, r); m.tag('the Moon\'s horizon'); m.tag('Earth, small'); earth(m, 1100, 120, 60, r); m.tag('a planet, far off'); m.poly(ell_pts(150, 120, 30, 30, 0, 14), '#C8603A', grad=0.5, light=LT)
    s.layer('mn', m, 'MID', 0.5, (-110, 1150))
    fr = []
    for k in range(3):
        L = new_layer(700, 800, f'cl{k}', krita=True); L.stroke([(200, 760), (200, 120)], '#8A8A90', 10); L.rect(205, 120, 560, 340, '#F4F2EC', grad=0.2, light=LT, rough=0); L.stroke([(250, 190), (520, 190)], '#1A1A1E', 14); L.stroke([(250, 260), (460, 260)], '#1A1A1E', 14); L.tag('a "claimed" sign on the Moon')
        if k >= 1: L.stroke([(180, 100), (600, 380)], '#C9302C', 30 if k == 2 else 16); L.stroke([(600, 100), (180, 380)], '#C9302C', 30 if k == 2 else 16); L.tag('crossed out')
        fr.append(L)
    d = s.dur; s.frames(['cl0', 'cl1', 'cl2'], fr, 'HERO', 0.75, (190, 420), ['a "claimed" sign on the Moon'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.55, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 380, 1320, 700, '#6A665E', rough=0); [g.poly(ell_pts(x, 380, 120, 40, 0, 14), '#7A766E') for x in (100, 500, 1000)]; g.tag('lunar dust, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=5)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s05 wide: no flags of ownership, no space empires
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'No empires')
    s.layer('bg', space_bg(13, 260), 'BG', 0.3, BGP)
    r = np.random.default_rng(14); m = new_layer(1300, 1300, 'pl'); planet(m, 300, 300, 120, '#C8603A', r); m.tag('Mars'); planet(m, 1050, 500, 200, '#D8B08A', r, bands=['#B8805A', '#E8D0A8', '#C8906A']); m.tag('Jupiter'); planet(m, 950, 1150, 70, '#E8C08A', r); m.tag('Venus'); [m.poly(ell_pts(x, y, 14, 9, 0.3, 10, 0.3, r), '#7A6A5A') for x, y in ((600, 700), (700, 760), (520, 800))]; m.tag('asteroids'); m.tag('Saturn'); planet(m, 200, 1000, 90, '#E0C890', r); m.stroke([(80, 1010), (320, 990)], '#C8B080', 6); m.tag('a dotted orbit'); [m.ellipse(650 + 500 * np.cos(t), 650 + 200 * np.sin(t), 3, 3, '#F4D03A') for t in np.linspace(0, 6.28, 40)]
    s.layer('pl', m, 'MID', 0.55, (-110, 400))
    m.poly(ell_pts(650, 650, 40, 40, 0, 18), '#FFE8A0', grad=0.4, light=LT); m.tag('the Sun, far off'); planet(m, 520, 1150, 50, '#2A6AC8', r); m.tag('Earth'); m.poly(ell_pts(760, 300, 28, 28, 0, 14), '#9AD0E0'); m.tag('Uranus')
    fr = []
    for k in range(3):
        L = new_layer(600, 700, f'fl{k}', krita=True); a = 1 - 0.45 * k; L.stroke([(300, 680), (300, 120)], '#8A8A90', 10); L.rect(305, 120, 305 + 240 * a, 120 + 150 * a, '#6A3A8A', rough=0); L.poly(ell_pts(305 + 120 * a, 120 + 75 * a, 40 * a + 2, 40 * a + 2, 0, 10), '#F4D03A'); L.tag('an empire\'s flag, shrinking away')
        L.poly(ell_pts(300, 680, 160, 30, 0, 14), '#8A5A3A'); L.tag('a red Martian rock'); fr.append(L)
    d = s.dur; s.frames(['fl0', 'fl1', 'fl2'], fr, 'HERO', 0.75, (240, 800), ['an empire\'s flag, shrinking away'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.65, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 560, 1320, 720, '#2A2620', rough=0); g.tag('a dark rock ledge, close'); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 700), 20, 12, 0, 10), '#5A5048') for _ in range(8)]; g.tag('space rocks, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s06 medium: no nuclear weapons in orbit
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'No nukes')
    s.layer('bg', space_bg(15), 'BG', 0.3, BGP, blur=3)
    r = np.random.default_rng(16); m = new_layer(1300, 800, 'e'); earth(m, 650, 900, 600, r); m.tag('Earth\'s curve below'); m.poly(ell_pts(650, 900, 620, 620, 0, 40), '#8AB0E0', alpha=0.25); m.tag('the thin blue atmosphere'); m.tag('city lights at dusk'); [m.ellipse(r.uniform(200, 1100), r.uniform(400, 700), 4, 4, '#FFE8A0') for _ in range(30)]
    s.layer('e', m, 'MID', 0.5, (-110, 1150))
    [m.poly(ell_pts(r.uniform(150, 1150), r.uniform(350, 600), 90, 20, 0, 14), '#FFFFFF', alpha=0.6) for _ in range(6)]; m.tag('cloud bands'); m.poly(ell_pts(400, 500, 160, 90, 0.3, 16, 0.3, r), '#4A8A4A'); m.tag('a continent'); m.rect(1000, 200, 1040, 240, '#E8E4DA', rough=0); m.tag('another satellite, far off')
    fr = []
    for k in range(3):
        L = new_layer(800, 600, f'sat{k}', krita=True); satellite(L, 400, 300, 280, np.random.default_rng(17), glint=k * 0.5); L.tag('a peaceful satellite, no weapons'); fr.append(L)
    d = s.dur; s.frames(['sat0', 'sat1', 'sat2'], fr, 'HERO', 0.75, (140, 500), ['a peaceful satellite, no weapons'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 120, 520], [d, 200, 470]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(r.uniform(100, 1200), r.uniform(300, 700), 16, 10, 0, 10), '#5A5048') for _ in range(8)]; g.tag('orbital debris, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=5)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s07 wide: astronauts as envoys of mankind
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Envoys')
    s.layer('bg', space_bg(18), 'BG', 0.3, BGP)
    r = np.random.default_rng(19); m = new_layer(1300, 1300, 'orb'); earth(m, 650, 1250, 520, r); m.tag('Earth from orbit'); m.tag('a capsule'); m.poly([(950, 300), (1150, 300), (1100, 160), (1000, 160)], '#3A3A44', grad=0.4, light=LT, smooth=False); m.poly(ell_pts(1050, 300, 100, 20, 0, 14), '#2A2A30'); m.tag('capsule window glow'); m.poly(ell_pts(1050, 220, 18, 14, 0, 10), '#FFE8A0'); m.tag('the Moon'); moon(m, 200, 200, 80, r); m.tag('a dotted orbit path'); [m.ellipse(650 + 600 * np.cos(t), 760 + 140 * np.sin(t), 3, 3, '#F4D03A') for t in np.linspace(3.3, 6.1, 24)]
    s.layer('orb', m, 'MID', 0.55, (-110, 400))
    fr = []
    for k in range(3):
        L = new_layer(700, 900, f'ast{k}', krita=True); astronaut(L, 340, 380, 420, np.random.default_rng(20), wave=[0, 1, 0.4][k]); L.tag('an astronaut, an envoy of mankind'); fr.append(L)
    d = s.dur; s.frames(['ast0', 'ast1', 'ast2'], fr, 'HERO', 0.75, (190, 160), ['an astronaut, an envoy of mankind'], schedule=[[round(t, 2), [0, 1, 2, 1][k % 4]] for k, t in enumerate(np.arange(0, d, 0.45))], path=[[0, 170, 200], [d, 230, 140]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 560, 1320, 720, '#2A2620', rough=0); g.tag('a dark rock ledge, close'); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 700), 18, 10, 0, 10), '#5A5048') for _ in range(8)]; g.tag('drifting ice crystals, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s08 medium: 118 countries today
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), '118')
    s.layer('bg', space_bg(21), 'BG', 0.3, BGP, blur=3)
    r = np.random.default_rng(22); m = new_layer(1300, 800, 'rk'); m.tag('a stand of member flags'); [(m.stroke([(x, 700), (x, 450)], BRASS, 4), m.rect(x + 3, 450, x + 70, 495, c, rough=0)) for x, c in zip(range(40, 1300, 105), ['#C8282C', '#1E5A3A', '#F4D03A', '#1E2A6A', '#E87A2A', '#3A8AC8', '#F4F2EC', '#8A2A4A', '#2A8A4A', '#C8282C', '#1E2A6A', '#F4D03A', '#3A3A44'])]; m.rect(-20, 700, 1320, 800, '#3A3A44', rough=0); m.tag('a UN podium base'); m.tag('a plaque')
    s.layer('rk', m, 'MID', 0.5, (-110, 1150))
    m.rect(500, 600, 800, 700, '#5A5A64', rough=0); m.tag('a plaque on the podium'); m.poly(ell_pts(650, 640, 40, 30, 0, 14), '#5A8AC8'); m.tag('a UN emblem'); m.rect(100, 620, 300, 700, '#1E2A4A', rough=0); m.tag('a delegate desk'); m.rect(1000, 620, 1200, 700, '#1E2A4A', rough=0); m.tag('another delegate desk')
    fr = []
    for k in range(3):
        L = new_layer(800, 800, f'gl{k}', krita=True); globe(L, 400, 400, 330, np.random.default_rng(23), lit=0.4 + 0.3 * k); L.tag('a globe of 118 member countries'); fr.append(L)
    d = s.dur; s.frames(['gl0', 'gl1', 'gl2'], fr, 'HERO', 0.75, (140, 380), ['a globe of 118 member countries'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A2A30', rough=0, grad=0.3); g.tag('podium edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s09 wide: the Moon still belongs to no one
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'No one')
    s.layer('bg', space_bg(24, 280), 'BG', 0.3, BGP)
    r = np.random.default_rng(25); m = new_layer(1300, 1300, 'gr'); lunar_ground(m, 1300, 700, 1300, r); m.tag('a far ridge'); m.poly([(0, 720), (300, 600), (600, 690), (900, 580), (1300, 700), (1300, 760), (0, 760)], '#8A867E'); m.tag('footprints, long ago'); [m.poly(ell_pts(500 + k * 40, 1000 + k * 25, 12, 6, 0.3, 8), '#6A665E') for k in range(8)]; m.tag('a lander\'s old base'); m.rect(950, 860, 1100, 900, '#C8A048', rough=0); [m.stroke([(x, 900), (x + (20 if x > 1020 else -20), 960)], '#8A8A90', 4) for x in (960, 1090)]
    s.layer('gr', m, 'MID', 0.55, (-110, 700))
    m.stroke([(1020, 860), (1020, 700)], '#8A8A90', 5); m.rect(1022, 700, 1110, 750, '#F4F2EC', rough=0); m.tag('an old experiment mast'); m.poly(ell_pts(300, 900, 140, 40, 0, 16), '#6A665E'); m.tag('a crater rim'); m.rect(700, 1100, 760, 1130, '#D8D4CC', rough=0); m.tag('a reflector panel')
    fr = []
    for k in range(3):
        L = new_layer(600, 600, f'er{k}', krita=True); earth(L, 300, 300, 200, np.random.default_rng(26)); L.poly(ell_pts(300, 300, 215, 215, 0, 30), '#8AB0E0', alpha=0.2 + 0.1 * k); L.tag('Earthrise'); fr.append(L)
    d = s.dur; s.frames(['er0', 'er1', 'er2'], fr, 'HERO', 0.75, (240, 520), ['Earthrise'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 240, 620], [d, 240, 440]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 560, 1320, 720, '#2A2620', rough=0); g.tag('a dark rock ledge, close'); g.rect(-20, 360, 1320, 700, '#5A564E', rough=0); [g.poly(ell_pts(x, 360, 160, 60, 0, 14), '#6A665E') for x in (100, 700, 1200)]; g.tag('lunar boulders, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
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
