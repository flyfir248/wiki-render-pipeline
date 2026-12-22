"""New Horizons Short (19 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python nh19f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j19')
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
rng = np.random.default_rng(2006)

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



from env_nh import *
from crowd2 import crowd2
from env_titan import control_room, console
SKY_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.3), dict(kind='birds', count=5, box=[0, 200, 1080, 800], color='#2A2A30', opacity=0.7)]
SPACE_AT = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#F4F0E8', opacity=0.35), dict(kind='shafts', count=2, color='#FFF0D8', opacity=0.08)]
ROOM_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#DDE8FF', opacity=0.25), dict(kind='shafts', count=2, color='#E8F0FF', opacity=0.1)]
GRADE = dict(contrast=1.06, lift=0.02)


def room_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); control_room(b, BGW, BGH, r); return b


def desk_mid(seed, name='desk'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); console(m, -20, 1320, 700, r, n=6)
    m.rect(200, 470, 300, 560, '#F4F0E8', rough=0); m.tag('coffee cups'); m.rect(700, 520, 860, 570, '#F8F4E8', rough=0); m.tag('printouts'); m.poly(ell_pts(1050, 540, 40, 40, 0, 16), PLUTO); m.tag('a little Pluto model')
    return m


def space_bg(seed, n=220):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); stars(b, BGW, BGH, r, n); b.ellipse(BGW * 0.1, BGH * 0.1, 10, 10, '#FFF4D8'); b.tag('the distant Sun'); b.tag('distant galaxies'); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(0, BGH), 14, 5, r.uniform(0, 3), 10), '#BFC8F4', alpha=0.5) for _ in range(6)]; b.tag('a nebula'); b.poly(ell_pts(BGW * 0.3, BGH * 0.75, 300, 100, 0.3, 20), '#4A2A5A', alpha=0.3); return b


# ---- s01 wide: 19 Jan 2006, Cape Canaveral launch
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Launch')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); fsky(b, BGW, 1300, r); b.tag('the Atlantic horizon'); b.rect(0, 1240, BGW, 1300, '#3A6AA0', rough=0); b.tag('the Vehicle Assembly Building'); b.rect(BGW * 0.75, 1000, BGW * 0.9, 1260, '#E8E4DA', rough=0); b.rect(BGW * 0.2, 1080, BGW * 0.23, 1260, '#F4F0E8', rough=0); b.poly([(BGW * 0.2, 1080), (BGW * 0.215, 1050), (BGW * 0.23, 1080)], '#C9302C', smooth=False); b.tag('the Cape Canaveral lighthouse')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'pad'); scrub(m, 1300, 500, 1100, r); pad(m, 650, 520, 220); smoke(m, 650, 520, 320, r, 18); m.tag('water tower'); m.rect(1100, 200, 1160, 500, '#D8D4CC', rough=0); m.poly(ell_pts(1130, 200, 60, 30, 0, 12), '#D8D4CC'); m.tag('spectators on a causeway'); crowd2(m, r, 0, 400, 900, 1, 40, 50, key='#FFF4D8', haze='#7A8A4A', hats=['cap', 'none'], props=False); m.tag('egrets'); [m.stroke([(x - 10, 700), (x, 694), (x + 10, 700)], '#FFFFFF', 3) for x in (900, 950)]
    s.layer('pad', m, 'MID', 0.55, (-110, 700))
    fr = []
    for k in range(3):
        L = new_layer(500, 1100, f'atl{k}', krita=True); atlas(L, 250, 900, 420, np.random.default_rng(4), burn=0.8 + k * 0.2); L.tag('Atlas V lifting off with New Horizons'); fr.append(L)
    d = s.dur; s.frames(['atl0', 'atl1', 'atl2'], fr, 'HERO', 0.75, (290, 200), ['Atlas V lifting off with New Horizons'], schedule=[[round(t, 2), k % 3] for k, t in enumerate(np.arange(0, d, 0.12))], path=[[0, 290, 360], [d, 290, 120]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 520, 140, 70, 0, 12, 0.3, r), '#4A5A2E') for x in (80, 300, 1100, 1250)]; g.tag('palmettos, close'); g.stroke([(1000, 700), (1000, 300)], '#3A3A40', 8); g.tag('a camera mast')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = SKY_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a mission scientist watching
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Mission team')
    s.layer('bg', room_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'nhsci', ['focus', 'surprise', 'grin'], (1, -0.2), (20, 520), tag='a mission scientist at launch')
    s.layer('desk', desk_mid(10), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s03 wide: faster than any spacecraft before it
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.5), 'Fastest')
    s.layer('bg', space_bg(11), 'BG', 0.3, BGP)
    r = np.random.default_rng(12); m = new_layer(1300, 1300, 'sys'); earth(m, 150, 1150, 160, r); planet(m, 600, 900, 50, '#C8C4BC', r); m.tag('the Moon, passed in 9 hours'); speed_lines(m, 1300, 1300, r, 40); m.tag('the spent upper stage'); m.rect(300, 700, 340, 780, '#E8E4DA', rough=0); m.tag('satellites in orbit'); [m.ellipse(x, y, 4, 4, '#F4F0E8') for x, y in ((250, 900), (100, 960), (320, 1000))]; m.poly(ell_pts(1000, 300, 36, 36, 0, 20), '#C8603A', grad=0.5, light=LT); m.tag('Mars, far off'); m.poly(ell_pts(780, 520, 22, 14, 0.6, 10, 0.3, r), '#7A6A5A'); m.tag('an asteroid'); m.tag('a dotted trajectory'); [m.ellipse(150 + t * 1100, 1150 - t * 900, 3, 3, '#F4D03A') for t in np.linspace(0, 1, 30)]
    s.layer('sys', m, 'MID', 0.5, (-110, 400))
    fr = []
    for k in range(3):
        L = new_layer(700, 600, f'nh{k}', krita=True); probe(L, 330, 300, 260, np.random.default_rng(13), glint=k * 0.5); L.tag('New Horizons racing away'); fr.append(L)
    d = s.dur; s.frames(['nh0', 'nh1', 'nh2'], fr, 'HERO', 0.75, (190, 700), ['New Horizons racing away'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 100, 820], [d, 340, 620]])
    g = new_layer(1300, 700, 'fg'); speed_lines(g, 1300, 700, r, 14); g.tag('dust grains, close'); [g.ellipse(r.uniform(0, 1300), r.uniform(300, 700), 10, 6, '#5A5048') for _ in range(6)]
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s04 medium: Pluto was still a planet
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Still a planet')
    r = np.random.default_rng(14); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#2A2E3A', rough=0); b.tag('an observatory office'); [b.rect(x, 200, x + 260, 600, '#1A1E2A', rough=0) for x in (80, 500, 920)]; b.tag('star charts'); b.tag('a poster of nine planets'); [b.poly(ell_pts(120 + k * 120, 900, 20 + 10 * (k % 3), 20 + 10 * (k % 3), 0, 14), ['#C8783A', '#E8C08A', '#2A6AC8', '#C8603A', '#D8B08A', '#E0C890', '#9AD0E0', '#3A6AC8', PLUTO][k]) for k in range(9)]
    s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'astro2006', ['talk', 'smile', 'talk'], (1, 0.1), (20, 520), mouths=[0.5, None, 0.6], tag='an astronomer in 2006')
    m = new_layer(1300, 800, 'desk'); m.rect(-20, 300, 1320, 800, '#5A4A3A', rough=0, grad=0.3); m.tag('her desk'); m.rect(100, 160, 400, 300, '#1A1A1E', rough=0); m.rect(110, 170, 390, 290, '#0A0A14', rough=0); m.ellipse(250, 230, 10, 10, PLUTO); m.tag('a blurry telescope image of Pluto'); m.tag('a textbook: nine planets'); m.rect(500, 240, 680, 300, '#2A4A8A', rough=0); m.tag('a mug'); m.rect(800, 230, 860, 300, '#C9302C', rough=0); m.tag('a planet mobile'); [m.ellipse(1000 + k * 40, 150 + k * 10, 12, 12, c) for k, c in enumerate(('#2A6AC8', '#C8603A', PLUTO))]; m.tag('papers')
    s.layer('desk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2E24', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s05 wide: August 2006, the vote: a dwarf planet
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'The vote')
    r = np.random.default_rng(15); b = new_layer(BGW, BGH, 'bg'); vote_hall(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'hall'); crowd2(m, r, 0, 1300, 300, 4, 100, 180, key='#E8E8FF', haze='#2A3448', hats=['none'], props=False); m.tag('astronomers voting')
    [m.rect(x, y, x + 40, y + 50, '#F4D03A', rough=0) for x, y in zip(r.uniform(0, 1260, 24), r.uniform(150, 600, 24))]; m.tag('yellow voting cards held up'); m.tag('a press photographer'); m.rect(1200, 500, 1260, 560, '#1A1A1E', rough=0); m.tag('microphones on stands'); [m.stroke([(x, 900), (x, 700)], '#3A3A40', 4) for x in (300, 900)]; m.tag('name badges'); m.tag('laptops'); [m.rect(x, 880, x + 70, 920, '#8A929E', rough=0) for x in (100, 600, 1100)]; m.rect(400, 20, 900, 90, '#1E3A6A', rough=0); m.stroke([(450, 55), (850, 55)], '#F4F0E8', 6); m.tag('a banner: IAU 2006 Prague'); [m.poly(ell_pts(x, y, 18, 18, 0, 10), '#FFFFFF', alpha=0.7) for x, y in ((150, 250), (1050, 320), (700, 200))]; m.tag('camera flashes')
    s.layer('hall', m, 'MID', 0.6, (-110, 900))
    fr = []
    for k in range(3):
        L = new_layer(600, 700, f'card{k}', krita=True); L.stroke([(300, 700), (300, 380 - k * 40)], '#ECBC9C', 60); L.rect(200, 120 - k * 40, 400, 400 - k * 40, '#F4D03A', grad=0.3, light=LT, rough=0); L.stroke([(230, 200 - k * 40), (370, 200 - k * 40)], '#1A1A1E', 8); L.tag('a yellow card raised'); fr.append(L)
    d = s.dur; s.frames(['card0', 'card1', 'card2'], fr, 'HERO', 0.75, (240, 900), ['a yellow card raised'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.55, 2]])
    g = new_layer(1300, 700, 'fg'); crowd2(g, r, 0, 1300, 520, 1, 260, 300, key='#E8E8FF', haze='#1A2030', hats=['none'], props=False); g.rect(-20, -20, 1320, 720, '#0A0E1E', alpha=0.4, rough=0); g.tag('heads, close'); g.tag('seat backs')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=5)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s06 medium: it kept going anyway, past Jupiter
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Kept going')
    s.layer('bg', space_bg(16), 'BG', 0.3, BGP, blur=3)
    r = np.random.default_rng(17); m = new_layer(1300, 800, 'jup'); planet(m, 900, 400, 340, '#D8B08A', r, bands=['#B8805A', '#E8D0A8', '#C8906A']); m.tag('Jupiter flyby, 2007'); m.poly(ell_pts(820, 460, 40, 24, 0, 12), '#C8603A'); m.tag('the Great Red Spot'); [m.ellipse(x, y, 10, 10, c) for x, y, c in ((300, 300, '#E8C860'), (420, 500, '#C8C4BC'), (200, 600, '#A89A8A'))]; m.tag('Io, Europa and Ganymede'); m.stroke([(520, 420), (1280, 360)], '#E8D0A8', 2, alpha=0.5); m.tag('Jupiter\'s faint ring'); m.poly(ell_pts(1000, 300, 30, 10, 0, 12), '#FFFFFF', alpha=0.5); m.tag('a storm flash on Jupiter'); m.tag('a gravity-assist arc'); [m.ellipse(100 + t * 600, 700 - t * 300, 3, 3, '#F4D03A') for t in np.linspace(0, 1, 20)]
    s.layer('jup', m, 'MID', 0.5, (-110, 1100))
    fr = []
    for k in range(3):
        L = new_layer(700, 600, f'nh{k}', krita=True); probe(L, 330, 300, 240, np.random.default_rng(18), glint=0.3 * k); L.tag('New Horizons cruising'); fr.append(L)
    d = s.dur; s.frames(['nh0', 'nh1', 'nh2'], fr, 'HERO', 0.75, (190, 500), ['New Horizons cruising'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 160, 520], [d, 260, 480]])
    g = new_layer(1300, 700, 'fg'); [g.ellipse(r.uniform(100, 1100), r.uniform(300, 700), 16, 10, '#5A5048') for _ in range(8)]; g.tag('dust grains, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=5)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s07 wide: 14 Jul 2015, 12,500 km above Pluto
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Flyby')
    s.layer('bg', space_bg(19), 'BG', 0.3, BGP)
    r = np.random.default_rng(20); m = new_layer(1300, 1300, 'pl'); pluto(m, 650, 1000, 460, r, heart=0.8); charon(m, 1150, 300, 120, r); m.tag('Nix and Hydra, tiny moons'); [m.ellipse(x, y, 6, 4, '#C8C4BC') for x, y in ((200, 200), (300, 400))]; m.tag('the 12,500 km line'); [m.stroke([(650, 520 - k * 30), (650, 505 - k * 30)], '#F4D03A', 4) for k in range(6)]; m.tag('mountains of water ice'); [m.poly([(x - 30, 600), (x, 560), (x + 30, 600)], '#E8E0D0', smooth=False) for x in (450, 520)]
    s.layer('pl', m, 'MID', 0.55, (-110, 600))
    fr = []
    for k in range(3):
        L = new_layer(600, 500, f'nh{k}', krita=True); probe(L, 300, 250, 160, np.random.default_rng(21), glint=0.4 * k); L.tag('New Horizons speeding past'); fr.append(L)
    d = s.dur; s.frames(['nh0', 'nh1', 'nh2'], fr, 'HERO', 0.75, (240, 300), ['New Horizons speeding past'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 40, 360], [d, 500, 300]])
    g = new_layer(1300, 700, 'fg'); [g.ellipse(r.uniform(0, 1300), r.uniform(300, 700), 12, 8, '#8A6A5A') for _ in range(8)]; g.tag('Kuiper dust, close'); g.tag('a glint of sunlight'); g.poly(ell_pts(200, 400, 100, 20, 0, 12), '#FFF4D8', alpha=0.4)
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s08 medium: it found a huge bright heart
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'The heart')
    s.layer('bg', room_bg(22), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'nhsci', ['surprise', 'grin', 'grin'], (1, 0.1), (20, 520), tag='the team seeing the heart',
                    props=lambda L, k: (L.rect(640, 820, 980, 1080, '#1A1E26', rough=0), L.rect(655, 835, 965, 1065, SPACE, rough=0), pluto(L, 810, 950, 100, np.random.default_rng(23), heart=0.4 + 0.3 * k)))
    s.layer('desk', desk_mid(24), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A929E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s09 wide: Clyde Tombaugh's ashes, still flying
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Tombaugh')
    s.layer('bg', space_bg(25, 260), 'BG', 0.3, BGP)
    r = np.random.default_rng(26); m = new_layer(1300, 1300, 'kb'); kuiper(m, 1300, 1300, r, 40); pluto(m, 150, 1150, 90, r, heart=0.6); m.tag('Pluto falling behind'); charon(m, 280, 1100, 30, r); m.tag('Arrokoth, the next target'); m.poly(ell_pts(1100, 300, 40, 24, 0.4, 12), '#8A5A4A'); m.poly(ell_pts(1140, 320, 30, 20, 0.4, 12), '#8A5A4A'); m.tag('a dotted path onward'); [m.ellipse(300 + t * 800, 1000 - t * 700, 3, 3, '#F4D03A') for t in np.linspace(0, 1, 30)]
    s.layer('kb', m, 'MID', 0.5, (-110, 400))
    h = new_layer(800, 700, 'ash', krita=True); probe(h, 400, 300, 280, np.random.default_rng(27)); h.rect(300, 470, 380, 530, '#C8A048', grad=0.4, light=LT, rough=0); h.stroke([(340, 470), (340, 420)], '#C8A048', 4); h.tag('the probe carrying Clyde Tombaugh\'s ashes')
    s.layer('ash', h, 'HERO', 0.75, (140, 700))
    g = new_layer(1300, 700, 'fg'); [g.ellipse(r.uniform(0, 1300), r.uniform(300, 700), 14, 9, '#6A5A50') for _ in range(10)]; g.tag('icy grains, close'); g.tag('starlight glints')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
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
