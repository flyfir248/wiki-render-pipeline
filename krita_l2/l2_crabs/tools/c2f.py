"""Christmas Island Red Crab Short (24 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots C2PROJ=<proj> python c2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('C2PROJ', '/home/user/c2proj')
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
rng = np.random.default_rng(2412)


from env_crabs import *
ATMO_RAIN = [dict(kind='leaves', count=90, color='#C8D8E8', drift=-40, life=1.2), dict(kind='haze', y=900, height=500, color='#C8D8C8', opacity=0.22)]
ATMO_FOREST = [dict(kind='dust', count=50, box=[0, 0, 1080, 1700], color='#F4F8D0', opacity=0.3), dict(kind='shafts', x=700, angle=-14, count=4, color='#F4F8D0', opacity=0.25)]
ATMO_NIGHT = [dict(kind='dust', count=40, box=[0, 600, 1080, 1920], color='#C8D8F8', opacity=0.25), dict(kind='haze', y=1000, height=400, color='#3A4A7A', opacity=0.25)]
FLOOR = 1250 + OY

def forest_scene_bg(name='bg'):
    L = new_layer(BGW, BGH, name); rainforest_bg(L, BGW, BGH, rng, FLOOR); forest_floor(L, BGW, FLOOR, BGH, rng)
    crab_swarm(L, 0, BGW, FLOOR + 20, FLOOR + 400, 160, 8, 18, rng); L.tag('distant crabs'); return L

def floor_mid(name='floor', W=1300, H=800):
    m = new_layer(W, H, name); forest_floor(m, W, 120, H, rng)
    for x in (80, 1180): pandanus(m, x, 260, 340, rng)
    for x in (300, 900): fern(m, x, 200, 160, rng)
    m.poly(ell_pts(640, 180, 120, 40, 0, 16, 0.2, rng), '#8A8A80', grad=0.4, light=LT, mottle=0.12); m.tag('limestone boulder')
    m.stroke([(450, 160), (800, 140)], '#5A3A24', 22, 16); m.tag('fallen log'); [m.poly(ell_pts(500 + k * 60, 138, 10, 6, 0, 8), '#E8D8B0') for k in range(4)]; m.tag('bracket fungi')
    for x in (200, 1050): m.poly(ell_pts(x, 330, 26, 12, 0, 12), '#2A1A10'); m.tag('crab burrows')
    crab_swarm(m, 0, W, 160, H, 110, 14, 30, rng); m.tag('marching crabs')
    return m

def hero_crab(name='crab', claws=1.0, gravid=False):
    h = new_layer(600, 500, name, krita=True); red_crab(h, 300, 290, 210, rng, claws_up=claws, gravid=gravid); h.tag('red crab'); return h

def floor_fg(name='fg'):
    g = new_layer(1300, 500, name); forest_floor(g, 1300, 300, 500, rng); fern(g, 60, 500, 360, rng); fern(g, 1240, 500, 320, rng); g.tag('ferns, close'); g.tag('leaf litter, close'); return g

for sid, title, ck in (('s01', 'The forest floor moves', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]]), ('s10', 'Loop', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]])):
    if not want(sid): continue
    s = Shot(sid, D[sid], 'wide', ck, title)
    s.layer('bg', forest_scene_bg(), 'BG', 0.3, BGP)
    s.layer('floor', floor_mid(), 'MID', 0.7, (-110, 1080))
    s.layer('crab', hero_crab(), 'HERO', 0.85, (240, 1300), path=[[0, 240, 1320], [D[sid], 270, 1300]], bob=[3, 3.0])
    s.layer('fg', floor_fg(), 'FG', 1.3, (-120, 1560), blur=4)
    s.atmo = ATMO_FOREST; s.save()

if want('s02'):
    s = Shot('s02', D['s02'], 'wide', cam('push', D['s02'], 1.2), 'Christmas Island')
    b = new_layer(BGW, BGH, 'bg')
    for k in range(60): t = k / 59; b.rect(0, 900 * k / 60, BGW, 900 * (k + 1) / 60 + 4, mix('#4A8AD0', '#CFE4F4', t), rough=0, grad=0.0, mottle=0.0)
    for _ in range(6):
        cx, cy, w = rng.uniform(0, BGW), rng.uniform(150, 700), rng.uniform(200, 380)
        for j in range(6): b.poly(ell_pts(cx + rng.uniform(-w / 2, w / 2), cy + rng.uniform(-w * 0.12, 0), w * 0.25, w * 0.15, 0, 16, 0.12, rng), '#FFFFFF', grad=0.4, light=LT)
    b.tag('tropical sky'); b.tag('trade-wind cumulus')
    for k in range(40): t = k / 39; b.rect(0, 900 + 1400 * k / 40, BGW, 900 + 1400 * (k + 1) / 40 + 4, mix('#1E4A8A', '#2A8AB0', t), rough=0, grad=0.0, mottle=0.0)
    for _ in range(200): x, y = rng.uniform(0, BGW), rng.uniform(900, BGH); b.stroke([(x, y), (x + rng.uniform(10, 50), y)], '#BFE6F4', 1.5, alpha=0.5)
    b.tag('Indian Ocean'); b.tag('swell')
    for k in range(3): b.poly([(x, 1265 + k * 8 + 18 * np.sin(x / 90 + k)) for x in np.linspace(0, BGW, 40)] + [(BGW, 1500 - k * 30), (0, 1500 - k * 30)], ['#3CC0C8', '#5ACAD0', '#7AD8D8'][k], alpha=0.45)   # fringing reef shallows
    b.tag('fringing reef')
    isl = [(660 + np.cos(a) * 640 * (1 + 0.08 * np.sin(3 * a)), 1180 + np.sin(a) * 280) for a in np.linspace(np.pi, 2 * np.pi, 40)]
    b.poly(isl + [(1300, 1230), (20, 1230)], '#3E6E3A', grad=0.45, light=LT)
    for k in range(1600):
        a = rng.uniform(np.pi, 2 * np.pi); r = np.sqrt(rng.uniform(0.05, 1)); cx, cy = 660 + np.cos(a) * 610 * r, 1180 + np.sin(a) * 260 * r; rr = rng.uniform(9, 20)
        col = rng.choice([FOREST, FOREST_D, '#5A8A44', '#4A7E3C', '#6A9A4A']); b.poly(ell_pts(cx, cy, rr, rr * 0.75, 0, 10, 0.2, rng), col, grad=0.45, light=LT); b.ellipse(cx - rr * 0.3, cy - rr * 0.3, rr * 0.35, rr * 0.25, light(col, 0.3), alpha=0.6)
    b.tag('rainforest plateau')
    for k in range(3):   # stepped limestone cliff terraces
        y0 = 1215 + k * 55; pts = [(x, y0 + 6 * np.sin(x / 60 + k)) for x in np.linspace(20, 1300, 40)]
        b.poly(pts + [(1300, y0 + 60), (20, y0 + 60)], ['#C8C0AE', '#B4AC9A', '#A29A88'][k], grad=0.35, light=LT, mottle=0.15)
        b.stroke(pts, '#EEE6D2', 4, alpha=0.8); [b.stroke([(x, y0 + 8), (x + rng.uniform(-3, 3), y0 + 50)], '#7A7262', 2, alpha=0.6) for x in rng.uniform(20, 1300, 40)]
        for x in np.linspace(40, 1280, 22): b.poly(ell_pts(x + rng.uniform(-20, 20), y0 + 4, 16, 7, 0, 8), rng.choice([FOREST, '#5A8A44']), alpha=0.9)   # scrub on each ledge
    b.tag('limestone cliffs'); b.tag('terrace scrub')
    for x in np.linspace(20, 1300, 90): b.ellipse(x + rng.uniform(-8, 8), 1385 + rng.uniform(-4, 6), rng.uniform(10, 22), rng.uniform(3, 6), '#FFFFFF', alpha=0.85)
    b.tag('surf line')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'cove')
    m.poly([(430, 150), (620, 120), (820, 130), (900, 190), (820, 215), (480, 215)], '#EEDDB4', grad=0.3, light=LT); m.poly([(420, 214), (900, 192), (910, 205), (430, 226)], '#7AD8D8', alpha=0.7); m.tag('Flying Fish Cove beach')
    for r in range(3):   # houses stepping up the slope behind the beach
        for k in range(7 - r):
            hx, hy = 470 + k * 52 + r * 24 + rng.uniform(-6, 6), 108 - r * 34; wc = rng.choice(['#F2EEE4', '#E8D8B8', '#D8E4E8', '#F4E0C8'])
            m.rect(hx, hy, hx + 36, hy + 22, wc, grad=0.3, light=LT, rough=0); m.poly([(hx - 4, hy), (hx + 18, hy - 14), (hx + 40, hy)], rng.choice(['#B84A3A', '#3A6A8A', '#8A8A8A']), smooth=False); m.rect(hx + 8, hy + 8, hx + 14, hy + 16, '#3A4A5A', rough=0)
            m.poly(ell_pts(hx + 44, hy + 14, 10, 12, 0, 10), rng.choice([FOREST, '#5A8A44']))   # garden tree
    m.tag('settlement houses'); m.tag('garden palms')
    m.rect(900, 70, 960, 150, '#8A929C', grad=0.3, light=LT, rough=0); m.rect(905, 60, 955, 72, '#5A626C', rough=0); m.stroke([(960, 90), (1160, 120)], '#5A626C', 10); m.stroke([(960, 80), (1160, 112)], '#9AA2AC', 3); [m.stroke([(980 + k * 36, 92 + k * 5.6), (980 + k * 36, 230)], '#4A525C', 4) for k in range(6)]
    m.tag('phosphate loader'); m.tag('cantilever jetty')
    m.poly([(1080, 200), (1260, 196), (1250, 236), (1090, 238)], '#3A4A5A', grad=0.3, light=LT); m.rect(1210, 170, 1245, 198, '#F2EEE4', rough=0); m.stroke([(1080, 214), (1260, 210)], '#C83A2A', 4); m.tag('bulk carrier')
    m.poly([(300, 300), (360, 290), (370, 310), (310, 320)], '#F4F4F0'); m.stroke([(330, 296), (340, 304)], '#2A6AB0', 4); m.tag('dive boat'); m.stroke([(300, 312), (160, 352)], '#FFFFFF', 4, alpha=0.6); m.stroke([(300, 306), (170, 330)], '#FFFFFF', 2, alpha=0.4); m.tag('boat wake')
    for x, y in ((150, 120), (1100, 330), (700, 420)): m.poly([(x - 30, y), (x - 10, y - 10), (x, y), (x + 10, y - 10), (x + 30, y), (x, y + 4)], '#1A1A20')
    m.tag('frigatebirds'); m.tag('boobies')
    s.layer('cove', m, 'MID', 0.5, (-110, 1040))
    h = new_layer(560, 300, 'whale_shark')
    body = [(40, 150), (120, 110), (300, 100), (440, 125), (480, 150), (440, 175), (300, 198), (120, 188)]
    h.poly(body, '#2E4A6A', alpha=0.72, grad=0.3, light=LT); h.poly([(470, 150), (540, 95), (525, 150), (545, 205)], '#2E4A6A', alpha=0.72)   # tail
    for d in (-1, 1): h.poly([(230, 150 + d * 40), (280, 150 + d * 95), (300, 150 + d * 42)], '#2E4A6A', alpha=0.7)   # pectorals
    h.poly([(300, 110), (340, 82), (350, 112)], '#2E4A6A', alpha=0.72); h.stroke([(44, 150), (70, 145)], '#1A2A3A', 4, alpha=0.7)   # dorsal, mouth
    for k in range(4): h.stroke([(140 + k * 70, 112 + k * 2), (140 + k * 70, 188 - k * 2)], '#A8C8E0', 2, alpha=0.5)   # ridges
    for _ in range(70): px = rng.uniform(70, 450); w = 40 * (1 - abs(px - 260) / 260) + 12; h.ellipse(px, 150 + rng.uniform(-w, w), 3.5, 3.5, '#D8EEF8', alpha=0.85)   # spot pattern
    h.tag('whale shark'); s.layer('shark', h, 'HERO', 0.6, (260, 1500), path=[[0, 230, 1500], [D['s02'], 360, 1480]])
    g = new_layer(1300, 2200, 'fg')
    for x, y, sc in ((150, 400, 110), (1150, 1300, 140)): g.poly([(x - sc, y), (x - sc * 0.3, y - sc * 0.25), (x, y), (x + sc * 0.3, y - sc * 0.25), (x + sc, y), (x, y + sc * 0.1)], '#1A1A20', grad=0.3, light=LT); g.poly([(x - sc * 0.2, y + sc * 0.05), (x + sc * 0.2, y + sc * 0.05), (x, y + sc * 0.2)], '#E83A2A')
    g.tag('frigatebird, close'); g.tag('frigatebird, far'); s.layer('fg', g, 'FG', 1.4, (-120, -100), blur=3, path=[[0, -120, -100], [D['s02'], -60, -150]])
    s.atmo = [dict(kind='birds', count=5, y=500), dict(kind='haze', y=1000, height=300, color='#DCEEF8', opacity=0.2)]; s.save()

def road_bg(name='bg', night=False):
    L = new_layer(BGW, BGH, name); rainforest_bg(L, BGW, BGH, rng, FLOOR - 200)
    road(L, BGW, FLOOR - 200, BGH, 660, rng); crab_swarm(L, 200, 1100, FLOOR - 180, FLOOR + 300, 260, 6, 18, rng); L.tag('crabs on the road'); return L

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.3), 'Millions march')
    s.layer('bg', road_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'roadside')
    crab_barrier(m, 0, 300, 350, 500, 60, rng); crab_barrier(m, 1300, 300, 950, 500, 60, rng); road_sign(m, 1150, 300, 220)
    m.rect(60, 150, 120, 300, '#E8E0D0', rough=0); m.stroke([(60, 170), (120, 170)], '#C9302C', 8); m.tag('road closed barrier')
    crab_swarm(m, 300, 1000, 380, 900, 220, 18, 40, rng); m.tag('crab carpet'); m.tag('wet road edge'); m.stroke([(0, 600), (1300, 600)], '#4A4A50', 4, alpha=0.4); m.tag('kerb'); m.poly(ell_pts(640, 700, 120, 20, 0, 14), '#8AA0B8', alpha=0.4); m.tag('puddle reflection')
    s.layer('roadside', m, 'MID', 0.75, (-110, 1000))
    s.layer('crab', hero_crab('crab', 0.6), 'HERO', 0.85, (240, 1360), path=[[0, 240, 1380], [D['s03'], 260, 1340]], bob=[3, 3.0])
    g = new_layer(1300, 600, 'fg'); crab_swarm(g, 0, 1300, 220, 600, 46, 40, 70, rng); [g.ellipse(rng.uniform(0, 1300), rng.uniform(300, 600), 5, 3, '#2A2A30') for _ in range(80)]; g.tag('crabs, close'); g.tag('road grit'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=5)
    s.atmo = ATMO_RAIN; s.save()

def ranger_frames(s, exprs, look, pos, hand_crabs=False):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'cr{k}', krita=True)
        portrait(L, 480, 470, 440, 'ciranger', e, look=look, blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(91))
        if hand_crabs:
            SKC, SKD = '#B07A52', '#7A4E32'
            for sx, ex in ((940, 600), (200, 420)): L.stroke([(sx, 1300), (sx + (ex - sx) * 0.5, 1180), (ex, 1110)], '#6A7A4A', 130, 100); L.stroke([(sx + 30, 1300), (ex + 10, 1120)], light('#6A7A4A', 0.2), 14, alpha=0.5)   # sleeves
            cup = [(380, 1060), (450, 1120), (560, 1140), (660, 1120), (720, 1060), (700, 1090), (640, 1150), (520, 1175), (420, 1150)]
            L.poly([(380, 1040), (720, 1040), (700, 1130), (560, 1170), (400, 1130)], SKC, grad=0.45, light=LT)   # palms
            for k in range(4): fx = 400 + k * 22; L.stroke([(fx, 1110), (fx - 20, 1060), (fx - 8, 1020)], SKC, 22, 16); L.stroke([(fx - 18, 1062), (fx - 6, 1024)], shade(SKC, 0.3), 3, alpha=0.6)   # left fingers curl up
            for k in range(4): fx = 700 - k * 22; L.stroke([(fx, 1110), (fx + 20, 1060), (fx + 8, 1020)], SKC, 22, 16); L.stroke([(fx + 18, 1062), (fx + 6, 1024)], shade(SKC, 0.3), 3, alpha=0.6)
            L.stroke([(410, 1000), (450, 1060)], SKC, 26, 20); L.stroke([(690, 1000), (650, 1060)], SKC, 26, 20)   # thumbs
            L.stroke([(550, 1060), (550, 1160)], SKD, 3, alpha=0.5); L.poly(ell_pts(550, 1070, 150, 30, 0, 18), shade(SKC, 0.35), alpha=0.5)   # palm crease + cupped shadow
            for j in range(11): mini_crab(L, 450 + (j % 4) * 50 + rng.uniform(-10, 10), 1040 + (j // 4) * 24 + rng.uniform(-6, 6), 30, rng)
            mini_crab(L, 690, 1012, 28, rng); L.tag('cupped hands with baby crabs')
        L.tag('the ranger'); fr.append(L)
    d = s.dur; s.frames([f'cr{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['the ranger'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]])

if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.15), 'Rain and the moon')
    b = new_layer(BGW, BGH, 'bg'); rainforest_bg(b, BGW, BGH, rng, FLOOR); forest_floor(b, BGW, FLOOR, BGH, rng); b.rect(0, 0, BGW, BGH, '#4A5A6A', alpha=0.3, rough=0); b.tag('rain-dark forest'); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1300, 700, 'board')
    m.rect(700, 40, 1260, 420, '#F2EEE4', grad=0.3, light=LT, rough=0); m.rect(690, 30, 1270, 50, '#6A5A3A', rough=0); m.tag('migration forecast board')
    for k in range(5): moon_phase(m, 760 + k * 110, 140, 40, [0.0, 0.25, 0.5, 0.75, 1.0][k])
    m.tag('moon phases'); m.rect(740, 240, 1220, 380, '#DCE8F0', rough=0); [m.rect(760 + k * 46, 380 - (k * 37 % 120) - 10, 790 + k * 46, 380, '#3A6AB0', rough=0) for k in range(10)]; m.tag('rainfall chart')
    m.rect(60, 300, 140, 600, '#F4F8FC', alpha=0.7, rough=0); m.rect(66, 460, 134, 596, '#5A9AD8', rough=0); [m.stroke([(60, 320 + k * 40), (90, 320 + k * 40)], '#2A2A2A', 3) for k in range(7)]; m.tag('rain gauge')
    m.rect(200, 500, 420, 640, '#3A3A3E', grad=0.3, light=LT, rough=0); m.rect(215, 515, 405, 600, '#5ACAE8', alpha=0.8, rough=0); m.tag('radio'); m.tag('raindrops on the board'); [m.ellipse(rng.uniform(700, 1260), rng.uniform(40, 420), 3, 5, '#FFFFFF', alpha=0.6) for _ in range(40)]
    s.layer('board', m, 'MID', 0.85, (-110, 1200))
    ranger_frames(s, ('neutral', 'neutral', 'talk'), (1, 0), (0, 520))
    g = new_layer(1300, 2200, 'fg'); [g.stroke([(x, y), (x - 6, y + 70)], '#E8F0F8', 3, alpha=0.6) for x, y in zip(rng.uniform(0, 1300, 120), rng.uniform(0, 2200, 120))]; g.tag('rain streaks, close')
    for (lx, ly, a) in ((40, 180, 0.5), (1260, 120, 2.6)):
        g.poly(ell_pts(lx, ly, 240, 70, a, 24), '#2E5A2E', grad=0.4, light=LT); g.stroke([(lx - np.cos(a) * 230, ly - np.sin(a) * 230), (lx + np.cos(a) * 230, ly + np.sin(a) * 230)], '#5A8A4A', 5); g.ellipse(lx + np.cos(a) * 200, ly + np.sin(a) * 200 + 60, 9, 13, '#DCEEF8', alpha=0.9)
    g.tag('dripping leaf, close'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=2)
    s.atmo = ATMO_RAIN; s.save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('pull', D['s05'], 1.3), 'Under the moon')
    b = new_layer(BGW, BGH, 'bg')
    for k in range(60): t = k / 59; b.rect(0, 1000 * k / 60, BGW, 1000 * (k + 1) / 60 + 4, mix('#0E1430', '#2A3A6A', t), rough=0, grad=0.0, mottle=0.0)
    for _ in range(260): b.ellipse(rng.uniform(0, BGW), rng.uniform(0, 900), rng.uniform(0.8, 2), rng.uniform(0.8, 2), '#FFFFFF', alpha=rng.uniform(0.4, 0.9))
    moon_phase(b, 950, 300, 70, 0.75); b.glow(950, 300, 200, '#F4EED8', 0.3); b.tag('starry sky'); b.tag('last-quarter moon')
    sea_night(b, BGW, 1000, 1500, rng, moon_x=950); terrace_coast(b, BGW, 1450, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'terrace'); terrace_coast(m, 1300, 200, 900, rng); crab_swarm(m, 0, 1300, 200, 800, 260, 14, 30, rng, col='#B8302A'); m.tag('crabs on the terraces'); m.tag('wet rock sheen'); [m.stroke([(rng.uniform(0, 1300), y), (rng.uniform(0, 1300), y)], '#8A9AC8', 2, alpha=0.3) for y in rng.uniform(200, 800, 12)]
    m.tag('rock pools'); [m.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(300, 800), 40, 10, 0, 12), '#3A4A7A', alpha=0.6) for _ in range(6)]; m.tag('sea spray')
    s.layer('terrace', m, 'MID', 0.7, (-110, 1050))
    p = new_layer(1300, 520, 'pandanus')
    for x in (60, 230, 1050, 1230): pandanus(p, x, 500, rng.uniform(300, 420), rng, dark=True)
    p.tag('pandanus silhouettes')
    for x in (420, 560, 760, 900): p.poly([(x - 14, 495), (x - 6, 470), (x + 4, 462), (x + 14, 470), (x + 12, 495)], '#E8E8F0', grad=0.3, light=LT); p.poly([(x + 4, 462), (x + 16, 458), (x + 6, 468)], '#8A9AB8'); p.poly(ell_pts(x - 2, 495, 18, 4, 0, 8), '#1A1A2A', alpha=0.5)
    p.tag('roosting boobies'); s.layer('pandanus', p, 'MID', 0.6, (-110, 960))
    s.layer('crab', hero_crab('crab', 0.3), 'HERO', 0.85, (240, 1300), path=[[0, 240, 1320], [D['s05'], 260, 1300]], bob=[3, 3.0])
    g = new_layer(1300, 500, 'fg'); g.poly([(0, 500), (0, 200), (300, 260), (500, 500)], '#2A2A3A', grad=0.3, light=LT); g.poly([(1300, 500), (1300, 180), (1000, 260), (900, 500)], '#2A2A3A', grad=0.3, light=LT); g.tag('rock, left'); g.tag('rock, right'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=4)
    s.atmo = ATMO_NIGHT; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('track', D['s06'], 0.3), 'Crab bridge')
    s.layer('bg', road_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'bridge'); crab_bridge(m, 650, 300, 700, 400, rng)
    crab_swarm(m, 320, 980, 230, 262, 40, 10, 14, rng); m.tag('crabs crossing the bridge')
    for x in (250, 1050): m.stroke([(x, 700), (x, 500)], '#6A6A70', 8); m.rect(x - 60, 440, x + 60, 510, '#F2C200', rough=0); m.tag('road closed signs')
    m.rect(500, 780, 800, 880, '#2A2A30', rough=0); m.rect(520, 800, 780, 870, '#141418', rough=0); m.tag('crab underpass grid'); crab_barrier(m, 0, 820, 500, 840, 50, rng); crab_barrier(m, 1300, 820, 800, 840, 50, rng)
    m.rect(900, 600, 1200, 720, '#E8E8E0', grad=0.3, light=LT, rough=0); m.rect(920, 620, 1000, 680, '#4A6A8A', rough=0); m.ellipse(940, 730, 24, 24, '#1A1A1A'); m.ellipse(1160, 730, 24, 24, '#1A1A1A'); m.tag('parked ranger ute')
    s.layer('bridge', m, 'MID', 0.7, (-110, 700))
    h = new_layer(300, 420, 'walker', krita=True)
    import figure2; from figure2 import grower2
    figure2.VEST, figure2.HAT, figure2.SHIRT, figure2.SASH, figure2.CORD, figure2.BASKET, figure2.HOLD = '#3A4A2A', '#4E5A3A', '#6A7A4A', '#2A2A30', '#4A4A3A', None, 'none'; figure2.OUTDOOR, figure2.HATWEAVE = True, False
    grower2(h, 150, 400, 360, np.random.default_rng(93)); figure2.VEST, figure2.HAT, figure2.SHIRT, figure2.SASH, figure2.CORD, figure2.BASKET, figure2.HOLD = '#2E2E3C', '#E0C98E', '#EFE6D4', '#B02A26', '#6A5038', 'grapes', 'grapes'; figure2.OUTDOOR, figure2.HATWEAVE = False, True
    h.tag('ranger'); s.layer('ranger', h, 'HERO', 0.8, (120, 1200), bob=[1, 0.6])
    g = new_layer(1300, 500, 'fg'); crab_swarm(g, 0, 1300, 300, 500, 30, 40, 70, rng); g.tag('crabs, close'); g.tag('road grit'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=5)
    s.atmo = ATMO_RAIN; s.save()

def shore_bg(name='bg', dawn=True):
    b = new_layer(BGW, BGH, name)
    keys = ['#1E2448', '#4A4A7A', '#A86A7A', '#F4A880'] if dawn else ['#4A8AD0', '#8AC0E8', '#CFE4F4', '#E8F4F8']
    for k in range(80): t = k / 79 * 3; i = min(int(t), 2); b.rect(0, 1000 * k / 80, BGW, 1000 * (k + 1) / 80 + 4, mix(keys[i], keys[i + 1], t - i), rough=0, grad=0.0, mottle=0.0)
    b.tag('pre-dawn sky' if dawn else 'morning sky'); b.tag('horizon glow')
    if dawn: moon_phase(b, 300, 260, 40, 0.75); b.tag('waning moon')
    else: b.tag('cumulus'); [b.poly(ell_pts(rng.uniform(0, BGW), rng.uniform(200, 700), 120, 40, 0, 14, 0.15, rng), '#FFFFFF', grad=0.4, light=LT) for _ in range(6)]
    for k in range(30): t = k / 29; b.rect(0, 1000 + 500 * k / 30, BGW, 1000 + 500 * (k + 1) / 30 + 4, mix('#3A4A7A' if dawn else '#1E6AB0', '#5A7AA8' if dawn else '#3CC0D0', t), rough=0, grad=0.0, mottle=0.0)
    for _ in range(120): x, y = rng.uniform(0, BGW), rng.uniform(1000, 1500); b.stroke([(x, y), (x + rng.uniform(10, 50), y)], '#F4C8A0' if dawn else '#FFFFFF', 1.5, alpha=0.4)
    b.tag('ocean'); terrace_coast(b, BGW, 1480, BGH, rng, night=dawn); return b

if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.2), 'Eggs into the waves')
    s.layer('bg', shore_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'waterline')
    m.poly([(-20, 300), (1320, 260), (1320, 900), (-20, 900)], '#4A4A5A', grad=0.4, light=LT, mottle=0.12); m.tag('shore platform')
    for k in range(4): y = 200 + k * 30; m.stroke([(x, y + np.sin(x / 80 + k) * 10) for x in np.linspace(-20, 1320, 30)], '#E8F0F8', 6 - k, alpha=0.7)
    crest = [(x, 205 + np.sin(x / 140) * 18) for x in np.linspace(-20, 1320, 60)]
    m.poly([(-20, 120)] + [(x, y - 40 - 25 * (0.5 + 0.5 * np.sin(x / 90))) for x, y in crest] + [(1320, 120)][::-1][:0] + crest[::-1], '#5A7AA8', grad=0.5, light=LT, alpha=0.9)   # wave face
    for x, y in crest[::2]: m.poly(ell_pts(x, y - 30, rng.uniform(26, 46), rng.uniform(12, 22), 0, 12, 0.3, rng), '#F4F0EC', alpha=rng.uniform(0.75, 0.95)); m.ellipse(x, y - 60, rng.uniform(6, 16), rng.uniform(4, 10), '#FFFFFF', alpha=0.6)   # breaking crest foam
    m.tag('breaking waves'); m.tag('foam'); m.tag('wave crest spray')
    for _ in range(14): x = rng.uniform(80, 1220); egg_cloud(m, x, 240 + rng.uniform(-20, 20), 40, rng); red_crab(m, x, 300, 40, rng, claws_up=0.8, gravid=True)
    m.tag('females releasing eggs'); m.tag('egg clouds'); crab_swarm(m, 0, 1300, 360, 880, 240, 16, 32, rng, col='#B8302A'); m.tag('crabs waiting'); m.tag('wet rock sheen')
    s.layer('waterline', m, 'MID', 0.7, (-110, 1000))
    w = new_layer(1300, 400, 'watchers')
    for x in (90, 150, 1120, 1190, 1240):
        hgt = rng.uniform(150, 175); w.poly([(x - 18, 380), (x - 20, 380 - hgt * 0.5), (x - 24, 380 - hgt * 0.78), (x + 24, 380 - hgt * 0.78), (x + 20, 380 - hgt * 0.5), (x + 18, 380)], '#1E1E30'); w.ellipse(x, 380 - hgt * 0.88, 15, 17, '#1E1E30')
        w.ellipse(x + 8, 380 - hgt * 0.9, 4, 4, '#FFF4C8'); w.stroke([(x + 10, 380 - hgt * 0.9), (x + 160 * (1 if x < 600 else -1), 380 + 20)], '#FFF4C8', 26, 2, alpha=0.18)   # headlamp beam
    w.poly([(-20, 380), (1320, 380), (1320, 400), (-20, 400)], '#2A2A3A'); w.tag('night watchers with headlamps'); s.layer('watchers', w, 'MID', 0.6, (-110, 1000))
    s.layer('crab', hero_crab('crab', 0.9, gravid=True), 'HERO', 0.85, (240, 1300), path=[[0, 240, 1320], [D['s07'], 260, 1300]], bob=[3, 3.0])
    g = new_layer(1300, 500, 'fg'); g.poly([(0, 500), (0, 200), (300, 260), (500, 500)], '#2A2A3A', grad=0.3, light=LT); g.poly([(1300, 500), (1300, 180), (1000, 260), (900, 500)], '#2A2A3A', grad=0.3, light=LT); g.tag('rock, left'); g.tag('rock, right'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=4)
    s.atmo = [dict(kind='dust', count=50, box=[0, 900, 1080, 1700], color='#FFFFFF', opacity=0.35), dict(kind='haze', y=900, height=300, color='#A86A7A', opacity=0.25)]; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('push', D['s08'], 1.2), 'Babies march home')
    s.layer('bg', shore_bg(dawn=False), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'beach')
    m.poly([(-20, 200), (1320, 180), (1320, 900), (-20, 900)], '#E8D8B0', grad=0.35, light=LT); m.tag('sand beach')
    for _ in range(1400): x, y = rng.uniform(0, 1300), rng.uniform(220, 900); s0 = 3 + 6 * (y - 220) / 680; mini_crab(m, x, y, s0, rng)
    m.tag('baby crabs'); m.tag('red carpet of juveniles'); m.stroke([(-20, 210), (1320, 190)], '#FFFFFF', 8, alpha=0.8); m.tag('surf line')
    for x in (100, 1200): m.poly(ell_pts(x, 300, 90, 40, 0, 14, 0.2, rng), '#B8B0A0', grad=0.4, light=LT); m.tag('limestone boulder')
    m.stroke([(600, 900), (700, 600)], '#C8B890', 10, alpha=0.4); m.tag('footprints'); m.poly(ell_pts(900, 500, 40, 14, 0.3, 12), '#5A4A3A'); m.tag('driftwood'); m.poly([(300, 450), (330, 440), (340, 460)], '#F4F0E8'); m.tag('shells')
    s.layer('beach', m, 'MID', 0.7, (-110, 1000))
    h = new_layer(600, 400, 'babies'); [red_crab(h, 80 + k * 110, 200 + (k % 2) * 60, 46, rng, claws_up=0.6, rot=rng.uniform(-0.3, 0.3)) for k in range(5)]; h.tag('juvenile crabs, close'); s.layer('babies', h, 'HERO', 0.85, (240, 1400), path=[[0, 240, 1440], [D['s08'], 240, 1380]])
    g = new_layer(1300, 500, 'fg'); g.poly([(-20, 180)] + [(x, 160 + 20 * np.sin(x / 200)) for x in np.linspace(0, 1300, 20)] + [(1320, 500), (-20, 500)], '#D8C8A0', grad=0.3, light=LT); [mini_crab(g, rng.uniform(0, 1300), rng.uniform(200, 500), rng.uniform(12, 20), rng) for _ in range(80)]; g.tag('sand, close'); g.tag('babies, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1420), blur=4)
    s.atmo = [dict(kind='birds', count=4, y=500), dict(kind='haze', y=1000, height=300, color='#DCEEF8', opacity=0.2)]; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'medium', [[0, 540, 960, 1.04], [D['s09'], 540, 940, 1.1]], 'In the hand')
    s.layer('bg', shore_bg(dawn=False), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1300, 1000, 'sand')
    m.poly([(-20, 150)] + [(x, 140 + 10 * np.sin(x / 150)) for x in np.linspace(0, 1300, 20)] + [(1320, 1000), (-20, 1000)], '#E8D8B0', grad=0.35, light=LT, mottle=0.1)
    [m.ellipse(x, 150 + rng.uniform(-6, 8), rng.uniform(12, 26), 4, '#FFFFFF', alpha=0.8) for x in rng.uniform(0, 1300, 60)]; m.tag('surf line')
    [mini_crab(m, rng.uniform(0, 1300), rng.uniform(180, 1000), rng.uniform(6, 14), rng) for _ in range(480)]; m.tag('baby crabs on sand')
    m.poly([(980, 300), (1180, 280), (1200, 300), (990, 322)], '#7A5A3A', grad=0.4, light=LT); [m.stroke([(1000 + k * 40, 300), (1010 + k * 40, 312)], '#5A4028', 2) for k in range(5)]; m.tag('driftwood')
    m.poly([(60, 330), (180, 320), (196, 440), (50, 450)], '#2E5A8A', grad=0.35, light=LT); m.poly([(70, 330), (120, 296), (176, 322)], '#24486E'); m.stroke([(90, 380), (170, 374)], '#1A2A3A', 3); m.tag('ranger kit bag')
    pandanus(m, 1240, 200, 260, rng); m.poly(ell_pts(700, 600, 60, 20, 0, 12), '#B8B0A0', grad=0.4, light=LT); m.tag('pebble')
    s.layer('sand', m, 'MID', 0.5, (-110, 1080))
    ranger_frames(s, ('smile', 'smile', 'talk'), (1, 0.4), (40, 560), hand_crabs=True)
    g = new_layer(1300, 700, 'fg'); g.poly([(-20, 360)] + [(x, 340 + 14 * np.sin(x / 160)) for x in np.linspace(0, 1300, 20)] + [(1320, 700), (-20, 700)], '#D8C8A0', grad=0.3, light=LT); [mini_crab(g, rng.uniform(0, 1300), rng.uniform(220, 640), rng.uniform(18, 30), rng) for _ in range(44)]; g.tag('babies, close'); g.tag('sand, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1420), blur=5)
    s.atmo = [dict(kind='birds', count=3, y=500), dict(kind='haze', y=1000, height=300, color='#DCEEF8', opacity=0.2)]; s.save()
