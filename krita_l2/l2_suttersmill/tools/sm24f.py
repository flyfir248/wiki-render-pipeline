"""Sutter's Mill Short (24 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python sm24f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j24')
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
rng = np.random.default_rng(1848)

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



from env_sutter import *
from rig2 import figure
from crowd2 import crowd2
DAY_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF4D8', opacity=0.3), dict(kind='birds', count=5, box=[0, 150, 1080, 700], color='#2A2A30', opacity=0.7)]
GOLD_AT = [dict(kind='dust', count=90, box=[0, 0, 1080, 1920], color='#FFE88A', opacity=0.4), dict(kind='shafts', count=3, color='#FFF0C0', opacity=0.14)]
GRADE = dict(contrast=1.06, lift=0.02, warm=0.05)


def valley_bg(seed, muddy=0.0):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); csky(b, BGW, 1300, r); foothills(b, BGW, 1300, r); river(b, BGW, 1300, BGH, r, muddy); return b


def mill_mid(seed, glint=0.0):
    r = np.random.default_rng(seed); m = new_layer(1300, 1100, 'mill'); m.rect(-20, 500, 1320, 1100, '#8A7A50', rough=0, grad=0.25); [m.poly(ell_pts(r.uniform(0, 1300), r.uniform(560, 1100), r.uniform(20, 60), r.uniform(6, 14), 0, 10), '#7A6A44', alpha=0.6) for _ in range(30)]; m.tag('the gravel bank'); mill(m, 560, 520, 300, r, 0.6); m.tag('the half-built sawmill'); m.tag('its timber frame'); m.tag('the waterwheel')
    tailrace(m, 0, 1300, 760, 70, r, glint); m.tag('the tailrace channel')
    [m.rect(x, 470, x + 150, 500, TIMBER, rough=0) for x in (900, 1000)]; m.tag('stacked lumber'); m.stroke([(1150, 520), (1180, 380)], TIMBER_D, 4); m.poly([(1150, 380), (1220, 380), (1200, 400)], '#5A5A60', smooth=False); m.tag('an axe in a stump'); m.rect(1140, 480, 1210, 520, '#7A5A34', rough=0)
    m.tag('a sawpit'); m.rect(50, 480, 300, 520, '#3A2A1E', rough=0); m.tag('a wheelbarrow'); m.poly([(330, 500), (420, 500), (400, 530)], '#8A6A44', smooth=False); m.poly(ell_pts(340, 530, 14, 14, 0, 10), '#3A2A1E')
    return m


# ---- s01 wide: 24 Jan 1848, James Marshall building a sawmill
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Sawmill')
    s.layer('bg', valley_bg(1), 'BG', 0.3, BGP)
    s.layer('mill', mill_mid(2), 'MID', 0.55, (-110, 640))
    walker_frames(s, 'marshall1848', ['stand', 'point', 'stand'], (620, 1060), h=420, view='34', facing=-1, sched=[[0, 0], [D['s01'] * 0.35, 1], [D['s01'] * 0.75, 2]], depth=0.75, objects=['James Marshall at the mill'], key='mar', hold='hammer')
    r = np.random.default_rng(3); g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 600, 140, 70, 0, 12, 0.3, r), '#5A6A3A') for x in (60, 1240)]; g.tag('manzanita bushes, close'); g.poly(ell_pts(300, 640, 120, 40, 0, 12), '#8A8A80'); g.tag('a river boulder, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s02 medium: the carpenter
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Marshall')
    s.layer('bg', valley_bg(4), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'marshall1848', ['focus', 'talk', 'focus'], (1, 0.1), (20, 520), mouths=[None, 0.5, None], tag='James Marshall, carpenter')
    r = np.random.default_rng(5); m = new_layer(1300, 800, 'bench'); m.rect(-20, 300, 1320, 800, '#8A6A44', rough=0, grad=0.3, light=LT); m.tag('a workbench'); [m.rect(x, 240, x + 300, 300, TIMBER, rough=0) for x in (100, 800)]; m.tag('planks'); m.stroke([(500, 280), (700, 260)], '#8A8A90', 8); m.tag('a saw'); m.rect(450, 270, 520, 300, '#5A3A24', rough=0); m.tag('a mallet'); [m.poly(ell_pts(x, 330, 6, 3, 0, 6), '#E8D8A8') for x in r.uniform(0, 1300, 20)]; m.tag('wood shavings'); m.poly([(1150, 300), (1200, 200), (1250, 300)], '#8A8A90', smooth=False); m.tag('a set square')
    s.layer('bench', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#5A4A34', rough=0, grad=0.3); g.tag('bench edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s03 medium: the mill belonged to John Sutter
if want('s03'):
    s = Shot('s03', D['s03'], 'medium', cam('push', D['s03'], 1.2), 'Sutter')
    r = np.random.default_rng(6); b = valley_bg(6); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'sutter1848', ['smile', 'talk', 'smile'], (1, 0), (20, 520), mouths=[None, 0.5, None], tag='John Sutter, the owner')
    m = new_layer(1300, 800, 'fort'); fort(m, 900, 300, 380, r); m.rect(-20, 300, 1320, 800, '#C8B888', rough=0); m.tag('the fort yard'); cow(m, 200, 300, 120, 1); cow(m, 420, 310, 100, -1, '#3A2A1E'); m.tag('his cattle'); m.stroke([(600, 300), (600, 120)], '#6A4A2A', 6); m.poly([(600, 120), (700, 140), (600, 170)], '#C9302C', smooth=False); m.tag('a flag'); m.rect(30, 230, 120, 300, '#8A6A44', rough=0); m.tag('a hay cart'); m.tag('fence rails'); [m.stroke([(-20, 280 + k * 14), (560, 280 + k * 14)], TIMBER_D, 4) for k in range(2)]
    s.layer('fort', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#A89868', rough=0, grad=0.3); g.tag('dry grass, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s04 wide: something glittering in the channel
if want('s04'):
    s = Shot('s04', D['s04'], 'wide', cam('push', D['s04'], 1.2), 'Glitter')
    s.layer('bg', valley_bg(7), 'BG', 0.3, BGP, blur=2)
    s.layer('mill', mill_mid(8, glint=0.9), 'MID', 0.55, (-110, 640))
    walker_frames(s, 'marshall1848', ['kneel', 'kneel_lift', 'kneel_lift'], (380, 1000), h=440, view='34', facing=1, sched=[[0, 0], [D['s04'] * 0.5, 1]], depth=0.75, objects=['Marshall kneeling at the channel'], key='mak')
    r = np.random.default_rng(9); g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 620, 160, 60, 0, 12, 0.3, r), '#8A8A80') for x in (100, 1200)]; g.tag('wet rocks, close'); g.stroke([(900, 700), (960, 400)], '#5A6A3A', 10); g.tag('reeds, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = GOLD_AT; s.grade = GRADE; s.save()

# ---- s05 medium: flakes of gold
if want('s05'):
    s = Shot('s05', D['s05'], 'medium', cam('push', D['s05'], 1.3), 'Gold')
    r = np.random.default_rng(10); b = new_layer(BGW, BGH, 'bg'); river(b, BGW, 0, BGH, r); b.tag('clear water'); b.tag('sunlight on the water'); [b.stroke([(x, 0), (x + 200, BGH)], '#E8F8F8', 8, alpha=0.15) for x in range(0, BGW, 160)]; b.tag('gravel'); [b.poly(ell_pts(r.uniform(0, BGW), r.uniform(0, BGH), 10, 7, 0, 8), '#8A8A80') for _ in range(80)]
    s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    fr = []
    for k in range(3):
        L = new_layer(1000, 1000, f'palm{k}', krita=True); L.rect(380, 760, 640, 1000, '#6A5A44', grad=0.3, light=LT, rough=0); L.tag('a sleeve'); palm(L, 500, 600, 260); [flake(L, 420 + j * 70, 590 + (j % 2) * 40, 38, np.random.default_rng(11 + j), glint=0.5 + 0.25 * k) for j in range(3)]; L.tag('gold flakes in a palm'); fr.append(L)
    d = s.dur; s.frames(['palm0', 'palm1', 'palm2'], fr, 'HERO', 0.75, (40, 500), ['gold flakes in a palm'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    m = new_layer(1300, 800, 'bank'); m.rect(-20, 300, 1320, 800, '#8A7A5A', rough=0); m.tag('the muddy bank'); [m.poly(ell_pts(x, 320, 60, 30, 0, 12, 0.3, r), '#8A8A80') for x in (100, 1100)]; m.tag('rocks'); m.poly(ell_pts(700, 330, 80, 20, 0, 12), '#5A5A60'); m.tag('a tin plate'); m.stroke([(300, 300), (380, 200)], TIMBER_D, 5); m.tag('a stick'); [m.poly(ell_pts(x, 360, 4, 3, 0, 6), GOLD) for x in r.uniform(200, 1100, 8)]; m.tag('specks of gold'); m.poly(ell_pts(1000, 380, 50, 14, 0, 10), '#4A8A9A'); m.tag('a puddle')
    s.layer('bank', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#4A7A8A', rough=0, grad=0.3); g.tag('rippling water, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = GOLD_AT; s.grade = GRADE; s.save()

# ---- s06 wide: 300,000 people came
if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('push', D['s06'], 1.12), 'Rush')
    s.layer('bg', valley_bg(12, 0.6), 'BG', 0.3, BGP)
    r = np.random.default_rng(13); m = new_layer(1300, 1100, 'camp'); [tent(m, x, 300 + (k % 3) * 20, 70, r.choice([CANVAS, '#D8C8A8', '#C8B898'])) for k, x in enumerate(range(40, 1300, 110))]; m.tag('rows of tents'); m.tag('a mining camp')
    m.rect(-20, 300, 1320, 640, '#8A7A50', rough=0); m.tag('trampled ground'); river(m, 1300, 640, 1100, r, 0.6); m.tag('a muddy river'); sluice(m, 100, 500, 680, r); sluice(m, 800, 1200, 720, r); m.tag('long-tom sluices')
    crowd2(m, r, 0, 1300, 440, 2, 90, 130, key='#FFF0C8', haze='#8A7A5A', hats=['cap', 'none'], props=False); m.tag('thousands of miners'); m.tag('a supply wagon'); m.rect(560, 320, 720, 380, TIMBER, rough=0); [m.poly(ell_pts(x, 385, 22, 22, 0, 12), TIMBER_D) for x in (580, 700)]; m.tag('smoke from campfires'); [m.stroke([(x, 300), (x + 20, 200), (x - 10, 120)], '#C8C4BC', 6, alpha=0.4) for x in (200, 900)]
    s.layer('camp', m, 'MID', 0.55, (-110, 640))
    walker_frames(s, 'miner1849', ['walk_a', 'walk_b'], (520, 1080), h=400, view='back', sched=walk_sched(D['s06']), path=[[0, 500, 1100], [D['s06'], 560, 1060]], depth=0.75, objects=['a miner arriving'], key='min')
    g = new_layer(1300, 700, 'fg'); [pan(g, x, 620, 120, 0.5) for x in (150, 1150)]; g.tag('gold pans, close'); g.stroke([(400, 700), (500, 420)], TIMBER_D, 12); g.poly([(470, 400), (560, 420), (520, 450)], '#5A5A60', smooth=False); g.tag('a pickaxe, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s07 medium: the California Gold Rush
if want('s07'):
    s = Shot('s07', D['s07'], 'medium', cam('push', D['s07'], 1.2), 'Gold Rush')
    s.layer('bg', valley_bg(14, 0.6), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'miner1849', ['focus', 'grin', 'grin'], (1, 0), (-40, 520), tag='a forty-niner with his pan', props=lambda L, k: pan(L, 820, 1000, 170, 0.3 + 0.35 * k))
    r = np.random.default_rng(15); m = new_layer(1300, 800, 'camp'); m.rect(-20, 300, 1320, 800, '#8A7A5A', rough=0); m.tag('the diggings'); tent(m, 1100, 300, 160); m.tag('his tent'); m.rect(100, 230, 220, 300, '#5A5A60', rough=0); m.tag('a rocker box'); m.stroke([(300, 300), (360, 150)], TIMBER_D, 6); m.tag('a shovel'); m.poly(ell_pts(520, 300, 60, 20, 0, 12), '#3A2A1E'); m.tag('a campfire'); m.poly([(500, 290), (520, 250), (540, 290)], '#F4A040', smooth=False); m.rect(700, 250, 760, 300, '#3A3A40', rough=0); m.tag('a coffee pot')
    s.layer('camp', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#6A5A40', rough=0, grad=0.3); g.tag('mud, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = GOLD_AT; s.grade = GRADE; s.save()

# ---- s08 wide: miners took his animals and stole his millstones
if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('push', D['s08'], 1.12), 'Plunder')
    s.layer('bg', valley_bg(16, 0.4), 'BG', 0.3, BGP)
    r = np.random.default_rng(17); m = new_layer(1300, 1100, 'ranch'); fort(m, 650, 420, 420, r, ruined=1.0); m.rect(-20, 420, 1320, 1100, '#B8A878', rough=0); m.tag('the trampled ranch'); m.tag('broken fences'); [m.stroke([(x, 460), (x + 60, 430)], TIMBER_D, 6) for x in range(0, 1300, 120)]; cow(m, 200, 560, 110, -1); cow(m, 1100, 600, 120, 1, '#3A2A1E'); m.tag('cattle being driven off'); m.tag('empty fields'); [m.stroke([(x, 700), (x + 200, 700)], '#8A7A4A', 3) for x in range(0, 1300, 300)]; m.tag('a cart'); m.stroke([(400, 520), (420, 400)], TIMBER_D, 6); m.poly([(420, 400), (480, 410), (430, 430)], '#F4F2EC', smooth=False); m.tag('a squatter\'s claim stake'); tent(m, 1250, 500, 60); m.tag('a squatter\'s tent'); m.tag('a cart of stolen goods'); m.rect(900, 480, 1100, 540, TIMBER, rough=0); [m.poly(ell_pts(x, 545, 24, 24, 0, 12), TIMBER_D) for x in (920, 1080)]
    s.layer('ranch', m, 'MID', 0.55, (-110, 640))
    fr = []
    for k in range(3):
        L = new_layer(900, 700, f'ms{k}', krita=True); millstone(L, 450, 500, 220, np.random.default_rng(18)); figure(L, 200 + k * 10, 640, 360, 'miner1849', 'walk_a' if k % 2 else 'walk_b', facing=1, rng=np.random.default_rng(19)); figure(L, 700 + k * 10, 640, 340, 'marshall1848', 'walk_b' if k % 2 else 'walk_a', facing=1, rng=np.random.default_rng(20)); L.tag('miners rolling off a millstone'); fr.append(L)
    d = s.dur; s.frames(['ms0', 'ms1', 'ms2'], fr, 'HERO', 0.75, (90, 1000), ['miners rolling off a millstone'], schedule=[[round(t, 2), k % 3] for k, t in enumerate(np.arange(0, d, 0.4))], path=[[0, 40, 1020], [d, 160, 1000]])
    g = new_layer(1300, 700, 'fg'); [g.stroke([(x, 700), (x + 10, 420)], '#A89868', 6) for x in range(0, 1300, 50)]; g.tag('dry grass, close'); g.rect(1100, 400, 1140, 700, TIMBER_D, rough=0); g.tag('a broken fence post')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = DAY_AT; s.grade = GRADE; s.save()

# ---- s09 medium: Sutter went bankrupt
if want('s09'):
    s = Shot('s09', D['s09'], 'medium', cam('pull', D['s09'], 1.15), 'Bankrupt')
    r = np.random.default_rng(21); s.layer('bg', valley_bg(21, 0.4), 'BG', 0.3, BGP, blur=5)
    def ledger(L, k):
        L.rect(640, 860, 980, 1100, '#F2EAD6', grad=0.3, light=LT, rough=0); [L.stroke([(670, 900 + j * 24), (950, 900 + j * 24)], '#6A6058', 2, alpha=0.6) for j in range(8)]; L.rect(670, 1060, 950, 1090, '#C9302C', alpha=0.4 + 0.3 * k, rough=0)
    portrait_frames(s, 'sutter1848', ['worried', 'worried', 'focus'], (1, 0.3), (-40, 520), tag='Sutter ruined', props=ledger)
    m = new_layer(1300, 800, 'ruin'); m.rect(-20, 300, 1320, 800, '#A89868', rough=0); m.tag('the empty yard'); fort(m, 1000, 300, 300, r, ruined=1.0); m.tag('a broken cart wheel'); m.stroke([(100 + np.cos(a) * 60, 260 + np.sin(a) * 60) for a in np.linspace(0, 6.3, 20)], TIMBER_D, 6); m.tag('an empty corral'); [m.stroke([(300, 280 + k * 14), (650, 280 + k * 14)], TIMBER_D, 4) for k in range(2)]; m.tag('a tumbleweed'); m.poly(ell_pts(500, 330, 30, 26, 0, 12), '#8A7A4A', alpha=0.8); m.tag('papers blowing'); [m.rect(x, 340, x + 30, 360, '#F2EAD6', rough=0) for x in (700, 760)]
    s.layer('ruin', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#8A7A50', rough=0, grad=0.3); g.tag('dust, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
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
