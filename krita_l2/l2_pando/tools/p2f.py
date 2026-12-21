"""Pando Short (19 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters and animals.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots P2PROJ=<proj> python p2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('P2PROJ', '/home/user/p2proj')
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

from env_pando import *
from figure2 import hand, grower2
import figure2
from env31 import framed
ATMO_GOLD = [dict(kind='leaves', count=45, color=GOLD2, drift=220, life=5), dict(kind='shafts', x=850, angle=-14, count=3, color='#FFF2C8', opacity=0.35)]
HOR = 1150 + OY

def valley_bg(name='bg', horizon=HOR, far_grove=True):
    L = new_layer(BGW, BGH, name); sky_autumn(L, BGW, horizon, rng, sun=(1050 + OX, 260 + OY)); plateau(L, BGW, horizon, rng); meadow(L, BGW, horizon + 30, BGH, rng)
    if far_grove:
        for k in range(26): aspen(L, rng.uniform(0, BGW), horizon + rng.uniform(40, 120), rng.uniform(150, 260), rng.uniform(6, 10), rng, scars=False)
    return L

def grove_mid(name, base=860, n=22, h=(500, 820), W=1300, H=900):
    m = new_layer(W, H, name)
    for x in sorted(rng.uniform(-40, W + 40, n), key=lambda v: rng.random()):
        aspen(m, x, base + rng.uniform(-30, 20), rng.uniform(*h), rng.uniform(16, 32), rng, lean=rng.uniform(-0.03, 0.03))
    for k in range(40): m.poly(ell_pts(rng.uniform(0, W), base + rng.uniform(-10, 40), rng.uniform(20, 50), rng.uniform(8, 16), 0, 10, 0.2, rng), rng.choice([GOLD, GOLD3, '#9A6A2A']), alpha=0.95)
    for k in range(5): x = rng.uniform(100, 1200); m.poly(ell_pts(x, base + 20, 50, 28, 0, 14, 0.15, rng), '#8E8A80', grad=0.4, light=LT); m.stroke([(x - 30, base + 2), (x + 20, base - 2)], '#C8C4B8', 3)
    for k in range(18): x = rng.uniform(0, W); [m.stroke([(x, base + 30), (x + np.sin(a) * 30, base + 30 - np.cos(a) * 40)], '#7A8A3A', 3, 1) for a in rng.uniform(-0.6, 0.6, 3)]   # suckers
    m.stroke([(200, H), (600, base + 10), (1000, H)], '#B8A27A', 40, 10, alpha=0.6)
    for t in ('fallen leaves', 'young suckers', 'grass tufts', 'boulders', 'trail', 'aspen trunks'): m.tag(t)
    return m

def fg_trunks(name='fg', xs=(150, 1170)):
    g = new_layer(1300, 2200, name)
    for x in xs: aspen(g, x, 2200, 2400, 150, rng, crown=False)
    for k in range(14): g.poly(ell_pts(rng.uniform(0, 1300), 2160, rng.uniform(80, 160), 50, 0, 14, 0.15, rng), rng.choice([GOLD, GOLD3]), alpha=0.95)
    g.tag('near aspen trunk, left'); g.tag('near aspen trunk, right'); g.tag('leaf litter'); return g

def ranger_walker(L, x, base, h):
    keep = (figure2.VEST, figure2.SASH, figure2.HAT, figure2.SHIRT, figure2.CORD, figure2.BASKET, figure2.HOLD, figure2.HATWEAVE, figure2.OUTDOOR)
    figure2.VEST, figure2.SASH, figure2.HAT, figure2.SHIRT, figure2.CORD = '#3E5A6A', '#2E3A2A', '#6A5A3E', '#C8B890', '#5A5A40'
    figure2.BASKET, figure2.HOLD, figure2.HATWEAVE, figure2.OUTDOOR = 'pack', 'pole', False, True   # hiker: daypack, trekking pole, felt hat
    grower2(L, x, base, h, np.random.default_rng(9), line=True)
    (figure2.VEST, figure2.SASH, figure2.HAT, figure2.SHIRT, figure2.CORD, figure2.BASKET, figure2.HOLD, figure2.HATWEAVE, figure2.OUTDOOR) = keep

def ranger_frames(s, exprs, look, pos, hand_up=False, flip=False):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'rg{k}', krita=True)
        portrait(L, 500, 480, 460, 'ranger', e, look=look, blink=1.0 if k == 1 else 0.0, flip=flip, rng=np.random.default_rng(21))
        if hand_up: L.stroke([(330, 1000), (200, 760), (120, 600)], '#B8A878', 90, 70); L.stroke([(340, 1000), (210, 760)], shade('#B8A878', 0.3), 30, alpha=0.6); hand(L, 120, 600, 150, -2.0, grip=False, col='#D89A74')
        L.tag('the ranger'); fr.append(L)
    d = s.dur; s.frames([f'rg{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['the ranger'], schedule=[[0, 0], [d * 0.42, 1], [d * 0.48, 0], [d * 0.7, 2]])

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1040, 1.1]], 'A golden forest')
    s.layer('bg', valley_bg(), 'BG', 0.3, BGP)
    s.layer('grove', grove_mid('grove'), 'MID', 0.65, (-110, 700))
    h = new_layer(300, 400, 'walker', krita=True); ranger_walker(h, 150, 380, 300); h.tag('hiker in the grove')
    s.layer('walker', h, 'HERO', 0.8, (380, 1190), path=[[0, 380, 1190], [D['s01'], 470, 1200]], bob=[4, 2.2])
    s.layer('fg', fg_trunks(), 'FG', 1.3, (-120, -330), blur=4)
    s.atmo = ATMO_GOLD; s.save()

if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Looking up')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#8AB8E0', grad=0.4, light=(0, 1), rough=0); b.glow(900, 300, 400, '#FFF2D0', 0.6)
    for k in range(16): x = rng.uniform(0, BGW); aspen(b, x, BGH + 200, rng.uniform(2000, 2400), rng.uniform(30, 60), rng, lean=(x - BGW / 2) / BGW * -0.12)   # trunks converging up into the canopy
    for k in range(40): leaf_cluster(b, rng.uniform(0, BGW), rng.uniform(0, 700), rng.uniform(60, 140), rng)
    b.tag('canopy'); b.tag('converging trunks'); b.tag('sky gaps'); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    ranger_frames(s, ('surprise', 'surprise', 'smile'), (0.3, -1), (40, 640))
    m = new_layer(1300, 700, 'near'); m.rect(0, 200, 1300, 700, '#6E7A34', grad=0.3, light=LT, rough=0)
    for k in range(60): leaf_cluster(m, rng.uniform(-40, 1340), rng.uniform(80, 650), rng.uniform(40, 80), rng, cols=(GOLD, GOLD3, '#9A8A3A'))
    m.poly([(980, 300), (1000, 120), (1140, 110), (1160, 300)], '#5E5A3E', grad=0.35, light=LT); m.stroke([(1000, 150), (1140, 150)], '#3A3A2A', 6); m.rect(1040, 180, 1100, 240, '#4A4A30', rough=0)   # backpack
    m.stroke([(900, 300), (1010, 40)], '#6E5038', 12, 9); m.poly(ell_pts(200, 150, 90, 60, 0, 14, 0.15, rng), '#8E8A80', grad=0.4, light=LT)
    m.poly([(420, 330), (760, 300), (770, 350), (430, 385)], '#6A5440', grad=0.35, light=LT); m.ellipse(765, 325, 14, 26, '#A88A64'); [m.stroke([(450 + k * 40, 335 - k * 2), (470 + k * 40, 370 - k * 2)], '#4A3A2A', 2, alpha=0.5) for k in range(7)]   # fallen log
    for k in range(5): mx = 480 + k * 55; m.stroke([(mx, 335), (mx, 312)], '#EADCC0', 6, 4); m.poly(ell_pts(mx, 310, 16, 8, 0, 10), ['#B8402A', '#C8A05A'][k % 2], grad=0.4, light=LT)   # mushrooms on the log
    for t in ('golden shrubs', 'leaf litter', 'backpack', 'boulder', 'walking stick', 'fallen log', 'mushrooms'): m.tag(t)
    s.layer('near', m, 'MID', 0.9, (-110, 1360))
    g = new_layer(1300, 2200, 'fg'); aspen(g, 1180, 2200, 2400, 170, rng, crown=False); g.tag('near trunk'); g.tag('bark eyes'); s.layer('fg', g, 'FG', 1.35, (-120, -80), blur=5)
    s.atmo = ATMO_GOLD; s.save()

if want('s03'):
    s = Shot('s03', D['s03'], 'medium', cam('crane_down', D['s03'], 1.6), 'One root system')
    b = new_layer(BGW, BGH, 'bg'); sky_autumn(b, BGW, 900, rng, sun=None); b.rect(0, 880, BGW, BGH, '#6A4A32', grad=0.3, light=(0, -1), rough=0)
    for k in range(7):
        y = 1000 + k * 190; b.poly([(x, y + np.sin(x / 200 + k) * 20) for x in np.linspace(0, BGW, 12)] + [(BGW, BGH), (0, BGH)], ['#6A4A32', '#5E4230', '#7A5A3E', '#54402E', '#6A4E36', '#4E3A2A', '#5A4430'][k], grad=0.2)
    for _ in range(300): b.ellipse(rng.uniform(0, BGW), rng.uniform(900, BGH), rng.uniform(2, 8), rng.uniform(1.5, 5), rng.choice(['#8A6A4A', '#4A3424', '#A08A6A']), alpha=0.7)
    for t in ('soil cross-section', 'soil layers', 'pebbles', 'sky'): b.tag(t)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'trunks'); xs = np.linspace(80, 1220, 9)
    for x in xs: aspen(m, x, 600, rng.uniform(380, 520), 28, rng)
    for k in range(30): m.poly(ell_pts(rng.uniform(0, 1300), 600, 40, 14, 0, 10, 0.2, rng), rng.choice([GOLD3, GOLD]), alpha=0.95)
    for k in range(10): m.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(700, 1280), rng.uniform(20, 50), rng.uniform(14, 30), 0, 12, 0.2, rng), '#8E8A80', grad=0.4, light=LT)
    for k in range(4): wx, wy = rng.uniform(100, 1200), rng.uniform(800, 1200); m.stroke([(wx, wy), (wx + 20, wy + 10), (wx + 40, wy)], '#C87A7A', 6, 4)
    for t in ('aspen trunks', 'golden crowns', 'leaf litter', 'buried stones', 'grass line', 'worms'): m.tag(t)
    s.layer('trunks', m, 'MID', 1.0, (-110, 300))
    r = new_layer(1300, 1300, 'roots'); roots(r, xs, 880, rng); r.glow(650, 880, 500, '#FFD86A', 0.4); s.layer('roots', r, 'HERO', 1.0, (-110, 300))
    g = new_layer(1300, 400, 'fg'); [g.poly(ell_pts(80 + k * 160, 380, 140, 60, 0, 14, 0.15, rng), '#3E2A1C', grad=0.3) for k in range(9)]; g.tag('soil edge'); g.tag('roots, close'); s.layer('fg', g, 'FG', 1.2, (-120, 1280), blur=3)
    s.atmo = [dict(kind='dust', count=40, box=[0, 900, 1080, 1920], color='#FFE2A0', opacity=0.35), dict(kind='leaves', count=30, color=GOLD2, drift=150, life=5)]
    s.save()

def aerial(name):
    L = new_layer(1500, 2400, name); L.rect(0, 0, 1500, 2400, '#4E6A48', grad=0.3, light=LT, rough=0)
    for k in range(1100):
        x, y = rng.uniform(0, 1500), rng.uniform(0, 2400); r = rng.uniform(10, 20)
        L.poly(ell_pts(x + r * 0.4, y + r * 0.5, r, r * 0.8, 0, 8), '#1E2E22', alpha=0.5)   # tree shadow down-left... toward lower left
        L.poly(ell_pts(x, y, r, r, 0, 8), rng.choice([CONIFER, '#2E4A36', '#466A4A']), grad=0.4, light=LT)
    for k in range(6): L.poly(ell_pts(rng.uniform(0, 1500), rng.uniform(0, 2400), rng.uniform(60, 140), rng.uniform(40, 90), rng.uniform(0, 3), 14, 0.3, rng), '#A8A06A', alpha=0.9)   # clearings
    for k in range(8): L.poly(ell_pts(rng.uniform(0, 1500), rng.uniform(0, 2400), rng.uniform(20, 50), rng.uniform(14, 30), 0, 8, 0.3, rng), '#9A9690', grad=0.4, light=LT)   # rock outcrops
    for k in range(3): y0 = rng.uniform(300, 2100); L.stroke([(0, y0), (500, y0 + rng.uniform(-200, 200)), (1000, y0 + rng.uniform(-200, 200)), (1500, y0 + rng.uniform(-150, 150))], '#9A8A66', 8, alpha=0.75)   # dirt forest tracks
    for k in range(2): px, py = rng.uniform(150, 1350), rng.uniform(200, 2200); L.poly(ell_pts(px, py, rng.uniform(30, 60), rng.uniform(20, 40), 0, 14, 0.2, rng), '#4A7A9A', grad=0.4, light=LT); L.stroke([(px - 20, py - 8), (px + 15, py - 10)], '#BFE0FF', 2, alpha=0.6)   # beaver ponds
    for t in ('conifer forest from above', 'clearings', 'rock outcrops', 'tree shadows', 'forest tracks', 'beaver ponds'): L.tag(t)
    return L
def patch(name, outl=False):
    P = new_layer(1100, 1300, name)
    for k in range(1100):
        a = rng.uniform(0, 6.28); rr = np.sqrt(rng.uniform(0, 1)); x = 550 + np.cos(a) * rr * 470 * (1 + 0.15 * np.sin(3 * a)); y = 650 + np.sin(a) * rr * 560; r = rng.uniform(10, 18)
        P.poly(ell_pts(x + r * 0.4, y + r * 0.5, r, r * 0.8, 0, 8), '#6A4A1A', alpha=0.4); P.poly(ell_pts(x, y, r, r, 0, 8), rng.choice([GOLD, GOLD2, GOLD3, '#C88A2A']), grad=0.4, light=LT)
    P.tag('Pando, 47,000 trunks from above')
    if outl:
        pts = [(550 + np.cos(a) * 500 * (1 + 0.15 * np.sin(3 * a)), 650 + np.sin(a) * 590) for a in np.linspace(0, 6.28, 40)]
        for i in range(0, 40, 2): P.stroke([pts[i], pts[i + 1]], '#FFFFFF', 8, smooth=False)
        P.tag('43 hectare outline')
    return P
def aerial_mid(name):
    m = new_layer(1300, 2000, name)
    m.stroke([(0, 1600), (400, 1450), (800, 1500), (1300, 1300)], '#C9C0AC', 34); m.stroke([(0, 1600), (400, 1450), (800, 1500), (1300, 1300)], '#F2ECDC', 2); m.tag('Highway 25')
    m.poly(ell_pts(1050, 300, 280, 170, 0.2, 30, 0.08, rng), '#5A8AB0', grad=0.4, light=LT); m.stroke([(800, 260), (1300, 340)], '#BFE0FF', 3, alpha=0.6); m.tag('Fish Lake shore')
    m.poly(ell_pts(230, 1850, 180, 100, 0, 20, 0.15, rng), '#A8A45E', grad=0.2); m.tag('meadow')
    for k in range(5): m.rect(900 + k * 60, 520, 940 + k * 60, 550, '#8A5A3A', grad=0.4, light=LT, rough=0); m.poly([(898 + k * 60, 520), (920 + k * 60, 508), (942 + k * 60, 520)], '#5A3A2A', smooth=False)
    m.tag('cabins'); m.tag('campground'); m.stroke([(200, 200), (500, 500), (450, 900)], '#B8A27A', 10, alpha=0.8); m.tag('forest trail'); m.tag('creek'); m.stroke([(1300, 900), (1000, 1000), (1100, 1250)], '#6A9AC0', 10)
    for k in range(5): m.rect(300 + k * 150, 1480 - k * 10, 330 + k * 150, 1495 - k * 10, ['#C9302C', '#E8E2D0', '#3A5A8A'][k % 3], rough=0)
    m.tag('cars on the road'); m.tag('power line'); m.stroke([(0, 1100), (1300, 1000)], '#2A2A2A', 3, alpha=0.6); return m
def clouds_fg(name):
    g = new_layer(1300, 2200, name)
    for x, y in ((80, 300), (1200, 1700), (100, 1900)):
        for k in range(8): g.poly(ell_pts(x + rng.uniform(-200, 200), y + rng.uniform(-60, 60), rng.uniform(80, 160), rng.uniform(50, 90), 0, 16, 0.1, rng), '#FFFFFF', alpha=0.6, grad=0.3, light=LT)
    g.tag('cloud wisp, left'); g.tag('cloud wisp, right'); return g
for sid, outl in (('s04', False), ('s06', True)):
    if want(sid):
        s = Shot(sid, D[sid], 'wide', cam('pull' if sid == 's04' else 'push', D[sid], 1.6), 'From above')
        s.layer('bg', aerial('bg'), 'BG', 0.3, (-210, -240))
        s.layer('ground', aerial_mid('ground'), 'MID', 0.6, (-110, 0))
        s.layer('patch', patch('patch', outl), 'HERO', 0.6, (-10, 300))
        s.layer('fg', clouds_fg('fg'), 'FG', 1.3, (-120, -100), blur=6, path=[[0, -120, -100], [D[sid], -40, -100]])
        s.atmo = [dict(kind='haze', y=0, height=1920, color='#E8F0F8', opacity=0.12), dict(kind='birds', count=3, y=700)]
        s.save()

if want('s05'):
    s = Shot('s05', D['s05'], 'medium', [[0, 560, 960, 1.04], [D['s05'], 520, 960, 1.1]], 'Hand on bark')
    s.layer('bg', valley_bg(), 'BG', 0.3, BGP, blur=4)
    ranger_frames(s, ('smile', 'smile', 'talk'), (-1, 0), (200, 760), hand_up=True, flip=True)
    m = new_layer(600, 2200, 'trunk'); aspen(m, 250, 2200, 2400, 260, rng, crown=False)
    for _ in range(30): m.poly(ell_pts(rng.uniform(150, 350), rng.uniform(200, 2000), rng.uniform(6, 16), rng.uniform(4, 10), 0, 10, 0.3, rng), rng.choice(['#B8C870', '#9AA868', '#D8D090']), alpha=0.8)   # lichen
    for t in ('aspen bark', 'black bark eyes', 'lichen', 'knots', 'branch scars'): m.tag(t)
    s.layer('trunk', m, 'MID', 0.7, (-40, -100))
    f = new_layer(1300, 700, 'floor'); f.rect(0, 200, 1300, 700, '#6E7A34', grad=0.3, light=LT, rough=0)
    for k in range(50): leaf_cluster(f, rng.uniform(-40, 1340), rng.uniform(80, 650), rng.uniform(40, 80), rng, cols=(GOLD, GOLD3, '#9A8A3A'))
    f.tag('golden shrubs'); f.tag('ferns'); f.tag('leaf litter'); s.layer('floor', f, 'MID', 1.0, (-110, 1400))
    g = new_layer(1300, 400, 'fg'); leaf_cluster(g, 1150, 200, 200, rng); g.tag('leaves, out of focus'); g.tag('twig'); s.layer('fg', g, 'FG', 1.4, (-120, 1550), blur=7)
    s.atmo = ATMO_GOLD; s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.3), 'Heavier than a whale')
    b = valley_bg(far_grove=False); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    m = new_layer(1300, 1400, 'scale')
    m.poly([(590, 1350), (630, 450), (670, 450), (710, 1350)], '#7A5A3A', grad=0.4, light=LT, smooth=False); [m.stroke([(600 + k * 6, 1340), (636 + k * 4, 470)], shade('#7A5A3A', 0.3), 2, alpha=0.5) for k in range(4)]
    m.rect(480, 1320, 820, 1380, '#5A4028', grad=0.3, light=LT, rough=0); m.tag('giant balance')
    m.stroke([(300, 650), (650, 450), (1000, 250)], '#5A4028', 30, 30, smooth=False); m.stroke([(300, 640), (650, 440), (1000, 240)], light('#5A4028', 0.3), 5, smooth=False); m.tag('beam'); m.poly(ell_pts(650, 450, 40, 40, 0, 16), '#C8A040', grad=0.4, light=LT)
    for (x, y) in ((300, 650), (1000, 250)):
        for d in (-1, 1): m.stroke([(x, y), (x + d * 170, y + 300)], '#6A6A68', 5); [m.ellipse(x + d * 170 * t, y + 300 * t, 4, 6, '#8A8A88') for t in np.linspace(0.05, 0.95, 12)]
    m.poly(ell_pts(300, 950, 200, 44, 0, 24), '#B8963A', grad=0.4, light=LT); m.poly(ell_pts(1000, 550, 200, 44, 0, 24), '#B8963A', grad=0.4, light=LT); m.tag('left pan'); m.tag('right pan'); m.tag('chains')
    for k in range(9): aspen(m, 140 + k * 40, 935, rng.uniform(200, 300), 10, rng)
    m.tag('aspen grove on the pan')
    for k in range(20): m.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(1340, 1400), 8, 6, 0, 8), rng.choice(['#E8E2F0', '#C88AC8', '#F2D860']), alpha=0.9)
    for t in ('meadow flowers', 'fence posts'): m.tag(t)
    s.layer('scale', m, 'MID', 0.7, (-110, 450))
    w = new_layer(420, 220, 'whale'); blue_whale(w, 20, 150, 380, rng); s.layer('whale', w, 'HERO', 0.7, (670, 795))
    g = new_layer(1300, 500, 'fg')
    for x in np.linspace(0, 1300, 60): g.stroke([(x, 500), (x + rng.uniform(-30, 30), rng.uniform(240, 320))], rng.choice(['#7A8A3A', '#9A9A4A', '#B8A860']), 9, 1.5)
    g.tag('grass, left'); g.tag('grass, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1520), blur=3)
    s.atmo = ATMO_GOLD; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'medium', [[0, 540, 950, 1.08], [D['s08'], 540, 970, 1.02]], 'I spread')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#7A5A3E', rough=0)
    for k in range(14):   # log wall: rounded logs, chinking, end grain
        y = k * 165; b.rect(0, y, BGW, y + 150, '#8A6444', grad=0.45, light=(0, -1), rough=0); b.stroke([(0, y + 30), (BGW, y + 34)], light('#8A6444', 0.3), 6, alpha=0.6); b.rect(0, y + 150, BGW, y + 165, '#D8C8A8', rough=0)
        for _ in range(6): x = rng.uniform(0, BGW); b.poly(ell_pts(x, y + 80, 20, 14, 0, 12), '#5A3E28', alpha=0.7)   # knots
    b.rect(780, 300, 1180, 700, '#D8CCA8', grad=0.3, rough=0); b.stroke([(800, 420), (900, 380), (1000, 500), (1150, 450)], '#C9302C', 4); [b.poly(ell_pts(rng.uniform(800, 1160), rng.uniform(320, 680), 30, 20, 0, 10, 0.3, rng), '#9AAA6A', alpha=0.7) for _ in range(6)]; b.tag('trail map')
    b.stroke([(200, 200), (200, 330)], '#2A2A2A', 3); b.poly(ell_pts(200, 380, 50, 60, 0, 16), '#FFE2A0', alpha=0.85); b.glow(200, 380, 200, '#FFE2A0', 0.6); b.tag('oil lamp')
    framed(b, 300, 650, 260, 200, rng, art='landscape'); b.rect(1000, 900, 1260, 920, '#5A3E28', rough=0); [b.rect(1010 + k * 40, 820, 1040 + k * 40, 900, rng.choice(['#7A2E2A', '#3A4A6A', '#4A5A3A']), rough=0) for k in range(6)]
    for t in ('log cabin wall', 'framed photo', 'bookshelf', 'chinking'): b.tag(t)
    s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    ranger_frames(s, ('focus', 'focus', 'smile'), (0.5, 0.8), (40, 560))
    m = new_layer(1300, 900, 'desk'); m.rect(0, 300, 1300, 900, '#9A6E44', grad=0.3, light=LT, rough=0); [m.stroke([(0, 340 + k * 60), (1300, 330 + k * 62)], shade('#9A6E44', 0.25), 3, alpha=0.5) for k in range(9)]; m.stroke([(0, 304), (1300, 304)], '#C9A070', 10, smooth=False)
    m.poly([(300, 360), (650, 400), (1000, 360), (1000, 640), (650, 680), (300, 640)], '#EFE2C0', grad=0.25, light=LT); m.stroke([(650, 400), (650, 680)], '#B8A27A', 5)
    from env_pando import leaf_cluster as lc
    m.poly(ell_pts(470, 510, 90, 80, 0, 24), '#E8B83A', grad=0.3, light=LT); m.stroke([(470, 440), (470, 590)], '#9A6A2A', 3); [m.stroke([(470, 470 + k * 25), (470 + d * 60, 450 + k * 25)], '#9A6A2A', 1.5) for k in range(4) for d in (-1, 1)]; m.stroke([(470, 590), (470, 650)], '#7A5A3A', 4)   # aspen leaf plate
    for k in range(6): m.stroke([(720, 450 + k * 30), (960, 450 + k * 30)], '#B8AA8A', 3, alpha=0.6)
    for k in range(3): m.poly(ell_pts(1080 + k * 50, 400 + k * 30, 30, 26, k, 12), [GOLD, GOLD3, '#C87A2A'][k], grad=0.3)   # pressed leaves
    m.stroke([(200, 700), (420, 650)], '#E8C04A', 10); m.poly(ell_pts(160, 560, 70, 70, 0, 20), '#8A8E92', grad=0.4, light=LT); m.poly(ell_pts(160, 560, 55, 55, 0, 20), '#F2ECE0'); m.stroke([(160, 510), (160, 610)], '#C9302C', 4)   # pencil, compass
    m.rect(1140, 440, 1220, 560, '#6E7A84', grad=0.4, light=LT, rough=0); m.stroke([(1220, 470), (1250, 500), (1220, 530)], '#6E7A84', 8)   # tin mug
    for t in ('old botanical book', 'aspen leaf illustration', 'pressed leaves', 'pencil', 'compass', 'tin mug'): m.tag(t)
    s.layer('desk', m, 'MID', 0.9, (-110, 1170))
    g = new_layer(1300, 500, 'fg'); g.poly(ell_pts(1150, 260, 230, 150, 0, 20), '#3A2A1E', alpha=0.95); g.stroke([(960, 160), (1320, 150)], '#5A4028', 14); g.tag('chair, out of focus'); g.tag('chair rail')
    s.layer('fg', g, 'FG', 1.4, (-120, 1500), blur=6)
    s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='shafts', x=850, angle=-12, count=3, color='#FFE8C0', opacity=0.35)]
    s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('track', D['s09'], 0.25), 'Fences protect it')
    s.layer('bg', valley_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'fence')
    for k in range(10): aspen(m, rng.uniform(650, 1300), 700 + rng.uniform(-20, 20), rng.uniform(260, 420), rng.uniform(10, 18), rng)
    for k in range(30): x = rng.uniform(600, 1280); [m.stroke([(x, 790), (x + np.sin(a) * 20, 790 - np.cos(a) * rng.uniform(40, 90))], '#7A9A3A', 4, 1.5) for a in rng.uniform(-0.4, 0.4, 2)]; m.poly(ell_pts(x, 790 - 60, 10, 8, 0, 8), GOLD2, alpha=0.9)   # young shoots inside
    for k in range(10): x = rng.uniform(40, 520); m.stroke([(x, 800), (x, 770)], '#8A7A4A', 4, 2); m.poly(ell_pts(x, 770, 5, 3, 0, 8), '#C8B898')   # nibbled stumps
    fence(m, 560, 1300, 800, 150, rng, posts=6)
    for t in ('young aspen shoots', 'nibbled stumps', 'meadow', 'fence posts', 'old trunks'): m.tag(t)
    s.layer('fence', m, 'MID', 0.7, (-110, 700))
    d = new_layer(500, 500, 'deer', krita=True); deer2(d, 230, 460, 260, rng, head_down=True); s.layer('deer', d, 'MID', 0.75, (560, 1290))
    h = new_layer(600, 600, 'elk', krita=True); deer2(h, 260, 560, 360, rng, col='#8A6A48', head_down=True, elk=True); s.layer('elk', h, 'HERO', 0.85, (20, 1100), bob=[3, 0.6])
    g = new_layer(1300, 500, 'fg')
    for x in np.linspace(0, 1300, 60): g.stroke([(x, 500), (x + rng.uniform(-30, 30), rng.uniform(260, 320))], rng.choice(['#8A8A3A', '#A89A50', '#6E7A34']), 9, 1.5)
    g.tag('grass, left'); g.tag('grass, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1520), blur=3)
    s.atmo = ATMO_GOLD + [dict(kind='haze', y=1100, height=300, color='#F4E8D0', opacity=0.25)]
    s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1040, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
