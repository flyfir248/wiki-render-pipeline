"""USS Monitor Short (30 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python m30f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j30')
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
rng = np.random.default_rng(1862)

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



from env_monitor import *
from crowd2 import crowd2
import crowd2 as C2
C2.COATS = ['#2A2A30', '#3A3028', '#1E2A4A', '#4A4038', '#5A4A3A']
YARD_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.35), dict(kind='birds', count=6, box=[0, 200, 1080, 800], color='#2A2A30', opacity=0.7)]
SMOKE_AT = [dict(kind='dust', count=90, box=[0, 0, 1080, 1920], color='#E8E4DA', opacity=0.4), dict(kind='shafts', count=2, color='#FFF0D8', opacity=0.1)]
STORM_AT = [dict(kind='dust', count=120, box=[0, 0, 1080, 1920], color='#C8D8E8', opacity=0.45), dict(kind='shafts', count=1, color='#E8F0FF', opacity=0.08)]
GRADE = dict(contrast=1.07, lift=0.02)


def yard_bg(seed=3):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); shipyard(b, BGW, BGH, r); return b


def office_bg(seed=4):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#5A4A3A', grad=0.3, light=LT, rough=0); b.tag('Ericsson\'s drawing office')
    b.rect(BGW * 0.55, 200, BGW * 0.9, 800, '#BFC8D0', rough=0); [b.stroke([(BGW * 0.55, y), (BGW * 0.9, y)], '#3A2A1E', 6) for y in (400, 600)]; b.tag('a frosted window')
    [b.rect(x, 250, x + 260, 600, '#2A4A7A', rough=0) for x in (60, 360)]; [b.stroke([(x + 20, 300 + k * 40), (x + 240, 300 + k * 40)], '#BFD8F4', 2) for x in (60, 360) for k in range(7)]; b.tag('pinned-up blueprints')
    b.rect(0, BGH * 0.6, BGW, BGH, '#3A2E24', rough=0); b.tag('floorboards'); b.rect(BGW * 0.1, 900, BGW * 0.3, 1000, '#E8E0D0', rough=0); b.tag('a model hull'); return b


def table_mid(seed, name='tbl'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); m.rect(-20, 300, 1320, 800, '#6A4A30', grad=0.3, light=LT, rough=0); m.tag('a drafting table')
    m.rect(100, 200, 500, 300, '#2A4A7A', rough=0); [m.stroke([(120, 220 + k * 18), (480, 220 + k * 18)], '#BFD8F4', 2) for k in range(4)]; m.tag('turret plans'); [m.stroke([(600 + k * 30, 300), (640 + k * 30, 200)], '#C8A048', 4) for k in range(3)]; m.tag('brass dividers'); m.rect(800, 240, 880, 300, '#1A1A1E', rough=0); m.tag('an inkwell'); m.poly(ell_pts(1100, 270, 70, 30, 0, 14), IRON); m.tag('a model turret'); m.rect(950, 200, 1020, 300, '#E8E0D0', rough=0); m.tag('a candle')
    return m


# ---- s01 wide: 30 Jan 1862, the launch
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.12), 'Launch')
    s.layer('bg', yard_bg(), 'BG', 0.3, BGP)
    r = np.random.default_rng(5); m = new_layer(1300, 1000, 'yd'); water(m, 1300, 560, 1000, r); crowd2(m, r, 0, 520, 360, 2, 110, 180, key='#FFFFFF', haze='#6A6A70', hats=['bowler', 'flatcap', 'none'], props=False); m.tag('a doubting crowd on the wharf')
    m.poly([(500, 520), (1300, 640), (1300, 680), (500, 560)], '#6A4A30'); m.tag('the greased slipway'); [m.rect(x, 520 + (x - 500) * 0.15, x + 30, 600 + (x - 500) * 0.15, '#5A3A24', rough=0) for x in range(540, 1300, 120)]; m.tag('timber cradles'); m.rect(40, 300, 80, 520, '#3A3430', rough=0); m.stroke([(60, 300), (300, 360)], '#3A3430', 6); m.tag('a derrick'); m.rect(300, 620, 420, 660, '#5A3A24', rough=0); m.tag('a rowing boat'); [m.poly(ell_pts(x, 540, 40, 8, 0, 10), '#F4F2EC', alpha=0.7) for x in (100, 400)]; m.tag('dirty snow'); m.poly(ell_pts(1100, 700, 120, 20, 0, 14), '#E8F0F0', alpha=0.6); m.tag('a splash')
    s.layer('yd', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(1300, 500, f'ln{k}', krita=True); monitor(L, 650, 400, 600, np.random.default_rng(6)); L.poly(ell_pts(300, 410, 260 * k / 2 + 10, 26, 0, 14), '#E8F0F0', alpha=0.7); L.tag('the Monitor sliding into the water'); fr.append(L)
    d = s.dur; s.frames(['ln0', 'ln1', 'ln2'], fr, 'HERO', 0.75, (200, 1080), ['the Monitor sliding into the water'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 260, 1020], [d, -60, 1120]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 380, 1320, 700, '#3A2A1E', rough=0); g.tag('wharf planks, close'); [g.rect(x, 200, x + 50, 380, '#2A2018', rough=0) for x in (80, 1180)]; g.tag('bollards, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = YARD_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a sceptical onlooker
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Onlooker')
    s.layer('bg', yard_bg(7), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'critic1862', ['focus', 'surprise', 'grin'], (1, -0.1), (20, 520), tag='an onlooker expecting it to sink')
    r = np.random.default_rng(8); m = new_layer(1300, 800, 'wf'); m.rect(-20, 300, 1320, 800, '#3A2A1E', rough=0); m.tag('the wharf'); m.rect(100, 200, 200, 300, '#5A3A24', rough=0); m.tag('a barrel'); m.rect(900, 220, 1000, 300, '#5A3A24', rough=0); m.tag('a crate'); m.stroke([(300, 300), (500, 250), (700, 300)], '#8A7A5A', 6); m.tag('a coiled rope'); m.rect(1100, 150, 1140, 300, '#2A2018', rough=0); m.tag('a bollard'); m.poly(ell_pts(600, 310, 60, 10, 0, 10), '#F4F2EC', alpha=0.7); m.tag('snow')
    s.layer('wf', m, 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A2018', rough=0, grad=0.3); g.tag('a railing, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = YARD_AT; s.grade = GRADE; s.save()

# ---- s03 wide: designed by John Ericsson
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.12), 'Ericsson')
    s.layer('bg', office_bg(), 'BG', 0.3, BGP)
    r = np.random.default_rng(9); m = new_layer(1300, 1000, 'off'); m.rect(-20, 560, 1320, 1000, '#6A4A30', grad=0.3, light=LT, rough=0); m.tag('a long drafting table'); [m.rect(x, 500, x + 160, 560, '#E8E0D0', rough=0) for x in (60, 900)]; m.tag('stacks of plans'); m.rect(300, 470, 340, 560, '#E8E0D0', rough=0); m.poly(ell_pts(320, 460, 12, 20, 0, 8), '#FFD860'); m.tag('a candle'); [m.stroke([(700 + k * 30, 560), (740 + k * 30, 460)], '#C8A048', 4) for k in range(3)]; m.tag('brass instruments'); m.rect(1100, 400, 1240, 560, '#3A3028', rough=0); m.tag('a draughtsman\'s stool'); m.poly(ell_pts(560, 520, 60, 30, 0, 14), IRON); m.tag('a model turret'); m.rect(150, 300, 250, 400, '#E8E0D0', rough=0); m.tag('a wall calendar: 1861'); m.rect(450, 640, 550, 700, '#1A1A1E', rough=0); m.tag('ink bottles')
    s.layer('off', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(900, 640, f'bp{k}', krita=True); w = 300 + 250 * k; L.rect(450 - w / 2, 80, 450 + w / 2, 560, '#2A4A7A', grad=0.2, light=LT, rough=0)
        if k: monitor(L, 450, 360, w * 0.42, np.random.default_rng(10)); [L.stroke([(450 - w / 2 + 20, 120 + j * 40), (450 + w / 2 - 20, 120 + j * 40)], '#BFD8F4', 2, alpha=0.6) for j in range(3)]
        L.rect(450 - w / 2 - 20, 70, 450 - w / 2, 570, '#E8E0D0', rough=0); L.rect(450 + w / 2, 70, 450 + w / 2 + 20, 570, '#E8E0D0', rough=0); L.tag('Ericsson\'s blueprint unrolling'); fr.append(L)
    d = s.dur; s.frames(['bp0', 'bp1', 'bp2'], fr, 'HERO', 0.8, (90, 1120), ['Ericsson\'s blueprint unrolling'], schedule=[[0, 0], [d * 0.25, 1], [d * 0.5, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#3A2A1E', rough=0); g.tag('table edge, close'); g.rect(1000, 200, 1200, 400, '#E8E0D0', rough=0); g.tag('a rolled plan, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SMOKE_AT; s.grade = GRADE; s.save()

# ---- s04 medium: the turret spins to aim
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Turret')
    s.layer('bg', yard_bg(11), 'BG', 0.3, BGP, blur=4)
    r = np.random.default_rng(12); m = new_layer(1300, 800, 'dk'); water(m, 1300, 350, 800, r); m.rect(-20, 300, 1320, 360, IRON, rough=0); m.tag('the iron deck'); [m.ellipse(x, 330, 3, 3, '#8A8E96') for x in range(20, 1300, 40)]; m.tag('rivets'); m.rect(1000, 250, 1100, 300, IRON_L, rough=0); m.tag('a hatch'); m.stroke([(200, 300), (200, 220)], '#3A3A40', 4); m.tag('a stanchion'); m.rect(500, 260, 560, 300, '#C8A048', rough=0); m.tag('a brass deck light'); m.poly(ell_pts(800, 380, 80, 14, 0, 12), '#8A9A9A', alpha=0.6); m.tag('a wash of spray')
    s.layer('dk', m, 'MID', 0.5, (-110, 1150))
    fr = []
    for k in range(4):
        L = new_layer(1000, 800, f'tu{k}', krita=True); rr = np.random.default_rng(13); tx, tr = 500, 380
        L.rect(tx - tr, 200, tx + tr, 760, IRON, grad=0.5, light=LT, rough=0); L.poly(ell_pts(tx, 200, tr, tr * 0.2, 0, 30), IRON_L); [L.stroke([(tx - tr, 260 + j * 60), (tx + tr, 260 + j * 60)], '#1A1C20', 2, alpha=0.6) for j in range(9)]
        a = -0.9 + 0.6 * k; gx = tx + tr * 0.8 * np.sin(a); L.poly(ell_pts(gx, 480, 60 * max(0.2, np.cos(a)), 60, 0, 16), '#0A0A0C'); L.tag('the turret turning to aim'); fr.append(L)
    d = s.dur; s.frames(['tu0', 'tu1', 'tu2', 'tu3'], fr, 'HERO', 0.75, (40, 700), ['the turret turning to aim'], schedule=[[round(d * j / 4, 2), j] for j in range(4)])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, IRON, rough=0, grad=0.3); g.tag('deck plating, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = SMOKE_AT; s.grade = GRADE; s.save()

# ---- s05 wide: a cheesebox on a raft
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Cheesebox')
    s.layer('bg', yard_bg(14), 'BG', 0.3, BGP)
    r = np.random.default_rng(15); m = new_layer(1300, 1000, 'rv'); water(m, 1300, 500, 1000, r); crowd2(m, r, 0, 1300, 340, 2, 100, 160, key='#FFFFFF', haze='#6A6A70', hats=['bowler', 'flatcap', 'none'], props=False); m.tag('laughing onlookers')
    m.rect(-20, 460, 1320, 500, '#3A2A1E', rough=0); m.tag('the pier'); m.poly([(900, 560), (1250, 560), (1200, 620), (950, 620)], '#5A3A24', smooth=False); m.stroke([(1075, 560), (1075, 300)], '#5A3A24', 8); m.poly([(1080, 310), (1200, 380), (1080, 470)], '#E8E4DA', smooth=False); m.tag('a sailing sloop'); m.rect(100, 600, 220, 630, '#5A3A24', rough=0); m.tag('a rowing boat'); [m.stroke([(x - 10, 300), (x, 294), (x + 10, 300)], '#FFFFFF', 3) for x in (500, 540)]; m.tag('gulls'); m.poly(ell_pts(600, 900, 300, 20, 0, 14), '#8A9A9A', alpha=0.5); m.tag('a wake'); m.rect(700, 400, 760, 460, '#5A3A24', rough=0); m.tag('a crate on the pier'); m.stroke([(300, 460), (300, 300)], '#3A2A1E', 6); m.tag('a pier lamp post')
    s.layer('rv', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(1300, 700, f'cb{k}', krita=True); rr = np.random.default_rng(16); monitor(L, 650, 560 + 6 * (k % 2), 600, rr)
        if k: L.poly(ell_pts(1000, 150, 150, 50, 0, 20), '#F2D888', grad=0.3, light=LT); L.rect(850, 150, 1150, 210, '#E8C870', rough=0); L.poly(ell_pts(1000, 210, 150, 50, 0, 20), '#D8B860'); L.tag('a round cheesebox, for comparison')
        fr.append(L)
    d = s.dur; s.frames(['cb0', 'cb1', 'cb2'], fr, 'HERO', 0.75, (-110, 960), ['the Monitor, mocked as a cheesebox on a raft'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.7, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 380, 1320, 700, '#3A2A1E', rough=0); g.tag('pier planks, close'); [g.rect(x, 200, x + 50, 380, '#2A2018', rough=0) for x in (80, 1180)]; g.tag('pilings, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = YARD_AT; s.grade = GRADE; s.save()

# ---- s06 medium: built in 101 days
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), '101 days')
    s.layer('bg', office_bg(17), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'ericsson1862', ['focus', 'smile', 'grin'], (1, -0.1), (20, 520), tag='John Ericsson')
    s.layer('tbl', table_mid(18), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('table edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = SMOKE_AT; s.grade = GRADE; s.save()

# ---- s07 wide: Hampton Roads, Monitor vs Virginia
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Battle')
    r = np.random.default_rng(19); b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1200, '#8A9098', '#D8D0C0'); b.tag('a smoky March sky'); b.rect(0, 1150, BGW, 1200, '#4A5040', rough=0); b.tag('the Virginia shore'); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(600, 1100), 200, 70, 0, 14, 0.3, r), '#B8B4AC', alpha=0.5) for _ in range(8)]; b.tag('drifting gun smoke'); b.rect(BGW * 0.7, 1000, BGW * 0.72, 1150, '#3A3430', rough=0); b.tag('a burning frigate\'s mast'); b.rect(0, 1200, BGW, BGH, '#5A6A68', rough=0); b.tag('Hampton Roads'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'bt'); water(m, 1300, 300, 1000, r); virginia(m, 900, 380, 420, r, fire=0.8); m.tag('splashes'); [m.poly(ell_pts(x, 520, 30, 60, 0, 12), '#E8F0F0', alpha=0.7) for x in (300, 700)]; m.rect(80, 340, 260, 380, '#3A3028', rough=0); m.stroke([(170, 340), (170, 200)], '#3A3028', 6); m.tag('a distant wooden warship'); m.poly(ell_pts(600, 280, 200, 50, 0, 14), '#C8C4BC', alpha=0.6); m.tag('smoke over the water'); m.tag('floating debris'); [m.rect(x, 700, x + 40, 712, '#5A3A24', rough=0) for x in (400, 900)]
    s.layer('bt', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(1300, 700, f'mf{k}', krita=True); monitor(L, 650, 560, 600, np.random.default_rng(20), turn=0.6, fire=[0, 1, 0.5][k]); L.tag('the Monitor firing back'); fr.append(L)
    d = s.dur; s.frames(['mf0', 'mf1', 'mf2'], fr, 'HERO', 0.75, (-210, 1020), ['the Monitor firing back'], schedule=[[round(t, 2), [0, 1, 2, 0][j % 4]] for j, t in enumerate(np.arange(0, d, 0.6))])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 500, 1320, 720, '#3A4A48', rough=0); g.tag('dark swell, close'); [g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 500), 120, 40, 0, 12), '#D8D4CC', alpha=0.6) for _ in range(5)]; g.tag('gun smoke, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SMOKE_AT; s.grade = GRADE; s.save()

# ---- s08 medium: it sank in a storm off Cape Hatteras
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Storm')
    r = np.random.default_rng(21); b = new_layer(BGW, BGH, 'bg'); storm(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    portrait_frames(s, 'sailor1862', ['worried', 'surprise', 'worried'], (1, 0.1), (20, 520), tag='a sailor in the storm')
    m = new_layer(1300, 800, 'sea'); m.rect(-20, 300, 1320, 800, '#1E2E34', rough=0); waves(m, 1300, 420, r, 8, 160); m.tag('rain streaks'); [m.stroke([(x, 0), (x - 30, 200)], '#C8D8E8', 2, alpha=0.5) for x in r.uniform(0, 1300, 30)]; m.tag('the tow ship Rhode Island\'s lamp'); m.poly(ell_pts(1100, 250, 20, 20, 0, 10), '#FFD860'); m.tag('a lifeboat'); m.poly([(200, 300), (380, 300), (350, 340), (230, 340)], '#5A3A24', smooth=False)
    m.poly([(500, 200), (700, 200), (680, 240), (520, 240)], '#3A3A40', smooth=False); m.tag('the Monitor\'s turret awash'); m.stroke([(600, 120), (1100, 250)], '#8A7A5A', 4); m.tag('the tow line'); m.poly(ell_pts(900, 500, 120, 30, 0, 12), '#C8D8DC', alpha=0.6); m.tag('spray')
    s.layer('sea', m, 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#14202A', rough=0, grad=0.3); g.tag('a wave crest, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = STORM_AT; s.grade = dict(contrast=1.1, lift=0.0); s.save()

# ---- s09 wide: 2002, the turret raised from the seabed
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), '2002')
    r = np.random.default_rng(22); b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1200, '#5A9AD8', '#D8ECF4'); b.tag('a bright August sky'); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(100, 600), 160, 40, 0, 14, 0.2, r), '#FFFFFF', alpha=0.7) for _ in range(5)]; b.tag('clouds'); b.rect(0, 1200, BGW, BGH, '#2A6A8A', rough=0); b.tag('the Atlantic off Cape Hatteras'); b.rect(BGW * 0.75, 1150, BGW * 0.9, 1200, '#E8E4DA', rough=0); b.tag('a support ship'); b.poly(ell_pts(BGW * 0.2, 1180, 80, 14, 0, 12), '#5A8AA8'); b.tag('a distant swell'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'sea'); water(m, 1300, 600, 1000, r, '#2A6A8A'); barge(m, 650, 620, 520, r); m.tag('divers in the water'); [m.poly(ell_pts(x, 720, 16, 10, 0, 10), '#1A1A1E') for x in (300, 900)]; m.tag('a dive boat'); m.poly([(1000, 700), (1200, 700), (1180, 740), (1020, 740)], '#E8E4DA', smooth=False); m.tag('a marker buoy'); m.poly(ell_pts(150, 760, 18, 18, 0, 10), '#E87A2A')
    s.layer('sea', m, 'MID', 0.55, (-110, 700))
    fr = []
    for k in range(3):
        L = new_layer(700, 700, f'rs{k}', krita=True); rr = np.random.default_rng(23); L.stroke([(350, 0), (350, 200)], '#3A3A40', 8); L.tag('the crane cable'); L.rect(150, 260, 550, 600, RUST, grad=0.5, light=LT, rough=0); L.poly(ell_pts(350, 260, 200, 40, 0, 24), '#6A3A20'); [L.poly(ell_pts(rr.uniform(170, 530), rr.uniform(300, 580), 20, 14, 0, 10), '#5A6A4A', alpha=0.7) for _ in range(14)]; L.tag('the Monitor\'s turret, crusted with coral')
        [L.stroke([(rr.uniform(160, 540), 600), (rr.uniform(160, 540), 640 + 20 * k)], '#8AC8E8', 3, alpha=0.7) for _ in range(8)]; L.tag('seawater pouring off'); fr.append(L)
    d = s.dur; s.frames(['rs0', 'rs1', 'rs2'], fr, 'HERO', 0.75, (330, 760), ['the Monitor\'s turret, raised in 2002'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]], path=[[0, 330, 1000], [d, 330, 720]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 720, '#C8A040', rough=0); g.tag('the barge deck, close'); [g.rect(x, 250, x + 40, 420, '#E87A2A', rough=0) for x in (100, 1200)]; g.tag('safety posts, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = YARD_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
