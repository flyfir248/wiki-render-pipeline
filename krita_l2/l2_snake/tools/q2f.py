"""Snake Island Short (2 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots Q2PROJ=<proj> python q2f.py [sids]"""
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
P = os.environ.get('Q2PROJ', '/home/user/q2proj')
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
rng = np.random.default_rng(202)


from env_snake import *
from env_snake import sky as ssky
from rig2 import figure
SEA_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.35), dict(kind='haze', y=820, height=260, color='#DDEEF6', opacity=0.25)]
FOREST_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#F4F0C0', opacity=0.35), dict(kind='shafts', x=700, angle=-12, count=4, color='#FFF6D0', opacity=0.18)]
SUNSET_AT = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFD8A0', opacity=0.3), dict(kind='haze', y=780, height=300, color='#FFB880', opacity=0.25)]


def ocean_bg(mode='day', horizon=1000, isl=(760, 1010, 640, 420), mainland_=False, chop=1.0, lighthouse=True):
    b = new_layer(BGW, BGH, 'bg'); ssky(b, BGW, horizon + 10, rng, mode)
    if mainland_: mainland(b, BGW, horizon, rng)
    sea(b, BGW, horizon, BGH, rng, 'sunset' if mode == 'sunset' else 'day', chop)
    if isl: island(b, *isl, rng, lighthouse=lighthouse, mode='sunset' if mode == 'sunset' else 'day')
    return b


def gulls(L, r, n, box, col='#2A2A30', tag='brown boobies overhead'):
    for _ in range(n):
        x, y = r.uniform(box[0], box[2]), r.uniform(box[1], box[3]); s = r.uniform(10, 22)
        L.stroke([(x - s, y + s * 0.2), (x - s * 0.4, y - s * 0.3), (x, y), (x + s * 0.4, y - s * 0.3), (x + s, y + s * 0.2)], col, s * 0.18, s * 0.08)
        L.ellipse(x, y + s * 0.05, s * 0.12, s * 0.08, '#F4F2EC', alpha=0.8)
    L.tag(tag)


def trawler(L, x, base, s, r):
    k = s / 100
    L.poly([(x - 90 * k, base - 30 * k), (x + 100 * k, base - 34 * k), (x + 80 * k, base), (x - 80 * k, base)], '#C9502C', grad=0.4, light=LT, smooth=False)
    L.stroke([(x - 88 * k, base - 22 * k), (x + 96 * k, base - 25 * k)], '#F4F2EC', 4 * k)
    L.rect(x - 20 * k, base - 70 * k, x + 30 * k, base - 32 * k, '#F4F2EC', grad=0.3, light=LT, rough=0); L.rect(x - 12 * k, base - 62 * k, x + 22 * k, base - 52 * k, '#2A3A4A', rough=0)
    L.stroke([(x - 60 * k, base - 32 * k), (x - 60 * k, base - 130 * k), (x + 90 * k, base - 34 * k)], '#4A4A50', 2.5 * k); L.stroke([(x - 60 * k, base - 120 * k), (x - 120 * k, base - 50 * k)], '#4A4A50', 2 * k)
    L.tag('fishing trawler')


def sea_mid(name='seamid', seed=3, mode='day', boat=True):
    r = np.random.default_rng(seed); m = new_layer(1300, 700, name)
    buoy(m, 1060, 520, 110)
    if boat: trawler(m, 260, 300, 90, r)
    for _ in range(7): cx, cy = r.uniform(400, 900), r.uniform(420, 640); m.poly(ell_pts(cx, cy, r.uniform(30, 60), r.uniform(6, 12), 0, 10, 0.4, r), '#A88A3A' if mode == 'day' else '#7A5A3A', alpha=0.85); [m.ellipse(cx + r.uniform(-30, 30), cy + r.uniform(-5, 5), 4, 4, '#D8B058') for _ in range(5)]
    m.tag('sargassum rafts')
    gulls(m, r, 6, (100, 40, 1200, 220), '#3A2E2A' if mode == 'day' else '#2A1E2A')
    m.poly(ell_pts(820, 250, 26, 8, 0, 10), '#F4FAFF', alpha=0.85); m.stroke([(820, 250), (812, 200), (826, 180)], '#F4FAFF', 6, 2, alpha=0.8); m.tag('gannet diving splash')
    m.poly([(540, 560), (700, 548), (706, 562), (546, 574)], '#7A5A3A', grad=0.4, light=LT); m.stroke([(600, 552), (590, 530)], '#6A4A2E', 4); m.tag('drifting log')
    for x in (180, 240): m.poly([(x, 470), (x + 16, 436), (x + 34, 470)], '#3A4A5A', grad=0.4, light=LT); m.stroke([(x - 20, 472), (x + 54, 472)], '#F4FAFF', 3, alpha=0.7)
    m.tag('dolphin fins')
    for _ in range(14): x, y = r.uniform(0, 1300), r.uniform(320, 700); m.stroke([(x, y), (x + r.uniform(40, 120), y + r.uniform(-4, 4))], '#F4FAFF', r.uniform(2, 5), alpha=0.7)
    m.tag('foam streaks')
    return m


