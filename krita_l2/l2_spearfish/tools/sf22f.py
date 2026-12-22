"""Spearfish Short (22 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python sf22f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j22')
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
rng = np.random.default_rng(1943)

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



from env_spear import *
from rig2 import figure
from crowd2 import crowd2
COLD_AT = [dict(kind='leaves', count=50, box=[0, 0, 1080, 1920], color='#F4FAFF', opacity=0.6), dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.3)]
WARM_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFE8B0', opacity=0.35), dict(kind='shafts', count=3, color='#FFE8B0', opacity=0.12)]
GRADE_C = dict(contrast=1.06, lift=0.03); GRADE_W = dict(contrast=1.05, lift=0.02, warm=0.06)


def town_bg(seed, warm=0.0):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); dsky(b, BGW, 1350, r, warm); hills(b, BGW, 1350, r, warm)
    b.rect(0, 1300, BGW, 1450, mix('#E8EEF4', '#7A8A5A', warm), rough=0); water_tower(b, 1100, 1310, 160); b.tag('the water tower'); b.rect(250, 1180, 300, 1310, '#E8E4DA', rough=0); b.poly([(240, 1180), (275, 1110), (310, 1180)], '#8A8A94', smooth=False); b.tag('a church steeple')
    return b


def main_street(seed, warm=0.0):
    r = np.random.default_rng(seed); m = new_layer(1300, 1100, 'street')
    storefront(m, -20, 520, 300, 360, r, col=BRICK, warm=warm); storefront(m, 300, 520, 260, 300, r, col='#C8B898', warm=warm); m.tag('Main Street stores'); m.tag('frosted windows'); m.tag('icicles')
    storefront(m, 960, 520, 360, 380, r, col='#8A4A3A', warm=warm, lit=False); m.tag('the bank')
    road(m, 1300, 520, 1100, r, warm); m.tag('a snowy road'); m.tag('tyre tracks')
    poster(m, 600, 300, 100, 140); m.tag('a war-bond poster'); m.stroke([(760, 520), (760, 300)], '#3A3A40', 6); m.rect(740, 280, 780, 310, '#3A3A40', rough=0); m.tag('a street lamp')
    m.stroke([(860, 520), (860, 180)], '#5A4A3A', 8); m.stroke([(820, 200), (900, 200)], '#5A4A3A', 5); [m.stroke([(-20, 200 + k * 8), (1320, 210 + k * 8)], '#2A2A30', 1) for k in range(2)]; m.tag('a telephone pole')
    return m


def therm_frames(s, vals, pos, tag, sched=None, warm=0.0):
    fr = []
    for k, v in enumerate(vals):
        L = new_layer(600, 1300, f'th{k}', krita=True); L.rect(80, 40, 520, 1300, mix('#8A5A40', '#A86A48', warm), grad=0.3, light=LT, rough=0); [L.stroke([(80, 40 + j * 40), (520, 40 + j * 40)], '#6A4A34', 2, alpha=0.4) for j in range(32)]
        thermometer(L, 300, 700, 400, v, np.random.default_rng(1)); icicles(L, 80, 520, 40, np.random.default_rng(2), max(0.0, 1 - warm - k * 0.3 * (warm > 0)), drip=warm)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'th{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=sched or [[d * k / len(fr), k] for k in range(len(fr))])


def porch_fg(warm, seed):
    r = np.random.default_rng(seed); g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, '#5A4030', rough=0); [g.stroke([(x, 460), (x, 700)], '#3A2A1E', 2) for x in range(0, 1300, 90)]; g.tag('porch boards, close')
    g.rect(1100, 100, 1160, 460, '#6A4A34', rough=0); icicles(g, 1060, 1200, 100, r, 1 - warm); g.tag('a porch post with icicles')
    if warm < 0.5: [g.poly(ell_pts(r.uniform(0, 1300), 470, r.uniform(60, 120), 18, 0, 12), FROST) for _ in range(5)]
    return g


# ---- s01 wide: freezing morning in Spearfish
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Freezing')
    s.layer('bg', town_bg(1), 'BG', 0.3, BGP)
    s.layer('street', main_street(2), 'MID', 0.55, (-110, 640))
    walker_frames(s, 'druggist1943', ['walk_a', 'walk_b'], (420, 1060), h=420, view='back', sched=walk_sched(D['s01']), path=[[0, 380, 1100], [D['s01'], 460, 1050]], depth=0.75, objects=['a man walking to open his store'], key='dru')
    r = np.random.default_rng(3); g = new_layer(1300, 700, 'fg'); sedan(g, 1100, 620, 260, r); g.tag('a frosted 1940s sedan, close'); [g.poly(ell_pts(x, 640, 140, 50, 0, 12, 0.3, r), FROST) for x in (100, 400)]; g.tag('snowbanks')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = COLD_AT; s.grade = GRADE_C; s.save()

# ---- s02 medium: a townswoman in the cold
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Cold')
    s.layer('bg', town_bg(4), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'woman1943', ['focus', 'surprise', 'focus'], (1, 0), (20, 520), tag='a townswoman in the freezing dawn',
                    props=lambda L, k: [L.poly(ell_pts(760 + j * 40 + k * 20, 560 - j * 30, 24 + j * 8, 16 + j * 5, 0, 12), '#F4FAFF', alpha=0.5 - j * 0.1) for j in range(4)])
    r = np.random.default_rng(5); m = new_layer(1300, 800, 'walk'); m.rect(-20, 300, 1320, 800, '#E8EEF4', rough=0); m.tag('a snowy sidewalk'); storefront(m, 700, 300, 620, 300, r); m.tag('a frosted shop window'); m.tag('icicles on the awning'); m.rect(80, 220, 200, 300, '#6A4A34', rough=0); m.tag('a crate'); m.poly(ell_pts(140, 220, 70, 20, 0, 12), FROST); m.tag('snow on the crate'); m.tag('milk bottles'); [m.rect(300 + j * 30, 240, 320 + j * 30, 300, '#F4F2EC', rough=0) for j in range(3)]
    s.layer('walk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#F4FAFF', rough=0, grad=0.3); g.tag('a snowbank, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = COLD_AT; s.grade = GRADE_C; s.save()

# ---- s03 wide: 7:30, -4 F
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.15), 'Minus four')
    s.layer('bg', town_bg(6), 'BG', 0.3, BGP, blur=2)
    s.layer('street', main_street(7), 'MID', 0.55, (-110, 640))
    therm_frames(s, [-4], (240, 700), 'the porch thermometer at minus four')
    s.layer('fg', porch_fg(0.0, 8), 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = COLD_AT; s.grade = GRADE_C; s.save()

# ---- s04 medium: the chinook rushes in
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Chinook')
    b = town_bg(9, 0.3); wind(b, BGW, BGH, np.random.default_rng(9), 40); b.tag('the chinook wind'); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'druggist1943', ['focus', 'surprise', 'grin'], (1, -0.2), (20, 520), tag='a storekeeper feeling the warm wind')
    r = np.random.default_rng(11); m = new_layer(1300, 800, 'walk'); m.rect(-20, 300, 1320, 800, '#D8E0E8', rough=0); m.tag('the sidewalk'); storefront(m, 700, 300, 620, 300, r, warm=0.3); m.tag('his drugstore'); m.tag('a broom'); m.stroke([(200, 300), (260, 80)], '#C8A060', 6); m.poly([(180, 300), (230, 260), (260, 300)], '#C8A060', smooth=False); m.tag('a newspaper stand'); m.rect(400, 200, 520, 300, '#3A4A6A', rough=0); m.tag('newspapers flapping'); [m.poly([(420 + j * 30, 190), (450 + j * 30, 150), (460 + j * 30, 190)], '#F4F2EC', smooth=False) for j in range(3)]; m.tag('newspapers'); m.poly(ell_pts(600, 330, 50, 16, 0, 12), '#F4F2EC'); m.tag('a blown-off hat')
    s.layer('walk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#E8EEF4', rough=0, grad=0.3); g.tag('a snowbank, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = WARM_AT; s.grade = GRADE_W; s.save()

# ---- s05 wide: 7:32, 45 F
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Forty-five')
    b = town_bg(12, 0.6); wind(b, BGW, BGH, np.random.default_rng(12), 30); b.tag('warm wind streaks'); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    s.layer('street', main_street(13, 0.6), 'MID', 0.55, (-110, 640))
    therm_frames(s, [-4, 20, 45], (240, 700), 'the thermometer leaping to 45', sched=[[0, 0], [D['s05'] * 0.08, 1], [D['s05'] * 0.18, 2]], warm=0.6)
    s.layer('fg', porch_fg(0.6, 14), 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = WARM_AT; s.grade = GRADE_W; s.save()

# ---- s06 medium: 2 minutes, a world record
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Record')
    b = town_bg(15, 0.7); wind(b, BGW, BGH, np.random.default_rng(15), 30); b.tag('warm wind'); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    def clock(L, k):
        L.poly(ell_pts(820, 960, 100, 100, 0, 30), '#F4F0E4', grad=0.3, light=LT); L.stroke([(820 + np.cos(a) * 100, 960 + np.sin(a) * 100) for a in np.linspace(0, 6.3, 40)], '#5A4A3A', 10)
        m = 30 + k; a = -np.pi / 2 + m / 60 * 2 * np.pi; L.stroke([(820, 960), (820 + np.cos(a) * 80, 960 + np.sin(a) * 80)], '#1A1A1E', 5); h = -np.pi / 2 + (7.5 + k / 60) / 12 * 2 * np.pi; L.stroke([(820, 960), (820 + np.cos(h) * 50, 960 + np.sin(h) * 50)], '#1A1A1E', 8)
    portrait_frames(s, 'woman1943', ['surprise', 'grin', 'grin'], (1, 0), (-40, 520), tag='a townswoman throwing off her scarf', props=lambda L, k: clock(L, k))
    r = np.random.default_rng(16); m = new_layer(1300, 800, 'walk'); m.rect(-20, 300, 1320, 800, '#8A9AA0', rough=0); m.tag('a wet sidewalk'); storefront(m, 700, 300, 620, 300, r, warm=0.8); m.tag('clear shop windows'); m.tag('dripping icicles'); [m.ellipse(x, 280, 3, 6, '#BFE4F4') for x in range(720, 1300, 30)]; m.tag('puddles'); [m.poly(ell_pts(x, 360, 80, 12, 0, 12), '#9AC0D8', alpha=0.6) for x in (200, 500)]; m.tag('a dropped scarf'); m.poly(ell_pts(300, 320, 60, 16, 0.2, 12), '#C8A040'); m.tag('a scarf'); m.rect(560, 230, 640, 300, '#6A4A34', rough=0); m.tag('a wet bench')
    s.layer('walk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#9AA8B0', rough=0, grad=0.3); g.tag('melting snow, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = WARM_AT; s.grade = GRADE_W; s.save()

# ---- s07 wide: 9 a.m., 54 F
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.12), 'Fifty-four')
    s.layer('bg', town_bg(17, 1.0), 'BG', 0.3, BGP)
    r = np.random.default_rng(18); m = main_street(18, 1.0); crowd2(m, r, 300, 1000, 560, 1, 90, 110, key='#FFE8B0', haze='#8A7A60', hats=['none', 'cap'], props=False); m.tag('townspeople out in shirtsleeves'); [m.stroke([(x, 600), (x + 10, 520), (x - 10, 450)], '#F4F4F0', 6, alpha=0.4) for x in (200, 600, 1100)]; m.tag('steam rising off the road')
    s.layer('street', m, 'MID', 0.55, (-110, 640))
    therm_frames(s, [45, 54], (240, 700), 'the thermometer at 54', warm=1.0)
    s.layer('fg', porch_fg(1.0, 19), 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = WARM_AT; s.grade = GRADE_W; s.save()

# ---- s08 medium: the wind suddenly died
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Wind died')
    s.layer('bg', town_bg(20, 0.8), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'druggist1943', ['grin', 'surprise', 'surprise'], (1, 0), (20, 520), tag='the storekeeper as the wind dies')
    r = np.random.default_rng(21); m = new_layer(1300, 800, 'walk'); m.rect(-20, 300, 1320, 800, '#8A9AA0', rough=0); m.tag('the wet sidewalk'); storefront(m, 700, 300, 620, 300, r, warm=0.8); m.tag('the drugstore'); m.stroke([(300, 300), (300, 40)], '#C8C8D0', 6); m.poly([(300, 40), (300, 200), (340, 190), (330, 60)], '#C9302C', smooth=False); m.tag('a flag falling limp'); m.tag('a weather vane'); m.stroke([(500, 120), (600, 120)], '#3A3A40', 4); m.poly([(600, 110), (630, 120), (600, 130)], '#3A3A40', smooth=False); m.tag('a puddle'); m.poly(ell_pts(200, 360, 90, 14, 0, 12), '#9AC0D8', alpha=0.6); m.tag('puddles'); m.rect(80, 220, 160, 300, '#5A6A74', rough=0); m.tag('a mailbox')
    s.layer('walk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#9AA8B0', rough=0, grad=0.3); g.tag('slush, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = WARM_AT; s.grade = GRADE_W; s.save()

# ---- s09 wide: 27 minutes later, back to -4
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Crash')
    s.layer('bg', town_bg(22, 0.0), 'BG', 0.3, BGP)
    m = main_street(23, 0.0); r = np.random.default_rng(23); [m.poly(ell_pts(x, 700, 80, 14, 0, 12), '#C8E4F4') for x in (200, 700, 1100)]; m.tag('puddles frozen to ice'); s.layer('street', m, 'MID', 0.55, (-110, 640))
    therm_frames(s, [54, 20, -4], (240, 700), 'the thermometer crashing to minus four', sched=[[0, 0], [D['s09'] * 0.3, 1], [D['s09'] * 0.6, 2]])
    s.layer('fg', porch_fg(0.0, 24), 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = COLD_AT; s.grade = GRADE_C; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
