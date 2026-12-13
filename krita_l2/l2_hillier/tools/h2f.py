"""Lake Hillier Short (22 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots H2PROJ=<proj> python h2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('H2PROJ', '/home/user/h2proj')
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
rng = np.random.default_rng(1802)


import figure2
from figure2 import grower2
from env_hillier import *
ATMO_SUN = [dict(kind='birds', count=5, y=500), dict(kind='haze', y=1000, height=300, color='#DCEEF8', opacity=0.2)]
ATMO_LAB = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.3), dict(kind='haze', y=1300, height=500, color='#F8E8F0', opacity=0.15)]

def aerial_island(name, W=BGW, H=BGH, horizon=380, lake=(700, 1250, 300, 170)):
    """Oblique aerial of Middle Island: sky + horizon, ocean, islets, the island with beach, forest belt and the pink lake."""
    L = new_layer(W, H, name); sky_summer(L, W, horizon, rng, clouds=5); ocean(L, W, horizon, H, rng)
    for x, y, w in ((150, horizon + 40, 60), (1100, horizon + 70, 90), (900, horizon + 30, 40)): islet(L, x, y, w, w * 0.25, rng)
    L.tag('Recherche islets')
    cx, cy, rx, ry = lake
    isl = [(cx + np.cos(a) * rx * 2.3 * (1 + 0.12 * np.sin(3 * a)), cy + np.sin(a) * ry * 2.6 * (1 + 0.1 * np.cos(2 * a)) - 60) for a in np.linspace(0, 6.28, 40)]
    L.poly(isl, SAND, grad=0.3, light=LT); L.stroke(isl + [isl[0]], '#FFFFFF', 8, alpha=0.8); L.stroke([(x, y + 10) for x, y in isl] + [(isl[0][0], isl[0][1] + 10)], '#BFEAF0', 14, alpha=0.5)
    L.tag('white sand beach'); L.tag('surf line')
    inner = [(cx + (x - cx) * 0.92, cy + (y - cy) * 0.9) for x, y in isl]
    L.poly(inner, EUC_D, grad=0.3, light=LT)
    for _ in range(2600):
        a = rng.uniform(0, 6.28); r = np.sqrt(rng.uniform(0.0, 1)); x = cx + np.cos(a) * rx * 2.05 * r * (1 + 0.12 * np.sin(3 * a)); y = cy - 60 + np.sin(a) * ry * 2.3 * r * (1 + 0.1 * np.cos(2 * a)); rr = rng.uniform(6, 12)
        L.poly(ell_pts(x + rr * 0.3, y + rr * 0.3, rr, rr * 0.8, 0, 8), '#1E3A28', alpha=0.4); L.poly(ell_pts(x, y, rr, rr * 0.85, 0, 8), rng.choice([EUC, EUC_D, PAPER, '#5E8A52']), grad=0.45, light=LT)
    L.tag('coastal forest')
    granite_boulders(L, cx - rx * 1.4, cy - ry * 1.6, 60, rng, 6); L.poly(ell_pts(cx - rx * 1.3, cy - ry * 1.9, 90, 40, 0.3, 16, 0.2, rng), '#A89888', grad=0.4, light=LT); L.tag('Flinders Peak')
    pink_lake(L, cx, cy, rx, ry, rng, rot=0.1)
    L.poly(ell_pts(cx + 260, cy - 420, 140, 50, 0, 16), '#2A3A5A', alpha=0.2); L.tag('cloud shadows')
    return L

def gull_fg(name='fg'):
    g = new_layer(1300, 2200, name)
    for x, y, s in ((140, 300, 110), (1150, 1500, 140)):
        g.poly([(x - s, y), (x - s * 0.3, y - s * 0.3), (x, y - s * 0.05), (x + s * 0.3, y - s * 0.3), (x + s, y), (x + s * 0.2, y - s * 0.12), (x, y + s * 0.08), (x - s * 0.2, y - s * 0.12)], '#F4F4F2', grad=0.4, light=LT)
        g.stroke([(x - s, y), (x - s * 0.7, y - s * 0.15)], '#2A2A2A', s * 0.06); g.stroke([(x + s, y), (x + s * 0.7, y - s * 0.15)], '#2A2A2A', s * 0.06); g.ellipse(x + s * 0.06, y - s * 0.02, s * 0.05, s * 0.03, '#E8A020')
    g.tag('gull, left'); g.tag('gull, right'); return g

def aerial_shot(sid, title, camkeys, scale_bar=False):
    s = Shot(sid, D[sid], 'wide', camkeys, title)
    s.layer('bg', aerial_island('bg'), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'surf')
    for k in range(5): y = 600 + k * 50; m.stroke([(x, y + np.sin(x / 90 + k) * 10) for x in np.linspace(-20, 1320, 30)], '#FFFFFF', 4, alpha=0.6)
    m.tag('incoming swells'); granite_boulders(m, 1120, 520, 80, rng, 4); m.tag('surf on rocks')
    for x, y in ((200, 300), (950, 200), (600, 760)): m.stroke([(x - 14, y + 4), (x, y), (x + 14, y + 4)], '#F4F4F4', 3)
    m.tag('terns'); m.poly(ell_pts(300, 700, 26, 8, 0.2, 10), '#3A3A3A', alpha=0.6); m.tag('sea lion'); m.poly([(900, 740), (960, 730), (970, 745), (910, 752)], '#E8E4DC'); m.stroke([(935, 730), (935, 690)], '#8A6A4A', 2); m.tag('fishing boat'); m.stroke([(960, 745), (1100, 770)], '#FFFFFF', 3, alpha=0.6); m.tag('boat wake')
    for k in range(5): dx = 380 + k * 40; m.poly([(dx - 16, 480 + k * 6), (dx, 472 + k * 6), (dx + 16, 480 + k * 6), (dx, 484 + k * 6)], '#3A4A6A', alpha=0.8); m.stroke([(dx, 474 + k * 6), (dx + 2, 466 + k * 6)], '#3A4A6A', 3)
    m.tag('dolphin pod')
    if scale_bar:
        m.stroke([(380, 100), (900, 100)], '#FFFFFF', 8); m.stroke([(380, 70), (380, 130)], '#FFFFFF', 8); m.stroke([(900, 70), (900, 130)], '#FFFFFF', 8); m.tag('600 m scale bar')
    s.layer('surf', m, 'MID', 0.45, (-110, 1050))
    h = new_layer(800, 500, 'lake_hero'); pink_lake(h, 400, 250, 300, 170, rng, rot=0.1); s.layer('lake', h, 'HERO', 0.3, (180, 810))
    s.layer('fg', gull_fg(), 'FG', 1.4, (-120, -100), blur=3, path=[[0, -120, -100], [D[sid], -60, -140]])
    s.atmo = ATMO_SUN; s.save()

if want('s01'): aerial_shot('s01', 'Pink lake from the air', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]])
if want('s04'): aerial_shot('s04', '600 m', cam('push', D['s04'], 1.2), scale_bar=True)
if want('s10'): aerial_shot('s10', 'Loop', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]])

def walker(L, x, base, h):
    figure2.VEST, figure2.HAT, figure2.SHIRT, figure2.SASH, figure2.CORD, figure2.BASKET, figure2.HOLD = '#3A5A6A', '#D8C8A0', '#7AAAC4', '#2A2A30', '#8A7A60', None, 'none'; figure2.OUTDOOR, figure2.HATWEAVE = True, False
    grower2(L, x, base, h, np.random.default_rng(71)); figure2.VEST, figure2.HAT, figure2.SHIRT, figure2.SASH, figure2.CORD, figure2.BASKET, figure2.HOLD = '#2E2E3C', '#E0C98E', '#EFE6D4', '#B02A26', '#6A5038', 'grapes', 'grapes'; figure2.OUTDOOR, figure2.HATWEAVE = False, True

if want('s02') or want('s03'):
    for sid in ('s02', 's03'):
        if not want(sid): continue
        s = Shot(sid, D[sid], 'wide', cam('track' if sid == 's02' else 'push', D[sid], 0.3 if sid == 's02' else 1.3), 'Forest strip')
        b = new_layer(BGW, BGH, 'bg'); sky_summer(b, BGW, 700 + OY, rng); ocean(b, BGW, 700 + OY, 1000 + OY, rng)
        for x, y, w in ((300, 760 + OY, 70), (1100, 740 + OY, 50)): islet(b, x, y, w, w * 0.25, rng)
        b.tag('Recherche islets'); beach_strip(b, [(x, 1000 + OY + np.sin(x / 200) * 8) for x in np.linspace(-20, BGW + 20, 20)], [(x, 1030 + OY + np.sin(x / 200) * 8) for x in np.linspace(-20, BGW + 20, 20)], rng)
        forest_belt(b, -20, BGW + 20, 1030 + OY, 1140 + OY, rng); b.rect(0, 1140 + OY, BGW, BGH, SALT, rough=0); pink_lake(b, BGW / 2, 1500 + OY, 900, 360, rng, crust=True)
        s.layer('bg', b, 'BG', 0.3, BGP)
        m = new_layer(1300, 900, 'summit')
        m.poly([(-20, 300), (300, 220), (700, 260), (1100, 200), (1320, 260), (1320, 900), (-20, 900)], '#A89888', grad=0.4, light=LT, mottle=0.12); m.tag('granite summit')
        granite_boulders(m, 200, 340, 120, rng, 5); granite_boulders(m, 1100, 300, 100, rng, 4)
        for x in (420, 560, 860): euc_tree(m, x, 300, rng.uniform(160, 240), rng)
        m.tag('paperbark trees'); [m.stroke([(x, 330), (x + rng.uniform(-20, 20), 330 - rng.uniform(20, 60))], '#8AA060', 4, 1) for x in rng.uniform(0, 1300, 40)]; m.tag('saltbush'); m.tag('tussock grass')
        m.poly(ell_pts(700, 420, 50, 16, 0, 12), '#6A5A48', alpha=0.4); m.tag('trail'); m.stroke([(980, 420), (980, 300)], '#8A6A4A', 6); m.rect(940, 300, 1020, 340, '#3A6A4A', rough=0); m.tag('trail marker'); m.poly(ell_pts(300, 520, 30, 20, 0, 10), '#7A8A6A'); m.tag('skink on a rock')
        s.layer('summit', m, 'MID', 0.75, (-110, 1150))
        h = new_layer(300, 420, 'researcher', krita=True); walker(h, 150, 400, 360); h.tag('researcher'); s.layer('researcher', h, 'HERO', 0.8, (620, 1160), path=[[0, 620, 1160], [D[sid], 660, 1170]], bob=[2, 1.6])
        g = new_layer(1300, 500, 'fg'); [g.stroke([(x, 500), (x + rng.uniform(-40, 40), 500 - rng.uniform(150, 360))], rng.choice(['#8AA060', '#6A8A4A', '#C8C080']), rng.uniform(5, 10), 1) for x in rng.uniform(0, 1300, 70)]; euc_tree(g, 80, 500, 480, rng); g.tag('saltbush, close'); g.tag('paperbark, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=4)
        s.atmo = ATMO_SUN; s.save()

def researcher_frames(s, exprs, look, pos, prop='tube'):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'rs{k}', krita=True)
        portrait(L, 460, 470, 440, 'researcher', e, look=look, blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(81))
        L.stroke([(780, 1300), (840, 1000), (820, 880)], '#7AAAC4', 120, 90); L.stroke([(760, 1300), (820, 1000)], shade('#7AAAC4', 0.3), 30, alpha=0.5)   # raised forearm
        if prop == 'tube':
            L.rect(790, 520, 850, 880, '#F4F8FC', grad=0.3, light=LT, rough=0, alpha=0.7); L.rect(795, 640, 845, 870, PINK, rough=0); L.rect(785, 500, 855, 530, '#2A6AB0', rough=0); L.stroke([(800, 650), (800, 860)], '#FFFFFF', 4, alpha=0.7)
        else:
            L.poly([(720, 520), (920, 520), (900, 900), (740, 900)], '#E8F4FA', alpha=0.5, smooth=False); L.poly([(728, 600), (912, 600), (900, 890), (740, 890)], PINK, alpha=0.9, smooth=False); L.stroke([(720, 520), (920, 520)], '#FFFFFF', 4); L.stroke([(745, 540), (760, 880)], '#FFFFFF', 6, alpha=0.6)
        hand(L, 830, 900, 150, -1.6, grip=True, col='#B87A52')
        L.tag('the researcher'); fr.append(L)
    d = s.dur; s.frames([f'rs{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['the researcher'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]])

def shore_bg(name='bg'):
    b = new_layer(BGW, BGH, name); sky_summer(b, BGW, 600 + OY, rng, clouds=4); forest_belt(b, -20, BGW + 20, 560 + OY, 700 + OY, rng)
    b.rect(0, 700 + OY, BGW, BGH, PINK, grad=0.3, light=LT, rough=0); pink_lake(b, BGW / 2, 1100 + OY, 1100, 420, rng, crust=False)
    for _ in range(40): x = rng.uniform(0, BGW); b.stroke([(x, 720 + OY), (x + 30, 720 + OY)], SALT, 4, alpha=0.8)
    b.tag('far salt crust'); return b

if want('s05'):
    s = Shot('s05', D['s05'], 'medium', cam('push', D['s05'], 1.15), 'Sampling')
    s.layer('bg', shore_bg(), 'BG', 0.3, BGP, blur=3)
    m = new_layer(1300, 700, 'kit')
    m.rect(40, 300, 360, 520, '#2E5A8A', grad=0.35, light=LT, rough=0); m.rect(40, 300, 360, 340, '#F4F4F0', rough=0); m.tag('cool box')
    for k in range(6): m.rect(420 + k * 40, 330, 446 + k * 40, 500, '#F4F8FC', alpha=0.7, rough=0); m.rect(424 + k * 40, 420, 442 + k * 40, 496, PINK if k % 2 == 0 else '#FFA8C8', rough=0)
    m.tag('sample tubes'); m.rect(410, 490, 700, 520, '#C8C0B0', rough=0); m.tag('tube rack')
    m.rect(760, 360, 960, 520, '#F2EEE4', rough=0); [m.stroke([(780, 390 + k * 22), (940 - k * 20, 390 + k * 22)], '#2A2A2A', 3) for k in range(5)]; m.tag('field notebook')
    m.poly(ell_pts(1150, 480, 120, 40, 0, 16), SALT, grad=0.4, light=LT); [salt_crystal(m, 1100 + k * 30, 460, 16, rng) for k in range(4)]; m.tag('salt crust chunk')
    m.stroke([(1000, 520), (1100, 300)], '#3A3A3A', 8); m.tag('refractometer')
    s.layer('kit', m, 'MID', 0.85, (-110, 1250))
    researcher_frames(s, ('smile', 'smile', 'talk'), (1, -0.2), (0, 520), prop='tube')
    g = new_layer(1300, 400, 'fg'); [salt_crystal(g, rng.uniform(0, 1300), rng.uniform(200, 400), rng.uniform(20, 50), rng) for _ in range(30)]; g.tag('salt crystals, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=5)
    s.atmo = ATMO_SUN; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'medium', [[0, 540, 960, 1.0], [D['s06'], 540, 960, 1.15]], 'Algae')
    b = new_layer(BGW, BGH, 'bg'); microscope_view(b, BGW, BGH, 540 + OX, 960 + OY, 600, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1100, 1100, 'cells_mid')
    for _ in range(16): dunaliella(m, rng.uniform(100, 1000), rng.uniform(100, 1000), rng.uniform(30, 55), rng, rot=rng.uniform(0, 6.28))
    for _ in range(14): salt_crystal(m, rng.uniform(80, 1020), rng.uniform(80, 1020), rng.uniform(12, 30), rng)
    for t in ('Dunaliella cells', 'salt crystals', 'cell clusters', 'flagella', 'carotenoid globules', 'brine'): m.tag(t)
    s.layer('cells', m, 'MID', 0.6, (-10, 410), sway=[3, 6])
    h = new_layer(500, 500, 'hero_cell'); dunaliella(h, 280, 250, 170, rng, rot=0.3); h.tag('Dunaliella salina'); s.layer('hero', h, 'HERO', 0.8, (300, 700), path=[[0, 280, 720], [D['s06'], 320, 680]])
    g = new_layer(1300, 2200, 'fg'); g.stroke([(650 + np.cos(a) * 760, 1100 + np.sin(a) * 760) for a in np.linspace(0, 6.3, 80)], '#0E0E14', 260); g.tag('eyepiece rim'); s.layer('fg', g, 'FG', 1.2, (-120, -100), blur=8)
    s.atmo = [dict(kind='dust', count=50, box=[200, 400, 880, 1500], color='#FFF0F4', opacity=0.35), dict(kind='haze', y=600, height=700, color='#FFE8F0', opacity=0.12)]; s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'medium', cam('push', D['s07'], 1.15), 'Carotenoids')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#E8DCC8', grad=0.3, light=LT, rough=0, mottle=0.06); b.rect(700, 300, 1250, 900, '#7AB0E0', grad=0.3, light=(0, 1), rough=0); 
    b.stroke([(700, 300), (1250, 300), (1250, 900), (700, 900), (700, 300)], '#F4F0E8', 24, smooth=False); b.stroke([(975, 300), (975, 900)], '#F4F0E8', 16); b.tag('kitchen window'); b.tag('blue sky outside'); b.tag('plaster wall')
    b.rect(0, 1300, BGW, BGH, '#9A6A44', grad=0.3, light=LT, rough=0); [b.stroke([(0, 1300 + k * 60), (BGW, 1300 + k * 60)], '#7A5234', 3, alpha=0.6) for k in range(17)]; b.tag('wooden worktop'); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1300, 800, 'table')
    m.poly([(100, 500), (900, 480), (940, 560), (120, 580)], '#C89A64', grad=0.35, light=LT); m.tag('chopping board')
    for k in range(5): carrot(m, 380 + k * 30, 470 - k * 16, 300, rng, rot=-0.05 * k)
    m.tag('carrots'); m.poly([(980, 300), (1120, 300), (1110, 560), (990, 560)], '#F4F8FC', alpha=0.4, smooth=False); m.poly([(985, 380), (1115, 380), (1110, 555), (990, 555)], PINK, alpha=0.9, smooth=False); m.tag('glass of lake water')
    m.rect(1160, 380, 1220, 560, '#F4F8FC', alpha=0.6, rough=0); m.rect(1165, 440, 1215, 555, '#F08A2A', rough=0); m.rect(1158, 360, 1222, 384, '#2A2A2A', rough=0); m.tag('pigment vial')
    m.stroke([(60, 600), (300, 590)], '#C8C8C8', 10); m.poly([(300, 580), (420, 586), (300, 600)], '#E8E8E8'); m.tag('kitchen knife')
    [m.ellipse(rng.uniform(500, 900), rng.uniform(520, 570), 8, 4, '#F07A2A') for _ in range(10)]; m.tag('carrot slices')
    s.layer('table', m, 'MID', 0.85, (-110, 860))
    h = new_layer(800, 800, 'pigment'); h.glow(400, 400, 300, '#FFB060', 0.5)
    for rx in (120, 680):   # beta-carotene: a ring at each end of a long zig-zag chain
        for a in np.linspace(0, 6.28, 7)[:-1]: h.stroke([(rx + np.cos(a) * 70, 400 + np.sin(a) * 70), (rx + np.cos(a + 1.05) * 70, 400 + np.sin(a + 1.05) * 70)], '#F07A2A', 12, smooth=False)
    chain = [(190 + k * 33, 400 + (20 if k % 2 else -20)) for k in range(13)]; h.stroke(chain, '#F07A2A', 10, smooth=False)
    for k in range(1, 12, 3): h.stroke([chain[k], (chain[k][0], chain[k][1] - 50)], '#F07A2A', 8, smooth=False)   # methyl branches
    for k in range(0, 12, 2): h.stroke([(chain[k][0] + 4, chain[k][1] + 10), (chain[k + 1][0] + 4, chain[k + 1][1] + 10)], '#FFD0A0', 4, alpha=0.8, smooth=False)   # double bonds
    h.tag('beta-carotene molecule'); s.layer('pigment', h, 'HERO', 0.9, (140, 420), bob=[6, 0.8])
    g = new_layer(600, 500, 'fg'); carrot(g, 100, 300, 600, rng, rot=-0.2); g.tag('carrot, close'); s.layer('fg', g, 'FG', 1.3, (-200, 1500), blur=6)
    s.atmo = ATMO_LAB; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'medium', [[0, 540, 960, 1.04], [D['s08'], 540, 940, 1.1]], 'Scoop in a glass')
    s.layer('bg', shore_bg(), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1300, 700, 'shore')
    m.rect(0, 300, 1300, 700, SALT, grad=0.3, light=LT, rough=0); [salt_crystal(m, rng.uniform(0, 1300), rng.uniform(320, 680), rng.uniform(8, 20), rng) for _ in range(60)]; m.tag('salt crust shore')
    m.poly(ell_pts(1000, 420, 120, 30, 0, 16), PINK, alpha=0.8); m.tag('pink puddle'); m.rect(100, 300, 220, 420, '#2E5A8A', grad=0.35, light=LT, rough=0); m.tag('cool box'); m.stroke([(300, 420), (360, 300)], '#C8C8C8', 8); m.tag('sampling scoop')
    m.poly(ell_pts(700, 560, 60, 20, 0, 12), '#A89888', grad=0.4, light=LT); m.tag('granite pebble'); [m.stroke([(x, 320), (x + 8, 280)], '#8AA060', 4) for x in (40, 70, 1250)]; m.tag('samphire')
    s.layer('shore', m, 'MID', 0.85, (-110, 1250))
    researcher_frames(s, ('surprise', 'surprise', 'smile'), (1, -0.4), (0, 520), prop='glass')
    g = new_layer(1300, 400, 'fg'); [salt_crystal(g, rng.uniform(0, 1300), rng.uniform(200, 400), rng.uniform(20, 50), rng) for _ in range(30)]; g.tag('salt crystals, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=5)
    s.atmo = ATMO_SUN; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.3), '1802')
    b = new_layer(BGW, BGH, 'bg'); sky_summer(b, BGW, 800 + OY, rng, clouds=7); ocean(b, BGW, 800 + OY, 1150 + OY, rng)
    for x, y, w in ((200, 840 + OY, 60), (1150, 820 + OY, 80)): islet(b, x, y, w, w * 0.25, rng)
    b.tag('Recherche islets'); tall_ship(b, 900 + OX, 900 + OY, 240, rng)
    forest_belt(b, -20, BGW + 20, 1150 + OY, 1230 + OY, rng); b.rect(0, 1230 + OY, BGW, BGH, SALT, rough=0); pink_lake(b, BGW / 2, 1500 + OY, 900, 260, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'summit')
    m.poly([(-20, 260), (400, 200), (800, 240), (1320, 190), (1320, 900), (-20, 900)], '#A89888', grad=0.4, light=LT, mottle=0.12); m.tag('granite summit')
    granite_boulders(m, 160, 300, 120, rng, 5); granite_boulders(m, 1150, 260, 100, rng, 4)
    for x in (380, 980): euc_tree(m, x, 270, rng.uniform(180, 240), rng)
    m.tag('paperbark trees'); m.poly([(700, 260), (760, 250), (770, 290), (690, 300)], '#6A4A30', grad=0.3, light=LT); m.stroke([(730, 255), (730, 150)], '#6A4A30', 6); m.tag('surveying chest')
    m.stroke([(560, 300), (600, 120)], '#5A4630', 6); m.stroke([(640, 300), (600, 120)], '#5A4630', 6); m.stroke([(600, 300), (600, 120)], '#5A4630', 6); m.rect(570, 100, 630, 130, '#C8A040', rough=0); m.tag('theodolite')
    m.poly([(840, 330), (920, 320), (930, 360), (850, 370)], '#F2EAD8', grad=0.3, light=LT); [m.stroke([(855, 335 + k * 8), (910, 333 + k * 8)], '#6A5A48', 1.5) for k in range(4)]; m.tag('logbook'); m.tag('saltbush'); [m.stroke([(x, 300), (x + 10, 250)], '#8AA060', 5) for x in rng.uniform(0, 1300, 30)]
    s.layer('summit', m, 'MID', 0.75, (-110, 1150))
    h = new_layer(420, 480, 'flinders', krita=True); flinders_back(h, 180, 470, 420, rng); s.layer('flinders', h, 'HERO', 0.8, (300, 1000), bob=[1, 0.5])
    s.layer('fg', gull_fg(), 'FG', 1.4, (-120, -100), blur=3, path=[[0, -120, -100], [D['s09'], -60, -140]])
    s.atmo = ATMO_SUN; s.save()
