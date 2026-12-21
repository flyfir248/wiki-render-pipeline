"""Mike the Headless Chicken Short (27 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots M2PROJ=<proj> python m2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('M2PROJ', '/home/user/m2proj')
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
rng = np.random.default_rng(2712)


from env_mike import *
from rig2 import figure
ATMO_FARM = [dict(kind='dust', count=50, box=[0, 900, 1080, 1920], color='#F4E6C4', opacity=0.32), dict(kind='haze', y=980, height=300, color='#E8E4DC', opacity=0.2)]
ATMO_ROOM = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF0D8', opacity=0.3), dict(kind='shafts', x=820, angle=-8, count=2, color='#FFE8C0', opacity=0.16)]


def farm_bg(mode='day', horizon=1000, lit=False, barn_at=(760, 300, 260), house_at=(140, 260, 220), mill=True):
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, horizon + 10, rng, mode)
    mesas(b, BGW, horizon - 30, rng, col=CLIFF if mode == 'day' else mix(CLIFF, '#6A5A8A', 0.35))
    fields(b, BGW, horizon - 30, horizon + 160, rng)
    for x in np.linspace(40, 1280, 14): b.poly(ell_pts(x, horizon - 40, 34, 26, 0, 12, 0.2, rng), '#5A7A3A', grad=0.4, light=LT)
    b.tag('orchard row')
    yard(b, BGW, horizon + 160, BGH, rng)
    if barn_at: track(b, BGW, horizon + 160, BGH, barn_at[0] + barn_at[1] * 0.5, 520, rng)
    hay_wagon(b, 1180, horizon + 260, 200, rng); tufts(b, BGW, horizon + 170, BGH, rng)
    for _ in range(6): cx, cy = rng.uniform(0, BGW), rng.uniform(horizon + 300, BGH); b.poly(ell_pts(cx, cy, rng.uniform(200, 400), rng.uniform(40, 80), 0, 18, 0.2, rng), '#4A3A5A', alpha=0.08)
    b.tag('cloud shadows on the yard')
    if house_at: farmhouse(b, house_at[0], horizon + 150, house_at[1], house_at[2], rng, lit=lit)
    if barn_at: barn(b, barn_at[0], horizon + 160, barn_at[1], barn_at[2], rng)
    if mill: windmill(b, 1150, horizon + 120, 300, rng)
    b.stroke([(0, horizon + 100), (BGW, horizon + 90)], '#6A5A48', 2); [b.stroke([(x, horizon + 100), (x, horizon + 60)], '#6A5A48', 3) for x in range(20, BGW, 60)]; b.tag('telegraph wire and posts')
    if mode != 'day':
        b.rect(0, 0, BGW, BGH, '#2A2A5A', rough=0, alpha=0.18)
    return b


def yard_mid(name='yard', hens=4, coop_at=1080, seed=5):
    r = np.random.default_rng(seed); m = new_layer(1300, 700, name)
    fence(m, -20, 1320, 300, 140, r); coop(m, coop_at, 330, 220, r)
    m.rect(140, 230, 260, 300, '#8A8A90', grad=0.35, light=LT, rough=0); m.poly(ell_pts(200, 230, 60, 14, 0, 14), '#5A7A9A'); m.tag('galvanised water trough')
    m.poly([(330, 300), (360, 220), (440, 210), (470, 300)], '#D8B860', grad=0.35, light=LT); [m.stroke([(340 + k * 12, 300), (360 + k * 10, 220)], '#B89840', 2, alpha=0.6) for k in range(10)]; m.tag('hay bale')
    m.rect(560, 250, 640, 300, '#A88A60', grad=0.3, light=LT, rough=0.5); m.stroke([(560, 260), (640, 260)], '#6A5A40', 3); m.tag('feed sack')
    m.poly([(700, 300), (720, 250), (800, 250), (820, 300)], '#7A7A80', grad=0.3, light=LT); m.stroke([(800, 270), (850, 230)], '#6A4A2A', 6); m.tag('wheelbarrow')
    m.stroke([(900, 300), (930, 150)], '#8A6A48', 6); [m.stroke([(910 + k * 6, 160), (900 + k * 9, 130)], '#C8B060', 2) for k in range(6)]; m.tag('pitchfork against the fence')
    for k in range(hens): hen(m, 120 + k * (1100 / max(1, hens)) + r.uniform(-30, 30), 560 + r.uniform(-40, 60), r.uniform(110, 140), r, facing=1 if k % 2 else -1, peck=bool(k % 2))
    m.tag('hens'); feathers(m, 0, 1300, 420, 680, r, n=8)
    return m


def straw_fg(name='fg', post=True):
    g = new_layer(1300, 900, name)
    g.poly([(-20, 900), (-20, 620)] + [(x, 600 + 24 * np.sin(x / 170)) for x in np.linspace(0, 1300, 20)] + [(1320, 900)], '#B89A6A', grad=0.3, light=LT, mottle=0.14)
    for _ in range(140): x, y = rng.uniform(0, 1300), rng.uniform(620, 900); g.stroke([(x, y), (x + rng.uniform(-30, 30), y - rng.uniform(10, 40))], rng.choice(['#E8C870', '#C8A850', GRASS_D]), 3, 1)
    g.tag('straw, close')
    if post: g.rect(1120, 120, 1190, 900, '#7A6048', grad=0.35, light=LT, rough=0.6); [g.stroke([(1125, y), (1185, y + 8)], '#5A4636', 2, alpha=0.6) for y in range(150, 880, 40)]; g.tag('fence post, close')
    return g


def mike_frames(s, poses, name, W_, H_, x, base, sz, head, pos, kind='HERO', depth=0.8, tagtxt='Mike', path=None, period=0.4, extra=None, facing=1):
    Ls = []
    for k, p in enumerate(poses):
        L = new_layer(W_, H_, f'{name}{k}', krita=True); rooster(L, x, base, sz, np.random.default_rng(7), head=head, pose=p, facing=facing)
        if extra: extra(L, k)
        L.tag(tagtxt); Ls.append(L)
    d = s.dur; sch = [[round(t, 2), k % len(Ls)] for k, t in enumerate(np.arange(0, d, period))] if len(Ls) > 1 else [[0, 0]]
    kw = dict(schedule=sch)
    if path: kw['path'] = path
    s.frames([f'{name}{k}' for k in range(len(Ls))], Ls, kind, depth, pos, [tagtxt], **kw)


def kitchen_bg():
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#D8C8A8', grad=0.4, light=LT, rough=0, mottle=0.1)
    for y in range(0, 1300, 12): b.stroke([(0, y), (BGW, y)], '#C8B898', 1, alpha=0.3)
    b.tag('wallpaper'); b.rect(0, 1300, BGW, BGH, '#8A6A48', grad=0.3, light=LT, rough=0); [b.stroke([(0, y), (BGW, y)], '#6A5038', 2, alpha=0.6) for y in range(1320, BGH, 70)]; b.tag('plank floor')
    b.rect(780, 420, 1160, 880, '#2A3050', rough=0); [b.glow(970, 650, 140, '#8A90C8', 0.25)]; b.stroke([(970, 420), (970, 880)], '#F0E8D8', 10); b.stroke([(780, 650), (1160, 650)], '#F0E8D8', 10); b.rect(760, 400, 1180, 420, '#F0E8D8', rough=0); b.rect(760, 880, 1180, 904, '#F0E8D8', rough=0)
    for k in range(10): b.ellipse(800 + rng.uniform(0, 340), 440 + rng.uniform(0, 200), 2, 2, '#FFFFFF', alpha=0.8)
    b.tag('night window'); b.poly([(740, 380), (880, 380), (860, 900), (760, 900)], '#E8D0A0', grad=0.3, alpha=0.0); [b.stroke([(760 + k * 20, 400), (750 + k * 22, 900)], '#E8B8A0', 8, alpha=0.4) for k in range(4)]; b.tag('gingham curtain')
    b.rect(80, 300, 600, 330, '#8A6A48', rough=0)
    for k, c in enumerate(['#C9302C', '#E8E0D0', '#2E6AC8', '#E8C04A', '#5A8A5A']): b.poly(ell_pts(130 + k * 100, 250, 36, 50, 0, 12), c, grad=0.4, light=LT); b.rect(118 + k * 100, 192, 142 + k * 100, 206, '#5A4A3A', rough=0)
    b.tag('shelf of preserve jars'); b.rect(140, 520, 520, 1300, '#3A3A40', grad=0.35, light=LT, rough=0); b.rect(160, 560, 500, 700, '#2A2A30', rough=0); b.ellipse(260, 540, 40, 10, '#5A5A60'); b.stroke([(460, 520), (460, 200)], '#3A3A40', 30); b.tag('wood stove and flue')
    b.rect(620, 700, 700, 800, '#F0E8D8', rough=0); b.ellipse(660, 750, 30, 30, '#E8E4DA'); [b.stroke([(660, 750), (660 + np.cos(a) * 22, 750 + np.sin(a) * 22)], '#1A1A1A', 3) for a in (-1.6, -0.4)]; b.tag('wall clock')
    b.rect(1180, 980, 1300, 1300, '#6A8AA0', grad=0.3, light=LT, rough=0); b.tag('icebox')
    return b


if want('s01') or want('s09'):
    for sid in [x for x in ('s01', 's09') if want(x)]:
        d = D[sid]; mode = 'day' if sid == 's01' else 'dusk'
        cm = [[0, 540, 1000, 1.06], [d, 560, 950, 1.0]] if sid == 's01' else [[0, 560, 950, 1.0], [d, 540, 1000, 1.08]]
        s = Shot(sid, d, 'wide', cm, 'Fruita, Colorado, 1945' if sid == 's01' else 'Loop: back to the farm'); rng = np.random.default_rng(11)
        s.layer('bg', farm_bg(mode, lit=(sid == 's09')), 'BG', 0.3, BGP)
        s.layer('yard', yard_mid(), 'MID', 0.65, (-110, 1080))
        Ls = []
        for k, p in enumerate(('walk_a', 'walk_b')):
            L = new_layer(820, 900, f'farm{k}', krita=True)
            figure(L, 300, 870, 680, 'farmer1945', p, facing=1, view='34', expr='neutral', look=(1, 0), rng=np.random.default_rng(3))
            rooster(L, 620, 870, 240, np.random.default_rng(7), head=True, pose='walk_a' if k else 'walk_b', facing=1)
            L.tag('farmer Lloyd Olsen and Mike'); Ls.append(L)
        s.frames(['farm0', 'farm1'], Ls, 'HERO', 0.85, (60, 900), ['farmer and Mike crossing the yard'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.42))], path=[[0, 40, 900], [d, 150, 890]])
        s.layer('fg', straw_fg(), 'FG', 1.3, (-120, 1260), blur=4)
        s.atmo = ATMO_FARM if sid == 's01' else [ATMO_FARM[0], dict(kind='haze', y=980, height=300, color='#F0B890', opacity=0.25)]; s.save()

if want('s02'):
    d = D['s02']; s = Shot('s02', d, 'medium', cam('push', d, 1.3), 'Mike, a rooster'); rng = np.random.default_rng(22)
    s.layer('bg', farm_bg('day', horizon=1150, barn_at=(500, 420, 380), house_at=None, mill=False), 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 600, 'block'); stump(m, 900, 520, 260, axe=True); hen(m, 160, 540, 130, rng, facing=1, peck=True); feathers(m, 300, 1100, 420, 600, rng, n=6)
    m.rect(420, 470, 520, 540, '#A88A60', grad=0.3, light=LT, rough=0.5); m.tag('grain sack'); m.ellipse(620, 560, 70, 14, '#8A8A90'); m.tag('tin feed pan'); m.stroke([(1080, 600), (1040, 300)], '#8A6A48', 8); m.tag('rake leaning on the block'); m.rect(20, 430, 100, 520, '#8A8A90', grad=0.4, light=LT, rough=0); m.tag('milk churn'); s.layer('block', m, 'MID', 0.7, (-40, 1220))
    mike_frames(s, ('stand', 'stand', 'crow'), 'mike', 900, 1000, 430, 960, 820, True, (40, 520), extra=None, period=d * 0.4)
    s.layer('fg', straw_fg(post=True), 'FG', 1.3, (-120, 1320), blur=4)
    s.atmo = ATMO_FARM; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'wide', [[0, 540, 960, 1.0], [d, 560, 980, 1.1]], 'The axe missed'); rng = np.random.default_rng(33)
    s.layer('bg', farm_bg('day', horizon=980), 'BG', 0.3, BGP)
    s.layer('yard', yard_mid(hens=3, seed=9), 'MID', 0.65, (-110, 1060))
    h = new_layer(900, 900, 'scene', krita=True); stump(h, 300, 840, 260, axe=True); feathers(h, 120, 860, 720, 880, rng, n=12)
    rooster(h, 620, 880, 440, np.random.default_rng(7), head=False, pose='stand', facing=-1)
    figure(h, 120, 860, 620, 'farmer1945', 'stand', facing=1, view='34', expr='surprise', mouth=0.6, look=(1, 0.2), rng=np.random.default_rng(3))
    h.tag('headless Mike standing by the block, the farmer stunned'); s.layer('scene', h, 'HERO', 0.85, (90, 880), ['headless Mike standing by the block'])
    s.layer('fg', straw_fg(), 'FG', 1.3, (-120, 1270), blur=4)
    s.atmo = ATMO_FARM; s.save()

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'medium', cam('pan', d, 0.5), 'He kept walking'); rng = np.random.default_rng(44)
    s.layer('bg', farm_bg('day', horizon=1100, barn_at=(700, 380, 330), house_at=(60, 300, 260), mill=False), 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 600, 'hens'); [hen(m, x, 560, 150, rng, facing=-1 if k % 2 else 1, peck=bool(k % 2)) for k, x in enumerate((120, 1020))]; m.tag('hens'); m.rect(450, 470, 650, 540, '#8A8A90', grad=0.35, light=LT, rough=0); m.tag('water trough')
    [m.ellipse(rng.uniform(0, 1150), rng.uniform(500, 600), 4, 2, '#E8D8A8') for _ in range(50)]; m.tag('scattered grain'); m.poly([(800, 540), (820, 470), (900, 465), (920, 540)], '#D8B860', grad=0.3, light=LT); m.tag('hay bale'); m.rect(300, 430, 380, 540, '#A88A60', grad=0.3, light=LT, rough=0.5); m.tag('feed sack'); feathers(m, 0, 1150, 480, 600, rng, n=8); m.stroke([(980, 540), (1060, 300)], '#8A6A48', 7); m.tag('pitchfork'); s.layer('hens', m, 'MID', 0.7, (-40, 1200))
    mike_frames(s, ('walk_a', 'walk_b', 'walk_a', 'peck'), 'mikew', 900, 900, 450, 860, 640, False, (60, 660), tagtxt='headless Mike walking and pecking', period=0.36, path=[[0, 20, 660], [d, 140, 650]])
    s.layer('fg', straw_fg(post=False), 'FG', 1.3, (-120, 1340), blur=4)
    s.atmo = ATMO_FARM; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'wide', [[0, 540, 1000, 1.04], [d, 540, 930, 1.12]], 'He tried to crow'); rng = np.random.default_rng(55)
    s.layer('bg', farm_bg('dawn', horizon=1040), 'BG', 0.3, BGP)
    s.layer('yard', yard_mid(hens=5, seed=12, coop_at=200), 'MID', 0.65, (-110, 1100))
    def post(L, k): L.rect(400, 640, 500, 1000, '#7A6048', grad=0.35, light=LT, rough=0.6); L.poly(ell_pts(450, 640, 52, 12, 0, 12), '#9A7A5A'); L.tag('fence post')
    mike_frames(s, ('stand', 'crow'), 'mikec', 900, 1000, 450, 640, 560, False, (90, 620), tagtxt='headless Mike crowing on a fence post', period=d * 0.4, extra=post)
    s.layer('fg', straw_fg(post=True), 'FG', 1.3, (-120, 1160), blur=4)
    s.atmo = [ATMO_FARM[0], dict(kind='haze', y=1000, height=320, color='#F8D0A8', opacity=0.28), dict(kind='shafts', x=900, angle=-14, count=3, color='#FFE0B0', opacity=0.16)]; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'medium', cam('push', d, 1.3), 'Fed with an eyedropper'); rng = np.random.default_rng(66)
    s.layer('bg', kitchen_bg(), 'BG', 0.3, BGP, blur=2)
    m = new_layer(1150, 900, 'room')
    m.rect(40, 300, 200, 700, '#8A6A48', grad=0.3, light=LT, rough=0); m.rect(30, 290, 210, 320, '#6A5038', rough=0); [m.stroke([(60 + k * 30, 320), (60 + k * 30, 700)], '#6A5038', 4) for k in range(5)]; m.tag('ladder-back chair')
    m.rect(250, 560, 360, 700, '#8A8A90', grad=0.4, light=LT, rough=0); m.stroke([(250, 560), (305, 500), (360, 560)], '#5A5A60', 4); m.tag('milk pail')
    m.poly(ell_pts(470, 660, 80, 40, 0, 16), '#C8A060', grad=0.4, light=LT); [m.poly(ell_pts(440 + k * 30, 630, 16, 20, 0, 10), '#F4ECDC', grad=0.4, light=LT) for k in range(3)]; m.tag('basket of eggs')
    m.stroke([(1100, 700), (1060, 160)], '#B8905A', 10); m.poly([(1040, 700), (1060, 600), (1110, 600), (1140, 700)], '#D8B860'); m.tag('broom')
    m.poly([(860, 420), (880, 240), (930, 240), (950, 420)], '#E8C88A', grad=0.4, light=LT); m.poly(ell_pts(905, 230, 40, 10, 0, 12), '#3A3A40'); m.rect(840, 420, 970, 440, '#5A4A3A', rough=0); m.glow(905, 320, 220, '#FFC870', 0.7); m.tag('kerosene lamp on the dresser')
    m.rect(700, 440, 1000, 700, '#7A5A3A', grad=0.3, light=LT, rough=0); [m.rect(720, 470 + k * 76, 980, 530 + k * 76, '#8A6A48', rough=0) for k in range(3)]; m.tag('dresser')
    m.poly(ell_pts(600, 700, 300, 30, 0, 18), '#8A3A2E', alpha=0.0); m.tag('rag rug')
    s.layer('room', m, 'MID', 0.65, (-40, 960))
    Ls = []
    for k in range(3):
        L = new_layer(1000, 1100, f'feed{k}', krita=True)
        figure(L, 300, 1060, 900, 'clara1945', 'stand_34', facing=1, view='34', expr='focus' if k < 2 else 'smile', look=(1, 0.3), blink=1.0 if k == 1 else 0.0, hold='dropper', rng=np.random.default_rng(4))
        L.poly([(-10, 780), (1010, 760), (1010, 820), (-10, 840)], '#A87A50', grad=0.3, light=LT); L.rect(-10, 820, 1010, 860, '#7A5634', rough=0); L.poly([(-10, 840)] + [(x, 1060 + 14 * np.sin(x / 40)) for x in np.linspace(-10, 1010, 30)] + [(1010, 800)], '#E8E0D0', grad=0.35, light=LT); [L.stroke([(x, 830), (x + 6, 1060)], '#C9302C', 10, alpha=0.5) for x in range(10, 1000, 60)]; [L.stroke([(-10, y), (1010, y - 20)], '#C9302C', 10, alpha=0.5) for y in (880, 960, 1040)]; L.tag('gingham tablecloth')
        for x in np.arange(-10, 1010, 50): L.rect(x, 786 - x * 0.02, x + 25, 812 - x * 0.02, '#C9302C', rough=0, alpha=0.0)
        L.tag('kitchen table with oilcloth')
        L.poly(ell_pts(640, 790, 150, 22, 0, 18), '#E8D8B8', grad=0.3, light=LT); L.tag('folded tea towel')
        rooster(L, 640, 800, 380, np.random.default_rng(7), head=False, pose='stand', facing=-1)
        L.poly(ell_pts(870, 770, 60, 16, 0, 14), '#E8E4DA', grad=0.3, light=LT); L.ellipse(870, 766, 44, 9, '#F4E8C8'); L.tag('saucer of milk and grain mash')
        L.tag('Clara feeding Mike with an eyedropper'); Ls.append(L)
    s.frames(['feed0', 'feed1', 'feed2'], Ls, 'HERO', 0.8, (40, 640), ['Clara feeding Mike'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.7, 2]])
    g = new_layer(1300, 700, 'fg'); g.poly([(-20, 700), (-20, 300), (1320, 260), (1320, 700)], '#8A603A', grad=0.3, light=LT); g.tag('table edge, close'); g.poly(ell_pts(1100, 260, 120, 40, 0, 14), '#E8E4DA', grad=0.3, light=LT); g.tag('enamel mug'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=5)
    s.atmo = ATMO_ROOM; s.grade = dict(warm=0.12); s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'wide', cam('pan', d, 0.6), 'Sideshow star'); rng = np.random.default_rng(77)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1010, rng, 'dusk'); mesas(b, BGW, 980, rng, col=mix(CLIFF, '#6A5A8A', 0.3)); yard(b, BGW, 980, BGH, rng)
    tent(b, 120, 1160, 560, 560, rng); tent(b, 820, 1100, 420, 420, rng, c1='#2E6AC8'); bunting(b, 0, BGW, 640, rng, n=18, sag=60)
    [b.glow(x, 700, 40, '#FFE0A0', 0.5) for x in np.linspace(80, 1240, 10)]; b.tag('string lights'); b.rect(0, 0, BGW, BGH, '#2A2A5A', rough=0, alpha=0.12); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'fair'); truck1940(m, 1080, 360, 220, rng); booth(m, 180, 360, 160, rng); m.tag('ticket booth'); banner(m, 380, 40, 380, 260, rng)
    crowd2(m, rng, 300, 1000, 620, 2, 90, 130, key='#FFD8A0', haze='#8A8AA8', hats=['cap', None, None], props=False); m.tag('crowd queueing'); [m.rect(x, 500, x + 50, 560, '#C8A060', rough=0) for x in (40, 1220)]; m.tag('crates'); s.layer('fair', m, 'MID', 0.65, (-110, 1040))
    h = new_layer(800, 760, 'show', krita=True); h.rect(200, 500, 600, 740, '#C9302C', grad=0.35, light=LT, rough=0); h.rect(190, 490, 610, 512, '#E8C04A', rough=0); h.tag('display stand')
    rooster(h, 400, 500, 420, np.random.default_rng(7), head=False, pose='stand', facing=1)
    figure(h, 680, 750, 640, 'farmer1945', 'point', facing=-1, view='34', expr='grin', mouth=0.4, look=(-1, 0), rng=np.random.default_rng(3))
    h.tag('Mike on show, the farmer presenting'); s.layer('show', h, 'HERO', 0.85, (140, 740), ['Mike on show at the sideshow'])
    g = new_layer(1300, 900, 'fg'); [person_back(g, x, 980, 620, rng, raise_arm=False, female=bool(k)) for k, x in enumerate((260, 1060))]; g.tag('spectators, close'); g.rect(500, 700, 760, 900, '#C8A060', grad=0.3, light=LT, rough=0.5); g.tag('crate, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1160), blur=5)
    s.atmo = [dict(kind='dust', count=40, box=[0, 900, 1080, 1920], color='#FFE0B0', opacity=0.3), dict(kind='haze', y=1000, height=300, color='#C8A8B8', opacity=0.22)]; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'wide', [[0, 540, 960, 1.08], [d, 540, 900, 1.0]], 'Fruita festival today'); rng = np.random.default_rng(88)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1000, rng, 'day'); mesas(b, BGW, 980, rng); b.rect(0, 980, BGW, BGH, '#9A9A98', grad=0.3, light=LT, rough=0); b.tag('main street')
    for k, x in enumerate(range(0, BGW, 220)): c = ['#C88A6A', '#E8D8B8', '#8AA0A8', '#D8B880', '#A86A5A', '#E8E0D0'][k % 6]; b.rect(x, 700, x + 210, 1000, c, grad=0.3, light=LT, rough=0); b.rect(x + 20, 860, x + 190, 1000, '#3A4A5A', rough=0); b.rect(x, 690, x + 210, 712, shade(c, 0.2), rough=0)
    b.tag('Fruita main street shopfronts'); bunting(b, 0, BGW, 760, rng, n=20, sag=50); bunting(b, 0, BGW, 840, rng, n=16, sag=40); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'fest'); stall(m, 20, 360, 260, rng); stall(m, 1000, 360, 280, rng, col='#C9302C'); crowd2(m, rng, 260, 1040, 600, 3, 70, 120, key='#FFF0D0', haze='#C8D0D8'); m.tag('festival crowd')
    for x in (300, 960): m.stroke([(x, 400), (x, 120)], '#5A5A60', 4); m.poly(ell_pts(x, 100, 30, 36, 0, 12), rng.choice(['#C9302C', '#E8C04A', '#2E6AC8']), grad=0.4, light=LT)
    m.tag('balloons'); m.rect(560, 560, 760, 620, '#E8C04A', rough=0); m.tag('race lane for the headless chicken run')
    m.rect(400, 300, 440, 420, '#3A5A3A', grad=0.3, light=LT, rough=0); m.tag('trash can'); m.poly([(880, 420), (900, 300), (940, 300), (960, 420)], '#D8B860', grad=0.3, light=LT); m.tag('hay bale seating')
    m.stroke([(180, 420), (180, 200)], '#6A5038', 6); m.rect(120, 180, 260, 230, '#F4F0E8', rough=0); m.tag('festival signpost'); m.rect(840, 200, 1000, 330, '#E8E0D0', grad=0.3, light=LT, rough=0); m.rect(860, 230, 980, 280, '#3A4A5A', rough=0); m.tag('food truck'); m.poly(ell_pts(1160, 460, 40, 30, 0, 12), '#E8C04A'); m.tag('rubber chicken toys')
    s.layer('fest', m, 'MID', 0.65, (-110, 1080))
    h = new_layer(800, 900, 'statue', krita=True); mike_statue(h, 400, 860, 620, np.random.default_rng(7)); s.layer('statue', h, 'HERO', 0.8, (140, 800), ['scrap-metal statue of Mike'])
    g = new_layer(1300, 900, 'fg'); [person_back(g, x, 980, 640, rng, raise_arm=not k, female=bool(k)) for k, x in enumerate((260, 1060))]; g.tag('festival-goers, close'); g.stroke([(640, 900), (660, 420)], '#5A5A60', 5); g.poly(ell_pts(660, 380, 50, 60, 0, 14), '#C9302C', grad=0.4, light=LT); g.tag('balloon, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1200), blur=5)
    s.atmo = [dict(kind='dust', count=40, box=[0, 900, 1080, 1920], color='#FFFFFF', opacity=0.3), dict(kind='birds', count=4, y=420)]; s.save()
