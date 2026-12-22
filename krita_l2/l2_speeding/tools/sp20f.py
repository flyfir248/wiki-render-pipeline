"""First speeding charge Short (20 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python sp20f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j20')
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
rng = np.random.default_rng(1896)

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



from env_speed import *
from crowd2 import crowd2
from rig2 import figure
DAY_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF4E0', opacity=0.25), dict(kind='birds', count=6, box=[0, 150, 1080, 700], color='#2A2A30', opacity=0.7)]
ROOM_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF0D0', opacity=0.3), dict(kind='shafts', count=3, color='#FFF0D0', opacity=0.12)]
GRADE = dict(contrast=1.05, lift=0.02, warm=0.04)


def village_bg(seed, far=False):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); wsky(b, BGW, 1350, r)
    b.rect(0, 1150, BGW, 1400, '#7A8A5A', rough=0, grad=0.2); b.tag('the Weald fields')
    hop_garden(b, 60, 520, 1250, 160, r); b.tag('a winter hop garden')
    oast(b, 820, 1260, 120, r); oast(b, 1100, 1270, 90, r); b.tag('oast houses')
    church(b, 650, 1240, 130); b.tag('the church tower')
    for x in (200, 560, 1000): b.poly(ell_pts(x, 1170, 60, 70, 0, 14, 0.3, r), '#4A5A3A'); b.stroke([(x, 1240), (x, 1160)], '#3A2E24', 6)
    b.tag('bare oaks'); return b


def village_mid(seed):
    r = np.random.default_rng(seed); m = new_layer(1300, 1100, 'street')
    cottage(m, 160, 520, 260, 220, r); cottage(m, 470, 520, 240, 200, r, door='#5A2A2A'); m.tag('brick cottages'); m.tag('hung-tile walls')
    cottage(m, 1130, 520, 280, 230, r, door='#2A3A5A'); pub_sign(m, 900, 540, 260); m.tag('the pub sign')
    street(m, 1300, 520, 1100, r); hedge(m, 640, 860, 540, 70, r); m.tag('a hedge')
    m.stroke([(30, 470), (30, 540)], '#3A2A1E', 5); m.rect(10, 450, 60, 475, '#EEE6D0', rough=0); m.tag('a fingerpost: TONBRIDGE')
    m.poly(ell_pts(700, 700, 40, 14, 0, 10), '#5A4A3A'); m.rect(690, 660, 720, 700, '#8A6A4A', rough=0); m.tag('a milk churn')
    for x in (300, 1000): m.stroke([(x, 540), (x, 410)], '#4A3A2A', 4); m.rect(x - 8, 400, x + 8, 420, '#3A3A40', rough=0)
    m.tag('a gas lamp')
    return m


def spin_frames(s, name, draw, n, pos, tag, depth=0.75, step=0.1, path=None):
    fr = []
    for k in range(n): L = new_layer(1100, 900, f'{name}{k}', krita=True); draw(L, k); L.tag(tag); fr.append(L)
    d = s.dur; ex = dict(path=path) if path else {}
    s.frames([f'{name}{k}' for k in range(n)], fr, 'HERO', depth, pos, [tag], schedule=[[round(t, 2), k % n] for k, t in enumerate(np.arange(0, d, step))], **ex)


def car_with_driver(L, k, x=550, base=820, s=520, who='arnold'):
    carriage(L, x, base, s, np.random.default_rng(5), spin=k * 0.17)
    figure(L, x - s * 0.36, base - s * 0.62, s * 1.02, who, 'sit', facing=1, view='34', rng=np.random.default_rng(6))
    L.stroke([(x + s * 0.0, base - s * 1.22), (x - s * 0.15, base - s * 1.05)], '#2A2420', max(3, s * 0.02))


# ---- s01 wide: a horseless carriage rolls through Paddock Wood
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Paddock Wood')
    s.layer('bg', village_bg(1), 'BG', 0.3, BGP)
    s.layer('street', village_mid(2), 'MID', 0.55, (-110, 640))
    spin_frames(s, 'car', lambda L, k: car_with_driver(L, k, s=380), 3, (-40, 1000), 'a horseless carriage rolling through', path=[[0, -260, 1000], [D['s01'], 160, 1000]])
    r = np.random.default_rng(3); g = new_layer(1300, 700, 'fg'); hedge(g, 0, 300, 640, 260, r, '#2E4A26'); hedge(g, 1000, 1320, 640, 300, r, '#2E4A26'); g.tag('hedgerow, close'); g.stroke([(1100, 700), (1120, 260)], '#4A3A2A', 14); g.tag('a gatepost')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a villager sees it
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Villager')
    s.layer('bg', village_bg(4), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'villager1896', ['neutral', 'surprise', 'surprise'], (1, 0), (20, 520), tag='a villager seeing a horseless carriage')
    r = np.random.default_rng(5); m = new_layer(1300, 800, 'gate'); m.rect(-20, 300, 1320, 800, '#8A7A5A', rough=0); m.tag('the street'); [m.rect(x, 200, x + 12, 400, '#E8E4DA', rough=0) for x in range(700, 1300, 40)]; m.stroke([(700, 240), (1300, 240)], '#E8E4DA', 8); m.tag('a white picket fence'); m.poly(ell_pts(200, 380, 60, 30, 0, 14), '#8A6A3A'); m.tag('a wicker basket'); m.rect(120, 330, 300, 380, '#C9302C', alpha=0.5, rough=0); m.tag('washing on a line'); m.stroke([(0, 120), (600, 140)], '#5A4A3A', 2); [m.rect(x, 130, x + 50, 200, c, rough=0) for x, c in ((80, '#F4F0E8'), (250, '#9AB0C8'), (420, '#E8D8B8'))]; m.tag('a hen'); m.poly(ell_pts(560, 420, 34, 24, 0, 12), '#8A5A3A'); m.tag('a watering can'); m.rect(400, 380, 470, 440, '#5A6A70', rough=0); m.stroke([(470, 400), (520, 370)], '#5A6A70', 6)
    s.layer('gate', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); hedge(g, -20, 1320, 600, 200, r, '#2E4A26'); g.tag('hedge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s03 wide: its driver, Walter Arnold
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.15), 'Walter Arnold')
    s.layer('bg', village_bg(7), 'BG', 0.3, BGP, blur=2)
    m = village_mid(8); s.layer('street', m, 'MID', 0.55, (-110, 600))
    spin_frames(s, 'car', lambda L, k: car_with_driver(L, k, s=560), 3, (-10, 760), 'Walter Arnold at the tiller', step=0.14, path=[[0, -40, 780], [D['s03'], 20, 760]])
    r = np.random.default_rng(9); g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 600, 90, 40, 0, 12), '#5A4A34', alpha=0.8) for x in (100, 400, 1200)]; g.tag('mud, close'); hedge(g, 900, 1320, 640, 220, r, '#2E4A26'); g.tag('hedge, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1240), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s04 medium: the law said 2 mph
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), '2 mph')
    s.layer('bg', village_bg(10), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'constable1896', ['talk', 'focus', 'talk'], (1, 0.1), (20, 500), mouths=[0.5, None, 0.6], tag='a village constable')
    m = new_layer(1300, 800, 'board'); m.rect(-20, 300, 1320, 800, '#8A7A5A', rough=0); m.tag('the street'); m.rect(820, 60, 1220, 520, '#5A4030', rough=0); m.tag('a parish noticeboard'); act_notice(m, 850, 90, 340, 400); m.tag('the 1865 Act notice'); m.rect(80, 250, 300, 300, '#3A3A40', rough=0); m.tag('a mounting block'); m.stroke([(380, 300), (380, 100)], '#4A3A2A', 6); m.rect(360, 80, 400, 110, '#3A3A40', rough=0); m.tag('a gas lamp'); m.tag('a horse trough'); m.rect(450, 230, 750, 300, '#6A6A70', rough=0); m.rect(460, 235, 740, 255, '#6A8AA8', rough=0)
    s.layer('board', m, 'MID', 0.5, (-110, 1240))
    r = np.random.default_rng(11); g = new_layer(1300, 700, 'fg'); hedge(g, -20, 1320, 600, 200, r, '#2E4A26'); g.tag('hedge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s05 wide: slower than walking (the man with the red flag walks ahead)
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('track', D['s05'], 0.4), 'Walking pace')
    s.layer('bg', village_bg(12), 'BG', 0.3, BGP)
    r = np.random.default_rng(13); m = village_mid(14); carriage(m, 560, 980, 300, r); m.tag('the carriage crawling behind'); s.layer('street', m, 'MID', 0.55, (-110, 640))
    walker_frames(s, 'flagman', ['walk_a', 'walk_b'], (600, 1000), h=560, view='34', facing=1, sched=walk_sched(D['s05'], 0.5), path=[[0, 600, 1030], [D['s05'], 680, 1030]], depth=0.75, objects=['a man walking ahead with a red flag'], key='flg', hold='flag')
    g = new_layer(1300, 700, 'fg'); hedge(g, 0, 260, 640, 260, r, '#2E4A26'); hedge(g, 1050, 1320, 640, 280, r, '#2E4A26'); g.tag('hedgerow, close'); g.tag('a milestone'); g.rect(820, 420, 900, 640, '#B8B0A0', rough=0)
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s06 medium: Arnold was going faster
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Faster')
    r = np.random.default_rng(15); b = village_bg(15); [b.stroke([(0, y), (BGW, y + r.uniform(-6, 6))], '#F4F0E8', 3, alpha=0.3) for y in r.uniform(900, 1500, 30)]; b.tag('a blurred hedgerow rushing past')
    s.layer('bg', b, 'BG', 0.3, BGP, blur=6)
    portrait_frames(s, 'arnold', ['grin', 'focus', 'grin'], (1, 0), (20, 520), tag='Walter Arnold going faster')
    m = new_layer(1300, 800, 'dash'); m.rect(-20, 300, 1320, 800, '#1A1A1E', rough=0, grad=0.3); m.tag('the carriage body'); m.stroke([(-20, 330), (1320, 330)], '#C9302C', 6); m.tag('red coachline'); m.stroke([(900, 300), (760, 40)], '#2A2A2E', 14); m.tag('the tiller'); m.rect(1100, 120, 1200, 300, BRASS, rough=0); m.tag('a brass lamp'); m.ellipse(1150, 210, 30, 30, '#FFF4C8'); m.poly(ell_pts(200, 260, 160, 40, 0, 14), '#5A2A22'); m.tag('the leather bench'); [m.ellipse(r.uniform(0, 1300), r.uniform(320, 700), 10, 6, '#5A4A34') for _ in range(14)]; m.tag('mud flecks')
    s.layer('dash', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); [g.stroke([(0, y), (1300, y)], '#3A5A2E', 30, alpha=0.6) for y in (460, 560, 650)]; g.tag('hedge streaking, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=8)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s07 wide: four summonses at the magistrates' court
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.12), 'Four summonses')
    r = np.random.default_rng(16); b = new_layer(BGW, BGH, 'bg'); courtroom(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1200, 'court')
    for j, x in enumerate((380, 650, 920)): figure(m, x, 560, 420, 'magistrate1896', 'stand', facing=(1 if j < 1 else -1), view='34', rng=np.random.default_rng(30 + j))
    m.tag('three magistrates'); m.rect(100, 230, 1200, 640, OAK, grad=0.3, light=LT, rough=0); m.tag('the magistrates\' bench'); m.rect(600, 160, 700, 230, OAK_D, rough=0)
    m.rect(-20, 700, 400, 1000, OAK_D, rough=0); m.tag('the dock'); m.rect(800, 760, 1320, 1000, OAK, rough=0); m.tag('the clerk\'s table'); m.rect(860, 700, 940, 760, '#3A3A40', rough=0); m.tag('an inkwell and quill'); m.stroke([(900, 700), (930, 640)], '#F4F0E8', 3); [m.rect(1000 + k * 30, 700 - k * 8, 1150, 760 - k * 8, '#E8DCC4', rough=0) for k in range(3)]; m.tag('law books')
    m.tag('a police witness'); m.rect(560, 640, 640, 900, '#1A1E2E', rough=0); m.poly(ell_pts(600, 600, 34, 40, 0, 12), '#ECB896'); m.poly([(566, 590), (600, 530), (636, 590)], '#1A1E2E', smooth=False)
    m.tag('the public gallery'); crowd2(m, r, 0, 1300, 1050, 1, 120, 30, key='#FFF0D0', haze='#8A7A60', hats=['none', 'cap'], props=False)
    s.layer('court', m, 'MID', 0.6, (-110, 600))
    fr = []
    for k in range(4):
        L = new_layer(900, 700, f'sum{k}', krita=True); [summons(L, 60 + j * 200, 120 + (j % 2) * 40, 170, r, j) for j in range(k + 1)]; L.tag('four summonses'); fr.append(L)
    d = s.dur; s.frames(['sum0', 'sum1', 'sum2', 'sum3'], fr, 'HERO', 0.75, (90, 1000), ['four summonses'], schedule=[[0, 0], [d * 0.25, 1], [d * 0.5, 2], [d * 0.72, 3]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 450, 1320, 700, OAK_D, rough=0, grad=0.3); g.tag('a pew back, close'); g.poly(ell_pts(150, 420, 90, 110, 0, 14), '#2A2420'); g.tag('a spectator\'s bowler, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=5)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s08 medium: one for exceeding 2 mph
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Exceeding')
    r = np.random.default_rng(17); b = new_layer(BGW, BGH, 'bg'); courtroom(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'magistrate1896', ['focus', 'talk', 'focus'], (1, 0.2), (20, 500), mouths=[None, 0.6, None], tag='a magistrate reading the charge',
                    props=lambda L, k: summons(L, 620, 900, 260, np.random.default_rng(2), 0))
    m = new_layer(1300, 800, 'bench'); m.rect(-20, 300, 1320, 800, OAK, rough=0, grad=0.3, light=LT); m.tag('the bench'); m.rect(60, 220, 200, 300, '#3A3A40', rough=0); m.tag('an inkwell'); m.stroke([(130, 220), (170, 120)], '#F4F0E8', 4); m.tag('a quill'); [m.rect(900 + k * 20, 260 - k * 14, 1200, 300 - k * 14, c, rough=0) for k, c in enumerate(('#5A2A22', '#2A3A5A', '#3A4A2A'))]; m.tag('law books'); m.rect(300, 250, 420, 300, '#C8A048', rough=0); m.tag('a brass bell'); m.tag('a water jug'); m.rect(500, 200, 560, 300, '#E8F0F4', alpha=0.7, rough=0)
    s.layer('bench', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, OAK_D, rough=0, grad=0.3); g.tag('bench edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s09 wide: the first speeding charge in history, driving off down the lane
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'First')
    s.layer('bg', village_bg(18), 'BG', 0.3, BGP)
    r = np.random.default_rng(19); m = new_layer(1300, 1100, 'lane'); street(m, 1300, 420, 1100, r); hedge(m, -20, 420, 440, 140, r); hedge(m, 880, 1320, 440, 160, r); m.tag('hedges either side'); oast(m, 1100, 300, 110, r); m.tag('a farm oast'); hop_garden(m, 0, 380, 300, 120, r); m.tag('hop poles'); m.tag('a fingerpost'); m.stroke([(820, 520), (820, 380)], '#3A2A1E', 5); m.rect(800, 370, 900, 395, '#EEE6D0', rough=0); m.tag('a farm cart'); m.rect(150, 480, 330, 540, '#7A5A3A', rough=0); m.poly(ell_pts(190, 560, 30, 30, 0, 14), '#3A2A1E')
    s.layer('lane', m, 'MID', 0.55, (-110, 700))
    spin_frames(s, 'car', lambda L, k: car_with_driver(L, k, s=420), 3, (100, 980), 'the first speeding motorist driving off', path=[[0, 100, 1000], [D['s09'], 260, 960]])
    g = new_layer(1300, 700, 'fg'); hedge(g, 0, 280, 640, 280, r, '#2E4A26'); hedge(g, 1040, 1320, 640, 300, r, '#2E4A26'); g.tag('hedgerow, close'); g.tag('a puddle, close'); g.poly(ell_pts(600, 640, 200, 30, 0, 14), '#9AA8B4', alpha=0.6)
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
