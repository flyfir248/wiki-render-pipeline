"""Tilly Smith Short (26 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots T2PROJ=<proj> python t2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('T2PROJ', '/home/user/t2proj')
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
rng = np.random.default_rng(2604)





from env_tilly import *
from rig2 import figure
ATMO_BEACH = [dict(kind='haze', y=980, height=260, color='#E8F4F8', opacity=0.2), dict(kind='dust', count=30, box=[0, 900, 1080, 1900], color='#FFFFFF', opacity=0.3), dict(kind='birds', count=3, y=380)]
ATMO_ROOM = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.3), dict(kind='shafts', x=900, angle=-10, count=2, color='#FFFFFF', opacity=0.18)]


def beach_bg(withdrawn=0.0, uneasy=0.0, horizon=1000, shore=1300, hotel_at=None, palms=True, far_wave=False):
    b = new_layer(BGW, BGH, 'bg'); tropic_sky(b, BGW, horizon + 10, rng, uneasy=uneasy)
    andaman(b, BGW, horizon, shore, rng, withdrawn=withdrawn)
    if far_wave: wave_far(b, BGW, horizon + 30, rng)
    beach(b, BGW, shore, BGH, rng)
    if hotel_at: hotel(b, *hotel_at, rng)
    if palms:
        for x, h in ((60, 760), (1240, 700), (1120, 560)): palm(b, x, shore + 120, h, rng, lean=0.12 if x < 600 else -0.14)
    return b


def beach_mid(name='beach', stranded=False):
    m = new_layer(1300, 700, name)
    umbrella(m, 160, 420, 200); umbrella(m, 1120, 380, 180, col='#3AA0C8')
    sunbed(m, 280, 470, 200); sunbed(m, 1000, 450, 180, towel='#E8C04A')
    longtail(m, 640, 280, 260, tilt=0.12 if stranded else 0.0, stranded=stranded)
    m.poly([(500, 560), (620, 540), (640, 600), (520, 620)], '#E85A8A', grad=0.3, light=LT); m.tag('beach towel')
    m.rect(820, 560, 870, 610, '#E8C04A', grad=0.3, light=LT, rough=0); m.stroke([(880, 600), (920, 520)], '#C9302C', 5); m.tag('bucket and spade')
    m.rect(400, 520, 480, 570, '#2E6AC8', grad=0.3, light=LT, rough=0); m.rect(396, 512, 484, 524, '#F4F4F0', rough=0); m.tag('cool box')
    for _ in range(14): m.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(450, 700), 8, 5, 0, 8), rng.choice(['#F4E8D8', '#E8C8B0', '#F0D0C0']), grad=0.3, light=LT)
    m.tag('shells'); m.tag('beach umbrellas'); m.tag('sunbeds')
    m.poly([(700, 640), (720, 590), (760, 580), (790, 600), (800, 640)], SAND_S, grad=0.4, light=LT); m.rect(735, 560, 760, 590, SAND_S, rough=0); m.poly([(745, 560), (748, 530), (770, 540)], '#C9302C'); m.tag('sandcastle with a flag')
    return m


def family_layer(name, poses, view='back', exprs=('neutral', 'neutral', 'neutral'), facing=1, W_=760, H_=820, scale=1.0, staff=False, tint=None, seed=0):
    L = new_layer(W_, H_, name, krita=True); base = H_ - 30
    who = [('tilly_dad', 300 + 0, 640), ('tilly_mum', 300 + 210 * facing, 600), ('tilly', 300 + 380 * facing, 440)]
    if staff: who = [('hotel_staff', 260, 640)]
    for k, ((w, x, h), p) in enumerate(zip(who, poses)):
        figure(L, x, base - (k % 2) * 6, h * scale, w, p, facing=facing, view=view, expr=exprs[k], look=(facing, 0), rng=np.random.default_rng(seed + k))
    L.tag('Tilly and her parents' if not staff else 'hotel staff'); return L


def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k == 1 else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        L.tag('Tilly'); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['Tilly'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])


def sand_fg(name='fg', frond=True):
    g = new_layer(1300, 900, name)
    g.poly([(-20, 900), (-20, 640)] + [(x, 620 + 30 * np.sin(x / 200)) for x in np.linspace(0, 1300, 20)] + [(1320, 900)], SAND, grad=0.3, light=LT, mottle=0.12)
    for _ in range(20): g.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(660, 900), 10, 6, 0, 8), '#F4E8D8', grad=0.3, light=LT)
    g.tag('sand, close')
    if frond:
        for k in range(16): a = 2.4 + k * 0.05; g.stroke([(1300, 300), (1300 + np.cos(a) * 520, 300 + np.sin(a) * 300 + k * 18)], PALM_G if k % 2 else PALM_D, 18, 4)
        g.tag('palm frond, close')
    return g


def class_mid(name='desks'):
    m = new_layer(1150, 600, name)
    for x in (0, 620):
        m.poly([(x, 300), (x + 520, 300), (x + 560, 380), (x - 20, 380)], '#C8A070', grad=0.3, light=LT, smooth=False); m.rect(x, 380, x + 540, 400, '#8A6A48', rough=0); [m.stroke([(x + d, 400), (x + d, 600)], '#5A5A60', 8) for d in (20, 520)]
    m.tag('school desks'); m.rect(80, 250, 200, 300, '#3A6AB0', rough=0); m.rect(90, 240, 210, 254, '#E8C04A', rough=0); m.tag('exercise books')
    m.rect(700, 240, 740, 300, '#C9302C', rough=0); [m.stroke([(705 + k * 8, 240), (705 + k * 8, 200)], c, 4) for k, c in enumerate(['#E8C04A', '#2E6AC8', '#3A8A3A', '#1A1A1A'])]; m.tag('pencil pot')
    m.poly([(900, 600), (920, 420), (1080, 420), (1100, 600)], '#C9302C', grad=0.3, light=LT); m.stroke([(940, 420), (980, 360), (1040, 360), (1060, 420)], '#8A2020', 6); m.tag('backpack')
    for x in (300, 860): m.rect(x, 330, x + 140, 345, '#2E6AC8', rough=0); m.stroke([(x + 10, 345), (x + 10, 520)], '#5A5A60', 5); m.stroke([(x + 130, 345), (x + 130, 520)], '#5A5A60', 5)
    m.tag('plastic chairs'); m.rect(420, 270, 560, 300, '#F4F0E4', rough=0); m.stroke([(430, 285), (550, 285)], '#5A5A6A', 2); m.tag('worksheet'); return m


def desk_fg(name='fg'):
    g = new_layer(1300, 700, name); g.poly([(-20, 700), (-20, 380), (1320, 330), (1320, 700)], '#C8A070', grad=0.3, light=LT, smooth=False); g.rect(-20, 380, 1320, 410, '#8A6A48', rough=0, alpha=0.0)
    g.rect(140, 250, 460, 370, '#F4F0E4', rough=0); [g.stroke([(160, 270 + k * 18), (440, 270 + k * 18)], '#8AA0C8', 2) for k in range(6)]; g.tag('open exercise book'); g.stroke([(520, 340), (760, 300)], '#E8C04A', 10, 6); g.tag('pencil')
    return g


if want('s01') or want('s10'):
    for sid in [x for x in ('s01', 's10') if want(x)]:
        d = D[sid]; cam1 = [[0, 540, 1000, 1.08], [d, 560, 940, 1.02]] if sid == 's01' else [[0, 560, 940, 1.02], [d, 540, 1000, 1.08]]
        s = Shot(sid, d, 'wide', cam1, 'Holiday in Thailand' if sid == 's01' else 'Loop'); rng = np.random.default_rng(11)
        s.layer('bg', beach_bg(hotel_at=(780, 1330, 520, 260)), 'BG', 0.3, BGP)
        s.layer('beach', beach_mid(), 'MID', 0.65, (-110, 1100))
        Ls = [family_layer(f'fam{k}', (p, p, p), view='back', seed=5) for k, p in enumerate(('walk_a', 'walk_b'))]
        s.frames(['fam0', 'fam1'], Ls, 'HERO', 0.85, (80, 900), ['Tilly and her parents walking on the beach'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.45))], path=[[0, 60, 920], [d, 160, 880]])
        s.layer('fg', sand_fg(), 'FG', 1.3, (-120, 1240), blur=4)
        s.atmo = ATMO_BEACH; s.save()

if want('s02') or want('s09'):
    for sid in [x for x in ('s02', 's09') if want(x)]:
        d = D[sid]; s = Shot(sid, d, 'medium', cam('push', d, 1.2), 'Geography lesson' if sid == 's02' else 'She remembered'); rng = np.random.default_rng(22)
        b = new_layer(BGW, BGH, 'bg'); classroom(b, BGW, 1900, rng); b.rect(0, 1900, BGW, BGH, '#7A8A9A', rough=0); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
        s.layer('desks', class_mid(), 'MID', 0.7, (-40, 1250))
        portrait_frames(s, 'tilly_school', ('focus', 'focus', 'smile') if sid == 's02' else ('smile', 'smile', 'grin'), (1, 0.0), (40, 520), seed=31)
        s.layer('fg', desk_fg(), 'FG', 1.3, (-120, 1380), blur=4)
        s.atmo = ATMO_ROOM; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'medium', cam('push', d, 1.4), 'The three warning signs'); rng = np.random.default_rng(33)
    b = new_layer(BGW, BGH, 'bg'); classroom(b, BGW, BGH, rng, board_y=500); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    s.layer('desks', class_mid(), 'MID', 0.7, (-40, 1300))
    h = new_layer(1000, 700, 'diagram'); h.rect(0, 0, 1000, 700, '#FAFAF6', grad=0.15, light=LT, rough=0); h.rect(-10, -10, 1010, 8, '#A8A8A8', rough=0); h.rect(-10, 692, 1010, 712, '#A8A8A8', rough=0); chalk_diagram(h, 1000, 700, rng)
    h.stroke([(1000, 760), (800, 420)], '#6A4A2A', 10, 5); h.ellipse(800, 420, 6, 6, '#C9302C'); h.tag("teacher's pointer"); s.layer('diagram', h, 'HERO', 0.8, (40, 460), ['marker diagram: sea pulls back, froth, the wave'])
    g = new_layer(1300, 700, 'fg'); [person_back(g, x, 760, 520, rng, raise_arm=False, female=bool(k % 2)) for k, x in enumerate((180, 1120))]; g.tag('pupils watching, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=4)
    s.atmo = ATMO_ROOM; s.save()

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'wide', [[0, 540, 940, 1.0], [d, 540, 900, 1.08]], 'The sea pulls back'); rng = np.random.default_rng(44)
    b = beach_bg(withdrawn=1.0, uneasy=0.5, horizon=900, shore=1500); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'floor'); m.rect(0, 0, 1300, 700, '#8A8A6A', grad=0.3, light=LT, rough=0, alpha=0.0)
    longtail(m, 260, 300, 240, tilt=0.25, stranded=True); longtail(m, 1000, 220, 180, tilt=-0.2, stranded=True, col='#C9502C')
    for _ in range(9): fish(m, rng.uniform(80, 1220), rng.uniform(380, 660), rng.uniform(26, 44), rng)
    m.tag('stranded fish')
    for _ in range(16): m.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(200, 700), rng.uniform(20, 60), rng.uniform(6, 14), 0, 10, 0.3, rng), '#5A6A6A', grad=0.4, light=LT)
    [m.stroke([(x - 60, y), (x + 60, y + 4)], '#B8B090', 3, alpha=0.6) for x, y in zip(rng.uniform(0, 1300, 30), rng.uniform(100, 700, 30))]; m.tag('wet sand ripples'); m.tag('exposed rocks'); [m.stroke([(x, y), (x + 40, y - 8)], '#3A6A3A', 5) for x, y in zip(rng.uniform(0, 1300, 16), rng.uniform(200, 700, 16))]; m.tag('seaweed')
    for k, x in enumerate((520, 700, 820)): person_back(m, x, 260 - k * 20, 110, rng, raise_arm=False, female=bool(k % 2))
    m.tag('tourists wandering out'); m.poly([(0, 40), (1300, 0), (1300, 30), (0, 70)], '#FFFFFF', alpha=0.6); m.tag('froth line'); s.layer('floor', m, 'MID', 0.6, (-110, 980))
    h = new_layer(900, 520, 'boat', krita=True); longtail(h, 450, 420, 520, tilt=0.18, stranded=True, col='#2E8AB0'); h.tag('longtail boat stranded on the sea floor'); s.layer('boat', h, 'HERO', 0.8, (60, 1040), ['stranded longtail boat'])
    s.layer('fg', sand_fg(frond=True), 'FG', 1.3, (-120, 1260), blur=4)
    s.atmo = [dict(kind='haze', y=900, height=320, color='#D8E0E0', opacity=0.3), dict(kind='dust', count=30, box=[0, 900, 1080, 1900], color='#FFFFFF', opacity=0.3)]; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'medium', cam('push', d, 1.5), 'She knows'); rng = np.random.default_rng(55)
    s.layer('bg', beach_bg(withdrawn=1.0, uneasy=0.6, horizon=1100, shore=1500, palms=False), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1150, 600, 'beach'); umbrella(m, 120, 500, 300); sunbed(m, 900, 560, 260); m.rect(560, 480, 620, 540, '#E8C04A', rough=0); m.tag('bucket'); palm(m, 1100, 600, 600, rng, lean=-0.1); m.poly([(300, 560), (450, 540), (470, 590), (320, 600)], '#E85A8A'); m.tag('towel')
    m.poly(ell_pts(700, 580, 30, 10, 0, 10), '#2E6AC8'); m.tag('flip-flops'); m.tag('beach umbrella'); m.tag('sunbed'); s.layer('beach', m, 'MID', 0.7, (-40, 1250))
    portrait_frames(s, 'tilly', ('worried', 'worried', 'surprise'), (1, 0.0), (40, 500), seed=35, mouths=[0.3, 0.3, 0.6])
    s.layer('fg', sand_fg(frond=False), 'FG', 1.3, (-120, 1180), blur=4)
    s.atmo = [dict(kind='haze', y=1000, height=300, color='#D8E0E0', opacity=0.3), dict(kind='dust', count=30, box=[0, 900, 1080, 1900], color='#FFFFFF', opacity=0.3)]; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'wide', [[0, 540, 960, 1.02], [d, 600, 940, 1.08]], 'She tells her parents'); rng = np.random.default_rng(66)
    s.layer('bg', beach_bg(withdrawn=1.0, uneasy=0.7, horizon=1000, shore=1450), 'BG', 0.3, BGP)
    s.layer('beach', beach_mid(stranded=True), 'MID', 0.65, (-110, 1100))
    L0 = family_layer('fam0', ('stand', 'stand', 'point'), view='34', exprs=('worried', 'worried', 'worried'), facing=1, seed=7)
    s.layer('fam0', L0, 'HERO', 0.85, (60, 880), ['Tilly pointing at the sea, her parents listening'])
    s.layer('fg', sand_fg(), 'FG', 1.3, (-120, 1260), blur=4)
    s.atmo = ATMO_BEACH[:2]; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'wide', cam('pan', d, 0.6), 'The beach is cleared'); rng = np.random.default_rng(77)
    b = beach_bg(withdrawn=1.0, uneasy=0.6, horizon=760, shore=1000, hotel_at=(120, 1180, 1100, 420)); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'guests')
    for k, x in enumerate(np.linspace(80, 1220, 9)): person_back(m, x + rng.uniform(-20, 20), 330 + rng.uniform(-30, 30), 200, rng, raise_arm=False, female=bool(k % 2))
    m.tag('guests walking up to the resort'); sunbed(m, 200, 620, 220); umbrella(m, 1100, 640, 200); m.poly([(600, 600), (700, 590), (710, 630), (610, 640)], '#E85A8A'); m.tag('abandoned towel'); m.tag('sunbeds'); m.tag('umbrella')
    for k in range(3): m.rect(400 + k * 30, 470, 420 + k * 30, 480, '#2E6AC8', rough=0)
    m.tag('flip-flops left behind'); m.stroke([(640, 700), (620, 400), (640, 200)], SAND_S, 30, 10, alpha=0.5); m.tag('footprints up the beach'); m.poly([(300, 520), (380, 520), (370, 580), (310, 580)], '#C8A060', grad=0.3, light=LT); m.stroke([(315, 520), (340, 490), (365, 520)], '#8A6A3A', 4); m.tag('straw beach bag'); m.rect(980, 180, 1000, 360, '#8A6A48', rough=0); m.rect(930, 140, 1050, 200, '#F4F0E4', rough=0); m.rect(940, 150, 1040, 160, '#C9302C', rough=0); m.tag('resort sign')
    s.layer('guests', m, 'MID', 0.7, (-110, 1000))
    h = new_layer(760, 820, 'staff', krita=True); figure(h, 260, 790, 640, 'hotel_staff', 'point', facing=-1, expr='talk', mouth=0.6, look=(-1, 0)); figure(h, 560, 790, 600, 'tilly_mum', 'walk_a', facing=-1, view='34', expr='worried', look=(-1, 0)); h.tag('hotel staff waving guests up the beach')
    s.layer('staff', h, 'HERO', 0.85, (300, 880), ['hotel staff evacuating guests'])
    s.layer('fg', sand_fg(), 'FG', 1.3, (-120, 1260), blur=4)
    s.atmo = [dict(kind='haze', y=900, height=300, color='#D8E0E0', opacity=0.25), dict(kind='dust', count=30, box=[0, 900, 1080, 1900], color='#FFFFFF', opacity=0.3)]; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'wide', [[0, 540, 960, 1.08], [d, 540, 900, 1.0]], 'About a hundred people saved'); rng = np.random.default_rng(88)
    b = beach_bg(withdrawn=0.6, uneasy=0.8, horizon=900, shore=1250, far_wave=True); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'empty'); sunbed(m, 200, 300, 200); sunbed(m, 900, 320, 200, towel='#E8C04A'); umbrella(m, 600, 260, 200); m.tag('empty sunbeds')
    m.poly([(400, 500), (520, 480), (540, 540), (420, 560)], '#E85A8A'); m.tag('abandoned towel'); [m.poly(ell_pts(x, 600, 20, 6, 0, 8), '#2E6AC8') for x in (700, 740)]; m.tag('flip-flops')
    [m.poly(ell_pts(x, y, 12, 5, 0, 8), SAND_S) for x, y in zip(np.linspace(100, 1200, 20), np.linspace(650, 380, 20))]; m.tag('footprints leading away'); longtail(m, 1100, 160, 160, tilt=0.15, stranded=True); m.rect(40, 520, 80, 560, '#E8C04A', rough=0); m.tag('bucket left behind'); m.poly([(300, 640), (320, 600), (360, 590), (390, 610), (400, 650)], SAND_S, grad=0.4, light=LT); m.tag('half-built sandcastle'); m.rect(1000, 560, 1080, 610, '#2E6AC8', grad=0.3, light=LT, rough=0); m.tag('cool box')
    s.layer('empty', m, 'MID', 0.65, (-110, 1080))
    h = new_layer(1100, 700, 'safe', krita=True); hotel(h, 0, 640, 1100, 420, rng); crowd2(h, rng, 60, 1040, 520, 3, 70, 110, key='#FFE2A0', haze='#C8D0D8')
    h.tag('about a hundred people safe at the hotel'); s.layer('safe', h, 'HERO', 0.6, (-10, 640), ['people safe on the hotel terraces'])
    g = new_layer(1300, 1000, 'fg'); [g.stroke([(0, 0), (np.cos(a) * 700, np.sin(a) * 600 + 80)], PALM_G if k % 2 else PALM_D, 22, 4) for k, a in enumerate(np.linspace(0.2, 1.3, 14))]; g.tag('palm frond, close')
    [g.stroke([(1300, 1000), (1300 - np.cos(a) * 500, 1000 - np.sin(a) * 500)], PALM_D, 18, 4) for a in np.linspace(0.3, 1.2, 10)]; g.tag('palm leaves, close'); s.layer('fg', g, 'FG', 1.3, (-120, -60), blur=5)
    s.atmo = [dict(kind='haze', y=900, height=300, color='#D8E0E0', opacity=0.3), dict(kind='birds', count=5, y=500)]; s.save()
