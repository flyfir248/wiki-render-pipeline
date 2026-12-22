"""Prohibition Short (16 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python p16f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j16')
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
rng = np.random.default_rng(1919)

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



from env_pro import *
from rig2 import figure
from crowd2 import crowd2
import crowd2 as C2
SNOW_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#F4F0E8', opacity=0.3), dict(kind='leaves', count=60, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.45)]
IN_AT = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#FFE8C0', opacity=0.35), dict(kind='shafts', count=3, color='#FFF0D0', opacity=0.14)]
SMOKE_AT = [dict(kind='dust', count=100, box=[0, 0, 1080, 1920], color='#FFD8A0', opacity=0.4), dict(kind='shafts', count=3, color='#FFD890', opacity=0.16)]
PARTY_AT = [dict(kind='leaves', count=90, box=[0, 0, 1080, 1920], color='#F4F0E8', opacity=0.6), dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF0D0', opacity=0.3)]
GRADE = dict(contrast=1.06, lift=0.02)
OLD = ['#2A2C38', '#3A3A44', '#4A4440', '#1E1A1A', '#3A4A3A', '#5A4A3A', '#6A5A4A']


def ocrowd(L, r, *a, **k):
    o = C2.COATS; C2.COATS = OLD; crowd2(L, r, *a, **k); C2.COATS = o


def ch_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); chamber(b, BGW, BGH, r); return b


def sal_bg(seed=9, dim=0.0):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); saloon(b, BGW, BGH, r, dim); return b


def bar_mid(seed, name='bar'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); bar_counter(m, 1300, 320, 800, r); m.tag('a bowl of pretzels'); m.poly(ell_pts(500, 300, 50, 16, 0, 12), '#C88A4A'); m.tag('a bar towel'); m.rect(700, 290, 780, 310, WHITE, rough=0)
    return m


# ---- s01 wide: 16 Jan 1919, Lincoln, Nebraska
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Lincoln, 1919')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); wsky(b, BGW, 1250, r); [b.rect(x, 1250 - r.uniform(160, 300), x + 150, 1250, mix('#A85A3A', '#C8C8CC', 0.5), rough=0) for x in range(-40, BGW, 180)]; b.tag('brick blocks'); b.tag('a grain elevator'); b.rect(1150, 800, 1230, 1250, '#B8B0A0', rough=0); b.tag('telegraph poles'); [b.stroke([(x, 1250), (x, 900)], '#4A3A2A', 6) for x in (100, 500, 900)]; b.stroke([(-20, 920), (BGW + 20, 930)], '#2A2A30', 2)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'cap'); capitol1888(m, 60, 1240, 720, 400, r); snow_street(m, 1300, 720, 1100, r); model_t(m, 250, 950, 160); model_t(m, 1050, 1000, 170, '#2A2A30')
    for k, x in enumerate((120, 980)): figure(m, x, 840, 220, 'wctu1919', 'point' if k else 'stand', facing=1 if k == 0 else -1, rng=np.random.default_rng(40 + k))
    banner(m, 60, 640, 180, 60); banner(m, 1080, 650, 180, 60, col=WHITE, text_col=RED); m.tag('temperance campaigners'); m.tag('banners: vote dry'); ocrowd(m, r, 400, 900, 700, 1, 70, 80, key='#F4F0E8', haze='#8A94A4', hats=['none'], props=False); m.tag('a crowd on the capitol steps')
    s.layer('cap', m, 'MID', 0.55, (-110, 580))
    walker_frames(s, 'senator1919', ['walk_a', 'walk_b'], (420, 1080), h=400, view='back', sched=walk_sched(D['s01']), path=[[0, 420, 1110], [D['s01'], 470, 1050]], depth=0.75, objects=['a legislator heading in to vote'], key='sen')
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#E8EEF4', rough=0, grad=0.2); [g.ellipse(r.uniform(0, 1300), r.uniform(420, 700), r.uniform(40, 100), r.uniform(10, 24), '#FFFFFF') for _ in range(12)]; g.tag('snowbank, close'); g.stroke([(1220, 700), (1220, 0)], '#1A1A22', 14); g.tag('lamp post')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = SNOW_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a Nebraska legislator votes yes
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Voting yes')
    s.layer('bg', ch_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'senator1919', ['focus', 'talk', 'smile'], (1, 0.0), (20, 520), mouths=[None, 0.6, None], tag='a Nebraska legislator voting yes')
    r = np.random.default_rng(10); m = new_layer(1300, 800, 'desk'); m.rect(-20, 300, 1320, 800, OAK, rough=0, grad=0.3); m.tag('his desk'); m.rect(200, 240, 420, 300, WHITE, rough=0); m.tag('the resolution'); m.rect(600, 230, 640, 300, '#1A1A1E', rough=0); m.tag('an inkwell'); m.stroke([(660, 300), (720, 200)], '#F4F0E8', 3); m.tag('a pen'); m.rect(900, 250, 1100, 300, '#C8B898', rough=0); m.tag('a stack of telegrams'); m.ellipse(1200, 280, 30, 20, '#3A3A40'); m.tag('a brass desk bell')
    s.layer('desk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, OAK_D, rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s03 wide: the 36th state
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.1), '36th state')
    s.layer('bg', ch_bg(11), 'BG', 0.3, BGP)
    r = np.random.default_rng(12); m = new_layer(1300, 1000, 'floor'); desks(m, 1300, 500, 1000, r); ocrowd(m, r, 0, 1300, 440, 2, 90, 120, key=AMBER, haze='#7A3A2A', hats=['none'], props=False); m.tag('legislators standing to vote'); m.tag('the speaker\'s rostrum'); m.rect(520, 300, 780, 460, OAK_D, rough=0); m.tag('a gavel'); m.rect(620, 280, 680, 300, OAK, rough=0); m.tag('a page boy running a message'); figure(m, 400, 520, 200, 'operator1910', 'walk_a', facing=1, rng=np.random.default_rng(60)); m.tag('spittoons'); [m.ellipse(x, 980, 20, 14, BRASS) for x in (250, 1050)]
    us_map(m, 1150, 200, 300, r, 36)
    s.layer('floor', m, 'MID', 0.6, (-110, 900))
    fr = []
    for k in range(3):
        L = new_layer(900, 700, f'tal{k}', krita=True); tally(L, 450, 350, 400, 34 + k, np.random.default_rng(13)); L.tag('the tally reaching 36'); fr.append(L)
    d = s.dur; s.frames(['tal0', 'tal1', 'tal2'], fr, 'HERO', 0.75, (90, 380), ['the tally reaching 36'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.6, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, OAK_D, rough=0, grad=0.3); g.tag('desk edge, close'); g.rect(100, 360, 300, 420, WHITE, rough=0); g.tag('ballot papers')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=4)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s04 medium: banned making, moving and selling
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Banned')
    r = np.random.default_rng(14); b = new_layer(BGW, BGH, 'bg'); wsky(b, BGW, BGH * 0.5, r); b.rect(0, BGH * 0.3, BGW, BGH, '#8A7A6A', rough=0); b.tag('a brewery yard'); b.rect(BGW * 0.6, BGH * 0.1, BGW * 0.75, BGH * 0.5, '#A85A3A', rough=0); b.tag('a brick chimney'); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'agent1920', ['focus', 'talk', 'focus'], (1, 0.1), (20, 520), mouths=[None, 0.5, None], tag='a Prohibition agent')
    m = new_layer(1300, 800, 'brew'); barrels(m, 650, 600, 220, r, 5, smashed=True); m.tag('an axe'); m.stroke([(1100, 600), (1250, 300)], OAK, 12); m.poly([(1230, 280), (1290, 310), (1270, 360)], '#8A8A90', smooth=False); m.tag('a beer truck'); m.rect(-20, 200, 200, 600, '#2A3A2A', rough=0); m.tag('crates of bottles'); bottles(m, 900, 1100, 600, r, 6)
    s.layer('brew', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#5A4A3A', rough=0, grad=0.3); g.tag('wet cobbles, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = SNOW_AT; s.grade = GRADE; s.save()

# ---- s05 wide: it never made drinking illegal
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Still legal')
    r = np.random.default_rng(15); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH * 0.62, '#C8B890', grad=0.25, light=LT, rough=0); [b.stroke([(x, 0), (x, BGH * 0.62)], '#B8A880', 8, alpha=0.5, smooth=False) for x in range(0, BGW, 60)]; b.tag('a striped-wallpaper parlour')
    b.rect(BGW * 0.1, BGH * 0.1, BGW * 0.35, BGH * 0.4, '#C8D0D8', rough=0); b.tag('a lace-curtained window'); b.rect(BGW * 0.6, BGH * 0.12, BGW * 0.8, BGH * 0.3, OAK_D, rough=0); b.tag('a family photograph'); b.rect(0, BGH * 0.62, BGW, BGH, '#7A3A2A', rough=0); b.tag('a patterned rug'); b.rect(BGW * 0.82, BGH * 0.3, BGW * 0.95, BGH * 0.62, OAK, rough=0); b.tag('a gramophone cabinet')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'parlour'); m.rect(-20, 600, 1320, 1000, OAK, rough=0, grad=0.3); m.tag('a dining table'); figure(m, 220, 620, 440, 'celebrant1933', 'sit', facing=1, rng=np.random.default_rng(16)); figure(m, 1080, 620, 420, 'wctu1919', 'sit', facing=-1, rng=np.random.default_rng(17)); m.tag('a couple at home')
    m.tag('a teapot'); m.poly(ell_pts(560, 560, 50, 40, 0, 12), WHITE, grad=0.3, light=LT); m.tag('a plate of biscuits'); m.poly(ell_pts(760, 590, 60, 14, 0, 12), '#E8D8B0'); m.tag('a newspaper: dry law'); m.rect(860, 560, 1000, 600, '#E8E4DA', rough=0); m.tag('an oil lamp'); m.rect(420, 500, 450, 600, BRASS, rough=0); m.tag('a pantry stocked with bottles'); bottles(m, 20, 300, 400, r, 6)
    s.layer('parlour', m, 'MID', 0.6, (-110, 860))
    fr = []
    for k in range(3):
        L = new_layer(700, 700, f'pour{k}', krita=True); L.rect(300, 200, 380, 520, '#5A3A1A', alpha=0.9, rough=0); L.rect(325, 120, 355, 200, '#5A3A1A', rough=0); L.rect(310, 320, 370, 400, WHITE, rough=0)
        L.rect(440, 440, 540, 600, '#E8E4DA', alpha=0.5, rough=0); L.rect(444, 600 - k * 50, 536, 600, '#C8803A', alpha=0.85, rough=0); L.tag('a drink poured at home, legally'); fr.append(L)
    d = s.dur; s.frames(['pour0', 'pour1', 'pour2'], fr, 'HERO', 0.75, (190, 900), ['a drink poured at home, legally'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 450, 1320, 700, OAK_D, rough=0, grad=0.3); g.tag('table edge, close'); g.poly(ell_pts(1100, 440, 120, 30, 0, 14), WHITE); g.tag('a lace doily')
    s.layer('fg', g, 'FG', 1.3, (-110, 1280), blur=4)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s06 medium: 17 Jan 1920, last orders
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Last orders')
    s.layer('bg', sal_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'bartender1920', ['worried', 'talk', 'worried'], (1, 0.1), (20, 520), mouths=[None, 0.6, None], tag='a bartender on the last night')
    m = bar_mid(18); m.tag('a sign: closing at midnight'); m.rect(1000, 120, 1250, 220, '#1A1A1E', rough=0); [m.stroke([(1020, 150 + k * 30), (1230, 150 + k * 30)], WHITE, 4) for k in range(2)]
    s.layer('bar', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, OAK_D, rough=0, grad=0.3); g.tag('bar edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s07 wide: almost fourteen years: the speakeasy
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.1), 'Speakeasy')
    r = np.random.default_rng(19); b = new_layer(BGW, BGH, 'bg'); speakeasy(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'club'); [figure(m, x, 560, 300, 'celebrant1933', 'stand', facing=1, rng=np.random.default_rng(50 + k)) for k, x in enumerate((80, 200, 320))]; m.tag('a jazz band')
    m.stroke([(110, 420), (200, 400)], BRASS, 8); m.tag('a trumpet'); m.poly(ell_pts(330, 500, 40, 60, 0, 12), OAK); m.tag('a double bass'); m.tag('an upright piano'); m.rect(-20, 400, 60, 560, '#2A1A16', rough=0); m.rect(-20, 470, 60, 490, WHITE, rough=0); m.tag('a drum kit'); m.ellipse(260, 540, 40, 24, '#C9302C'); m.rect(-20, 640, 1320, 1000, '#2A1A16', rough=0); [m.poly(ell_pts(x, 700, 80, 24, 0, 14), '#3A2A22') for x in (500, 800, 1100)]; m.tag('little round tables')
    ocrowd(m, r, 400, 1300, 620, 2, 110, 150, key=AMBER, haze=PLUM, hats=['none'], props=False); m.tag('people drinking in secret'); m.tag('cocktail glasses'); [m.poly([(x - 14, 660), (x + 14, 660), (x, 690)], '#E8E4DA', alpha=0.8, smooth=False) for x in (500, 800, 1100)]; m.tag('cigarette smoke'); [m.poly(ell_pts(r.uniform(400, 1300), r.uniform(300, 600), 80, 20, 0, 12, 0.2, r), '#C8B8C8', alpha=0.3) for _ in range(5)]
    m.rect(-20, -20, 1320, 1020, '#0A0610', alpha=0.25, rough=0)
    s.layer('club', m, 'MID', 0.6, (-110, 860))
    walker_frames(s, 'flapper', ['stand', 'point', 'stand'], (300, 860), h=520, view='34', sched=[[0, 0], [D['s07'] * 0.35, 1], [D['s07'] * 0.7, 2]], depth=0.75, objects=['a flapper dancing'], key='fla')
    g = new_layer(1300, 700, 'fg'); g.poly(ell_pts(1050, 520, 260, 90, 0, 16), '#3A2A22'); g.tag('a table, close'); g.rect(1000, 360, 1040, 440, '#C8803A', alpha=0.8, rough=0); g.tag('a teacup of gin')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = SMOKE_AT; s.grade = GRADE; s.save()

# ---- s08 medium: December 1933, the 21st Amendment
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Repeal')
    s.layer('bg', sal_bg(20), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'celebrant1933', ['surprise', 'grin', 'grin'], (1, -0.1), (20, 520), tag='a man celebrating repeal',
                    props=lambda L, k: (L.rect(760, 1000 - k * 20, 880, 1180 - k * 20, '#E8D8A0', alpha=0.8, rough=0), L.rect(756, 980 - k * 20, 884, 1010 - k * 20, WHITE, alpha=0.9, rough=0)))
    m = bar_mid(21); m.tag('a newspaper: repeal'); m.rect(100, 120, 400, 220, '#E8E4DA', rough=0); [m.stroke([(120, 150 + k * 25), (380, 150 + k * 25)], '#1A1A1E', 6 if k == 0 else 2) for k in range(4)]
    s.layer('bar', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, OAK_D, rough=0, grad=0.3); g.tag('bar edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = PARTY_AT; s.grade = GRADE; s.save()

# ---- s09 wide: the only amendment ever repealed
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Repealed')
    r = np.random.default_rng(22); b = new_layer(BGW, BGH, 'bg'); wsky(b, BGW, 1250, r); [b.rect(x, 1250 - r.uniform(400, 700), x + 160, 1250, mix('#A85A3A', '#C8C0B0', r.random()), rough=0) for x in range(-40, BGW, 180)]; b.tag('city blocks'); b.tag('fire escapes'); b.tag('bunting strung across the street'); [b.stroke([(-20, 700 + k * 120), (BGW + 20, 760 + k * 120)], c, 10) for k, c in enumerate((RED, WHITE, BLUE))]
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'street'); m.rect(-20, 600, 1320, 1100, '#6A6A6E', rough=0, grad=0.2); m.tag('the street'); ocrowd(m, r, 0, 1300, 560, 3, 100, 160, key='#F4F0E8', haze='#8A94A4', hats=['none'], props=False); m.tag('a cheering crowd'); banner(m, 100, 260, 300, 90); banner(m, 900, 280, 300, 90, col=BLUE); m.tag('banners: happy days are here again')
    m.tag('hats thrown in the air'); [m.poly(ell_pts(r.uniform(0, 1300), r.uniform(100, 400), 30, 10, 0, 10), '#2A2A30') for _ in range(5)]; m.tag('a saloon reopening'); m.rect(500, 200, 800, 560, '#6A3A24', rough=0); m.rect(540, 260, 760, 420, AMBER, alpha=0.6, rough=0); m.tag('a policeman watching'); figure(m, 1200, 640, 300, 'agent1920', 'stand', facing=-1, rng=np.random.default_rng(23))
    m.tag('confetti'); [m.rect(x, y, x + 8, y + 6, c, rough=0) for x, y, c in zip(r.uniform(0, 1300, 60), r.uniform(0, 600, 60), r.choice([RED, WHITE, BLUE, AMBER], 60))]; m.tag('a newsboy'); figure(m, 80, 660, 240, 'leonard', 'point', facing=1, rng=np.random.default_rng(61)); m.tag('Stars and Stripes flags'); [banner(m, x, 120, 90, 50, col=c, lines=2) for x, c in ((420, RED), (840, BLUE))]
    s.layer('street', m, 'MID', 0.6, (-110, 640))
    h = new_layer(1000, 600, 'truck', krita=True); model_t(h, 400, 560, 500, '#B8302C'); barrels(h, 280, 320, 110, np.random.default_rng(24), 4); h.tag('the first legal beer truck'); s.layer('truck', h, 'HERO', 0.75, (40, 1100))
    g = new_layer(1300, 700, 'fg'); ocrowd(g, r, 0, 1300, 560, 1, 240, 280, key='#F4F0E8', haze='#8A94A4', hats=['none'], props=False); g.tag('heads, close'); g.tag('waving arms')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = PARTY_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
