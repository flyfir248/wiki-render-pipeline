"""Newgrange Solstice Short (21 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots N2PROJ=<proj> python n2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('N2PROJ', '/home/user/n2proj')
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
rng = np.random.default_rng(3200)


from env_newgrange import *
ATMO_DAWN = [dict(kind='dust', count=50, box=[0, 600, 1080, 1920], color='#FFE8C0', opacity=0.35), dict(kind='haze', y=1150, height=300, color='#E8D0D8', opacity=0.3)]
ATMO_CHAMBER = [dict(kind='dust', count=90, box=[300, 0, 780, 1600], color='#FFF0C0', opacity=0.5), dict(kind='shafts', x=540, angle=0, count=3, color='#FFD890', opacity=0.35)]
HOR = 1150 + OY

def valley_bg(name='bg', sun=None, night=0.0, horizon=HOR):
    L = new_layer(BGW, BGH, name); dawn_sky(L, BGW, horizon - 80, rng, sun=sun, night=night)
    boyne_valley(L, BGW, horizon, BGH, rng); frosty_meadow(L, BGW, horizon + 100, BGH, rng)
    return L

def tomb_mid(name, glow=0.0, W=1300, H=1000):
    m = new_layer(W, H, name); mound(m, 650, 760, 1180, 760, rng, roofbox_glow=glow); return m

def grounds_mid(name='grounds', W=1300, H=500, sheep_n=3):
    m = new_layer(W, H, name)
    for x, h in ((60, 230), (1230, 260), (300, 150), (1040, 170)): standing_stone(m, x, 240 + (h - 200) * 0.2, h, rng)
    m.tag('Great Circle standing stones')
    m.poly([(615, 190), (685, 190), (820, H), (480, H)], '#A89C86', grad=0.3, light=LT, smooth=False); [m.ellipse(rng.uniform(560, 740), rng.uniform(220, H), 3, 2, '#7A6E5A') for _ in range(120)]; m.stroke([(615, 190), (480, H)], '#6E8A4A', 4, alpha=0.6); m.stroke([(685, 190), (820, H)], '#6E8A4A', 4, alpha=0.6); m.tag('gravel path')
    m.stroke([(160, 180), (1140, 180)], '#4A4A4E', 3, alpha=0.6); [m.stroke([(x, 180), (x, 140)], '#4A4A4E', 4) for x in np.linspace(160, 1140, 12)]; m.tag('rope barrier')
    m.rect(820, 120, 840, 220, '#5A4636', rough=0); m.rect(770, 90, 890, 130, '#2E5A3A', rough=0); m.stroke([(785, 105), (875, 105)], '#F4F2EA', 4); m.stroke([(785, 118), (850, 118)], '#F4F2EA', 3); m.tag('heritage sign')
    for x in (470, 830): m.stroke([(x, 300), (x, 230)], '#3A3A3E', 5); m.ellipse(x, 230, 8, 6, '#FFE0A0'); m.glow(x, 236, 30, '#FFC870', 0.4)
    m.tag('path lamps'); m.stroke([(0, 120), (300, 110)], '#3A4A2E', 18, 12); [m.ellipse(x, 108, 14, 10, '#3A4A2E') for x in range(0, 300, 22)]; m.tag('hawthorn hedge')
    for x in rng.uniform(100, 1200, sheep_n): sheep(m, x, 420 + rng.uniform(-20, 40), rng.uniform(80, 110), rng)
    m.poly([(980, 420), (1080, 420), (1090, 470), (970, 470)], '#9A9690', grad=0.4, light=LT); m.tag('stone stile')
    return m

def meadow_fg(name='fg', sheep_x=None):
    g = new_layer(1300, 600, name); frosty_meadow(g, 1300, 200, 600, rng, frost=0.7)
    for x in rng.uniform(0, 1300, 60): g.stroke([(x, 600), (x + rng.uniform(-30, 30), 600 - rng.uniform(150, 380))], rng.choice(['#4E7A3A', '#E8F0F4', '#8AA868']), rng.uniform(5, 10), 1, alpha=0.85)
    g.tag('frosted grass, close'); standing_stone(g, 1180, 560, 420, rng); g.tag('standing stone, near')
    return g

def exterior(sid, title, camkeys, sun=None, glow=0.0, sheep_n=3):
    s = Shot(sid, D[sid], 'wide', camkeys, title)
    s.layer('bg', valley_bg(sun=sun), 'BG', 0.3, BGP)
    s.layer('tomb', tomb_mid('tomb', glow), 'HERO', 0.6, (-110, 640))
    s.layer('grounds', grounds_mid(sheep_n=sheep_n), 'MID', 0.7, (-110, 1220))
    s.layer('fg', meadow_fg(), 'FG', 1.3, (-120, 1480), blur=4)
    s.atmo = ATMO_DAWN; s.save()

if want('s01'): exterior('s01', 'The tomb at dawn', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], sun=None)
if want('s10'): exterior('s10', 'Loop', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], sun=(1180, 1020 + OY), glow=0.8)

def builder_frames(s, exprs, look, pos, lit=None):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'bd{k}', krita=True)
        portrait(L, 500, 470, 460, 'builder', e, look=look, blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(51), extra=dict(glow=lit) if lit else None)
        L.tag('the builder'); fr.append(L)
    d = s.dur; s.frames([f'bd{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['the builder'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]])

def camp_bg(name='bg'):
    L = new_layer(BGW, BGH, name); dawn_sky(L, BGW, HOR - 80, rng); L.rect(0, 0, BGW, HOR, '#8AA0C0', alpha=0.25, rough=0)
    boyne_valley(L, BGW, HOR, BGH, rng); frosty_meadow(L, BGW, HOR + 100, BGH, rng, frost=0.1)
    for x in (200, 360, 980, 1140): round_hut(L, x + OX, HOR + 160, 120, 130, rng)
    L.tag('round huts'); L.tag('hearth smoke'); return L

if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'The builder')
    s.layer('bg', camp_bg(), 'BG', 0.3, BGP, blur=3)
    m = new_layer(1300, 800, 'work')
    log_rollers_scene(m, 900, 520, 420, rng)
    m.stroke([(120, 520), (300, 300)], '#7A5A3A', 14); m.poly([(290, 290), (330, 300), (320, 330), (280, 320)], '#6A6A70'); m.tag('antler pick')
    m.poly(ell_pts(200, 600, 60, 30, 0, 12, 0.2, rng), '#8A8A8E', grad=0.4, light=LT); [m.poly(ell_pts(260 + k * 40, 620, 16, 10, 0, 8, 0.3, rng), '#5A5A60', grad=0.3, light=LT) for k in range(3)]; m.tag('flint hammerstones')
    s.layer('work', m, 'MID', 0.85, (-110, 1150))
    builder_frames(s, ('neutral', 'neutral', 'talk'), (1, 0), (40, 560))
    g = new_layer(600, 500, 'fg'); st = [(0, 500), (20, 160), (200, 60), (480, 120), (600, 500)]; g.poly(st, KERB, grad=0.45, light=LT, mottle=0.12); spiral(g, 260, 260, 90, rng, 2.6); spiral(g, 440, 320, 60, rng, 2.0, flip=-1); g.tag('carved kerbstone, close'); s.layer('fg', g, 'FG', 1.3, (560, 1520), blur=4)
    s.atmo = ATMO_DAWN; s.save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.3), 'Building it')
    s.layer('bg', camp_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'site')
    half = [(650 + 520 * np.cos(a), 600 - 260 * np.sin(a)) for a in np.linspace(0, np.pi, 30)]; m.poly(half + [(130, 640), (1170, 640)], '#7A6A58', grad=0.4, light=LT)
    for _ in range(260): a = rng.uniform(0, np.pi); r = rng.uniform(0, 1); m.poly(ell_pts(650 + 500 * np.cos(a) * r, 600 - 250 * np.sin(a) * r ** 0.5, rng.uniform(8, 16), rng.uniform(5, 10), 0, 8, 0.2, rng), rng.choice(['#8A7A66', '#6E604E', '#9A8A74']), grad=0.4, light=LT)
    m.tag('half-built cairn'); [m.rect(200 + k * 120, 600, 300 + k * 120, 650, KERB, grad=0.4, light=LT, rough=0) for k in range(8)]; m.tag('kerbstones in place')
    m.poly([(400, 600), (430, 600), (1000, 360), (970, 360)], '#8A6A48', alpha=0.9); m.tag('timber ramp')
    for x in (300, 520, 780, 1000): m.stroke([(x, 600), (x, 280)], '#6A4A30', 10); m.stroke([(x - 40, 300), (x + 40, 300)], '#6A4A30', 8)
    m.tag('scaffold poles'); m.poly([(560, 360), (740, 360), (760, 300), (540, 300)], '#EDEBE6', grad=0.3, light=LT); m.tag('quartz pile')
    for k in range(10): m.rect(80 + k * 30, 700, 104 + k * 30, 760, '#5A7A3A', grad=0.3, light=LT, rough=0)
    m.tag('turf stack'); m.poly(ell_pts(1120, 720, 40, 16, 0, 12), '#3A2E24'); [m.poly([(1100 + k * 12, 720), (1110 + k * 12, 680 - (k % 2) * 20), (1120 + k * 12, 720)], '#FF9A3A', alpha=0.9) for k in range(4)]; m.glow(1120, 700, 80, '#FFB060', 0.5); m.tag('hearth fire')
    for k in range(3): m.stroke([(940 + k * 30, 760), (960 + k * 30, 700)], '#D8D0C0', 6, 3); m.tag('antler picks')
    s.layer('site', m, 'MID', 0.65, (-110, 760))
    h = new_layer(1100, 520, 'haulers', krita=True); log_rollers_scene(h, 200, 480, 300, rng)
    for k in range(6): neolithic_hauler(h, 560 + k * 85, 490 - k * 4, 230 - k * 6, rng, tunic=['#8A6A48', '#6A5A40', '#9A7A50'][k % 3])
    h.stroke([(350, 400), (1100, 370)], '#C8A870', 5); h.tag('haulers'); s.layer('haulers', h, 'HERO', 0.8, (-40, 1220), path=[[0, -40, 1220], [D['s03'], 0, 1220]])
    s.layer('fg', meadow_fg(), 'FG', 1.3, (-120, 1520), blur=4)
    s.atmo = ATMO_DAWN; s.save()

if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('crane_up', D['s04'], 1.6), 'The roof-box')
    b = new_layer(BGW, BGH, 'bg'); dawn_sky(b, BGW, 500, rng); b.rect(0, 420, BGW, BGH, QUARTZ, grad=0.3, light=LT, rough=0, mottle=0.06)
    for _ in range(500): x, y = rng.uniform(0, BGW), rng.uniform(440, BGH); b.poly(ell_pts(x, y, rng.uniform(10, 24), rng.uniform(7, 15), rng.uniform(0, 3), 8, 0.2, rng), rng.choice(['#6A6A70', '#8A8A90', '#5A5A60']), grad=0.4, light=LT)
    for _ in range(300): b.ellipse(rng.uniform(0, BGW), rng.uniform(440, BGH), rng.uniform(2, 4), 2, '#FFFFFF', alpha=0.9)
    for t in ('quartz revetment, close', 'granite cobbles', 'quartz glints'): b.tag(t)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1000, 1500, 'portal'); cx = 500
    m.rect(cx - 260, 300, cx + 260, 1500, '#7A7A7E', grad=0.4, light=LT, rough=0, mottle=0.1); m.tag('portal stones')
    m.rect(cx - 150, 700, cx + 150, 1500, '#100C0A', rough=0); m.tag('passage mouth')
    m.rect(cx - 300, 640, cx + 300, 720, '#9A9A9E', grad=0.4, light=LT, rough=0); m.tag('door lintel')
    m.rect(cx - 160, 380, cx + 160, 600, '#160E0A', rough=0); [m.rect(cx - 160 + k * 100, 380, cx - 140 + k * 100, 600, '#5A5A5E', grad=0.3, light=LT, rough=0) for k in range(4)]; m.tag('roof box opening')
    m.rect(cx - 220, 300, cx + 220, 380, '#A0A0A4', grad=0.4, light=LT, rough=0)
    for k in range(8): x0 = cx - 200 + k * 50; m.stroke([(x0, 310), (x0 + 36, 370)], '#3A3834', 5); m.stroke([(x0 + 36, 310), (x0, 370)], '#3A3834', 5)
    m.tag('carved lintel X-marks'); [m.poly(ell_pts(cx + rng.uniform(-240, 240), rng.uniform(300, 1500), 18, 10, 0, 10, 0.3, rng), rng.choice(['#C8C070', '#9AA868']), alpha=0.6) for _ in range(14)]; m.tag('lichen')
    s.layer('portal', m, 'MID', 0.8, (40, 300))
    h = new_layer(1100, 600, 'entrance_stone'); es = [(40, 600), (20, 200), (200, 60), (900, 50), (1080, 200), (1060, 600)]
    h.poly(es, '#8A8882', grad=0.45, light=LT, mottle=0.12); outline(h, es, 3, alpha=0.5); triple_spiral(h, 380, 300, 220, rng); spiral(h, 740, 260, 130, rng, 2.4); spiral(h, 930, 380, 80, rng, 2.0, flip=-1); lozenges(h, 100, 480, 1000, 560, 9, w=5)
    h.tag('entrance stone'); s.layer('entrance', h, 'HERO', 0.9, (-10, 1420))
    g = new_layer(1300, 400, 'fg'); frosty_meadow(g, 1300, 100, 400, rng, frost=0.8); [g.stroke([(x, 400), (x, 400 - rng.uniform(100, 260))], '#E8F0F4', 6, 1, alpha=0.8) for x in rng.uniform(0, 1300, 40)]; g.tag('frosted grass'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=5)
    s.atmo = ATMO_DAWN; s.save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', [[0, 540, 980, 1.08], [D['s05'], 540, 960, 1.0]], 'Sunrise')
    s.layer('bg', valley_bg(sun=(1150, 1010 + OY)), 'BG', 0.3, BGP)
    s.layer('tomb', tomb_mid('tomb', 0.9), 'HERO', 0.6, (-110, 640))
    s.layer('grounds', grounds_mid(sheep_n=1), 'MID', 0.7, (-110, 1220))
    m = new_layer(1300, 1100, 'beam'); m.poly([(1300, 330), (650, 630), (650, 660), (1300, 420)], GOLD, alpha=0.35); m.glow(650, 640, 120, '#FFE0A0', 0.6)
    for t in ('sunbeam into the roof box',): m.tag(t)
    for x, y in ((100, 900), (400, 980), (900, 960)): m.poly(ell_pts(x, y, 140, 16, 0, 14), '#F4E8E8', alpha=0.4)
    m.tag('ground mist'); [m.poly(ell_pts(x, 1050, 30, 10, 0, 10), '#F4F4F4', alpha=0.7) for x in (200, 700, 1100)]; m.tag('frost patches')
    for x in (180, 1080): m.stroke([(x, 1000), (x - 6, 860)], '#5A4636', 8); m.stroke([(x - 30, 900), (x + 30, 900)], '#5A4636', 6)
    m.tag('fence stiles'); m.stroke([(0, 1080), (1300, 1060)], '#6A5A3A', 6, alpha=0.6); m.tag('field wall'); [sheep(m, x, 1000, 90, rng) for x in (300, 520)]
    m.tag('long shadows'); [m.poly([(x, 1000), (x - 260, 1050), (x - 250, 1060), (x + 10, 1010)], '#3A3A5A', alpha=0.25) for x in (300, 520, 180, 1080)]
    s.layer('beam', m, 'MID', 0.62, (-110, 300))
    s.layer('fg', meadow_fg(), 'FG', 1.3, (-120, 1480), blur=4)
    s.atmo = [dict(kind='shafts', x=900, angle=-30, count=4, color='#FFD890', opacity=0.35), dict(kind='haze', y=1150, height=300, color='#FFE0C8', opacity=0.3)]; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('track', D['s06'], -0.4), 'Down the passage')
    b = new_layer(BGW, BGH, 'bg'); dawn_sky(b, BGW, 900 + OY, rng, sun=(140, 760 + OY)); b.rect(0, 900 + OY, BGW, BGH, '#5A4A3A', rough=0); boyne_valley(b, BGW, 900 + OY, 1000 + OY, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1200, 'section'); passage_section(m, 1300, 1200, 0, rng); s.layer('section', m, 'MID', 0.7, (-110, 560))
    h = new_layer(400, 300, 'chamber_glow'); h.glow(200, 150, 140, '#FFD890', 0.7); h.poly(ell_pts(200, 160, 110, 20, 0, 14), '#FFD070', alpha=0.7); h.tag('lit chamber floor'); s.layer('glow', h, 'HERO', 0.7, (660, 1100))
    g = new_layer(1300, 500, 'fg'); frosty_meadow(g, 1300, 200, 500, rng, 0.6); g.tag('frost grass, close'); [g.poly(ell_pts(x, 470, 80, 30, 0, 12, 0.2, rng), '#7A6A58', grad=0.3, light=LT) for x in (100, 1200)]; g.tag('cairn stones, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=4)
    s.atmo = [dict(kind='dust', count=50, box=[0, 600, 1080, 1700], color='#FFE8C0', opacity=0.35), dict(kind='haze', y=600, height=300, color='#E8D0D8', opacity=0.2)]; s.save()

def guide_frames(s, exprs, look, pos):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'gd{k}', krita=True)
        portrait(L, 500, 470, 440, 'guide', e, look=look, blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(61), extra=dict(glow='#FFC860'))
        L.tag('the guide'); fr.append(L)
    d = s.dur; s.frames([f'gd{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['the guide'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]])

if want('s07'):
    s = Shot('s07', D['s07'], 'medium', [[0, 540, 960, 1.04], [D['s07'], 540, 940, 1.1]], 'Seventeen minutes')
    b = new_layer(BGW, BGH, 'bg'); chamber_interior(b, BGW, BGH, rng, beam=1.0, floor_y=1500); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1300, 700, 'chamber_near')
    for x in (60, 1180): st = [(x - 90, 700), (x - 100, 200), (x - 40, 40), (x + 60, 60), (x + 100, 260), (x + 90, 700)]; m.poly(st, '#6A6054', grad=0.4, light=(0, -1), mottle=0.12); spiral(m, x, 300, 60, rng, 2.4, '#2A221C')
    m.tag('carved orthostat, left'); m.tag('carved orthostat, right')
    m.poly(ell_pts(650, 620, 260, 60, 0, 20), '#FFD070', alpha=0.7); m.glow(650, 600, 260, '#FFC860', 0.5); m.tag('sunlight pool on the floor')
    m.rect(860, 420, 980, 520, '#2A2420', rough=0); m.ellipse(920, 470, 34, 34, '#F4F2EC'); m.stroke([(920, 470), (920, 446)], '#1A1A1A', 3); m.stroke([(920, 470), (938, 470)], '#C9302C', 3); m.tag('guide stopwatch')
    m.stroke([(200, 680), (1100, 680)], '#8A7A60', 6, alpha=0.6); m.tag('floor sill stone'); [m.poly(ell_pts(rng.uniform(100, 1200), rng.uniform(600, 700), 20, 8, 0, 8, 0.3, rng), '#5A4E40', alpha=0.8) for _ in range(12)]; m.tag('floor stones')
    s.layer('chamber_near', m, 'MID', 0.85, (-110, 1220))
    guide_frames(s, ('smile', 'smile', 'talk'), (1, -0.2), (40, 520))
    g = new_layer(1300, 2200, 'fg'); g.rect(0, 0, 120, 2200, '#2A221C', grad=0.4, light=(1, 0), rough=0); g.rect(1180, 0, 1300, 2200, '#2A221C', grad=0.4, light=(-1, 0), rough=0); [g.ellipse(rng.uniform(200, 1100), rng.uniform(200, 1600), rng.uniform(4, 10), rng.uniform(4, 10), '#FFF2C8', alpha=0.5) for _ in range(40)]; g.tag('chamber wall edges'); g.tag('dust motes, close'); s.layer('fg', g, 'FG', 1.3, (-40, -100), blur=6)
    s.atmo = ATMO_CHAMBER; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('push', D['s08'], 1.2), 'The lottery')
    s.layer('bg', valley_bg(night=0.55), 'BG', 0.3, BGP)
    s.layer('tomb', tomb_mid('tomb'), 'MID', 0.6, (-110, 560))
    m = new_layer(1300, 500, 'visitors_mid')
    m.rect(60, 120, 300, 300, '#2E5A3A', grad=0.3, light=LT, rough=0); m.rect(80, 140, 280, 200, '#F4F2EA', rough=0); [m.stroke([(100, 156 + k * 12), (260 - k * 30, 156 + k * 12)], '#2A2A2A', 3) for k in range(3)]; m.tag('lottery board')
    m.poly(ell_pts(1150, 240, 70, 50, 0, 16), '#C8A040', grad=0.4, light=LT); m.rect(1080, 240, 1220, 360, '#8A6A30', grad=0.3, light=LT, rough=0); [m.rect(1100 + k * 30, 200 - k * 6, 1124 + k * 30, 220 - k * 6, '#F4F2EA', rough=0) for k in range(4)]; m.tag('drum of names'); m.tag('entry slips')
    for x in (380, 860): m.stroke([(x, 360), (x, 140)], '#3A3A3E', 6); m.ellipse(x, 140, 14, 10, '#FFE0A0'); m.glow(x, 150, 60, '#FFC870', 0.5)
    m.tag('path lamps'); s.layer('visitors_mid', m, 'MID', 0.75, (-110, 1150))
    h = new_layer(1300, 700, 'crowd', krita=True); crowd2(h, rng, 0, 1300, 160, 3, 170, 260, key='#FFD8A0', hats=['none', 'beanie', 'beanie', 'cap', 'none']); h.tag('visitors waiting'); s.layer('crowd', h, 'HERO', 0.85, (-110, 1220))
    g = new_layer(1300, 500, 'fg'); frosty_meadow(g, 1300, 200, 500, rng, 0.8); g.stroke([(0, 300), (1300, 280)], '#4A4A4E', 6); [g.stroke([(x, 300), (x, 160)], '#4A4A4E', 10) for x in np.linspace(40, 1260, 6)]; g.tag('rope barrier, close'); g.tag('frosted grass'); s.layer('fg', g, 'FG', 1.3, (-120, 1600), blur=4)
    s.atmo = [dict(kind='dust', count=40, box=[0, 600, 1080, 1920], color='#FFE8C0', opacity=0.3), dict(kind='haze', y=1150, height=300, color='#C8C0D8', opacity=0.3)]; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.4), 'Watching the sunrise')
    b = new_layer(BGW, BGH, 'bg'); chamber_interior(b, BGW, BGH, rng, beam=1.0, floor_y=1400); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'chamber_mid')
    for x in (100, 1200): st = [(x - 120, 800), (x - 130, 260), (x - 60, 60), (x + 70, 80), (x + 120, 300), (x + 110, 800)]; m.poly(st, '#5A5046', grad=0.4, light=(0, -1), mottle=0.12); spiral(m, x, 360, 70, rng, 2.4, '#2A221C'); lozenges(m, x - 90, 160, x + 90, 200, 4, '#2A221C', 3)
    for t in ('orthostat, left', 'orthostat, right', 'carved spirals', 'lozenge band'): m.tag(t)
    m.poly(ell_pts(650, 560, 300, 60, 0, 20), '#FFD070', alpha=0.6); m.tag('lit floor'); [m.poly(ell_pts(rng.uniform(200, 1100), rng.uniform(560, 760), 22, 8, 0, 8, 0.3, rng), '#4A3E32', alpha=0.8) for _ in range(14)]; m.tag('floor stones')
    m.poly(ell_pts(1000, 640, 110, 30, 0, 16), '#6A6052', grad=0.4, light=(0, -1)); m.tag('basin stone, near'); m.poly([(560, 0), (740, 0), (780, 560), (520, 560)], GOLD, alpha=0.18); m.tag('beam column')
    s.layer('chamber_mid', m, 'MID', 0.75, (-110, 860))
    h = new_layer(1300, 700, 'watchers', krita=True); crowd2(h, rng, 60, 1240, 200, 2, 220, 300, key='#FFC860', haze='#1A120C', hats=['none', 'beanie', 'none']); h.tag('visitors in the chamber'); s.layer('watchers', h, 'HERO', 0.9, (-110, 1320))
    g = new_layer(1300, 2200, 'fg'); g.rect(0, 0, 160, 2200, '#2A221C', grad=0.4, light=(1, 0), rough=0); g.rect(1140, 0, 1300, 2200, '#2A221C', grad=0.4, light=(-1, 0), rough=0); g.tag('passage wall, left'); g.tag('passage wall, right'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=6)
    s.atmo = ATMO_CHAMBER; s.save()
