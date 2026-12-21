"""Kola Superdeep Borehole Short (18 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots K2PROJ=<proj> python k2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('K2PROJ', '/home/user/k2proj')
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
rng = np.random.default_rng(1812)

from env_kola import *
from env31 import window, framed
from figure2 import hand
ATMO_SNOW = [dict(kind='leaves', count=60, color='#FFFFFF', drift=200, life=5), dict(kind='haze', y=1200, height=300, color='#DDE2E8', opacity=0.3)]
ATMO_LAB = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='shafts', x=850, angle=-12, count=3, color='#F4F0E6', opacity=0.4)]
HOR = 1200 + OY

def arctic_bg(name='bg', horizon=HOR, ruins=True, top='#5E6E86', bottom='#D4D2D8', sun=None):
    L = new_layer(BGW, BGH, name); arctic_sky(L, BGW, horizon, rng, top, bottom, sun)
    far_hills(L, BGW, horizon - 10, rng)
    far_town(L, 760 + OX, 1150 + OX, horizon - 4, rng)
    tundra2(L, BGW, BGH, horizon, rng)
    power_line(L, -40, BGW + 40, horizon + 60, 120, 6, rng)
    if ruins:
        hall(L, 40 + OX, horizon + 150, 560, 300, rng); hall(L, 640 + OX, horizon + 90, 240, 160, rng, label="workers' block")
        derrick(L, 900 + OX, horizon + 110, 150, 560, rng)
        for x in (620, 660, 980): birch(L, x + OX, horizon + 160 + rng.uniform(0, 40), rng.uniform(90, 140), rng)
    return L

def yard_mid(name='yard', W=1300, H=900, y=420):
    m = new_layer(W, H, name)
    for k in range(7):   # rusted pipe sections on timber skids
        px, py = 60 + k * 170, y + (k % 2) * 30; L0 = 120
        m.rect(px - 10, py + 34, px + L0 + 10, py + 44, '#5A4636', rough=0)
        m.rect(px, py, px + L0, py + 34, RUST, grad=0.4, light=LT, rough=0); m.poly(ell_pts(px + L0, py + 17, 9, 17, 0, 12), RUST_D); m.poly(ell_pts(px + L0, py + 17, 5, 11, 0, 12), '#2A1E18')
        m.stroke([(px, py + 6), (px + L0, py + 6)], '#C8703A', 3, alpha=0.6); m.stroke([(px, py - 2), (px + L0, py - 2)], '#FFFFFF', 5, alpha=0.9)
    m.poly(ell_pts(1150, 560, 90, 40, 0, 20), '#4A4A48', grad=0.35, light=LT); m.poly(ell_pts(1150, 560, 30, 40, 0, 16), '#2A2A28'); [m.stroke([(1100 + k * 12, 530), (1100 + k * 12, 590)], '#2A2A2A', 2) for k in range(9)]   # cable drum
    for k in range(3): ox_ = 260 + k * 70; m.rect(ox_, 600, ox_ + 56, 690, ['#3A5A7A', '#7A2E2A', '#4A5A3A'][k], grad=0.35, light=LT, rough=0); m.stroke([(ox_, 620), (ox_ + 56, 620)], shade('#3A5A7A', 0.4), 3); m.stroke([(ox_, 600), (ox_ + 56, 600)], '#FFFFFF', 6)   # oil drums
    m.stroke([(300, 720), (700, 660), (1200, 710)], '#2A2A28', 6, alpha=0.8)
    for k in range(6): m.poly(ell_pts(400 + k * 120, 770, 50, 16, rng.uniform(-0.2, 0.2), 8, 0.3, rng), CONC, grad=0.3, light=LT, smooth=False)   # broken concrete
    for k in range(12): m.ellipse(rng.uniform(0, W), rng.uniform(y + 50, H), rng.uniform(40, 120), rng.uniform(10, 24), '#FFFFFF', alpha=0.9)   # drifts
    for t in ('rusted pipe sections', 'cable drum', 'oil drums', 'loose cable', 'broken concrete', 'snow drifts', 'timber skids', 'scattered bolts'): m.tag(t)
    return m

def snow_fg(name='fg', birches=(140, 1150)):
    g = new_layer(1300, 600, name)
    for x in birches: birch(g, x, 560, rng.uniform(380, 460), rng)
    for k in range(10): g.poly(ell_pts(60 + k * 140, 560, 130, 46, 0, 16, 0.1, rng), SNOW, grad=0.3, light=LT); g.stroke([(60 + k * 140 - 100, 525), (60 + k * 140 + 100, 522)], '#FFFFFF', 5, alpha=0.8)
    for _ in range(14): x = rng.uniform(0, 1300); [g.stroke([(x, 540), (x + np.sin(a) * 40, 540 - np.cos(a) * 50)], '#8A7A5A', 3, 1) for a in rng.uniform(-0.8, 0.8, 4)]
    g.tag('snow bank'); g.tag('dead birch'); g.tag('frozen grass'); return g

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1040, 1.1]], 'A metal cap on the ground')
    s.layer('bg', arctic_bg(), 'BG', 0.3, BGP)
    s.layer('yard', yard_mid(), 'MID', 0.65, (-110, 1080))
    c = new_layer(800, 500, 'cap'); cap(c, 400, 250, 250, rng); s.layer('cap', c, 'HERO', 0.9, (140, 1220))
    s.layer('fg', snow_fg(), 'FG', 1.35, (-120, 1400), blur=3)
    s.atmo = ATMO_SNOW + [dict(kind='birds', count=2, y=400)]; s.grade = {'contrast': 1.04, 'lift': 0.01}; s.save()

if want('s02'):
    s = Shot('s02', D['s02'], 'close', [[0, 540, 960, 1.05], [D['s02'], 540, 990, 1.14]], 'The cap close')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#A8A49C', grad=0.25, light=LT, rough=0)
    for _ in range(60): b.stroke([(rng.uniform(0, BGW), rng.uniform(0, BGH)), (rng.uniform(0, BGW), rng.uniform(0, BGH))], shade('#A8A49C', 0.3), 2, alpha=0.3)
    for _ in range(400): b.ellipse(rng.uniform(0, BGW), rng.uniform(0, BGH), rng.uniform(1, 4), rng.uniform(1, 3), rng.choice(['#8A8680', '#C8C4BC', '#6A6660']), alpha=0.6)   # aggregate
    for k in range(10): b.poly(ell_pts(rng.uniform(0, BGW), rng.uniform(0, BGH), rng.uniform(80, 220), rng.uniform(30, 70), 0, 16, 0.15, rng), SNOW, alpha=0.9)
    for t in ('frozen concrete pad', 'aggregate', 'cracks', 'snow patches'): b.tag(t)
    s.layer('bg', b, 'BG', 0.3, BGP)
    c = new_layer(1300, 900, 'capbig'); cap(c, 650, 400, 520, rng); s.layer('capbig', c, 'HERO', 0.8, (-110, 620))
    m = new_layer(1300, 800, 'snow')
    for _ in range(14): m.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(300, 800), rng.uniform(60, 180), rng.uniform(20, 50), 0, 16, 0.12, rng), SNOW, grad=0.3, light=LT)
    for _ in range(40): x, y = rng.uniform(0, 1300), rng.uniform(300, 800); m.poly([(x, y), (x + 8, y - 14), (x + 16, y)], '#E8F4FF', alpha=0.9, smooth=False)   # ice crystals
    for _ in range(30): m.ellipse(rng.uniform(0, 1300), rng.uniform(300, 800), rng.uniform(3, 8), rng.uniform(2, 4), RUST, alpha=0.8)
    for t in ('snow crust', 'ice crystals', 'rust flakes'): m.tag(t)
    s.layer('snow', m, 'MID', 0.95, (-110, 1250))
    h = new_layer(700, 600, 'glove', krita=True)
    h.poly([(700, 600), (520, 380), (600, 300), (700, 360)], '#4E5A42', grad=0.3, light=LT); [h.stroke([(560 + k * 30, 330 + k * 20), (700, 380 + k * 40)], shade('#4E5A42', 0.35), 4) for k in range(4)]   # quilted sleeve
    h.poly(ell_pts(470, 330, 110, 80, -0.4, 20), '#3A2E24', grad=0.35, light=LT); h.poly(ell_pts(380, 300, 60, 40, -0.8, 16), '#3A2E24', grad=0.3, light=LT)   # leather mitten, thumb
    h.stroke([(420, 260), (540, 380)], shade('#3A2E24', 0.4), 4); h.poly(ell_pts(560, 390, 70, 26, -0.4, 16), '#8A7460', grad=0.3)   # seam, fur cuff
    for k in range(10): h.ellipse(rng.uniform(380, 560), rng.uniform(280, 400), rng.uniform(4, 9), rng.uniform(3, 6), '#FFFFFF', alpha=0.9)   # snow on the mitten
    h.tag('mittened hand'); s.layer('glove', h, 'HERO', 1.0, (520, 900), path=[[0, 520, 900], [D['s02'], 380, 960]])
    s.atmo = [dict(kind='leaves', count=50, color='#FFFFFF', drift=150, life=4), dict(kind='haze', y=1500, height=400, color='#DDE2E8', opacity=0.2)]
    s.save()

def xsection():
    L = new_layer(1300, 6000, 'xsec')
    arctic_sky(L, 1300, 420, rng); L.rect(0, 360, 1300, 420, SNOW, rough=0)
    derrick(L, 650, 420, 200, 330, rng, rust=0.1, lit=True); hall(L, 820, 420, 300, 120, rng, broken=False, label='drilling hall')
    strata(L, 1300, 420, 6000, rng, ['#8A7A66', '#7A6A5A', '#6E5E52', '#5E5048', '#54463E', '#4A3E38', '#3E3430', '#5A3A2E', '#7A3A26', '#9A3A1E'])
    L.glow(650, 5900, 500, '#FF6A20', 0.5)
    L.stroke([(650, 420), (650, 5980)], '#0E0A08', 10, 10, smooth=False); L.stroke([(655, 420), (655, 5980)], '#5A4A40', 2, smooth=False); L.tag('the borehole, a thin line')
    for k in range(1, 13): y = 420 + k * 463; L.stroke([(590, y), (710, y)], '#F2ECDC', 5, smooth=False); L.stroke([(590, y + 3), (710, y + 3)], '#1A1410', 2, smooth=False)
    L.tag('kilometre ticks')
    for k in range(9): fx, fy = rng.uniform(150, 1150), 2900 + rng.uniform(-200, 200)
    for k in range(9):   # fossil flecks: tiny coiled forams
        fx, fy = rng.uniform(150, 1150), 2900 + rng.uniform(-220, 220); L.stroke([(fx + np.cos(a) * a * 2.4, fy + np.sin(a) * a * 2.4) for a in np.linspace(0, 12, 20)], '#F2ECDC', 3, 1, alpha=0.85)
    L.tag('fossil layer'); L.tag('drilling tower on the surface'); return L

if want('s03') or want('s04'):
    xs = xsection()
    for sid, y0, y1 in (('s03', 960, 2600), ('s04', 2900, 5400)):
        s = Shot(sid, D[sid], 'medium', [[0, 540, y0, 1.0], [D[sid], 540, y1, 1.0]], 'Down the shaft')
        s.layer('xsec', xs, 'BG', 1.0, (-110, 300), ['rock strata', 'granite', 'gneiss', 'deep hot rock', 'drilling tower'])
        m = new_layer(1300, 6000, 'marks')
        for k in range(18):   # mineral pockets / geodes
            mx, my = rng.uniform(80, 1220), rng.uniform(600, 5900); r = rng.uniform(16, 50)
            m.poly(ell_pts(mx, my, r, r * 0.6, rng.uniform(0, 3), 12, 0.25, rng), '#2A2420', alpha=0.85)
            for j in range(6): a = rng.uniform(0, 6.28); m.poly([(mx, my), (mx + np.cos(a) * r * 0.8, my + np.sin(a) * r * 0.5), (mx + np.cos(a + 0.3) * r * 0.6, my + np.sin(a + 0.3) * r * 0.4)], rng.choice(['#C8D8E8', '#E8C8E8', '#F2ECDC']), smooth=False, alpha=0.85)   # crystals
        for k in range(10): cx_, cy_ = rng.uniform(100, 1200), rng.uniform(500, 5900); m.stroke([(cx_, cy_), (cx_ + rng.uniform(-40, 40), cy_ + 60), (cx_ + rng.uniform(-60, 60), cy_ + 130)], '#1A1614', 3, 1, alpha=0.6)   # short pressure cracks
        for k in range(8): wy = rng.uniform(800, 3000); m.stroke([(0, wy), (650, wy + rng.uniform(-60, 60)), (1300, wy)], '#4A6A8A', 6, alpha=0.5)   # water seams
        for t in ('quartz veins', 'fault lines', 'crystal pockets', 'water seams', 'pressure cracks', 'ore streaks', 'fossil flecks', 'core samples'): m.tag(t)
        s.layer('marks', m, 'MID', 1.0, (-110, 300))
        if sid == 's03':
            from crowd2 import person_back
            h = new_layer(400, 500, 'person', krita=True); person_back(h, 200, 520, 150, np.random.default_rng(4), hat='beanie'); h.tag('engineer for scale'); s.layer('person', h, 'MID', 1.0, (460, 260), ['engineer for scale'])
        hot = sid == 's04'
        h = new_layer(300, 600, 'probe'); h.stroke([(150, 0), (150, 420)], '#3A3E42', 16, smooth=False); h.stroke([(146, 0), (146, 420)], '#8A8E92', 4, smooth=False)
        for k in range(6): h.rect(138, 60 + k * 64, 162, 70 + k * 64, '#5A5E62', rough=0)   # pipe joints
        h.poly([(100, 420), (200, 420), (190, 470), (150, 540), (110, 470)], '#FF8A3A' if hot else '#8A8E92', grad=0.4, light=LT, smooth=False)
        for k in range(5): h.poly([(110 + k * 20, 470), (120 + k * 20, 500), (130 + k * 20, 470)], '#3A3A3E', smooth=False)   # cutter teeth
        if hot: h.glow(150, 480, 100, '#FF6A20', 0.7)
        h.tag('drill string and bit'); s.layer('probe', h, 'HERO', 1.0, (390, y0 - 300), path=[[0, 390, y0], [D[sid], 390, y1]])
        g = new_layer(1300, 6000, 'fg'); g.rect(110, 0, 170, 6000, '#1A1614', alpha=0.85, rough=0); g.rect(1150, 0, 1210, 6000, '#1A1614', alpha=0.85, rough=0)
        g.tag('cut-away rock edge, left'); g.tag('cut-away rock edge, right'); s.layer('fg', g, 'FG', 1.0, (-110, 300))
        s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#F2E2C0', opacity=0.3), dict(kind='haze', y=1700, height=400, color='#FF8A4A' if hot else '#C9C0B0', opacity=0.2)]
        s.save()

def lab_bg(name='bg', red=False):
    b = new_layer(BGW, BGH, name)
    b.rect(0, 0, BGW, BGH * 0.55, '#8A9A88', grad=0.3, light=LT, rough=0)
    for i in range(int(BGH * 0.45 / 60)):
        for j in range(int(BGW / 60) + 1): b.rect(j * 60 + (i % 2) * 30, BGH * 0.55 + i * 60, j * 60 + 58 + (i % 2) * 30, BGH * 0.55 + i * 60 + 58, rng.choice(['#D8D8C8', '#CACABA', '#E0E0D0']), rough=0)   # tiled lower wall
    b.rect(700, 300, 1160, 900, '#C8D4DC', grad=0.4, light=(0, 1), rough=0)
    for k in range(3): b.stroke([(700 + k * 230, 300), (700 + k * 230, 900)], '#4A4E48', 12)
    b.stroke([(700, 600), (1160, 600)], '#4A4E48', 10)
    for _ in range(40): x, y = rng.uniform(700, 1160), rng.uniform(300, 900); b.poly([(x, y), (x + 10, y - 16), (x + 20, y)], '#FFFFFF', alpha=0.6, smooth=False)   # frost on the glass
    b.rect(700, 880, 1160, 900, '#FFFFFF', rough=0)
    b.rect(80, 380, 560, 1000, '#E6E0CC', grad=0.2, rough=0)
    for k, c in enumerate(['#8A7A66', '#7A6A5A', '#6E5E52', '#5E5048', '#4A3E38', '#7A3A26', '#9A3A1E']): b.rect(120, 420 + k * 76, 520, 490 + k * 76, c, rough=0)
    b.stroke([(320, 420), (320, 950)], '#1A1410', 4); b.tag('wall chart of rock layers')
    for k in range(3):   # shelves with core boxes
        y = 1150 + k * 120; b.rect(60, y, 600, y + 12, '#5A4636', rough=0)
        for j in range(4): b.rect(80 + j * 130, y - 70, 190 + j * 130, y, '#C9BC9C', grad=0.3, light=LT, rough=0); [b.poly(ell_pts(100 + j * 130 + i * 22, y - 30, 9, 9, 0, 10), rng.choice(['#8A7A66', '#5E5048', '#7A3A26'])) for i in range(4)]
    b.stroke([(950, 0), (950, 160)], '#2A2A2A', 3); b.poly([(900, 160), (1000, 160), (980, 120), (920, 120)], '#4E5A42', smooth=False); b.glow(950, 180, 220, '#FFE6B0', 0.5)   # pendant lamp
    if red: b.rect(0, 0, BGW, BGH, '#3A1410', alpha=0.25, rough=0)
    for t in ('frosted window', 'tiled wall', 'core box shelves', 'pendant lamp'): b.tag(t)
    return b

def bench_mid(name='bench', bit=True):
    m = new_layer(1300, 800, name)
    m.rect(0, 300, 1300, 800, '#6A4E3A', grad=0.25, light=LT, rough=0)
    for k in range(9): m.stroke([(0, 330 + k * 50), (1300, 320 + k * 52)], shade('#6A4E3A', 0.25), 3, alpha=0.5)   # wood grain
    if bit:   # 23 cm tri-cone drill bit
        m.poly(ell_pts(640, 560, 260, 70, 0, 30), '#2A2E3A', alpha=0.35)
        m.rect(530, 340, 750, 520, '#8A8E92', grad=0.45, light=LT, rough=0); m.poly(ell_pts(640, 340, 110, 30, 0, 24), '#A8ACB0', grad=0.3, light=LT)
        for k in range(3): cx = 560 + k * 80; m.poly(ell_pts(cx, 540, 50, 46, 0, 20), '#6A6E72', grad=0.45, light=LT); [m.ellipse(cx + np.cos(a) * 32, 540 + np.sin(a) * 28, 7, 7, '#D8C890') for a in np.linspace(0, 6.3, 9)]   # cones with carbide studs
        m.stroke([(640, 330), (640, 250)], '#5A5E62', 40, 34); m.stroke([(628, 330), (628, 250)], '#B8BCC0', 6, alpha=0.6)
        m.tag('23 cm drill bit')
    m.stroke([(380, 680), (900, 680)], '#D9C26A', 24, smooth=False); [m.stroke([(390 + k * 26, 668), (390 + k * 26, 668 + (14 if k % 5 == 0 else 8))], '#1A1410', 2, smooth=False) for k in range(20)]; m.tag('folding ruler')
    m.rect(980, 380, 1140, 560, '#C9BC9C', grad=0.3, light=LT, rough=0); [m.poly(ell_pts(1010 + i * 32, 470, 13, 13, 0, 10), '#5E5048') for i in range(4)]; m.tag('core box')
    m.poly([(150, 380), (210, 380), (205, 470), (155, 470)], '#E8D8A0', alpha=0.7, smooth=False); m.poly([(145, 400), (215, 400), (210, 480), (150, 480)], '#B8963A', alpha=0.9, smooth=False); m.stroke([(215, 410), (240, 430), (212, 460)], '#B8963A', 6); m.tag('tea glass in a holder')
    m.rect(60, 560, 300, 720, '#3A4A6A', grad=0.3, rough=0); [m.stroke([(80, 590 + k * 18), (280, 590 + k * 18)], '#E8E2D0', 2, alpha=0.7) for k in range(7)]; m.tag('logbook'); m.tag('pliers')
    return m

if want('s05'):
    s = Shot('s05', D['s05'], 'medium', cam('push', D['s05'], 1.5), 'Only 23 cm wide')
    s.layer('bg', lab_bg(), 'BG', 0.3, BGP, blur=3)
    fr = []
    for k, e in enumerate(('talk', 'neutral', 'smile')):
        L = new_layer(1000, 1300, f'eng{k}', krita=True); portrait(L, 480, 460, 460, 'driller', e, look=(0.6, 0.6), blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(11)); L.tag('the drilling engineer'); fr.append(L)
    s.frames(['eng0', 'eng1', 'eng2'], fr, 'HERO', 0.75, (40, 520), ['the drilling engineer'], schedule=[[0, 0], [D['s05'] * 0.4, 1], [D['s05'] * 0.46, 0], [D['s05'] * 0.7, 2]])
    s.layer('bench', bench_mid(), 'MID', 0.9, (-110, 1260))
    g = new_layer(1300, 500, 'fg'); g.poly([(1000, 500), (1060, 140), (1260, 140), (1300, 500)], '#3A3E36', grad=0.3, smooth=False); g.poly(ell_pts(1160, 140, 110, 40, 0, 20), '#4E5A42', grad=0.3); g.glow(1160, 160, 160, '#FFE6B0', 0.5); g.tag('desk lamp, out of focus'); g.tag('lamp glow')
    s.layer('fg', g, 'FG', 1.4, (-120, 1500), blur=6)
    s.atmo = ATMO_LAB; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('crane_up', D['s06'], 1.2), '1970: drilling starts')
    b = new_layer(BGW, BGH, 'bg'); arctic_sky(b, BGW, 1300 + OY, rng, '#4A5A74', '#E8C8B0', sun=(300 + OX, 1150 + OY)); far_hills(b, BGW, 1290 + OY, rng); tundra2(b, BGW, BGH, 1300 + OY, rng)
    b.poly(ell_pts(300 + OX, 1420 + OY, 380, 40, 0, 24), '#9AAAB8', grad=0.3, light=(0, -1)); b.stroke([(0 + OX, 1410 + OY), (600 + OX, 1412 + OY)], '#F2E2C8', 4, alpha=0.7); b.tag('frozen lake'); b.tag('low winter sun')
    s.layer('bg', b, 'BG', 0.3, BGP)
    t = new_layer(800, 1500, 'tower'); derrick(t, 400, 1300, 420, 1180, rng, rust=0.0, lit=True)
    t.rect(180, 1280, 620, 1480, '#6E7A84', grad=0.3, light=LT, rough=0); [t.rect(210 + k * 100, 1320, 270 + k * 100, 1380, '#FFE2A0', rough=0) for k in range(4)]; t.stroke([(170, 1278), (630, 1278)], '#FFFFFF', 10)
    t.tag('SG-3 drilling tower'); t.tag('tower housing'); s.layer('tower', t, 'HERO', 0.6, (140, 120))
    m = new_layer(1300, 900, 'site')
    truck(m, 140, 470, 260, rng); truck(m, 470, 500, 230, rng, col='#4A5A6A')
    from crowd2 import person_back
    for k, x in enumerate(np.linspace(700, 1220, 6)): person_back(m, x, 560 + rng.uniform(-10, 10), 120, np.random.default_rng(40 + k), hat=rng.choice(['beanie', 'cap']), raise_arm=None)
    for k in range(8): m.rect(700 + k * 60, 600, 750 + k * 60, 640, '#8A8E92', grad=0.3, light=LT, rough=0); m.stroke([(700 + k * 60, 598), (750 + k * 60, 598)], '#FFFFFF', 4)
    m.rect(1000, 380, 1260, 500, '#8A6A4A', grad=0.3, light=LT, rough=0); m.stroke([(995, 376), (1265, 376)], '#FFFFFF', 8); m.rect(1030, 410, 1080, 450, '#FFE2A0', rough=0)   # cabin
    m.rect(60, 640, 220, 720, '#5A6A5A', grad=0.3, rough=0); m.ellipse(140, 640, 20, 10, '#3A3A3A')   # generator
    for t in ('six-wheel trucks', 'workers in padded jackets', 'pipe stacks', 'portable cabin', 'diesel generator', 'tyre tracks', 'fuel tank', 'cable spools'): m.tag(t)
    s.layer('site', m, 'MID', 0.7, (-110, 1250))
    s.layer('fg', snow_fg(birches=(1100,)), 'FG', 1.35, (-120, 1400), blur=3)
    s.atmo = [dict(kind='leaves', count=50, color='#FFFFFF', drift=260, life=5), dict(kind='haze', y=1300, height=300, color='#C9CCD4', opacity=0.3)]
    s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'medium', [[0, 520, 960, 1.04], [D['s07'], 580, 940, 1.1]], 'Fossil plankton')
    s.layer('bg', lab_bg(), 'BG', 0.3, BGP, blur=3)
    fr = []
    for k, e in enumerate(('focus', 'focus', 'surprise')):
        L = new_layer(1000, 1300, f'eng{k}', krita=True); portrait(L, 420, 440, 420, 'driller', e, look=(0.8, 0.5), blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(12)); L.tag('the engineer studying a core'); fr.append(L)
    s.frames(['eng0', 'eng1', 'eng2'], fr, 'HERO', 0.75, (-80, 560), ['the engineer studying a core'], schedule=[[0, 0], [D['s07'] * 0.3, 1], [D['s07'] * 0.36, 0], [D['s07'] * 0.6, 2]])
    m = new_layer(1300, 900, 'core')
    m.rect(0, 420, 1300, 900, '#6A4E3A', grad=0.25, light=LT, rough=0)
    m.rect(200, 440, 1100, 520, '#7A6A5A', grad=0.4, light=LT, rough=0); [m.stroke([(200 + k * 150, 440), (200 + k * 150, 520)], '#3E3430', 4) for k in range(7)]
    for _ in range(80): m.ellipse(rng.uniform(205, 1095), rng.uniform(445, 515), rng.uniform(1.5, 4), rng.uniform(1, 3), rng.choice(['#E8E2D0', '#4A3E38', '#9A8A76']), alpha=0.7)
    m.tag('rock core, 6 km deep')
    m.poly(ell_pts(820, 200, 210, 210, 0, 40), '#2A2A2A'); m.poly(ell_pts(820, 200, 195, 195, 0, 40), '#DCE8E0', grad=0.3, light=(0, -1))   # magnified view
    for k in range(9):
        a = k / 9 * 6.28; x = 820 + np.cos(a) * 105; y = 200 + np.sin(a) * 105; r = rng.uniform(22, 34)
        m.stroke([(x + np.cos(t) * t * r / 12, y + np.sin(t) * t * r / 12) for t in np.linspace(0, 12, 26)], '#6E8A66', 4, 1.5)   # coiled foraminifera
        m.poly(ell_pts(x, y, r, r * 0.9, a, 16), '#B8CCB0', alpha=0.35)
    for k in range(5): a = rng.uniform(0, 6.28); x = 820 + np.cos(a) * 40; y = 200 + np.sin(a) * 40; m.poly(ell_pts(x, y, 20, 14, a, 14), '#C8D8B8', alpha=0.8); [m.stroke([(x, y), (x + np.cos(b) * 20, y + np.sin(b) * 14)], '#7A9A70', 1.5) for b in np.linspace(0, 6.3, 8)]   # radiolarian discs
    m.stroke([(960, 340), (1120, 520)], '#3A2E24', 26); m.poly(ell_pts(820, 200, 200, 200, 0, 40)[:10], '#FFFFFF', alpha=0.15)
    for k in range(3): m.rect(60 + k * 60, 340, 100 + k * 60, 420, '#C8D8E0', alpha=0.7, rough=0); m.rect(58 + k * 60, 330, 102 + k * 60, 342, '#3A3A3A', rough=0)
    for t in ('magnifier', 'microfossils, magnified', 'sample jars', 'notebook', 'workbench'): m.tag(t)
    s.layer('core', m, 'MID', 0.9, (-110, 1000))
    g = new_layer(1300, 500, 'fg'); g.rect(300, 120, 380, 500, '#3E4450', grad=0.3, light=LT, rough=0); g.poly(ell_pts(340, 120, 90, 40, 0.3, 16), '#3E4450'); g.ellipse(400, 140, 30, 30, '#2A2A2E'); g.tag('microscope, out of focus'); g.tag('lab stool')
    s.layer('fg', g, 'FG', 1.4, (-120, 1500), blur=6)
    s.atmo = ATMO_LAB; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'medium', [[0, 540, 940, 1.1], [D['s08'], 540, 980, 1.02]], '180 degrees: they had to stop')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#3A2E2A', grad=0.35, light=(0, 1), rough=0)
    for k in range(6):
        px = 100 + k * 200; b.rect(px, 200, px + 170, 1400, '#5A4A40', grad=0.3, light=LT, rough=0)
        for j in range(5):
            gx, gy = px + 85, 300 + j * 220; b.poly(ell_pts(gx, gy, 50, 50, 0, 24), '#E8E2D0', grad=0.3); b.stroke([(gx + np.cos(a) * 40, gy + np.sin(a) * 40) for a in np.linspace(2.4, 7.0, 20)], '#C9302C' if j < 2 else '#2A2A2A', 3)
            a = rng.uniform(-0.5, 1.4) if j > 1 else rng.uniform(1.0, 1.4); b.stroke([(gx, gy), (gx + np.cos(a) * 38, gy - np.sin(a) * 38)], '#1A1410', 4); b.ellipse(gx, gy, 6, 6, '#2A2A2A')
            b.rect(px + 20, gy + 60, px + 60, gy + 80, rng.choice(['#3A8A4A', '#C9302C', '#E8C04A']), rough=0)   # indicator lamps
    b.ellipse(900, 160, 50, 50, '#FF4A2A'); b.glow(900, 160, 260, '#FF4A2A', 0.6)
    for t in ('control room', 'dial panels', 'red warning lamp', 'indicator lamps'): b.tag(t)
    s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    fr = []
    for k, e in enumerate(('worried', 'worried', 'surprise')):
        L = new_layer(1000, 1300, f'eng{k}', krita=True); portrait(L, 480, 460, 460, 'driller', e, look=(0.4, 0.4), blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(13), extra=dict(sweat=True, glow='#FF6A2A')); L.tag('the engineer, lit by the readout'); fr.append(L)
    s.frames(['eng0', 'eng1', 'eng2'], fr, 'HERO', 0.75, (40, 520), ['the engineer, lit by the readout'], schedule=[[0, 0], [D['s08'] * 0.35, 1], [D['s08'] * 0.4, 0], [D['s08'] * 0.7, 2]])
    m = new_layer(1300, 900, 'desk'); m.rect(0, 300, 1300, 900, '#2A2624', grad=0.3, light=LT, rough=0)
    for k in range(5):
        gx = 150 + k * 240; m.poly(ell_pts(gx, 450, 84, 84, 0, 30), '#1A1614'); m.poly(ell_pts(gx, 450, 76, 76, 0, 30), '#E8E2D0', grad=0.3)
        m.stroke([(gx + np.cos(a) * 64, 450 + np.sin(a) * 64) for a in np.linspace(5.5, 7.0, 10)], '#C9302C', 8)
        m.stroke([(gx, 450), (gx + np.cos(-0.3 - k * 0.05) * 60, 450 + np.sin(-0.3 - k * 0.05) * 60)], '#C9302C', 6); m.glow(gx, 450, 90, '#FF6A2A', 0.25)
    m.rect(60, 620, 600, 700, '#E8E2D0', rough=0); [m.stroke([(80, 640 + k * 12), (560, 640 + k * 12)], '#3A3A3A', 1.5, alpha=0.6) for k in range(5)]   # telex paper
    for k in range(10): m.rect(700 + k * 50, 640, 730 + k * 50, 680, '#3A3A3A', rough=0); m.rect(708 + k * 50, 630, 722 + k * 50, 650, '#B8B8B0', rough=0)   # switches
    for t in ('temperature gauges', 'pressure gauges', 'telex paper', 'switches', 'mug of tea', 'logbook'): m.tag(t)
    s.layer('desk', m, 'MID', 0.9, (-110, 1250))
    g = new_layer(1300, 500, 'fg'); g.poly(ell_pts(200, 300, 260, 180, 0, 20), '#1A1614', alpha=0.95); g.stroke([(60, 200), (340, 180)], '#3A2E28', 10); g.tag('chair back'); g.tag('steam')
    for k in range(5): g.stroke([(900 + k * 40, 500), (880 + k * 40, 300), (920 + k * 40, 120)], '#E8E2D8', 30, 10, alpha=0.18)
    s.layer('fg', g, 'FG', 1.4, (-120, 1480), blur=6)
    s.atmo = [dict(kind='haze', y=1100, height=500, color='#FF6A2A', opacity=0.15), dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFB080', opacity=0.35)]
    s.grade = {'contrast': 1.08}; s.vignette = 0.38; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.5), 'Abandoned')
    b = new_layer(BGW, BGH, 'bg'); arctic_sky(b, BGW, 1150 + OY, rng, '#3E4660', '#C8A8B4'); b.tag('dusk sky')
    far_hills(b, BGW, 1140 + OY, rng, '#7A7896'); tundra2(b, BGW, BGH, 1150 + OY, rng)
    hall(b, 60 + OX, 1400 + OY, 700, 420, rng); derrick(b, 1000 + OX, 1350 + OY, 200, 800, rng, rust=0.9)
    for x in (820, 900, 60): birch(b, x + OX, 1380 + OY, rng.uniform(100, 160), rng)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = yard_mid('junk'); truck(m, 900, 470, 300, rng, col='#5E6E5A'); m.tag('abandoned truck'); m.tag('broken windows')
    s.layer('junk', m, 'MID', 0.65, (-110, 1250))
    c = new_layer(800, 500, 'cap'); cap(c, 400, 250, 190, rng); s.layer('cap', c, 'HERO', 0.85, (140, 1380))
    s.layer('fg', snow_fg(), 'FG', 1.35, (-120, 1300), blur=3)
    s.atmo = [dict(kind='leaves', count=70, color='#FFFFFF', drift=300, life=5), dict(kind='birds', count=3, y=500), dict(kind='haze', y=1200, height=300, color='#A8A4B4', opacity=0.3)]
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