def spray_fg(name='fg', seed=5, mode='day'):
    r = np.random.default_rng(seed); g = new_layer(1300, 900, name); c0 = '#2A6A98' if mode == 'day' else '#5A4A6A'
    crest = [(x, 420 + 90 * np.sin(x / 210 + 0.6) + 30 * np.sin(x / 70)) for x in np.linspace(-20, 1320, 40)]
    g.poly(crest + [(1320, 900), (-20, 900)], c0, grad=0.5, light=LT); g.poly([(x, y + 30) for x, y in crest] + [(1320, 900), (-20, 900)], shade(c0, 0.3), alpha=0.6)
    for x, y in crest[::2]: g.poly(ell_pts(x, y, r.uniform(20, 50), r.uniform(10, 20), 0, 10, 0.4, r), '#F4FAFF', alpha=0.85)
    g.tag('wave crest, close')
    for _ in range(80): g.ellipse(r.uniform(0, 1300), r.uniform(150, 450), r.uniform(2, 7), r.uniform(2, 7), '#F4FAFF', alpha=r.uniform(0.4, 0.9))
    g.tag('spray, close')
    return g


def boat_hero(name, sailors=1, s=200, facing=1, seed=1, wake=True, poses=('stand', 'binos')):
    L = new_layer(1100, 700, name, krita=True); r = np.random.default_rng(seed)
    patrol_boat(L, 550, 560, s, r, facing=facing, wake=wake); k = s / 100
    for j in range(sailors):
        x = 550 + (150 + j * 60) * k * facing * (0.5 if j else 1); y = 560 - 42 * k
        figure(L, x, y, 70 * k, 'sailor', poses[j % len(poses)], facing=facing, view='34', look=(facing, 0), hold='binoculars' if poses[j % len(poses)] == 'binos' else None, rng=np.random.default_rng(seed + j))
    L.tag('Brazilian Navy patrol boat with sailors'); return L


def palm(L, x, base, h, r, lean=0.15):
    top = (x + h * lean, base - h)
    L.stroke([(x, base), (x + h * lean * 0.3, base - h * 0.5), top], '#8A7258', h * 0.06, h * 0.035)
    for k in range(9): L.stroke([(x + h * lean * 0.3 + 3, base - h * (0.1 + k * 0.09)), (x + h * lean * 0.3 + h * 0.03, base - h * (0.1 + k * 0.09) - 4)], '#6A5A48', 3)
    for j in range(9):
        a = -np.pi / 2 + (j - 4) * 0.42; tip = (top[0] + np.cos(a) * h * 0.42, top[1] + np.sin(a) * h * 0.3 + h * 0.12 * abs(np.sin(j)))
        L.stroke([top, ((top[0] + tip[0]) / 2, (top[1] + tip[1]) / 2 - h * 0.05), tip], '#3A7A3A' if j % 2 else '#4A8A3A', h * 0.04, 2)
        for t in np.linspace(0.2, 0.9, 7): px, py = top[0] + (tip[0] - top[0]) * t, top[1] + (tip[1] - top[1]) * t - h * 0.04 * np.sin(np.pi * t); L.stroke([(px, py), (px + 6, py + h * 0.05)], '#2E6A2E', 2)
    for d in (-1, 1): L.ellipse(top[0] + d * 8, top[1] + 10, 9, 9, '#8A6A2A')
    L.tag('coconut palm')


def forest_bg(name='bg', seed=7):
    b = new_layer(BGW, BGH, name); atlantic_forest_bg(b, BGW, BGH, np.random.default_rng(seed)); return b


def orchid(L, x, y, s, r):
    for j in range(3):
        cx, cy = x + j * s * 0.9, y + j * s * 0.3
        for a in np.linspace(0, 2 * np.pi, 5, endpoint=False): L.poly(ell_pts(cx + np.cos(a) * s * 0.3, cy + np.sin(a) * s * 0.3, s * 0.3, s * 0.14, a, 10), '#F4E8F0', grad=0.3, light=LT)
        L.poly(ell_pts(cx, cy + s * 0.1, s * 0.16, s * 0.2, 0, 10), '#C84A8A', grad=0.4, light=LT); L.ellipse(cx, cy - s * 0.02, s * 0.05, s * 0.05, '#F2D060')
    L.tag('wild orchids')


def coil_path(cx, cy, R, turns=1.6, sq=0.42):
    pts = []
    for t in np.linspace(0, turns * 2 * np.pi, int(turns * 14)):
        rr = R * (1 - 0.55 * t / (turns * 2 * np.pi)); pts.append((cx + np.cos(t + 2.4) * rr, cy + np.sin(t + 2.4) * rr * sq))
    pts += [(cx + R * 0.15, cy - R * 0.18), (cx + R * 0.45, cy - R * 0.3)]
    return pts


def snake_frames(s, names, path, w, pos, sched, kind='HERO', tag='golden lancehead', size=(1100, 800), extra=None, tongues=(0, 1.0, 0), blinks=(0, 0, 1), seed=4):
    Ls = []
    for k, nm in enumerate(names):
        L = new_layer(*size, nm, krita=True)
        if extra: extra(L, k)
        lancehead(L, path, w, np.random.default_rng(seed), tongue=tongues[k], blink=bool(blinks[k])); L.tag(tag); Ls.append(L)
    s.frames(names, Ls, kind, 0.85, pos, [tag], schedule=sched)


