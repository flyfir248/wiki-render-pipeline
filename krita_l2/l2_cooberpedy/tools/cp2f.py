"""Coober Pedy Short (15 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots CP2PROJ=<proj> python cp2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('CP2PROJ', '/home/user/cp2proj')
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
rng = np.random.default_rng(1915)





from env_coober import *
from rig2 import figure
NIGHT = ('#1A2448', 0.42)
ATMO_DAY = [dict(kind='haze', y=900, height=300, color='#F6E2C2', opacity=0.22), dict(kind='dust', count=40, box=[0, 900, 1080, 1900], color='#F2C894', opacity=0.4), dict(kind='birds', count=3, y=360)]
ATMO_1915 = [dict(kind='dust', count=50, box=[0, 900, 1080, 1900], color='#FFD8A0', opacity=0.45), dict(kind='haze', y=1000, height=300, color='#F8C890', opacity=0.22)]
ATMO_NIGHT = [dict(kind='haze', y=1000, height=260, color='#3A4A7A', opacity=0.25), dict(kind='dust', count=30, box=[0, 900, 1080, 1900], color='#B8C8F0', opacity=0.3)]


def plain_bg(mode='day', horizon=1120, heaps=0, hill=None, mulga_x=None, town=False, night=False):
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, horizon + 10, rng, mode)
    ridge(b, BGW, horizon - 70, 80, rng, col='#B88A8A' if mode == 'dusk' else ('#3A3A5A' if night else '#C8907A'))
    ground(b, BGW, horizon, BGH, rng, col=RED if not night else '#4A3442', stones=320)
    if town:   # distant Coober Pedy: water towers, church, roofs on the ridge line
        for k in range(16): x = 300 + k * 40 + rng.uniform(-10, 10); b.rect(x, horizon - rng.uniform(14, 30), x + rng.uniform(20, 34), horizon + 2, rng.choice(['#E8E0D0', '#B8BCC0', '#C8A888']), rough=0)
        b.rect(560, horizon - 70, 572, horizon, '#8A8A8A', rough=0); b.ellipse(566, horizon - 74, 22, 12, '#A8A8A8'); b.tag('Coober Pedy skyline'); b.tag('distant town')
    if heaps: mullock_field(b, BGW, horizon + 6, horizon + 420, rng, n=heaps, col=MULL if not night else '#8A8AA8')
    if mulga_x: mulga(b, mulga_x, horizon + 60, 200, rng)
    if hill: dugout_hill(b, *hill, rng, night=night)
    return b


def fg_rocks(name='fg', night=False, picket=True, side='left'):
    g = new_layer(1300, 700, name)
    bx = 180 if side == 'left' else 1100
    boulder(g, bx, 640, 260, rng, night=night); saltbush(g, bx + (300 if side == 'left' else -320), 660, 120, rng, col=SALT if not night else '#3A4A4A')
    if picket: star_picket(g, bx + (480 if side == 'left' else -520), 680, 300)
    for _ in range(40): x = rng.uniform(0, 1300); y = rng.uniform(560, 700); g.poly(ell_pts(x, y, rng.uniform(8, 22), rng.uniform(5, 12), 0, 8, 0.2, rng), rng.choice(['#6A3A26', '#8A4A2E']) if not night else '#3A2A38', grad=0.4, light=LT)
    g.tag('gibber stones, close'); return g


def walker_frames(s, who, poses, pos, h=520, view='back', facing=1, sched=None, path=None, depth=0.85, objects=None, hold=None, tint=None, W=520, H=760, fps=None):
    Ls = []
    for k, p in enumerate(poses):
        L = new_layer(W, H, f'{who[:3]}{k}', krita=True); figure(L, W / 2, H - 30, h, who, p, facing=facing, view=view, hold=hold, tint=tint, rng=np.random.default_rng(40 + k))
        L.tag(objects[0] if objects else who); Ls.append(L)
    extra = {}
    if sched: extra['schedule'] = sched
    if path: extra['path'] = path
    if fps: extra['fps'] = fps
    s.frames([f'{who[:3]}{k}' for k in range(len(Ls))], Ls, 'HERO', depth, pos, objects or [who], **extra)


def walk_sched(d, step=0.42, n=2):
    return [[round(t, 2), k % n] for k, t in enumerate(np.arange(0, d, step))]


def yard_mid(name='yard', night=False):
    m = new_layer(1300, 800, name)
    clothesline(m, 60, 330, 330, 190, rng, night=night)
    ute(m, 930, 470, 150, col='#F0EEE8' if not night else '#8A8C98', night=night)
    tank(m, 1180, 330, 70, 180, rng); letterbox(m, 640, 430, 120)
    saltbush(m, 330, 450, 60, rng); saltbush(m, 1000, 470, 70, rng); m.tag('saltbush')
    wheelbarrow(m, 260, 520, 70)
    if night:
        m.rect(170, 400, 290, 480, '#5A4A3A', rough=0); m.poly([(160, 400), (230, 350), (300, 400)], '#4A3A2E', smooth=False); m.ellipse(230, 450, 26, 22, '#140E0A'); m.tag('dog kennel')
        m.stroke([(940, 420), (940, 330)], '#3A3A3A', 3); m.rect(925, 330, 955, 370, '#FFD27A', rough=0); m.glow(940, 350, 120, WARM, 0.6); m.tag('lantern')
    for k in range(2): m.stroke([(380 + k * 40, 800), (520 + k * 30, 470), (700 + k * 20, 420)], shade(RED, 0.25), 8, alpha=0.4)
    m.tag('tyre tracks'); m.tag('gibber stones')
    return m


if want('s01'):
    d = D['s01']; s = Shot('s01', d, 'wide', [[0, 540, 1000, 1.12], [d, 540, 940, 1.04]], 'A front door in a hill')
    s.layer('bg', plain_bg('day', 1150, heaps=50, hill=(760, 1340, 980)), 'BG', 0.3, BGP)
    s.layer('yard', yard_mid(), 'MID', 0.65, (-110, 1080))
    walker_frames(s, 'opalminer', ['walk_a', 'walk_b'], (180, 760), h=430, sched=walk_sched(d), path=[[0, 160, 830], [d, 300, 770]], objects=['opal miner walking to his door'])
    s.layer('fg', fg_rocks(), 'FG', 1.35, (-120, 1380), blur=3)
    s.atmo = ATMO_DAY; s.save()

if want('s02'):
    d = D['s02']; s = Shot('s02', d, 'wide', [[0, 540, 700, 1.0], [d, 540, 1500, 1.0]], 'Crane down through the hill')
    CW, CH = 1320, 3000
    b = new_layer(CW, CH, 'bg'); rooms = cutaway(b, CW, CH, rng); s.layer('bg', b, 'BG', 1.0, (-120, -300))
    m = new_layer(CW, CH, 'rooms')
    (lx, ly, lw, lh, _), (kx, ky, kw, kh, _), (bx, by, bw, bh, _) = rooms
    fl = ly + lh / 2 - 16
    m.poly([(lx - 170, fl), (lx - 170, fl - 70), (lx - 150, fl - 110), (lx - 20, fl - 110), (lx, fl - 70), (lx, fl)], '#A83A3A', grad=0.4, light=LT); m.rect(lx - 175, fl - 60, lx + 5, fl - 40, '#C84A4A', rough=0); m.tag('red velvet sofa')
    lamp(m, lx + 150, fl, 170); arch_niche(m, lx - 80, fl - 120, 90, 110, rng=rng); m.tag('bookshelf'); rug(m, lx, fl - 4, 150, 14)
    framed_photo(m, lx + 60, fl - 170, 50)
    fk = ky + kh / 2 - 16
    m.rect(kx - 90, fk - 60, kx + 60, fk - 52, '#8A6A48', rough=0); [m.stroke([(kx + dd, fk - 52), (kx + dd, fk)], '#6A4A30', 5) for dd in (-80, 50)]; m.tag('kitchen table')
    for cx in (kx - 120, kx + 90): m.rect(cx - 15, fk - 90, cx + 15, fk - 40, '#6A4A30', rough=0); m.stroke([(cx - 12, fk - 40), (cx - 12, fk)], '#6A4A30', 4); m.stroke([(cx + 12, fk - 40), (cx + 12, fk)], '#6A4A30', 4)
    m.tag('two chairs'); m.rect(kx + 120, fk - 170, kx + 175, fk, '#E8ECEE', grad=0.4, light=LT, rough=0); m.stroke([(kx + 125, fk - 110), (kx + 170, fk - 110)], '#A8ACB0', 2); m.tag('fridge')
    m.rect(kx - 170, fk - 190, kx - 70, fk - 182, '#8A6A48', rough=0); [m.rect(kx - 165 + j * 26, fk - 220, kx - 145 + j * 26, fk - 190, c, rough=0) for j, c in enumerate(['#E8C04A', '#C9302C', '#3A6A9A', '#F2F0EA'])]; m.tag('kitchen shelf with jars')
    fb = by + bh / 2 - 16
    m.rect(bx - 200, fb - 60, bx + 60, fb, '#E8E0D0', grad=0.3, light=LT, rough=0); m.rect(bx - 200, fb - 64, bx + 60, fb - 44, '#3A6A9A', rough=0); m.rect(bx - 220, fb - 120, bx - 200, fb, '#6A4A30', rough=0); m.ellipse(bx - 160, fb - 70, 30, 14, '#F4F0E8'); m.tag('bed')
    framed_photo(m, bx + 150, fb - 170, 60); rug(m, bx + 140, fb - 4, 110, 12); lamp(m, bx + 100, fb, 110)
    s.layer('rooms', m, 'MID', 1.0, (-120, -300))
    hx, hy = lx + 80 - 120, fl - 300
    h = new_layer(220, 320, 'miner', krita=True); figure(h, 110, 300, 250, 'opalminer', 'stand_34', hold='mug', expr='smile'); h.tag('miner with a mug')
    s.layer('miner', h, 'HERO', 1.0, (hx - 110 + 40, hy + 0), ['resident holding a mug'])
    g = new_layer(1300, 3600, 'roots')
    for sx in (0, 1300):
        dd = 1 if sx == 0 else -1
        g.poly([(sx, 0)] + [(sx + dd * (60 + 40 * np.sin(y / 160) + rng.uniform(0, 20)), y) for y in np.linspace(0, 3600, 40)] + [(sx, 3600)], '#8A5A3A', grad=0.4, light=LT, mottle=0.15)
        for y in np.linspace(100, 3500, 26): g.stroke([(sx, y), (sx + dd * rng.uniform(70, 120), y + rng.uniform(-20, 20))], '#6A4028', 4, alpha=0.6)
    for k in range(9): x = rng.uniform(80, 1220); g.stroke([(x, 640), (x + rng.uniform(-30, 30), 760), (x + rng.uniform(-50, 50), 880)], '#5A3A26', 6, 1.5)
    g.tag('rock strata edge'); g.tag('roots'); s.layer('roots', g, 'FG', 1.3, (-120, -700), blur=2)
    s.atmo = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE8C0', opacity=0.35), dict(kind='haze', y=300, height=300, color='#F6E2C2', opacity=0.15)]; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'wide', [[0, 540, 820, 1.0], [d, 540, 1000, 1.07]], 'Opal fields from above')
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 640, rng, 'day'); ground(b, BGW, 620, BGH, rng, stones=200, cracks=False)
    for k in range(10): x = 360 + k * 34; b.rect(x, 600, x + 24, 628, rng.choice(['#E8E0D0', '#B8BCC0']), rough=0)
    b.tag('distant town'); b.poly([(556, 630), (566, 630), (260, 2300), (-60, 2300)], '#4A4448', grad=0.2, light=LT, smooth=False); b.stroke([(561, 640), (100, 2300)], '#E8D890', 1, 5, alpha=0.8); b.tag('Stuart Highway')
    mullock_field(b, BGW, 640, 2300, rng, n=320); b.tag('red desert'); b.tag('big sky')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'field')
    for x, w in ((80, 120), (300, 90), (980, 140), (1200, 100)): mullock(m, x, 560, w, rng)
    m.tag('small mullock heaps'); winch_frame(m, 640, 520, 160, rng); warning_sign(m, 760, 600, 120); warning_sign(m, 180, 640, 100)
    ute(m, 440, 640, 90, rng=rng); caravan(m, 1100, 640, 100); tank(m, 860, 640, 40, 90, rng); drums(m, 520, 660, 30, rng); tin_shed(m, 1180, 520, 110, 80, rng)
    s.layer('field', m, 'MID', 0.6, (-110, 1000))
    t = new_layer(700, 420, 'truck'); blower_truck(t, 330, 380, 110, rng); s.layer('truck', t, 'HERO', 0.7, (180, 860), ['opal blower truck'], path=[[0, 160, 880], [d, 300, 870]])
    g = new_layer(1300, 700, 'fg'); saltbush(g, 1050, 600, 200, rng); saltbush(g, 120, 650, 120, rng, dry=True); g.tag('saltbush')
    for _ in range(30): x = rng.uniform(0, 1300); g.poly(ell_pts(x, rng.uniform(600, 700), rng.uniform(10, 24), rng.uniform(6, 12), 0, 8, 0.2, rng), '#7A3E26', grad=0.4, light=LT)
    g.tag('gibber stones'); s.layer('fg', g, 'FG', 1.35, (-120, 1180), blur=3)
    s.atmo = [dict(kind='haze', y=1000, height=260, color='#F6E2C2', opacity=0.3), dict(kind='dust', count=40, box=[0, 900, 1080, 1900], color='#F2C894', opacity=0.35)]; s.save()


def camp_mid(name='camp'):
    m = new_layer(1300, 600, name)
    tent_camp(m, 980, 380, 170, rng); campfire(m, 760, 420, 34, rng); camel(m, 1180, 470, 110, rng); crates(m, 560, 420, 46, rng)
    windlass(m, 320, 400, 120); sieve(m, 160, 470, 50); barrel(m, 640, 440, 60); swag(m, 880, 460, 60)
    for _ in range(20): m.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(380, 600), 14, 7, 0, 8, 0.2, rng), '#7A3E26', grad=0.4, light=LT)
    return m

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'wide', [[0, 520, 960, 1.0], [d, 580, 960, 1.03]], '1915: the boy')
    s.grade = {'contrast': 1.05, 'lift': 0.01}
    b = plain_bg('1915', 1120, mulga_x=1100); b.tag('scattered clouds'); s.layer('bg', b, 'BG', 0.3, BGP)
    s.layer('camp', camp_mid(), 'MID', 0.55, (-110, 880))
    walker_frames(s, 'opalboy', ['walk_a', 'walk_b'], (40, 840), h=600, view='34', facing=1, sched=walk_sched(d, 0.38), path=[[0, 20, 830], [d, 360, 830]], objects=['boy walking across the plain'], W=560, H=760)
    s.layer('fg', fg_rocks(picket=False), 'FG', 1.35, (-120, 1400), blur=3)
    s.atmo = ATMO_1915; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'medium', [[0, 540, 980, 1.05], [d, 560, 1040, 1.12]], 'He kneels and brushes the dirt')
    b = plain_bg('1915', 980); boulder(b, 1080, 1140, 300, rng); b.tag('sandstone outcrop'); b.tag('golden sky'); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    m = new_layer(1150, 600, 'ground'); sieve(m, 900, 380, 80); pick(m, 120, 420, 220, 0.15)
    m.rect(560, 380, 610, 440, '#8A8A90', grad=0.4, light=LT, rough=0); m.stroke([(610, 395), (630, 400), (630, 425), (610, 430)], '#8A8A90', 5); m.tag('tin cup')
    for _ in range(40): m.poly(ell_pts(rng.uniform(0, 1150), rng.uniform(420, 600), rng.uniform(6, 16), rng.uniform(4, 9), 0, 8, 0.2, rng), rng.choice(['#7A3E26', '#A85A36', '#5A3428']), grad=0.4, light=LT)
    m.tag('pebbles'); m.stroke([(300, 500), (380, 480), (430, 490)], '#6A5038', 5); m.tag('dry twig')
    m.poly([(980, 520), (1120, 520), (1110, 600), (990, 600)], '#6A4428', grad=0.4, light=LT); m.poly([(980, 520), (1120, 520), (1100, 560), (1000, 560)], '#7A5030'); m.tag('leather satchel')
    s.layer('ground', m, 'MID', 1.0, (-40, 1180))
    Ls = []
    for k, (p, hold) in enumerate((('kneel', None), ('kneel_lift', 'opal'))):
        L = new_layer(820, 1100, f'boy{k}', krita=True); figure(L, 380, 1060, 900, 'opalboy', p, facing=1, hold=hold, expr='focus' if k == 0 else 'surprise', mouth=0.5 if k else None, look=(1, 0.5) if k == 0 else (1, -0.2), rng=np.random.default_rng(7)); L.tag('boy crouching on the ground'); Ls.append(L)
    s.frames(['boy0', 'boy1'], Ls, 'HERO', 0.85, (100, 400), ['boy crouching low on the bare ground'], schedule=[[0, 0], [d * 0.55, 1]])
    g = new_layer(1300, 700, 'fg'); water_bag(g, 1080, 460, 200); pick(g, 60, 600, 320, -0.2); [g.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(560, 700), 20, 10, 0, 8, 0.2, rng), '#7A3E26', grad=0.4, light=LT) for _ in range(20)]
    s.layer('fg', g, 'FG', 1.35, (-100, 1360), blur=3)
    s.atmo = [dict(kind='dust', count=50, box=[200, 1000, 1000, 1700], color='#FFD8A0', opacity=0.5), dict(kind='haze', y=900, height=300, color='#F8C890', opacity=0.2)]; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'close', [[0, 540, 960, 1.0], [d, 540, 960, 1.12]], 'The opal fire')
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 700, rng, '1915'); ground(b, BGW, 680, BGH, rng, stones=180); b.tag('golden light'); s.layer('bg', b, 'BG', 0.9, BGP, blur=9)
    m = new_layer(1150, 500, 'chips')
    for _ in range(40): m.poly(ell_pts(rng.uniform(0, 1150), rng.uniform(200, 500), rng.uniform(10, 26), rng.uniform(6, 14), 0, 8, 0.25, rng), rng.choice(['#7A3E26', '#A85A36', '#5A3428']), grad=0.45, light=LT)
    m.tag('red pebbles')
    for _ in range(9): x, y = rng.uniform(100, 1050), rng.uniform(250, 480); m.poly(ell_pts(x, y, 9, 6, 0, 8, 0.2, rng), '#3AA8C8', grad=0.5, light=LT); m.ellipse(x - 2, y - 1, 3, 2, rng.choice(['#4AE0A0', '#E84A6A']))
    m.tag('opal chips')
    for _ in range(12): m.poly(ell_pts(rng.uniform(0, 1150), rng.uniform(300, 500), rng.uniform(20, 40), rng.uniform(12, 20), 0, 10, 0.35, rng), '#9A5A3A', grad=0.4, light=LT, alpha=0.9)
    m.tag('dirt clumps'); s.layer('chips', m, 'MID', 1.1, (-40, 1300))
    h = new_layer(1000, 1100, 'opal', krita=True); SKB = '#D89470'; r2 = np.random.default_rng(66)
    h.poly(ell_pts(450, 640, 430, 200, 0, 30, 0.08, r2), '#A85A36', grad=0.4, light=LT, mottle=0.15)   # mound of red dirt
    for _ in range(70): h.poly(ell_pts(r2.uniform(80, 820), r2.uniform(500, 800), r2.uniform(8, 22), r2.uniform(5, 12), 0, 8, 0.3, r2), r2.choice(['#7A3E26', '#C87A4A', '#5A3428']), grad=0.45, light=LT)
    h.tag('red dirt')
    ox, oy = 450, 560; pts = ell_pts(ox, oy, 230, 150, 0.15, 24, 0.12, np.random.default_rng(2))
    h.poly(pts, '#6A4A3A', grad=0.4, light=LT); outline(h, pts, 5, alpha=0.6)   # potch / ironstone matrix
    h.poly(ell_pts(ox + 20, oy - 14, 180, 112, 0.15, 24, 0.1, np.random.default_rng(3)), '#183E6A', grad=0.5, light=LT)
    for k in range(70):
        r0 = np.random.default_rng(k); a = r0.uniform(0, 6.28); r = r0.uniform(0, 1) ** 0.6 * 150
        h.poly(ell_pts(ox + 20 + np.cos(a) * r, oy - 14 + np.sin(a) * r * 0.6, r0.uniform(14, 34), r0.uniform(6, 14), a + r0.uniform(-0.5, 0.5), 6, 0.35, r0), ['#4AE0A0', '#E84A6A', '#5A7AF0', '#F0E04A', '#3AD8E8', '#B84AE8', '#F08A3A'][k % 7], alpha=0.85)
    for k in range(5): h.stroke([(ox - 120 + k * 50, oy - 80 + k * 8), (ox - 60 + k * 50, oy - 60 + k * 10)], '#FFFFFF', 3, 1, alpha=0.5)   # surface sheen
    h.ellipse(ox - 60, oy - 70, 50, 16, '#FFFFFF', alpha=0.6); h.glow(ox + 20, oy, 260, '#7AE8E0', 0.3)
    h.poly([(150, 640), (300, 600), (450, 700), (650, 620), (760, 660), (800, 760), (100, 760)], '#B8643C', grad=0.4, light=LT, mottle=0.15)   # dirt still covering the lower half
    for _ in range(30): h.poly(ell_pts(r2.uniform(150, 780), r2.uniform(620, 760), r2.uniform(6, 14), r2.uniform(4, 8), 0, 8, 0.3, r2), '#7A3E26', grad=0.45, light=LT)
    h.tag('rough opal with colour fire')
    for k, (p0, p1, tip) in enumerate((((1010, 250), (780, 330), (590, 420)), ((1010, 350), (800, 420), (630, 500)))):   # two dusty fingertips brushing the dirt away, hand off frame right
        h.stroke([p0, p1, tip], SKB, 96 - k * 8, 78 - k * 6)
        h.stroke([(p0[0], p0[1] - 30), (p1[0], p1[1] - 28), (tip[0] + 4, tip[1] - 26)], light(SKB, 0.3), 16, 8, alpha=0.6); h.stroke([(p0[0], p0[1] + 34), (p1[0], p1[1] + 30), (tip[0] + 8, tip[1] + 24)], shade(SKB, 0.3), 20, 12, alpha=0.5)
        for q in (p1, ((p1[0] + tip[0]) / 2, (p1[1] + tip[1]) / 2)): h.stroke([(q[0] - 8, q[1] - 30), (q[0] + 8, q[1] + 30)], shade(SKB, 0.35), 4, alpha=0.6)   # knuckle creases
        h.poly(ell_pts(tip[0] + 18, tip[1] - 6, 26, 20, 0.4, 10), '#F0C0A0', grad=0.4, light=LT); h.poly(ell_pts(tip[0] + 6, tip[1] + 2, 8, 18, 0.4, 8), '#5A2E1A', alpha=0.55)
        for _ in range(40): h.ellipse(r2.uniform(tip[0], 1000), r2.uniform(tip[1] - 60, tip[1] + 40) - (r2.uniform(0, 1) * 120), r2.uniform(2, 5), r2.uniform(2, 4), '#A85A36', alpha=0.5)
    h.tag('fingertips brushing the dirt')
    for k in range(14): a = r2.uniform(-2.6, -0.6); h.ellipse(300 + np.cos(a) * r2.uniform(60, 200), 640 + np.sin(a) * r2.uniform(40, 160), r2.uniform(3, 7), r2.uniform(3, 6), '#C8784A', alpha=0.7)   # flicked grit
    s.layer('opal', h, 'HERO', 1.0, (90, 420), ['dusty hand with opal'])
    s.atmo = [dict(kind='dust', count=40, box=[200, 500, 900, 1400], color='#B8F0FF', opacity=0.5), dict(kind='haze', y=1000, height=300, color='#F8C890', opacity=0.15)]; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'close', [[0, 540, 900, 1.04], [d, 540, 900, 1.1]], 'His face lit by the stone')
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1300, rng, 'dusk'); ground(b, BGW, 1280, BGH, rng, stones=120); b.tag('dusk sky'); b.tag('blurred desert'); s.layer('bg', b, 'BG', 0.3, BGP, blur=6)
    m = new_layer(1200, 560, 'soft')
    for x in rng.uniform(0, 1200, 30): m.stroke([(x, 560), (x + rng.uniform(-40, 40), 560 - rng.uniform(100, 260))], '#B8A060', 6, 1)
    m.tag('grass tufts'); pick(m, 900, 300, 300, 0.6); m.tag('pick handle'); water_bag(m, 200, 380, 160); s.layer('soft', m, 'MID', 1.2, (-60, 1350), blur=4)
    fr = []
    for k, (e, mo) in enumerate((('surprise', 0.8), ('surprise', 0.8), ('smile', None))):
        L = new_layer(1080, 1500, f'face{k}', krita=True)
        portrait(L, 540, 560, 520, 'opalboy', e, look=(0.6, 0.5), blink=1.0 if k == 1 else 0.0, mouth=mo, rng=np.random.default_rng(31))
        L.glow(640, 1020, 200, '#7AE8E0', 0.3); L.tag('the boy, amazed'); fr.append(L)
    s.frames(['face0', 'face1', 'face2'], fr, 'HERO', 0.9, (0, 360), ['extreme close-up portrait of his face'], schedule=[[0, 0], [d * 0.45, 1], [d * 0.5, 0], [d * 0.62, 2]])
    s.atmo = [dict(kind='dust', count=30, box=[200, 900, 900, 1500], color='#B8F0FF', opacity=0.45), dict(kind='haze', y=1100, height=300, color='#F8C890', opacity=0.2)]; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'wide', [[0, 520, 960, 1.0], [d, 560, 960, 1.04]], 'Then and now')
    b = plain_bg('day', 1120, heaps=180, mulga_x=1100, town=True); b.tag('mine shafts'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 650, 'field'); blower_truck(m, 260, 420, 90, rng); winch_frame(m, 640, 400, 170, rng); warning_sign(m, 760, 470, 120); drums(m, 820, 500, 32, rng)
    caravan(m, 1100, 470, 110); tank(m, 980, 470, 45, 100, rng); generator(m, 520, 480, 60); ute(m, 120, 560, 80, rng=rng)
    for x, w in ((440, 120), (1240, 140)): mullock(m, x, 600, w, rng)
    s.layer('field', m, 'MID', 0.6, (-60, 960))
    h = new_layer(400, 640, 'miner', krita=True); figure(h, 200, 610, 520, 'opalminer', 'shade', facing=-1, expr='focus', look=(-1, -0.1)); h.tag('miner shading his eyes')
    s.layer('miner', h, 'HERO', 0.75, (620, 840), ['miner standing and shading his eyes'])
    s.layer('fg', fg_rocks(side='left'), 'FG', 1.35, (-120, 1400), blur=3)
    s.atmo = [dict(kind='dust', count=40, box=[0, 900, 1080, 1900], color='#FFD8A0', opacity=0.35), dict(kind='haze', y=1000, height=300, color='#F8C890', opacity=0.2)]; s.save()

if want('s09'):
    d = D['s09']; s = Shot('s09', d, 'medium', [[0, 540, 960, 1.0], [d, 540, 960, 1.08]], 'Forty-five in the shade')
    s.grade = {'contrast': 1.02, 'lift': 0.03}
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1150, rng, 'noon'); ground(b, BGW, 1140, BGH, rng, col='#C8885A', stones=120)
    b.poly([(560, 1140), (760, 1140), (1320, 2300), (0, 2300)], '#8A7A72', grad=0.2, light=LT); [b.rect(650 + k * 0, 1200 + k * 140, 670, 1240 + k * 140, '#E8E0C8', rough=0) for k in range(7)]; b.tag('empty main street')
    for k, (x, sg) in enumerate(((20, 'OPALS'), (250, 'DUGOUT'), (900, 'OPALS'), (1100, 'STORE'))): shopfront(b, x, 1150 + (60 if k in (0, 3) else 0), 200, 170 + (40 if k % 2 else 0), rng, sign=sg, col=['#E8D8B8', '#D8C0A0', '#F0E4CC', '#C8B090'][k])
    dog_sleeping(b, 380, 1215, 60); b.tag('heat shimmer'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1200, 600, 'street'); bench(m, 60, 420, 220); ute(m, 900, 470, 130, rng=rng); m.rect(400, 330, 450, 420, '#3A6A4A', grad=0.4, light=LT, rough=0); m.tag('rubbish bin')
    bowser(m, 600, 430, 140); m.rect(1080, 200, 1180, 280, '#F4EEDC', rough=0); m.rect(1088, 210, 1172, 230, '#C9302C', rough=0); m.stroke([(1130, 280), (1130, 420)], '#6A5038', 6); m.tag('hand-painted shop sign')
    m.rect(250, 440, 380, 480, IRON_S, grad=0.3, light=LT, rough=0); m.rect(256, 444, 374, 454, '#6A9AC0', rough=0); m.tag('water trough')
    s.layer('street', m, 'MID', 0.6, (-60, 1000))
    t = new_layer(360, 1100, 'therm'); thermometer(t, 180, 60, 560, 0.9); s.layer('therm', t, 'HERO', 0.8, (600, 560), ['shade thermometer'])
    g = new_layer(1300, 2200, 'fg'); g.rect(1180, -20, 1240, 2200, '#9A7A5A', grad=0.4, light=LT, rough=0.4); [g.stroke([(1180, y), (1240, y + 8)], '#7A5A40', 2) for y in range(0, 2200, 90)]; g.tag('verandah post')
    saltbush(g, 120, 2150, 160, rng, dry=True); g.tag('saltbush'); s.layer('fg', g, 'FG', 1.35, (-120, -200), blur=3)
    s.atmo = [dict(kind='haze', y=1050, height=420, color='#FFF0D0', opacity=0.35), dict(kind='dust', count=40, box=[0, 900, 1080, 1900], color='#FFE8C0', opacity=0.35)]; s.save()

if want('s10'):
    d = D['s10']; s = Shot('s10', d, 'medium', [[0, 540, 980, 1.0], [d, 540, 900, 1.35]], 'Into the cool')
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 700, rng, 'noon'); b.poly([(-20, 400), (300, 260), (900, 230), (1340, 330), (1340, 2300), (-20, 2300)], SAND_ST, grad=0.4, light=LT, mottle=0.14)
    for k in range(10): y = 400 + k * 90; b.stroke([(0, y), (1320, y + rng.uniform(-20, 20))], shade(SAND_ST, 0.15), 3, alpha=0.4)
    b.rect(380, 520, 940, 1700, '#F4EEE2', grad=0.3, light=LT, rough=0.6); b.ellipse(660, 520, 280, 160, '#F4EEE2'); b.tag('sandstone hillside')
    b.rect(480, 700, 840, 1700, '#5A3A22', rough=0); b.ellipse(660, 700, 180, 110, '#5A3A22')
    for k in range(10): t = k / 9; b.rect(480 + 120 * t, 700 + 200 * t, 840 - 120 * t, 1700 - 300 * t, mix('#8A5A2E', '#F0B86A', t), rough=0)   # amber-lit hallway receding
    b.glow(660, 1200, 300, WARM, 0.6); b.tag('amber-lit hallway'); b.tag('open dugout door')
    b.poly([(840, 700), (1000, 640), (1000, 1760), (840, 1700)], '#7A5A3A', grad=0.35, light=LT, smooth=False); [b.stroke([(860, 760 + k * 220), (980, 720 + k * 220)], '#5A3A22', 4) for k in range(5)]; b.tag('open wooden door')
    ground(b, BGW, 1700, BGH, rng, col='#C8885A', stones=120); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1150, 600, 'porch'); m.rect(20, 300, 200, 310, '#6A4A30', rough=0); m.rect(20, 380, 200, 390, '#6A4A30', rough=0)
    for k in range(3): m.poly([(40 + k * 55, 370), (80 + k * 55, 370), (85 + k * 55, 300), (50 + k * 55, 290)], '#4A3220', grad=0.4, light=LT)
    m.tag('boot rack with boots'); cactus(m, 280, 400, 120); m.ellipse(980, 330, 60, 60, '#3A7A3A'); m.ellipse(980, 330, 24, 24, '#C8C0B0'); m.tag('hose reel')
    m.rect(420, 440, 720, 480, '#8A6A3A', rough=0); [m.stroke([(430 + k * 20, 444), (430 + k * 20, 476)], '#6A4A2A', 2) for k in range(15)]; m.tag('welcome mat')
    m.stroke([(800, 290), (800, 250)], '#3A3A3A', 3); m.rect(780, 290, 820, 350, '#E8C870', rough=0); m.tag('hurricane lantern'); m.stroke([(1100, 420), (1060, 100)], '#8A6A48', 8); m.poly([(1080, 410), (1130, 420), (1140, 470), (1070, 460)], '#C8A050'); m.tag('broom')
    s.layer('porch', m, 'MID', 0.8, (-40, 1150))
    walker_frames(s, 'opalminer', ['walk_a', 'step'], (300, 760), h=680, view='back', sched=[[0, 0], [d * 0.5, 1]], path=[[0, 290, 780], [d, 320, 700]], objects=['miner stepping into the doorway'], W=560, H=900)
    g = new_layer(1300, 700, 'fg'); g.rect(880, 0, 960, 700, '#C8B8A0', grad=0.4, light=LT, rough=0.8); [g.stroke([(885, y), (955, y + 6)], '#A89878', 2) for y in range(0, 700, 40)]; g.tag('sun-bleached gate post')
    [g.poly(ell_pts(rng.uniform(200, 900), rng.uniform(560, 700), 22, 12, 0, 8, 0.2, rng), '#7A3E26', grad=0.4, light=LT) for _ in range(20)]; g.tag('gibber stones'); s.layer('fg', g, 'FG', 1.35, (-120, 1340), blur=3)
    s.atmo = [dict(kind='haze', y=900, height=300, color='#FFF0D0', opacity=0.25), dict(kind='dust', count=40, box=[300, 600, 800, 1400], color='#FFE0B0', opacity=0.4)]; s.save()

if want('s11'):
    d = D['s11']; s = Shot('s11', d, 'medium', [[0, 500, 960, 1.04], [d, 580, 960, 1.04]], 'Twenty-four degrees')
    s.vignette = 0.3
    b = new_layer(BGW, BGH, 'bg'); carved_room(b, BGW, 1600, rng); arch_niche(b, 260, 1200, 260, 520, rng=rng); arch_niche(b, 1080, 1200, 220, 460, rng=rng)
    b.rect(560, 0, 760, 420, '#FFF6E0', rough=0); b.glow(660, 300, 320, '#FFF2C8', 0.6); b.tag('skylight shaft')
    b.rect(0, 1580, BGW, BGH, '#C89A70', grad=0.3, light=LT, rough=0, mottle=0.1); rug(b, 660, 1800, 520, 120); lamp(b, 980, 1560, 360); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1150, 600, 'props'); side_table(m, 900, 420, 260, rng); radio(m, 150, 330, 110); m.rect(70, 330, 230, 342, '#6A4A30', rough=0); m.stroke([(150, 342), (150, 440)], '#6A4A30', 8)
    framed_photo(m, 700, 120, 90); cat_sleeping(m, 420, 470, 140); lamp(m, 1080, 480, 380); s.layer('props', m, 'MID', 0.7, (-40, 1150))
    fr = []
    for k in range(2):
        L = new_layer(820, 1100, f'mi{k}', krita=True); armchair(L, 330, 1060, 640)
        figure(L, 380, 1060 - 640 * 0.45 + 640 * 0.45, 860, 'opalminer', 'sit', facing=1, hold='paper', expr='smile', blink=float(k), look=(1, 0.3), rng=np.random.default_rng(9)); L.tag('miner reading in an armchair'); fr.append(L)
    s.frames(['mi0', 'mi1'], fr, 'HERO', 0.78, (180, 640), ['sitting in an armchair reading a newspaper'], blinks=[1.2, 3.6])
    g = new_layer(1300, 900, 'fg'); armchair(g, 160, 880, 700, col='#5A3420'); pot_plant(g, 1150, 880, 300, rng); s.layer('fg', g, 'FG', 1.35, (-160, 1300), blur=3)
    s.atmo = [dict(kind='dust', count=60, box=[300, 0, 900, 1300], color='#FFF0D0', opacity=0.45), dict(kind='shafts', x=600, angle=6, count=2, spread=80, color='#FFF0C8', opacity=0.5)]; s.save()

if want('s12'):
    d = D['s12']; s = Shot('s12', d, 'medium', [[0, 540, 900, 1.0], [d, 540, 900, 1.08]], 'A church underground')
    s.vignette = 0.3
    b = new_layer(BGW, BGH, 'bg'); church_vault(b, BGW, BGH, rng); pews(b, BGW, 1500, 2250, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1150, 600, 'church'); icon_easel(m, 120, 560, 260, rng); icon_easel(m, 1030, 560, 260, rng)
    m.rect(820, 380, 900, 560, '#6A4028', grad=0.4, light=LT, rough=0); m.poly([(800, 380), (920, 380), (900, 340), (820, 340)], '#7A4A2E'); m.tag('wooden lectern')
    m.rect(566, 40, 584, 300, '#B8804E', rough=0); m.rect(520, 100, 630, 118, '#B8804E', rough=0); m.tag('carved cross')
    for x in (300, 760): m.poly([(x - 25, 560), (x + 25, 560), (x + 18, 480), (x - 18, 480)], '#C8A040', grad=0.4, light=LT, smooth=False); [m.ellipse(x + rng.uniform(-40, 40), 460 - rng.uniform(0, 50), 16, 14, rng.choice(['#F2F0EA', '#E84A6A', '#F0C040'])) for _ in range(9)]
    m.tag('flower vases'); m.rect(230, 420, 300, 560, '#5A3A22', rough=0); m.poly([(210, 420), (320, 420), (300, 390), (230, 390)], '#8A2E2A'); m.tag('prayer book stand')
    for x in (380, 700): m.stroke([(x, 560), (x, 450)], '#C8A040', 6); m.ellipse(x, 445, 9, 9, '#C8A040')
    m.stroke([(380, 470), (540, 500), (700, 470)], '#9A2A2A', 6); m.tag('rope barrier'); s.layer('church', m, 'MID', 0.6, (-40, 880))
    h = new_layer(560, 520, 'candles'); candle_stand(h, 280, 500, 440, rng); s.layer('candles', h, 'HERO', 0.85, (260, 900), ['candle stand'])
    g = new_layer(1400, 1400, 'fg')
    for x in (190, 1210):
        g.rect(x - 110, 0, x + 110, 1400, '#C8986A', grad=0.4, light=LT, rough=0.5, mottle=0.14); [g.rect(x - 120, y, x + 120, y + 30, '#B8885A', rough=0) for y in (100, 600, 1100)]
        for y in range(160, 1400, 110): g.ellipse(x, y, 30, 40, shade('#C8986A', 0.2), alpha=0.6)
    g.tag('carved pillars'); s.layer('fg', g, 'FG', 1.35, (-160, 400), blur=3)
    s.atmo = [dict(kind='dust', count=70, box=[200, 300, 900, 1400], color='#FFE8C0', opacity=0.45), dict(kind='shafts', x=540, angle=0, count=3, spread=200, color='#FFE8B8', opacity=0.5)]; s.save()

if want('s13'):
    d = D['s13']; s = Shot('s13', d, 'medium', [[0, 500, 960, 1.0], [d, 580, 960, 1.02]], 'Night golf')
    s.grade = {'contrast': 1.06, 'lift': 0.03}; s.vignette = 0.3
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1180, rng, 'night'); ridge(b, BGW, 1100, 80, rng, col='#2A2A44'); ground(b, BGW, 1170, BGH, rng, col='#4A3442', stones=200)
    mullock_field(b, BGW, 1176, 1400, rng, n=40, col='#9A9AB8'); b.tag('moonlit mullock heaps')
    b.poly([(400, 1180), (800, 1180), (1320, 2300), (-100, 2300)], '#5A4450', grad=0.2, light=LT, alpha=0.8); b.tag('dirt fairway'); golf_green(b, 760, 1260, 160, rng)
    b.rect(1100, 1130, 1180, 1176, '#3A3440', rough=0); b.rect(1110, 1140, 1130, 1156, '#FFD890', rough=0); b.glow(1120, 1150, 60, WARM, 0.5); b.tag('distant clubhouse light'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1150, 600, 'course'); golf_buggy(m, 920, 420, 170); m.rect(120, 480, 150, 500, '#C9302C', rough=0); m.tag('tee box marker')
    m.stroke([(330, 400), (330, 340)], '#3A3A3A', 3); m.rect(315, 400, 345, 450, '#FFD27A', rough=0); m.glow(330, 425, 140, WARM, 0.6); m.tag('hurricane lantern')
    m.poly([(480, 460), (530, 460), (520, 300), (490, 300)], '#2A3A5A', grad=0.4, light=LT); [m.stroke([(500 + k * 8, 300), (495 + k * 10, 240)], '#8A8A96', 3) for k in range(3)]; m.tag('golf bag')
    bench(m, 620, 470, 160); m.stroke([(1100, 500), (1100, 380)], '#E8E8E8', 6); m.rect(1090, 380, 1110, 410, '#C9302C', rough=0); m.tag('distance post'); s.layer('course', m, 'MID', 0.6, (-40, 1000))
    walker_frames(s, 'opalminer', ['golf_address', 'golf_top', 'golf_follow'], (60, 600), h=760, view='34', facing=1, sched=[[0, 0], [d * 0.45, 1], [d * 0.58, 2]], objects=['swinging a golf club at night'], tint=NIGHT, W=760, H=1050)
    bl = new_layer(60, 60, 'ball'); glow_ball(bl, 30, 30, 8); s.layer('ball', bl, 'MID', 0.85, (420, 1570), ['glowing golf ball'], path=[[0, 420, 1570], [d * 0.58, 420, 1570], [d * 0.8, 760, 1000], [d, 900, 900]])
    g = new_layer(1300, 700, 'fg'); boulder(g, 1100, 680, 300, rng, night=True); saltbush(g, 120, 690, 160, rng, col='#2A3A3A'); g.tag('saltbush silhouette'); s.layer('fg', g, 'FG', 1.35, (-160, 1340), blur=3)
    s.atmo = [dict(kind='dust', count=40, box=[0, 1100, 1080, 1900], color='#B8C8F0', opacity=0.3), dict(kind='haze', y=1100, height=300, color='#3A4A7A', opacity=0.25)]; s.save()

for sid in ('s14', 's15'):
    if not want(sid): continue
    d = D[sid]
    cam14 = [[0, 540, 1300, 1.15], [d, 540, 960, 1.0]] if sid == 's14' else [[0, 540, 960, 1.0], [d, 540, 1000, 1.08]]
    s = Shot(sid, d, 'wide', cam14, 'The name' if sid == 's14' else 'Loop: the door closes')
    s.grade = {'contrast': 1.05}
    rng = np.random.default_rng(1414)
    s.layer('bg', plain_bg('night', 1150, heaps=50, hill=(760, 1340, 980), night=True), 'BG', 0.3, BGP)
    s.layer('yard', yard_mid(night=True), 'MID', 0.65, (-60, 1080))
    if sid == 's14':
        walker_frames(s, 'opalminer', ['carry', 'walk_b'], (240, 700), h=430, view='back', hold='lantern', sched=walk_sched(d, 0.45), path=[[0, 160, 830], [d, 290, 770]], objects=['walking home with a lantern'], tint=NIGHT)
    else:
        walker_frames(s, 'opalminer', ['stand'], (330, 740), h=400, view='back', hold=None, objects=['resident at the door'], tint=NIGHT)
    s.layer('fg', fg_rocks(night=True), 'FG', 1.35, (-160, 1380), blur=3)
    s.atmo = ATMO_NIGHT; s.save()
