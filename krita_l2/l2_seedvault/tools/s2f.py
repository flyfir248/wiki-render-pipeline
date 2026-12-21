"""Svalbard Global Seed Vault Short (20 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots S2PROJ=<proj> python s2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('S2PROJ', '/home/user/s2proj')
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
rng = np.random.default_rng(2008)


import figure2
from figure2 import grower2
from env_seed import *
ATMO_SNOW = [dict(kind='leaves', count=80, color='#FFFFFF', drift=220, life=5), dict(kind='haze', y=1150, height=320, color='#9AB8D8', opacity=0.25)]
ATMO_COLD = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#E8F4FF', opacity=0.4), dict(kind='haze', y=1250, height=600, color='#CFE4F4', opacity=0.2)]
ATMO_DRY = [dict(kind='dust', count=70, box=[0, 600, 1080, 1920], color='#E8C890', opacity=0.4), dict(kind='haze', y=1000, height=500, color='#C8A070', opacity=0.25)]
ATMO_WARM = [dict(kind='dust', count=40, box=[0, 600, 1080, 1920], color='#FFF0C0', opacity=0.3), dict(kind='birds', count=4, y=520)]
HOR = 1150 + OY

def night_bg(name='bg', horizon=HOR):
    L = new_layer(BGW, BGH, name); polar_sky(L, BGW, horizon - 200, rng)
    svalbard_peaks(L, BGW, horizon - 60, rng, lit=0.1)
    fjord(L, -10, BGW + 10, horizon - 60, 70, rng)
    longyearbyen(L, 80, BGW - 80, horizon - 64, rng, n=14, s=0.55)
    snowfield(L, BGW, horizon + 10, BGH, rng, glow_x=560 + OX)
    return L

def slope_mid(name='slope', W=1300, H=900):
    m = new_layer(W, H, name)
    m.poly([(-20, 260), (300, 160), (700, 90), (1000, 40), (1320, 0), (1320, H), (-20, H)], SNOW_SH, grad=0.35, light=LT)   # Platåberget slope
    for k in range(6): m.stroke([(-20, 300 + k * 90), (1320, 40 + k * 110)], SNOW_LT, rng.uniform(4, 9), alpha=0.5)
    m.poly([(560, 330), (640, 330), (1100, H), (760, H)], '#C8D2E2', grad=0.3, light=LT); m.stroke([(585, 330), (880, H)], '#8A9AB0', 5, 3, alpha=0.7); m.stroke([(620, 330), (1000, H)], '#8A9AB0', 5, 3, alpha=0.7)   # road + tracks
    for k in range(14): x = 80 + k * 40; m.stroke([(x, 420 - k * 6), (x, 360 - k * 6)], '#4A4A54', 3); m.stroke([(x, 400 - k * 6), (x + 40, 394 - k * 6)], '#4A4A54', 2) if k < 13 else None   # snow fence
    for x, y in ((520, 430), (720, 560), (900, 720)): marker_pole(m, x, y, 120)
    snowmobile(m, 980, 470, 210, rng, '#2E5A9A')
    m.rect(140, 230, 300, 330, '#5A626E', grad=0.35, light=LT, rough=0); m.poly([(130, 230), (220, 190), (310, 230)], SNOW, smooth=False); m.rect(200, 280, 240, 330, '#3A3E48', rough=0); m.ellipse(270, 260, 6, 6, '#FFD88A'); m.glow(270, 260, 30, '#FFC870', 0.4)   # service shed
    m.rect(410, 300, 450, 360, '#7A828C', grad=0.3, light=LT, rough=0); m.ellipse(430, 318, 4, 4, '#3AE06A')   # power cabinet
    m.stroke([(1180, 200), (1180, 40)], '#6A727E', 14); m.poly(ell_pts(1180, 38, 16, 6, 0, 10), '#8A929C')   # vent stack
    for t in ('Platåberget slope', 'access road', 'tyre tracks', 'snow fence', 'service shed', 'power cabinet', 'vent stack'): m.tag(t)
    return m

def entrance_shot(sid, title, camkeys):
    s = Shot(sid, D[sid], 'wide', camkeys, title)
    s.layer('bg', night_bg(), 'BG', 0.3, BGP)
    s.layer('slope', slope_mid(), 'MID', 0.6, (-110, 1000))
    h = new_layer(700, 800, 'vault'); vault_wedge(h, 380, 700, 620, rng); s.layer('vault', h, 'HERO', 0.65, (120, 660))
    k = new_layer(200, 260, 'keeper', krita=True); keeper_back(k, 100, 240, 150, rng); s.layer('keeper', k, 'MID', 0.66, (600, 1240), path=[[0, 600, 1240], [D[sid], 560, 1200]], bob=[2, 2.0])
    g = new_layer(1300, 600, 'fg'); snow_drift_fg(g, 1300, 250, rng, 600); marker_pole(g, 1160, 420, 380); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=4)
    s.atmo = ATMO_SNOW; s.save()

if want('s01'): entrance_shot('s01', 'A door into a mountain', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]])
if want('s11'): entrance_shot('s11', 'Loop', [[0, 540, 1030, 1.1], [D['s11'], 540, 1000, 1.0]])

def keeper_frames(s, exprs, look, pos, flip=False, box=False, breath=True):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'kp{k}', krita=True)
        r = portrait(L, 500, 470, 440, 'keeper', e, look=look, blink=1.0 if k == 1 else 0.0, flip=flip, rng=np.random.default_rng(31))
        if breath:
            mx, my = r['mouth']; d = -1 if flip else 1
            for j in range(5): L.poly(ell_pts(mx + d * (30 + j * 38), my - j * 10, 20 + j * 12, 12 + j * 7, 0, 14, 0.2, np.random.default_rng(j)), '#F4FAFF', alpha=0.32 - j * 0.05)   # breath vapour
        if box:
            L.rect(260, 1000, 740, 1300, '#1E2126', grad=0.35, light=LT, rough=0); L.rect(260, 1000, 740, 1040, '#3A3E44', rough=0); L.rect(380, 1100, 620, 1190, '#F2EEE4', rough=0)
            for j in range(22): L.stroke([(400 + j * 9, 1115), (400 + j * 9, 1160)], '#1A1A1A', 2 if j % 3 else 3, smooth=False)
            for d in (-1, 1): hand(L, 500 + d * 250, 1060, 130, 1.57 - d * 0.3, grip=True, col='#E8B494')
        L.tag('the keeper'); fr.append(L)
    d = s.dur; s.frames([f'kp{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['the keeper'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]])

if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'The keeper')
    b = new_layer(BGW, BGH, 'bg'); steel_door_wall(b, BGW, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    keeper_frames(s, ('neutral', 'neutral', 'talk'), (1, 0), (60, 560))
    m = new_layer(1300, 700, 'props')
    m.stroke([(0, 120), (1300, 140)], '#8A929C', 30); m.stroke([(0, 112), (1300, 132)], '#F4FAFF', 6, alpha=0.8); m.tag('frosted pipe run')
    m.rect(980, 260, 1260, 700, '#5A626C', grad=0.3, light=LT, rough=0); [seed_box(m, 1000, 290 + j * 120, 240, 100, BOXC[j * 3 % len(BOXC)], rng) for j in range(3)]; m.ellipse(1010, 690, 20, 20, '#2A2A2A'); m.ellipse(1230, 690, 20, 20, '#2A2A2A'); m.tag('box trolley'); m.tag('seed boxes')
    m.rect(40, 250, 140, 330, '#E8B83A', rough=0); m.poly([(90, 262), (126, 318), (54, 318)], '#1A1A1A', smooth=False); m.tag('warning sign')
    m.rect(40, 380, 120, 470, '#C8B88A', rough=0); [m.stroke([(50, 400 + j * 14), (110, 400 + j * 14)], '#3A3A3A', 2) for j in range(5)]; m.tag('clipboard')
    m.rect(1080, 0, 1300, 80, '#6A727E', grad=0.3, light=LT, rough=0); [m.stroke([(1090 + j * 20, 10), (1090 + j * 20, 70)], '#3A3E44', 3) for j in range(10)]; m.tag('vent duct')
    s.layer('props', m, 'MID', 0.9, (-110, 1240))
    g = new_layer(300, 2200, 'fg'); g.rect(0, 0, 300, 2200, '#4A525C', grad=0.4, light=LT, rough=0); [g.stroke([(280, y), (300, y + 20)], '#F4FAFF', 3, alpha=0.7) for y in range(0, 2200, 60)]; g.tag('frosted door frame'); s.layer('fg', g, 'FG', 1.3, (-200, -100), blur=6)
    s.atmo = ATMO_COLD; s.save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 2.0), 'The tunnel')
    b = new_layer(BGW, BGH, 'bg'); tunnel_interior(b, BGW, BGH, 540 + OX, 900 + OY, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1400, 'walls')
    m.rect(60, 500, 110, 620, '#C9302C', grad=0.4, light=LT, rough=0); m.rect(70, 480, 100, 500, '#2A2A2A', rough=0); m.tag('fire extinguisher')
    m.rect(1150, 420, 1230, 540, '#E8B83A', grad=0.3, light=LT, rough=0); m.rect(1170, 440, 1210, 470, '#2A2A2A', rough=0); m.tag('emergency phone')
    m.rect(580, 60, 720, 110, '#2A8A4A', rough=0); m.poly([(600, 70), (640, 70), (630, 100)], '#FFFFFF'); m.glow(650, 85, 90, '#3AE06A', 0.4); m.tag('exit sign')
    m.rect(860, 980, 1120, 1080, '#3A6AB0', grad=0.3, light=LT, rough=0); [seed_box(m, 880 + j * 80, 900, 70, 80, BOXC[j], rng) for j in range(3)]; m.ellipse(880, 1090, 16, 16, '#2A2A2A'); m.ellipse(1100, 1090, 16, 16, '#2A2A2A'); m.tag('pallet trolley')
    m.stroke([(150, 1200), (220, 700)], '#C8CCD0', 10); m.stroke([(230, 1200), (300, 700)], '#C8CCD0', 10); [m.stroke([(150 + j * 9, 1200 - j * 62), (230 + j * 9, 1200 - j * 62)], '#C8CCD0', 6) for j in range(8)]; m.tag('ladder')
    m.rect(1000, 200, 1120, 320, '#6A727E', rough=0); [m.stroke([(1010, 210 + j * 12), (1110, 210 + j * 12)], '#3A3E44', 4) for j in range(9)]; m.tag('vent grille')
    m.ellipse(360, 1150, 60, 60, '#5A3A2A', grad=0.4, light=LT); m.ellipse(360, 1150, 24, 24, '#2A1E16'); m.tag('cable reel')
    m.rect(1180, 760, 1260, 840, '#F4F2EC', rough=0); m.stroke([(1195, 790), (1245, 790)], '#1A1A1A', 6); m.stroke([(1195, 815), (1230, 815)], '#1A1A1A', 6); m.tag('distance marker')
    s.layer('walls', m, 'MID', 0.7, (-110, 500))
    k = new_layer(260, 340, 'keeper', krita=True); keeper_back(k, 130, 320, 280, rng); s.layer('keeper', k, 'HERO', 0.75, (420, 1100), path=[[0, 420, 1100], [D['s03'], 440, 1020]], bob=[3, 2.2])
    g = new_layer(1300, 2200, 'fg')
    for side in (0, 1):
        xs = (0, 150) if side == 0 else (1150, 1300); g.rect(xs[0], 0, xs[1], 2200, '#8A929C', grad=0.4, light=LT, rough=0)
        for y in range(0, 2200, 70): g.stroke([(xs[0], y), (xs[1], y + 30)], '#C8D0D8', 8, alpha=0.6)
    g.stroke([(300, 0), (340, 260), (420, 300)], '#2A2A2A', 10, 6); g.tag('near tube rim'); g.tag('hanging cable'); s.layer('fg', g, 'FG', 1.35, (-120, -100), blur=6)
    s.atmo = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='shafts', x=540, angle=0, count=3, color='#FFF8E0', opacity=0.3)]; s.save()

def near_rack(name, W=1300, H=1100, x0=0, cols=3, frost=0.5):
    m = new_layer(W, H, name)
    for c in range(cols):
        cx = x0 + c * 250
        m.rect(cx, 0, cx + 16, H, '#6A7684', grad=0.3, light=LT, rough=0); m.stroke([(cx + 14, 0), (cx + 14, H)], '#E8F2FA', 3, alpha=0.7)
        for r in range(6):
            y = 40 + r * 170; m.rect(cx, y + 140, cx + 250, y + 150, '#D8E2EC', rough=0)
            for j in range(2): seed_box(m, cx + 22 + j * 112, y + 40, 100, 100, BOXC[int(rng.integers(len(BOXC)))], rng, frost)
    return m

if want('s04'):
    s = Shot('s04', D['s04'], 'wide', cam('track', D['s04'], 0.3), 'The boxes')
    b = new_layer(BGW, BGH, 'bg'); shelf_hall(b, BGW, BGH, 540 + OX, 1000 + OY, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = near_rack('rack', x0=0, cols=2)
    m.poly([(700, 980), (1000, 980), (1010, 1040), (690, 1040)], '#E8B83A', grad=0.3, light=LT); m.stroke([(700, 980), (660, 760)], '#2A2A2A', 10); m.ellipse(720, 1050, 20, 20, '#2A2A2A'); m.ellipse(990, 1050, 20, 20, '#2A2A2A'); m.tag('pallet jack')
    [m.stroke([(1110 + j * 6, 1040 - j * 80), (1230 - j * 6, 1040 - j * 80)], '#C8CCD0', 8) for j in range(5)]; m.stroke([(1100, 1060), (1160, 700)], '#C8CCD0', 10); m.stroke([(1240, 1060), (1200, 700)], '#C8CCD0', 10); m.tag('step ladder')
    m.rect(560, 1060, 1300, 1080, '#E8B83A', alpha=0.8, rough=0); m.tag('floor marking')
    m.rect(840, 300, 940, 380, '#2A2E34', rough=0); m.rect(850, 310, 930, 340, '#3AE06A', alpha=0.7, rough=0); m.tag('data logger')
    for t in ('near rack', 'seed boxes, close', 'frost crust', 'barcode labels'): m.tag(t)
    s.layer('rack', m, 'MID', 0.8, (-110, 700))
    k = new_layer(260, 340, 'keeper', krita=True); keeper_back(k, 130, 320, 240, rng); k.rect(70, 100, 190, 170, '#3A5A8A', grad=0.3, light=LT, rough=0); k.tag('box in arms'); s.layer('keeper', k, 'HERO', 0.7, (540, 1060), path=[[0, 540, 1060], [D['s04'], 520, 1040]], bob=[2, 2.2])
    g = new_layer(400, 2200, 'fg'); g.rect(260, 0, 330, 2200, '#5A6672', grad=0.4, light=LT, rough=0); g.stroke([(325, 0), (325, 2200)], '#F4FAFF', 6, alpha=0.8); seed_box(g, 0, 1500, 260, 230, BOXC[5], rng, 0.7); g.tag('near upright'); g.tag('frosted box edge'); s.layer('fg', g, 'FG', 1.35, (850, -100), blur=6)
    s.atmo = ATMO_COLD; s.save()

if want('s05'):
    s = Shot('s05', D['s05'], 'medium', [[0, 540, 960, 1.04], [D['s05'], 540, 940, 1.1]], 'Minus 18')
    b = new_layer(BGW, BGH, 'bg'); shelf_hall(b, BGW, BGH, 300 + OX, 1000 + OY, rng); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    m = new_layer(1300, 900, 'wall')
    m.rect(700, 0, 1300, 900, '#9AA4AE', grad=0.3, light=LT, rough=0, mottle=0.12); m.tag('frosted wall')
    dial(m, 980, 260, 150, -18)
    m.stroke([(700, 560), (1300, 580)], '#8A929C', 36); m.stroke([(700, 548), (1300, 568)], '#F4FAFF', 8, alpha=0.85); m.tag('frosted pipe')
    m.rect(1120, 640, 1260, 760, '#2A2E34', rough=0); m.rect(1135, 655, 1245, 700, '#3AE0C8', alpha=0.7, rough=0); m.tag('data logger')
    m.rect(760, 640, 940, 720, '#3A6AB0', rough=0); m.stroke([(780, 668), (920, 668)], '#FFFFFF', 8); m.stroke([(780, 696), (880, 696)], '#FFFFFF', 6); m.tag('cold store sign')
    for _ in range(80): x, y = rng.uniform(700, 1300), rng.uniform(0, 900); m.stroke([(x - 5, y), (x + 5, y)], '#F4FAFF', 1.5, alpha=0.6); m.stroke([(x, y - 5), (x, y + 5)], '#F4FAFF', 1.5, alpha=0.6)
    m.tag('ice crust')
    s.layer('wall', m, 'MID', 0.85, (-110, 400))
    keeper_frames(s, ('surprise', 'surprise', 'talk'), (1, -0.3), (-60, 620))
    g = new_layer(1300, 400, 'fg'); [g.stroke([(x, 380), (x + rng.uniform(-30, 30), 380 - rng.uniform(60, 200))], '#F4FAFF', rng.uniform(4, 10), 1, alpha=0.6) for x in rng.uniform(0, 1300, 40)]; g.tag('frost crystals'); s.layer('fg', g, 'FG', 1.3, (-120, 1460), blur=5)
    s.atmo = ATMO_COLD; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('push', D['s06'], 1.2), 'If crops fail')
    b = new_layer(BGW, BGH, 'bg'); storm_sky(b, BGW, 1100 + OY, rng)
    b.poly([(x, 1080 + OY - 60 - 40 * np.sin(x / 200)) for x in np.linspace(-20, BGW + 20, 14)] + [(BGW + 20, 1120 + OY), (-20, 1120 + OY)], '#8A7458', grad=0.3, light=LT); b.tag('dry hills')
    b.rect(900 + OX, 1000 + OY, 940 + OX, 1100 + OY, '#9AA0A8', grad=0.4, light=LT, rough=0); b.poly(ell_pts(920 + OX, 1000 + OY, 20, 8, 0, 10), '#8A9098'); b.tag('far silo')
    b.rect(980 + OX, 1050 + OY, 1060 + OX, 1100 + OY, '#C8B8A0', grad=0.3, light=LT, rough=0); b.poly([(975 + OX, 1050 + OY), (1020 + OX, 1025 + OY), (1065 + OX, 1050 + OY)], '#7A4A3A', smooth=False); b.tag('far farmhouse')
    cracked_earth(b, BGW, 1100 + OY, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'field')
    dead_wheat(m, 0, 1300, 600, 160, rng, n=140); dead_tree(m, 1060, 560, 460, rng); tractor(m, 260, 420, 300, rng)
    for x in np.linspace(560, 980, 6): m.stroke([(x, 520), (x + 4, 430)], '#5A4636', 8); m.stroke([(x, 455), (x + 84, 455)], '#6A6A6A', 2, alpha=0.7)
    m.tag('fence posts'); m.stroke([(0, 700), (500, 650), (1300, 690)], '#6A4A30', 24, alpha=0.6); m.tag('dry irrigation ditch')
    for x, y in ((1000, 200), (1110, 230), (1150, 160)): m.stroke([(x - 18, y + 6), (x, y), (x + 18, y + 6)], '#1A1A1A', 4); m.tag('crows')
    m.stroke([(720, 560), (740, 420), (700, 300), (760, 200)], '#C8A070', 50, 10, alpha=0.3); m.tag('dust devil')
    s.layer('field', m, 'MID', 0.7, (-110, 1000))
    f = new_layer(300, 400, 'farmer', krita=True); figure2.HAT, figure2.VEST, figure2.SASH, figure2.SHIRT, figure2.BASKET, figure2.HOLD, figure2.OUTDOOR, figure2.HATWEAVE = '#7A6A4A', '#5A4A3A', '#3A3028', '#B8C8D8', None, 'wheat', True, False; grower2(f, 150, 390, 360, np.random.default_rng(12)); figure2.HAT, figure2.VEST, figure2.SASH, figure2.SHIRT, figure2.BASKET, figure2.HOLD, figure2.OUTDOOR, figure2.HATWEAVE = '#E0C98E', '#2E2E3C', '#B02A26', '#EFE6D4', 'grapes', 'grapes', False, True; f.tag('farmer')
    s.layer('farmer', f, 'HERO', 0.8, (620, 1180), bob=[1, 0.5])
    g = new_layer(1300, 500, 'fg'); dead_wheat(g, 0, 1300, 500, 320, rng, n=60); [g.poly(ell_pts(rng.uniform(0, 1300), 480, rng.uniform(40, 90), rng.uniform(20, 40), 0, 10, 0.3, rng), '#9A7048', grad=0.3, light=LT) for _ in range(8)]; g.tag('dead stalks'); g.tag('dry clods'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=4)
    s.atmo = ATMO_DRY; s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('pull', D['s07'], 1.8), 'The boxes')
    b = new_layer(BGW, BGH, 'bg'); shelf_hall(b, BGW, BGH, 540 + OX, 900 + OY, rng, rows=7); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    m = new_layer(1300, 900, 'cart')
    m.rect(250, 520, 1050, 560, '#6A727E', grad=0.3, light=LT, rough=0); [m.ellipse(x, 600, 28, 28, '#2A2A2A') for x in (290, 1010)]; m.stroke([(1050, 540), (1140, 300)], '#8A929C', 14); m.tag('trolley')
    m.rect(300, 260, 800, 520, '#1E2126', grad=0.35, light=LT, rough=0); m.poly([(300, 260), (800, 260), (860, 160), (360, 160)], '#2A2E34', grad=0.3, light=LT); m.tag('open seed box')
    for j in range(16): foil_packet(m, 340 + (j % 8) * 58, 220 + (j // 8) * 40, 60, rng, rot=rng.uniform(-0.3, 0.3))
    m.tag('foil seed packets')
    for j in range(4): foil_packet(m, 880 + j * 28, 480 - j * 22, 70, rng, rot=0.1 * j)
    m.tag('packet stack'); seed_box(m, 820, 380, 200, 140, BOXC[3], rng); m.tag('box labels')
    m.rect(120, 420, 230, 520, '#2A2E34', rough=0); m.rect(130, 430, 220, 470, '#3AE06A', alpha=0.6, rough=0); m.tag('scanner')
    m.poly([(1070, 520), (1150, 500), (1170, 540), (1090, 560)], '#3A6AB0'); m.tag('gloves'); [m.ellipse(rng.uniform(250, 1050), rng.uniform(520, 560), 3, 1.5, '#F4FAFF', alpha=0.8) for _ in range(60)]; m.stroke([(250, 520), (1050, 520)], '#F4FAFF', 4, alpha=0.7); m.tag('frost on the trolley')
    s.layer('cart', m, 'MID', 0.85, (-110, 1000))
    h = new_layer(500, 700, 'packet'); h.glow(250, 380, 200, '#E8F4FF', 0.35); foil_packet(h, 250, 400, 260, rng, rot=-0.08); h.stroke([(250, 0), (250, 160)], '#2E4A8A', 120, 100); hand(h, 250, 190, 110, 1.57, grip=True, col='#3A5AA0'); h.tag('a seed sample'); h.tag('gloved hand'); s.layer('packet', h, 'HERO', 0.95, (300, 780), path=[[0, 300, 820], [D['s07'], 300, 740]])
    g = new_layer(400, 2200, 'fg'); g.rect(0, 0, 90, 2200, '#5A6672', grad=0.4, light=LT, rough=0); g.stroke([(85, 0), (85, 2200)], '#F4FAFF', 6, alpha=0.8); seed_box(g, 90, 1600, 300, 240, BOXC[0], rng, 0.7); g.tag('rack edge'); g.tag('frosted box'); s.layer('fg', g, 'FG', 1.35, (-120, -100), blur=6)
    s.atmo = ATMO_COLD; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'medium', [[0, 540, 960, 1.08], [D['s08'], 540, 980, 1.02]], 'First withdrawal')
    b = new_layer(BGW, BGH, 'bg'); tunnel_interior(b, BGW, BGH, 760 + OX, 760 + OY, rng, depth=8); b.glow(760 + OX, 760 + OY, 600, '#FFF8E0', 0.4); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    m = new_layer(1300, 800, 'crates')
    for j in range(3): m.rect(820 + j * 150, 260 - (j % 2) * 120, 960 + j * 150, 400 - (j % 2) * 120, '#8A6A44', grad=0.35, light=LT, rough=0); [m.stroke([(820 + j * 150, 290 + k * 40 - (j % 2) * 120), (960 + j * 150, 290 + k * 40 - (j % 2) * 120)], '#5A4428', 3) for k in range(3)]; m.rect(850 + j * 150, 300 - (j % 2) * 120, 930 + j * 150, 340 - (j % 2) * 120, '#F2EEE4', rough=0)
    m.tag('export crates'); m.tag('shipping labels')
    m.rect(780, 400, 1300, 440, '#C8A070', rough=0); [m.rect(790 + j * 100, 440, 850 + j * 100, 470, '#A88050', rough=0) for j in range(5)]; m.tag('pallet')
    m.rect(40, 300, 150, 420, '#C8B88A', rough=0); [m.stroke([(50, 320 + j * 16), (140, 320 + j * 16)], '#3A3A3A', 2) for j in range(5)]; m.tag('clipboard')
    m.rect(0, 0, 90, 800, '#5A626C', grad=0.3, light=LT, rough=0); m.tag('door frame'); m.ellipse(200, 80, 30, 14, '#FFF2C0'); m.glow(200, 90, 100, '#FFE8B0', 0.4); m.tag('wall lamp')
    s.layer('crates', m, 'MID', 0.85, (-110, 1150))
    keeper_frames(s, ('smile', 'smile', 'talk'), (1, 0), (20, 520), box=True)
    g = new_layer(600, 500, 'fg'); g.rect(0, 0, 600, 500, '#6A5034', grad=0.4, light=LT, rough=0); [g.stroke([(0, 60 + k * 120), (600, 60 + k * 120)], '#4A3620', 6) for k in range(4)]; g.tag('crate edge'); s.layer('fg', g, 'FG', 1.3, (700, 1600), blur=6)
    s.atmo = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.4), dict(kind='shafts', x=760, angle=-8, count=4, color='#FFF8E0', opacity=0.35)]; s.save()

def scientist(L, x, base, h, seed, vest, hat, shirt):
    figure2.VEST, figure2.HAT, figure2.SHIRT, figure2.SASH, figure2.BASKET, figure2.HOLD = vest, hat, shirt, '#3A3A44', None, 'seedling'; figure2.OUTDOOR, figure2.HATWEAVE = True, False
    grower2(L, x, base, h, np.random.default_rng(seed)); figure2.VEST, figure2.HAT, figure2.SHIRT, figure2.SASH, figure2.BASKET, figure2.HOLD = '#2E2E3C', '#E0C98E', '#EFE6D4', '#B02A26', 'grapes', 'grapes'; figure2.OUTDOOR, figure2.HATWEAVE = False, True

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('track', D['s09'], 0.3), 'Replanting')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, 1000 + OY, '#7AB0E0', grad=0.4, light=(0, 1), rough=0); b.glow(1000, 300, 400, '#FFF4D0', 0.5); b.tag('spring sky')
    for cx, cy in ((300, 300), (900, 420), (1150, 220)): cloud(b, cx, cy, 300, rng)
    b.tag('clouds'); mountains_lebanon(b, BGW, 1000 + OY, rng)
    for x in np.linspace(40, BGW - 40, 18): b.poly(ell_pts(x, 960 + OY, 14, 60, 0, 12, 0.2, rng), '#4A7A3A', grad=0.4, light=LT); b.stroke([(x, 1020 + OY), (x, 990 + OY)], '#5A4A3A', 4)
    b.tag('poplar windbreak')
    for x in np.linspace(700, 1100, 7): b.rect(x + OX, 990 + OY, x + 40 + OX, 1020 + OY, '#E8DCC4', grad=0.3, light=LT, rough=0); b.rect(x + OX, 985 + OY, x + 40 + OX, 990 + OY, '#C8B8A0', rough=0)
    b.tag('far village'); b.rect(0, 1020 + OY, BGW, BGH, '#8A7A50', rough=0); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'field'); trial_plots(m, 1300, 0, 1000, 650, rng); polytunnel(m, 900, 60, 360, 150, rng)
    m.ellipse(160, 20, 70, 30, '#3A6AB0', grad=0.4, light=LT); m.rect(90, 20, 230, 90, '#3A6AB0', grad=0.3, light=LT, rough=0); m.tag('water tank')
    m.rect(330, -10, 470, 60, '#A88A60', grad=0.3, light=LT, rough=0); m.poly([(320, -10), (400, -40), (480, -10)], '#7A5A3A', smooth=False); m.tag('tool shed')
    m.rect(560, 640, 760, 700, '#2A2E34', grad=0.3, light=LT, rough=0); [m.poly(ell_pts(580 + j * 30, 640, 10, 6, 0, 8), '#6A9A3A') for j in range(6)]; m.tag('seed tray')
    s.layer('field', m, 'MID', 0.7, (-110, 1020 + 0))
    h = new_layer(700, 520, 'scientists', krita=True); scientist(h, 200, 500, 430, 41, '#F4F4F0', '#E8D8A8', '#5A7AA8'); scientist(h, 480, 500, 400, 42, '#3A6A8A', '#C8A870', '#E8E0D0'); h.tag('two scientists')
    s.layer('scientists', h, 'HERO', 0.8, (200, 1180), path=[[0, 200, 1180], [D['s09'], 230, 1180]])
    g = new_layer(1300, 500, 'fg'); g.rect(0, 200, 1300, 500, '#6A5A38', rough=0)
    for x in np.linspace(0, 1300, 30): g.stroke([(x, 300), (x - 20, 120), (x + 10, 40)], '#5A8A34', 16, 4); g.stroke([(x + 10, 300), (x + 40, 150)], '#7AAA48', 12, 3)
    g.stroke([(1150, 500), (1160, 150)], '#D8C8A0', 16); g.rect(1110, 110, 1210, 180, '#FFFFFF', rough=0); g.tag('crop row, close'); g.tag('plot stake'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=4)
    s.atmo = ATMO_WARM; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', cam('crane_down', D['s10'], 1.4), 'Permafrost')
    b = new_layer(BGW, BGH, 'bg'); polar_sky(b, BGW, 900 + OY, rng); svalbard_peaks(b, BGW, 860 + OY, rng); b.rect(0, 860 + OY, BGW, BGH, '#4A587E', rough=0); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1500, 'section'); permafrost_section(m, 1300, 1500, 60, rng, 560, 560)
    m.stroke([(1150, 40), (1150, 700)], '#C8CCD0', 6); [m.ellipse(1150, 200 + j * 120, 8, 8, '#E83A2A') for j in range(5)]; m.tag('temperature probe')
    m.stroke([(980, 60), (980, -80)], '#6A727E', 14); m.tag('vent stack')
    s.layer('section', m, 'MID', 0.75, (-110, 780))
    h = new_layer(500, 500, 'vault'); vault_wedge(h, 270, 420, 400, rng); s.layer('vault', h, 'HERO', 0.75, (80, 500))
    g = new_layer(1300, 2200, 'fg')
    for side in (0, 1):
        for _ in range(60):
            x = rng.uniform(0, 140) if side == 0 else rng.uniform(1160, 1300); y = rng.uniform(0, 2200); r = rng.uniform(10, 26)
            for a in range(3): ang = a * np.pi / 3; g.stroke([(x - np.cos(ang) * r, y - np.sin(ang) * r), (x + np.cos(ang) * r, y + np.sin(ang) * r)], '#F4FAFF', 3, alpha=0.7)
    g.tag('ice crystals, left'); g.tag('ice crystals, right'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=4)
    s.atmo = ATMO_SNOW; s.save()