def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Annie', props=None, blinks=(1,)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k in blinks else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])


# ---------------------------------------------------------------- shots
if want('s01'):
    d = D['s01']; s = Shot('s01', d, 'wide', [[0, 540, 1000, 1.06], [d, 560, 950, 1.0]], '33 km off Brazil'); rng = np.random.default_rng(11)
    s.layer('bg', ocean_bg('day', 1000, (820, 1012, 520, 330)), 'BG', 0.3, BGP)
    s.layer('seamid', sea_mid(), 'MID', 0.65, (-110, 1060))
    s.layer('boat', boat_hero('boat', 2, 180, 1, poses=('binos', 'stand')), 'HERO', 0.85, (-40, 1000), ['patrol boat with a sailor watching the island'])
    s.layer('fg', spray_fg(), 'FG', 1.3, (-120, 1240), blur=4)
    s.atmo = SEA_AT; s.save()

if want('s02'):
    d = D['s02']; s = Shot('s02', d, 'wide', cam('push', d, 1.2), 'Itanhaém beach, São Paulo'); rng = np.random.default_rng(22)
    b = ocean_bg('day', 1100, (1040, 1108, 240, 150), chop=0.8); beach(b, BGW, 1560, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'beach'); r = np.random.default_rng(3)
    palm(m, 80, 620, 560, r, 0.2); palm(m, 1220, 600, 480, r, -0.15)
    m.poly([(420, 560), (640, 548), (660, 580), (430, 590)], '#E8C060', grad=0.4, light=LT); m.stroke([(440, 556), (640, 546)], '#C9502C', 5); m.stroke([(520, 552), (530, 400)], '#6A4A2E', 5); m.poly([(530, 400), (600, 470), (532, 520)], '#F4F2EC', grad=0.3, light=LT); m.tag('beached jangada raft')
    m.stroke([(860, 640), (860, 470)], '#E8E2D4', 5); m.poly([(760, 480), (960, 480), (860, 430)], '#C9302C', grad=0.3, light=LT); [m.stroke([(860, 430), (x, 480)], '#F4F2EC', 2) for x in (800, 920)]; m.tag('beach umbrella')
    for x in (980, 1010): m.stroke([(x, 640), (x + 60, 420)], '#3A3A40', 3); m.stroke([(x + 60, 420), (x + 80, 640)], '#E8E8E8', 1, alpha=0.6)
    m.tag('fishing rods in the sand')
    m.rect(1080, 520, 1200, 600, '#F4E8D0', grad=0.3, light=LT, rough=0); m.poly([(1070, 520), (1210, 520), (1180, 480), (1100, 480)], '#3A8A6A'); m.rect(1100, 540, 1180, 560, '#2A6A9A', rough=0); m.tag('beach kiosk')
    for x in (300, 340, 700): m.poly(ell_pts(x, 650, 10, 6, 0, 8), '#8A7A6A'); m.stroke([(x, 656), (x, 668)], '#3A3A30', 2); m.stroke([(x + 8, 646), (x + 16, 648)], '#2A2A2A', 2)
    m.tag('sandpipers')
    for k in range(9): m.poly(ell_pts(160 + k * 42, 670 - k * 4, 8, 4, 0.3, 8), '#D8C8A0')
    m.tag('footprints'); m.poly([(200, 690), (330, 680), (334, 690), (206, 698)], '#9A7A5A', grad=0.3, light=LT); m.tag('driftwood')
    s.layer('beach', m, 'MID', 0.65, (-110, 1140))
    L = new_layer(900, 900, 'bia', krita=True); figure(L, 420, 870, 700, 'bia', 'binos', facing=1, view='34', look=(1, -0.1), hold='binoculars', rng=np.random.default_rng(2))
    L.rect(130, 760, 250, 870, '#5A6A3A', grad=0.4, light=LT, rough=0); L.stroke([(150, 760), (160, 720), (220, 720), (230, 760)], '#3A4A2A', 6); L.tag('field backpack'); L.tag('Bia, herpetologist, scanning the horizon')
    s.layer('bia', L, 'HERO', 0.85, (60, 960), ['Bia watching the island from the mainland'])
    g = new_layer(1300, 900, 'fg'); r = np.random.default_rng(9); g.poly([(-20, 900), (-20, 640)] + [(x, 610 + 30 * np.sin(x / 200)) for x in np.linspace(0, 1300, 20)] + [(1320, 900)], '#E8D4A8', grad=0.3, light=LT, mottle=0.1); g.tag('dune, close')
    for _ in range(40): x = r.uniform(900, 1300); g.stroke([(x, 640), (x + r.uniform(-40, 40), r.uniform(380, 520))], r.choice(['#8AA050', '#6A8A3A']), 6, 1)
    g.tag('dune grass, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1200), blur=4)
    s.atmo = SEA_AT; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'wide', cam('push', d, 1.1), 'Queimada Grande'); rng = np.random.default_rng(33)
    s.layer('bg', ocean_bg('day', 1200, (560, 1220, 1400, 900)), 'BG', 0.3, BGP)
    s.layer('seamid', sea_mid('seamid', 8), 'MID', 0.65, (-110, 1150))
    s.layer('boat', boat_hero('boat', 2, 210, -1, seed=3, poses=('stand', 'point')), 'HERO', 0.85, (0, 1130), ['patrol boat holding off the island'])
    s.layer('fg', spray_fg('fg', 6), 'FG', 1.3, (-120, 1320), blur=5)
    s.atmo = SEA_AT; s.save()

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'medium', cam('push', d, 1.3), 'The golden lancehead'); rng = np.random.default_rng(44)
    s.layer('bg', forest_bg(), 'BG', 0.3, BGP, blur=5)
    m = new_layer(1150, 1100, 'branchmid'); r = np.random.default_rng(4)
    fork_trunk(m, 1090, 1100, -100, 110, r); bromeliad(m, 980, 380, 170, r); bromeliad(m, 1080, 760, 130, r, flower='#F2A030'); orchid(m, 820, 560, 60, r)
    for x in (960, 1010, 1060): m.stroke([(x, 300), (x + 10, 470), (x - 6, 600)], '#8AAA7A', 7, 2, alpha=0.85)
    m.tag('hanging moss'); [m.ellipse(r.uniform(990, 1100), r.uniform(0, 1100), 12, 8, r.choice(['#B8C890', '#D8D8B0'])) for _ in range(24)]; m.tag('lichen on the bark')
    m.stroke([(60, 0), (90, 500), (40, 1100)], '#5A6A3A', 10, 5); m.tag('liana'); big_leaves(m, 80, 1100, 260, r, 7); m.tag('philodendron leaves')
    s.layer('branchmid', m, 'MID', 0.7, (-40, 820))
    path = [(-60, 660), (120, 580), (300, 660), (480, 590), (620, 500), (740, 450)]
    def br(L, k): branch(L, -40, 700, 1120, 560, 70, np.random.default_rng(6)); L.tag('the snake\'s branch')
    snake_frames(s, ['sn0', 'sn1', 'sn2'], path, 100, (-10, 700), [[0, 0], [d * 0.35, 1], [d * 0.5, 0], [d * 0.75, 2], [d * 0.82, 0]], extra=br, size=(1100, 800))
    g = new_layer(1300, 600, 'fg'); r = np.random.default_rng(12)
    for _ in range(9): a = r.uniform(-2.4, -0.6); x, y = r.uniform(0, 1300), r.uniform(300, 600); g.poly(ell_pts(x, y, 140, 50, a, 12), r.choice(['#2E6A2E', '#3A7A3A']), grad=0.4, light=LT)
    g.tag('leaves, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=6)
    s.atmo = FOREST_AT; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 1000, 1.08]], 'Found nowhere else'); rng = np.random.default_rng(55)
    s.layer('bg', forest_bg(), 'BG', 0.3, BGP, blur=2)
    m = new_layer(1300, 800, 'floor'); r = np.random.default_rng(5)
    forest_floor(m, 1300, 300, 800, r); tree_trunk(m, 120, 420, 420, 70, r); bromeliad(m, 420, 420, 160, r); bromeliad(m, 1150, 460, 130, r, flower='#F2A030'); ferns(m, 900, 430, 200, r); orchid(m, 1050, 120, 30, r)
    for x in (600, 680): m.poly(ell_pts(x, 360, 18, 12, 0, 10), '#C8A060', grad=0.3, light=LT); m.poly(ell_pts(x, 352, 22, 8, 0, 10), '#8A3A2A', grad=0.3, light=LT); m.stroke([(x, 360), (x, 380)], '#E8DCC0', 5)
    m.tag('mushrooms')
    s.layer('floor', m, 'MID', 0.65, (-110, 1000))
    def rock(L, k): boulder(L, 520, 700, 320, np.random.default_rng(2)); L.tag('granite boulder')
    snake_frames(s, ['co0', 'co1', 'co2'], coil_path(520, 570, 200, 2.0), 52, (20, 900), [[0, 0], [d * 0.4, 1], [d * 0.55, 0], [d * 0.8, 2], [d * 0.86, 0]], extra=rock, size=(1100, 900), tag='golden lancehead coiled on a rock')
    g = new_layer(1300, 900, 'fg'); r = np.random.default_rng(13); ferns(g, 120, 900, 420, r); ferns(g, 1200, 900, 380, r); g.tag('ferns, close')
    for _ in range(30): g.poly(ell_pts(r.uniform(0, 1300), r.uniform(700, 900), 30, 12, r.uniform(0, 3), 8), r.choice(['#8A6A3A', '#A8804A']), alpha=0.9)
    g.tag('leaf litter, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1240), blur=4)
    s.atmo = FOREST_AT; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'wide', [[0, 540, 960, 1.04], [d, 540, 960, 1.0]], 'The sea rises, 11,000 years ago'); rng = np.random.default_rng(66)
    b = new_layer(BGW, BGH, 'bg'); ssky(b, BGW, 1000, rng, 'ice'); mainland(b, BGW, 1010, rng); b.rect(0, 1000, BGW, BGH, '#8AA868', rough=0, grad=0.3, light=LT); b.tag('Ice Age coastal plain'); [crown(b, rng.uniform(0, BGW), rng.uniform(1010, 1060), rng.uniform(14, 26), '#4A7A40', rng, 5, haze=0.4) for _ in range(30)]; b.tag('distant woods')
    for k in range(3): b.poly([(k * 450 - 50, 1000), (k * 450 + 150, 880), (k * 450 + 230, 900), (k * 450 + 420, 1000)], '#E8EEF4', alpha=0.5)
    b.tag('snow on the far ridges'); s.layer('bg', b, 'BG', 0.3, BGP)
    Ls = []
    for k, lv in enumerate((0.0, 0.5, 1.0)):
        L = new_layer(1300, 1100, f'lb{k}'); r = np.random.default_rng(6)
        L.rect(-20, -20, 1320, 1100, '#7A9A5A', grad=0.3, light=LT, rough=0, mottle=0.1)
        L.stroke([(1320, 260), (900, 330), (700, 420), (560, 600), (420, 800), (300, 1100)], '#5A9AC8', 26, 10, alpha=0.9); L.tag('river across the plain')
        for _ in range(60): yy = r.uniform(40, 1050); crown(L, r.uniform(0, 1300), yy, 18 + yy * 0.05, '#3A7A3A', r, 6, haze=0.3 * (1 - yy / 1100))
        L.tag('lowland forest')
        island(L, 860, 640, 700, 470, r, lighthouse=False, birds=False, surf=lv > 0.8)
        wl = [1120, 760, 600][k]
        if wl < 1100:
            L.rect(-20, wl, 1320, 1100, SEA, grad=0.35, light=LT, rough=0, alpha=0.92)
            for _ in range(40): x, y = r.uniform(0, 1300), r.uniform(wl + 20, 1100); L.stroke([(x, y), (x + r.uniform(30, 90), y)], light(SEA, 0.3), 3, alpha=0.6)
            L.stroke([(x, wl + 5 * np.sin(x / 45)) for x in np.linspace(-20, 1320, 50)], '#F4FAFF', 6, alpha=0.9); L.tag('rising sea')
        L.tag('the island still joined to the mainland' if k == 0 else 'the land bridge drowning'); Ls.append(L)
    s.frames(['lb0', 'lb1', 'lb2'], Ls, 'HERO', 0.6, (-110, 820), ['sea level rising around Queimada Grande'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    m = new_layer(1300, 1100, 'bluff'); r = np.random.default_rng(16)
    m.poly([(-20, 1100), (-20, 260), (140, 240), (300, 300), (400, 460), (440, 700), (430, 1100)], '#6A8A4A', grad=0.45, light=LT, mottle=0.15); m.stroke([(-20, 262), (140, 242), (300, 302), (400, 462), (440, 702), (430, 1100)], light('#6A8A4A', 0.3), 5, alpha=0.7); m.tag('mainland hillside')
    for x, y in ((50, 260), (190, 262), (320, 330)):
        m.stroke([(x, y), (x, y - 360)], '#5A4A38', 12, 6)
        for j in range(6): m.stroke([(x - 95 + j * 9, y - 170 - j * 40), (x, y - 196 - j * 40), (x + 95 - j * 9, y - 170 - j * 40)], '#2E5A34', 18, 8); m.stroke([(x - 80 + j * 9, y - 176 - j * 40), (x, y - 200 - j * 40)], '#4A7A40', 6, 3, alpha=0.8)
    m.tag('araucaria pines')
    for x, y in ((120, 330), (220, 350)): m.poly(ell_pts(x, y, 30, 16, 0, 10), '#8A6A48', grad=0.3, light=LT); m.stroke([(x + 22, y - 8), (x + 38, y - 32)], '#8A6A48', 7); m.ellipse(x + 40, y - 34, 10, 7, '#8A6A48'); m.stroke([(x + 40, y - 40), (x + 34, y - 56)], '#5A4A38', 2); [m.stroke([(x + dx, y + 10), (x + dx, y + 34)], '#5A4A38', 3) for dx in (-16, 16)]
    m.tag('grazing deer'); gulls(m, r, 8, (500, 40, 1250, 220), tag='seabird flock')
    for x in r.uniform(0, 420, 60): y = r.uniform(380, 1000); m.stroke([(x, y), (x + 6, y - 40)], '#8AA050', 4)
    m.tag('tall grass'); boulder(m, 260, 560, 70, r); m.tag('boulder'); [m.ellipse(r.uniform(0, 400), r.uniform(400, 900), 6, 6, r.choice(['#F2D060', '#E8E2F4'])) for _ in range(30)]; m.tag('wildflowers')
    m.stroke([(60, 1100), (120, 800), (90, 600), (160, 400)], '#A89060', 12, 6, alpha=0.7); m.tag('game trail')
    s.layer('bluff', m, 'MID', 0.65, (-110, 700))
    g = new_layer(1300, 700, 'fg'); r = np.random.default_rng(26); g.poly([(-20, 700), (-20, 380), (300, 340), (480, 420), (520, 700)], GRANITE, grad=0.5, light=LT, mottle=0.2); g.tag('granite outcrop, close')
    [g.stroke([(x, 700), (x + r.uniform(-30, 30), r.uniform(360, 480))], '#7A9A4A', 6, 1) for x in r.uniform(0, 500, 40)]; g.tag('grass, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1420), blur=4)
    s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.3), dict(kind='haze', y=900, height=300, color='#E8EEF4', opacity=0.3)]; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'wide', cam('pan', d, 0.5), 'Migrant birds rest here'); rng = np.random.default_rng(77)
    b = forest_bg(); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'canopy'); r = np.random.default_rng(7)
    branch(m, -20, 300, 700, 260, 30, r); branch(m, 600, 520, 1320, 460, 34, r); bromeliad(m, 200, 290, 120, r); orchid(m, 1000, 400, 30, r)
    for (x, y, c) in ((300, 230, '#8A6A4A'), (420, 226, '#6A7A8A'), (900, 440, '#8A6A4A'), (1080, 430, '#A8804A')): songbird(m, x, y, 62, r, col=c)
    for x in (100, 1200): m.stroke([(x, 0), (x + 20, 400), (x - 10, 800)], '#5A6A3A', 8, 4)
    m.tag('lianas'); [m.ellipse(r.uniform(0, 1300), r.uniform(560, 800), 14, 10, '#E85A8A') for _ in range(12)]; m.tag('fallen flowers'); big_leaves(m, 650, 800, 260, r, 8); m.tag('understory leaves')
    s.layer('canopy', m, 'MID', 0.65, (-110, 760))
    Ls = []
    for k in range(3):
        L = new_layer(1100, 900, f'wait{k}', krita=True); r = np.random.default_rng(17)
        branch(L, -20, 640, 1120, 600, 50, r)
        lancehead(L, [(100, 640), (300, 610), (480, 650), (650, 600), (760, 560)], 48, np.random.default_rng(4), tongue=1.0 if k == 1 else 0.0)
        bx, by = [(1000, 200), (850, 420), (900, 560)][k]; songbird(L, bx, by, 90, r, pose='fly' if k < 2 else 'perch', facing=-1)
        L.tag('a songbird lands near a waiting lancehead'); Ls.append(L)
    s.frames(['wait0', 'wait1', 'wait2'], Ls, 'HERO', 0.85, (-10, 980), ['songbird landing, lancehead waiting'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.6, 2]])
    g = new_layer(1300, 700, 'fg'); r = np.random.default_rng(27)
    for _ in range(10): a = r.uniform(-2.4, -0.6); g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 700), 150, 55, a, 12), r.choice(['#2E6A2E', '#3A7A3A']), grad=0.4, light=LT)
    g.tag('leaves, close'); bromeliad(g, 1150, 650, 260, r); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=5)
    s.atmo = FOREST_AT; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'medium', cam('push', d, 1.3), 'Hunting from the branches'); rng = np.random.default_rng(88)
    s.layer('bg', forest_bg(), 'BG', 0.3, BGP, blur=5)
    m = new_layer(1150, 700, 'mid'); r = np.random.default_rng(8); branch(m, 300, 200, 1170, 160, 26, r); bromeliad(m, 1000, 200, 100, r); orchid(m, 200, 300, 34, r)
    m.stroke([(80, 0), (100, 700)], '#5A6A3A', 8, 4); m.tag('liana'); [m.ellipse(r.uniform(300, 1100), r.uniform(180, 200), 8, 5, '#D8D8B0') for _ in range(14)]; m.tag('lichen'); m.stroke([(600, 200), (610, 330), (596, 420)], '#8AAA7A', 6, 2, alpha=0.8); m.tag('hanging moss')
    s.layer('mid', m, 'MID', 0.7, (-40, 900))
    Ls = []
    for k in range(3):
        L = new_layer(1100, 1000, f'hunt{k}', krita=True); r = np.random.default_rng(18)
        branch(L, -20, 760, 1120, 700, 60, r)
        lancehead(L, [(60, 760), (260, 730), (420, 770), (560, 700), (640, 620)], 66, np.random.default_rng(4), tongue=[0.0, 1.0, 0.4][k], blink=k == 2)
        if k < 2: songbird(L, 900, 640 - k * 60, 100, r, pose='perch' if k == 0 else 'fly', facing=-1)
        else: songbird(L, 1000, 240, 90, r, pose='fly', facing=1)
        L.tag('the songbird escapes this time'); Ls.append(L)
    s.frames(['hunt0', 'hunt1', 'hunt2'], Ls, 'HERO', 0.85, (-10, 780), ['lancehead and songbird, bird flies off'], schedule=[[0, 0], [d * 0.45, 1], [d * 0.62, 2]])
    g = new_layer(1300, 600, 'fg'); r = np.random.default_rng(28)
    for _ in range(9): a = r.uniform(-2.4, -0.6); g.poly(ell_pts(r.uniform(0, 1300), r.uniform(300, 600), 140, 50, a, 12), r.choice(['#2E6A2E', '#3A7A3A']), grad=0.4, light=LT)
    g.tag('leaves, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=6)
    s.atmo = FOREST_AT; s.save()


def lighthouse_big(L, x, base, h, r):
    w = h * 0.16
    L.poly([(x - w, base), (x - w * 0.7, base - h), (x + w * 0.7, base - h), (x + w, base)], '#F4F2EC', grad=0.45, light=LT, smooth=False)
    for k in range(3): yb = base - h * (0.25 + k * 0.25); L.poly([(x - w * (0.97 - k * 0.08), yb), (x + w * (0.97 - k * 0.08), yb), (x + w * (0.93 - k * 0.08), yb - h * 0.06), (x - w * (0.93 - k * 0.08), yb - h * 0.06)], '#C9302C', grad=0.3, light=LT, smooth=False)
    for k in range(3): L.rect(x - w * 0.12, base - h * (0.18 + k * 0.25), x + w * 0.12, base - h * (0.12 + k * 0.25), '#2A3A4A', rough=0)
    L.rect(x - w * 0.95, base - h - h * 0.04, x + w * 0.95, base - h, '#2A2A30', rough=0); [L.stroke([(x - w * 0.95 + j * w * 0.38, base - h - h * 0.04), (x - w * 0.95 + j * w * 0.38, base - h - h * 0.1)], '#2A2A30', 3) for j in range(6)]
    L.rect(x - w * 0.55, base - h * 1.22, x + w * 0.55, base - h * 1.04, '#FFE6A0', grad=0.3, light=LT, rough=0); [L.stroke([(x - w * 0.55 + j * w * 0.37, base - h * 1.22), (x - w * 0.55 + j * w * 0.37, base - h * 1.04)], '#2A2A30', 2) for j in range(4)]
    L.poly([(x - w * 0.7, base - h * 1.22), (x + w * 0.7, base - h * 1.22), (x, base - h * 1.34)], '#C9302C', grad=0.3, light=LT); L.stroke([(x, base - h * 1.34), (x, base - h * 1.4)], '#2A2A30', 3)
    L.glow(x, base - h * 1.13, h * 0.4, '#FFE6A0', 0.35); L.tag('1909 lighthouse')


if want('s09'):
    d = D['s09']; s = Shot('s09', d, 'wide', cam('push', d, 1.1), 'The last keepers leave'); rng = np.random.default_rng(99)
    b = new_layer(BGW, BGH, 'bg'); ssky(b, BGW, 1250, rng, 'haze'); mainland(b, BGW, 1250, rng); sea(b, BGW, 1250, BGH, rng)
    b.poly([(-20, BGH), (-20, 1560), (300, 1480), (700, 1450), (1000, 1500), (1340, 1620), (1340, BGH)], '#8AA050', grad=0.4, light=LT, mottle=0.15); b.tag('island summit ridge')
    for _ in range(14): crown(b, rng.uniform(900, 1320), rng.uniform(1480, 1600), rng.uniform(40, 70), '#2E7A3A', rng, 6)
    b.tag('forest on the ridge'); lighthouse_big(b, 640, 1490, 500, rng); gulls(b, rng, 8, (100, 300, 1200, 800), tag='frigatebirds'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'station'); r = np.random.default_rng(9)
    m.poly([(-20, 1000), (-20, 300), (400, 250), (900, 270), (1320, 330), (1320, 1000)], '#7A9A4A', grad=0.35, light=LT, mottle=0.15); m.tag('grassy summit')
    m.rect(60, 120, 360, 300, '#E8E2D4', grad=0.35, light=LT, rough=0); m.poly([(40, 120), (380, 120), (210, 40)], '#A8503A', grad=0.3, light=LT); [m.rect(x, 170, x + 50, 230, '#2A3A4A', rough=0) for x in (100, 260)]; m.rect(180, 200, 220, 300, '#5A3A2A', rough=0); m.rect(300, 60, 330, 110, '#8A7A6A', rough=0); m.tag("keeper's cottage")
    for k in range(9): x = 560 + k * 60; m.poly(ell_pts(x, 330 + k * 60, 40, 14, 0, 10), '#B8AA9A', grad=0.3, light=LT)
    m.tag('stone path down to the landing'); [m.rect(x, 250, x + 40, 300, '#5A6A4A', grad=0.3, light=LT, rough=0) for x in (400, 450)]; m.tag('kerosene drums')
    m.stroke([(1180, 340), (1180, 60)], '#E8E2D4', 5); m.rect(1180, 60, 1260, 110, '#2E9A4A', rough=0); m.poly([(1220, 66), (1250, 85), (1220, 104), (1190, 85)], '#F2D040'); m.tag('flagpole')
    m.poly([(900, 360), (1010, 360), (990, 400), (920, 400)], '#6A4A2E', grad=0.3, light=LT); m.stroke([(1010, 380), (1060, 360)], '#5A4028', 6); m.ellipse(905, 402, 16, 16, '#3A2A1E'); m.tag('wheelbarrow')
    m.rect(800, 280, 880, 330, '#8A6A48', grad=0.3, light=LT, rough=0); m.tag('crates of supplies'); m.stroke([(360, 150), (520, 160)], '#E8E2D4', 2); [m.rect(x, 158, x + 22, 190, c, rough=0) for x, c in ((400, '#F4F2EC'), (450, '#7AA0C8'))]; m.tag('washing line')
    boulder(m, 1100, 520, 90, r); m.stroke([(-20, 380), (500, 360)], '#B8AA9A', 10); [m.stroke([(x, 360), (x, 400)], '#B8AA9A', 8) for x in range(0, 500, 80)]; m.tag('low stone wall')
    s.layer('station', m, 'MID', 0.65, (-110, 1000))
    Ls = []
    for k, p in enumerate(('walk_a', 'walk_b')):
        L = new_layer(700, 900, f'keep{k}', krita=True); figure(L, 350, 870, 600, 'keeper1920', p, facing=1, view='34', expr='neutral', look=(1, 0.1), hold='case', rng=np.random.default_rng(1))
        L.tag('the lighthouse keeper leaving with his case'); Ls.append(L)
    s.frames(['keep0', 'keep1'], Ls, 'HERO', 0.85, (120, 980), ['the last lighthouse keeper'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.42))], path=[[0, 120, 980], [d, 300, 1000]])
    g = new_layer(1300, 700, 'fg'); r = np.random.default_rng(29); g.poly([(780, 700), (820, 420), (1050, 360), (1320, 400), (1320, 700)], GRANITE, grad=0.5, light=LT, mottle=0.2); g.tag('granite, close')
    [g.stroke([(x, 700), (x + r.uniform(-30, 30), r.uniform(420, 540))], '#8AA050', 6, 1) for x in r.uniform(0, 800, 50)]; g.tag('grass, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=4)
    s.grade = dict(contrast=0.95, lift=0.02); s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF0D8', opacity=0.3), dict(kind='haze', y=900, height=300, color='#E8E0D0', opacity=0.3)]; s.save()

if want('s10'):
    d = D['s10']; s = Shot('s10', d, 'medium', cam('push', d, 1.2), 'Only scientists and the Navy'); rng = np.random.default_rng(100)
    s.layer('bg', forest_bg(), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1150, 700, 'gear'); r = np.random.default_rng(10); forest_floor(m, 1150, 380, 700, r)
    m.rect(60, 300, 220, 480, '#5A6A3A', grad=0.4, light=LT, rough=0); m.stroke([(80, 300), (100, 260), (180, 260), (200, 300)], '#3A4A2A', 8); m.tag('field backpack')
    for x in (900, 980, 1060): m.stroke([(980, 260), (x, 480)], '#2A2A30', 5)
    m.rect(950, 230, 1010, 270, '#1E1E22', rough=0); m.ellipse(1012, 250, 14, 14, '#4A7AA8'); m.tag('camera on a tripod')
    m.rect(300, 420, 400, 470, '#F4F2EC', grad=0.3, light=LT, rough=0); [m.stroke([(310, 432 + j * 10), (390, 432 + j * 10)], '#8A8478', 2) for j in range(3)]; m.tag('field notebook')
    m.poly(ell_pts(560, 450, 50, 26, 0, 12), '#E8E2D4', alpha=0.85); m.stroke([(520, 430), (600, 430)], '#C9302C', 4); m.tag('cloth specimen bag'); m.ellipse(700, 460, 24, 24, '#E8C040'); m.tag('tape measure'); m.rect(760, 430, 800, 480, '#3A3A40', rough=0); m.tag('GPS unit'); lancehead(m, coil_path(1040, 520, 90, 1.6), 26, r, tongue=1.0)
    s.layer('gear', m, 'MID', 0.7, (-40, 1200))
    def hook(L, k):
        for c_, w0 in (('#3A3E44', 22), ('#C8CCD4', 15)): L.stroke([(600, 1300), (930, 620)], c_, w0, w0 * 0.8); L.stroke([(930, 620), (990, 610)], c_, w0, w0 * 0.8)
        L.stroke([(600, 1300), (660, 1176)], '#1E1E22', 26); hand(L, 640, 1220, 150, -1.1, grip=True, col=CAST['bia']['skin']); L.tag('snake hook')
    portrait_frames(s, 'bia', ('focus', 'focus', 'smile'), (1, 0.25), (40, 470), seed=41, tag='Bia', props=hook)
    g = new_layer(1300, 600, 'fg'); r = np.random.default_rng(30); ferns(g, 1150, 600, 380, r); g.tag('fern, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=5)
    s.atmo = FOREST_AT; s.save()

if want('s11'):
    d = D['s11']; s = Shot('s11', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 1000, 1.06]], 'Snake Island at sunset'); rng = np.random.default_rng(111)
    s.layer('bg', ocean_bg('sunset', 1000, (700, 1012, 620, 400)), 'BG', 0.3, BGP)
    s.layer('seamid', sea_mid('seamid', 11, 'sunset'), 'MID', 0.65, (-110, 1060))
    s.layer('boat', boat_hero('boat', 1, 200, -1, seed=5, poses=('stand',)), 'HERO', 0.85, (60, 1040), ['patrol boat heading home'])
    s.layer('fg', spray_fg('fg', 7, 'sunset'), 'FG', 1.3, (-120, 1260), blur=4)
    s.atmo = SUNSET_AT; s.save()
