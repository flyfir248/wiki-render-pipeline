"""Samoa Skips a Day Short (30 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots A2PROJ=<proj> python a2f.py [sids]"""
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
P = os.environ.get('A2PROJ', '/home/user/a2proj')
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
rng = np.random.default_rng(3012)


from env_samoa import *
from rig2 import figure
ATMO_DAY = [dict(kind='haze', y=1000, height=260, color='#E8F4F8', opacity=0.2), dict(kind='dust', count=30, box=[0, 900, 1080, 1900], color='#FFFFFF', opacity=0.3), dict(kind='birds', count=3, y=380)]
ATMO_NIGHT = [dict(kind='haze', y=1000, height=300, color='#2A3A6A', opacity=0.25), dict(kind='dust', count=40, box=[0, 700, 1080, 1900], color='#FFE6A0', opacity=0.25)]
ATMO_ROOM = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF0D8', opacity=0.3), dict(kind='shafts', x=860, angle=-10, count=2, color='#FFF4E0', opacity=0.16)]
NIGHT = ('#1E2A5A', 0.3)


def village_bg(mode='day', horizon=1000, shore=1180, fales=True):
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, horizon + 10, rng, mode); ridge(b, BGW, horizon + 10, rng, mode)
    lagoon(b, BGW, horizon, shore, rng, mode); sand(b, BGW, shore, BGH, rng)
    if mode == 'sunset': b.rect(0, shore, BGW, BGH, '#FF9A5A', rough=0, alpha=0.12)
    if mode == 'night': b.rect(0, shore, BGW, BGH, '#0E1A3A', rough=0, alpha=0.45)
    if fales:
        for x, w in ((180, 300), (620, 260), (1080, 320)): fale(b, x, shore + 140, w, w * 0.8, rng, lit=(mode == 'night'), mode=mode)
    for x, h in ((40, 720), (900, 640), (1280, 760)): palm(b, x, shore + 180, h, rng, lean=0.12 if x < 600 else -0.14)
    return b


def village_mid(name='village', seed=5, mode='day'):
    r = np.random.default_rng(seed); m = new_layer(1300, 700, name)
    breadfruit(m, 120, 520, 420, r); banana(m, 1180, 560, 300, r); hibiscus_bush(m, 380, 600, 200, r); hibiscus_bush(m, 960, 620, 180, r, col='#F2A030')
    canoe(m, 700, 420, 380, r); m.rect(560, 560, 640, 620, '#8A8A90', grad=0.35, light=LT, rough=0); m.tag('water drum')
    for k in range(5): m.poly(ell_pts(820 + k * 40, 640, 26, 22, 0, 12), '#6A4A2A' if k % 2 else '#8A6A3A', grad=0.4, light=LT)
    m.tag('pile of coconuts'); m.poly([(220, 640), (330, 630), (340, 660), (230, 670)], '#E8D0A0', grad=0.3, light=LT); [m.stroke([(230 + k * 12, 640), (232 + k * 12, 666)], '#C8A870', 2) for k in range(9)]; m.tag('woven mat drying')
    m.stroke([(470, 640), (520, 520)], '#8A6A48', 6); m.poly(ell_pts(530, 510, 40, 14, 0.4, 10), '#5A9A3A'); m.tag('umu cooking leaves')
    if mode == 'night': m.glow(600, 560, 120, '#FF9A40', 0.6); m.tag('cooking fire')
    return m


def sand_fg(name='fg', frond=True):
    g = new_layer(1300, 900, name)
    g.poly([(-20, 900), (-20, 640)] + [(x, 620 + 30 * np.sin(x / 200)) for x in np.linspace(0, 1300, 20)] + [(1320, 900)], '#EEDCB0', grad=0.3, light=LT, mottle=0.12)
    for _ in range(20): g.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(660, 900), 10, 6, 0, 8), '#F4E8D8', grad=0.3, light=LT)
    g.tag('sand, close')
    if frond:
        for k in range(16): a = 2.4 + k * 0.05; g.stroke([(1300, 300), (1300 + np.cos(a) * 520, 300 + np.sin(a) * 300 + k * 18)], '#3A8A3A' if k % 2 else '#2E6A2E', 18, 4)
        g.tag('palm frond, close')
    return g


def family(name, poses, view='34', exprs=('neutral', 'neutral', 'neutral'), facing=1, W_=900, H_=900, tint=None, seed=0, hold=(None, None, None)):
    L = new_layer(W_, H_, name, krita=True); base = H_ - 30
    for k, ((w, x, h), p) in enumerate(zip((('tavita', 220, 680), ('sina', 430, 640), ('losa', 600, 450)), poses)):
        figure(L, x if facing > 0 else W_ - x, base - (k % 2) * 6, h, w, p, facing=facing, view=view, expr=exprs[k], look=(facing, 0), hold=hold[k], rng=np.random.default_rng(seed + k), tint=tint)
    L.tag('Sina, Tavita and Losa'); return L


def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Sina', props=None, blinks=(1,)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k in blinks else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])


if want('s01'):
    d = D['s01']; s = Shot('s01', d, 'wide', [[0, 540, 1000, 1.06], [d, 560, 950, 1.0]], 'Apia, 29 December 2011'); rng = np.random.default_rng(11)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1010, rng, 'night'); ridge(b, BGW, 1010, rng, 'night'); lagoon(b, BGW, 1000, 1120, rng, 'night')
    cathedral(b, 1000, 1180, 300); b.rect(0, 1120, BGW, BGH, '#3A3A44', grad=0.3, light=LT, rough=0); b.tag('waterfront road'); [b.rect(x, 1500, x + 60, 1510, '#E8E0C8', rough=0) for x in range(0, BGW, 120)]; b.tag('road markings')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'front'); shopfront(m, 40, 560, 460, 300, rng, lit=True); shopfront(m, 760, 560, 400, 280, rng, lit=False, col='#E8D8B8', name_col='#C9302C'); string_lights(m, 0, 1300, 160, rng, sag=60)
    bus(m, 620, 720, 260, rng, col='#3AB0C8', facing=-1); palm(m, 600, 600, 520, rng, lean=0.08); hibiscus_bush(m, 1220, 620, 160, rng)
    s.layer('front', m, 'MID', 0.65, (-110, 860))
    Ls = [family(f'fam{k}', (p, p, p), view='34', exprs=('smile', 'neutral', 'neutral'), tint=NIGHT, seed=5) for k, p in enumerate(('walk_a', 'walk_b'))]
    s.frames(['fam0', 'fam1'], Ls, 'HERO', 0.85, (40, 900), ['family walking home at night'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.45))], path=[[0, 20, 910], [d, 130, 900]])
    g = new_layer(1300, 900, 'fg'); g.poly([(-20, 900), (-20, 640), (1320, 600), (1320, 900)], '#2A2A34', grad=0.3, light=LT); g.tag('kerb, close'); hibiscus_bush(g, 120, 700, 360, rng); s.layer('fg', g, 'FG', 1.3, (-120, 1160), blur=4)
    s.atmo = ATMO_NIGHT; s.save()

if want('s02'):
    d = D['s02']; s = Shot('s02', d, 'medium', cam('push', d, 1.3), 'Bed on Thursday'); rng = np.random.default_rng(22)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, BGH, rng, 'night'); lagoon(b, BGW, 1100, BGH, rng, 'night')
    for k in range(6): px = 80 + k * 230; b.rect(px - 18, 300, px + 18, BGH, '#4A3424', grad=0.3, light=LT, rough=0)
    b.tag('fale posts'); b.poly([(0, 0), (BGW, 0), (BGW, 320), (0, 320)], mix(THATCH, '#1E2A4A', 0.5), grad=0.3, light=LT); [b.stroke([(x, 0), (x + 40, 320)], THATCH_S, 3, alpha=0.6) for x in range(0, BGW, 30)]; b.tag('thatch ceiling')
    b.rect(200, 1100, 420, 1500, '#E8D0A0', rough=0, alpha=0.5); b.tag('rolled blind'); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 600, 'room'); m.rect(-20, 340, 1170, 600, '#E8D0A0', grad=0.3, light=LT, rough=0); [m.stroke([(-20, y), (1170, y)], '#C8A870', 2, alpha=0.6) for y in range(350, 600, 18)]; m.tag('fine mat floor')
    m.poly([(60, 300), (560, 300), (600, 420), (20, 420)], '#F2EEE4', grad=0.3, light=LT); m.poly(ell_pts(180, 300, 120, 40, 0, 16), '#F4F4F0', grad=0.3, light=LT); m.tag('bed with pillow')
    m.poly([(0, 0), (620, 0), (660, 420), (-40, 420)], '#F4F4F8', alpha=0.25); m.tag('mosquito net')
    m.rect(900, 200, 1000, 320, '#C8A040', grad=0.3, light=LT, rough=0); m.poly(ell_pts(950, 180, 34, 44, 0, 12), '#FFE6A0'); m.glow(950, 190, 180, '#FFC870', 0.6); m.tag('kerosene lamp'); m.rect(760, 260, 860, 340, '#3A3A44', rough=0); m.tag('alarm clock')
    m.rect(1040, 120, 1130, 330, '#C9302C', grad=0.3, light=LT, rough=0); m.tag('Bible on a stool'); s.layer('room', m, 'MID', 0.7, (-40, 1230))
    portrait_frames(s, 'sina', ('neutral', 'neutral', 'smile'), (1, 0.1), (40, 480), seed=31, blinks=(1, 2), mouths=[0.35, 0.0, None])
    g = new_layer(1300, 600, 'fg'); g.poly([(-20, 600), (-20, 260), (1320, 220), (1320, 600)], '#F2EEE4', grad=0.3, light=LT); [g.stroke([(x, 240), (x + 40, 600)], '#D8D0C0', 4, alpha=0.5) for x in range(0, 1300, 90)]; g.tag('sheet fold, close'); g.poly(ell_pts(1150, 200, 120, 30, 0, 14), '#E83A4A', grad=0.3, light=LT); g.tag('hibiscus-print pillow'); s.layer('fg', g, 'FG', 1.3, (-120, 1520), blur=5)
    s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFE6A0', opacity=0.25), dict(kind='haze', y=900, height=400, color='#2A3A6A', opacity=0.2)]; s.save()

if want('s03') or want('s10'):
    for sid in [x for x in ('s03', 's10') if want(x)]:
        d = D[sid]; mode = 'dawn' if sid == 's03' else 'sunset'
        s = Shot(sid, d, 'wide', [[0, 540, 940, 1.0], [d, 540, 980, 1.08]] if sid == 's03' else [[0, 560, 950, 1.0], [d, 540, 1000, 1.08]], 'Woke up on Saturday' if sid == 's03' else 'Loop: a day that never was'); rng = np.random.default_rng(33)
        s.layer('bg', village_bg(mode), 'BG', 0.3, BGP)
        s.layer('village', village_mid(mode=mode), 'MID', 0.65, (-110, 1100))
        p = ('shade', 'stand', 'point') if sid == 's03' else ('stand', 'stand', 'stand')
        L = family('fam', p, view='34' if sid == 's03' else 'back', exprs=('surprise', 'smile', 'grin'), seed=7)
        s.layer('fam', L, 'HERO', 0.85, (60, 900), ['family greeting the dawn' if sid == 's03' else 'family watching the sunset'])
        s.layer('fg', sand_fg(), 'FG', 1.3, (-120, 1240), blur=4)
        s.atmo = [ATMO_DAY[0] | dict(color='#FFD8B0'), ATMO_DAY[1], ATMO_DAY[2]]; s.save()

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'medium', cam('push', d, 1.25), 'Friday the 30th never happened'); rng = np.random.default_rng(44)
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#E8D8B8', grad=0.4, light=LT, rough=0, mottle=0.1); [b.stroke([(x, 0), (x, BGH)], '#D8C8A8', 3, alpha=0.5) for x in range(0, BGW, 60)]; b.tag('painted timber wall')
    b.rect(900, 300, 1200, 700, '#8AC8E8', rough=0); [b.stroke([(x, 300), (x, 700)], '#F2EEE4', 8) for x in (900, 1050, 1200)]; palm(b, 1080, 720, 380, rng); b.tag('window with a palm'); b.rect(100, 1400, 600, 1440, '#6A4A2E', rough=0); b.tag('shelf')
    for k, c in enumerate(('#C9302C', '#2E6AC8', '#E8C04A')): b.rect(140 + k * 80, 1300, 200 + k * 80, 1400, c, grad=0.3, light=LT, rough=0)
    b.tag('hymn books'); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 600, 'wall'); m.rect(60, 60, 260, 300, '#F2EEE4', rough=0); m.rect(80, 80, 240, 280, '#8AA0B8', rough=0); m.tag('framed family photo'); m.stroke([(400, 0), (400, 200)], '#3A3A40', 3); m.poly(ell_pts(400, 220, 60, 60, 0, 20), '#F4F0E4', grad=0.3, light=LT); m.tag('wall clock')
    m.poly([(700, 120), (1000, 120), (980, 300), (720, 300)], '#E8D0A0', grad=0.3, light=LT); m.tag('woven fan'); m.poly(ell_pts(560, 520, 160, 30, 0, 16), '#C9302C', alpha=0.0); m.tag('tapa cloth hanging'); [m.rect(600 + k * 60, 380, 640 + k * 60, 560, '#8A5A3A' if k % 2 else '#E8D8B8', rough=0) for k in range(8)]
    m.tag('tapa cloth stripes'); [m.ellipse(80 + k * 40, 340 + 10 * np.sin(k), 14, 14, rng.choice(['#E83A4A', '#F2D060', '#F4F0E8'])) for k in range(10)]; m.tag('flower garland'); m.rect(300, 420, 420, 560, '#3A9A4A', grad=0.3, light=LT, rough=0); m.tag('school certificate'); s.layer('wall', m, 'MID', 0.7, (-40, 1260))
    Ls = []
    for k in range(2):
        L = new_layer(900, 900, f'cal{k}', krita=True); calendar(L, 60, 60, 780, 780, rng, missing=True, torn=float(k))
        hand(L, 700, 560 + k * 40, 160, -2.2, grip=True, col=CAST['losa']['skin']); L.tag("Losa's hand tearing the page"); L.tag('December 2011 wall calendar'); Ls.append(L)
    s.frames(['cal0', 'cal1'], Ls, 'HERO', 0.8, (90, 480), ['calendar with Friday 30 missing'], schedule=[[0, 0], [d * 0.5, 1]])  # pos set below
    g = new_layer(1300, 600, 'fg'); g.poly(ell_pts(140, 300, 260, 300, 0, 20), '#2E6A2E', grad=0.35, light=LT); [g.poly(ell_pts(100 + rng.uniform(-150, 150), 260 + rng.uniform(-200, 200), 60, 36, rng.uniform(0, 3), 10), '#3A8A3A', grad=0.3, light=LT) for _ in range(8)]; g.tag('potted plant, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=5)
    s.atmo = ATMO_ROOM; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'wide', cam('push', d, 1.15), 'Across the date line'); rng = np.random.default_rng(55)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1100, rng, 'day'); ridge(b, BGW, 1100, rng); lagoon(b, BGW, 1090, 1300, rng)
    for k in range(6): px = 60 + k * 240; b.rect(px - 16, 360, px + 16, BGH, '#5A3E28', grad=0.3, light=LT, rough=0)
    b.poly([(-20, 0), (BGW + 20, 0), (BGW + 20, 380), (-20, 380)], THATCH, grad=0.3, light=LT, mottle=0.15); [b.stroke([(x, 0), (x + 30, 380)], THATCH_S, 3, alpha=0.5) for x in range(0, BGW, 28)]; b.tag('school fale roof'); b.tag('open fale sides')
    b.rect(0, 1300, BGW, BGH, '#C8A870', grad=0.3, light=LT, rough=0); b.tag('pebble floor'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'class'); m.rect(60, 120, 520, 400, '#2E4A3A', grad=0.2, light=LT, rough=0); m.rect(50, 110, 530, 124, '#8A6A48', rough=0); [m.stroke([(100 + k * 40, 200 + 30 * np.sin(k)), (130 + k * 40, 230)], '#F4F4F0', 3, alpha=0.8) for k in range(9)]; m.tag('blackboard with a date-line sketch')
    m.rect(820, 100, 1240, 380, '#F2EEE4', rough=0); m.rect(840, 120, 1220, 360, '#8AC8E8', rough=0); [m.poly(ell_pts(rng.uniform(860, 1200), rng.uniform(140, 340), 30, 16, 0, 10, 0.3, rng), '#C8A060') for _ in range(4)]; m.stroke([(1030, 120), (1030, 200), (1060, 240), (1030, 360)], '#E83A3A', 4); m.tag('Pacific wall map')
    for x in (100, 420, 760, 1100): m.rect(x, 520, x + 180, 560, '#A8805A', grad=0.3, light=LT, rough=0); [m.stroke([(x + d_, 560), (x + d_, 660)], '#6A4A2E', 6) for d_ in (10, 170)]
    m.tag('school desks'); [m.rect(x + 40, 500, x + 120, 520, c, rough=0) for x, c in ((100, '#C9302C'), (760, '#2E6AC8'))]; m.tag('exercise books')
    m.poly(ell_pts(640, 300, 50, 50, 0, 20), '#F4F0E4', grad=0.3, light=LT); m.stroke([(640, 300), (640, 260)], '#1A1A1A', 4); m.tag('classroom clock'); m.rect(600, 420, 700, 500, '#C8A060', grad=0.3, light=LT, rough=0); m.tag('woven basket of chalk')
    m.stroke([(560, 60), (560, 0)], '#3A3A40', 2); [m.poly([(x, 40 + (x % 3) * 4), (x + 30, 40), (x + 15, 70)], c) for x, c in zip(range(520, 820, 40), ['#C9302C', '#2E6AC8', '#F2EEE4'] * 3)]; m.tag('Samoan flag bunting')
    hibiscus_bush(m, 1240, 640, 160, rng); m.poly([(20, 640), (40, 560), (100, 560), (120, 640)], '#3A6A9A', grad=0.3, light=LT); m.tag('water jug'); m.tag('slippers by the step')
    s.layer('class', m, 'MID', 0.65, (-110, 1060))
    Ls = []
    for k in range(2):
        L = new_layer(900, 1000, f'globe{k}', krita=True); globe(L, 450, 420, 340, np.random.default_rng(5), shift=float(k)); globe_stand(L, 450, 420, 340); L.tag('globe with the date line'); Ls.append(L)
    s.frames(['globe0', 'globe1'], Ls, 'HERO', 0.85, (90, 640), ['globe with the date line jumping east of Samoa'], schedule=[[0, 0], [d * 0.45, 1]])
    g = new_layer(1300, 800, 'fg'); g.rect(-20, 400, 1320, 800, '#6A4A2E', grad=0.3, light=LT, rough=0); g.tag("teacher's desk, close"); [g.rect(900 + k * 40, 320, 940 + k * 40, 400, c, grad=0.3, light=LT, rough=0) for k, c in enumerate(('#C9302C', '#2E6AC8', '#3A9A4A', '#E8C04A'))]; g.tag('stack of books'); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=5)
    s.atmo = ATMO_DAY[:2]; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'wide', cam('pan', d, 0.6), 'Trading partners'); rng = np.random.default_rng(66)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1000, rng, 'day'); ridge(b, BGW, 1000, rng); lagoon(b, BGW, 990, 1250, rng, reef_y=1010)
    container_ship(b, 700, 1240, 210, rng); gantry(b, 1120, 1300, 520, rng); b.rect(0, 1250, BGW, BGH, '#8A8A86', grad=0.3, light=LT, rough=0); b.tag('wharf apron'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'wharf')
    for c in range(5):
        for r in range(2): m.rect(40 + c * 150, 300 - r * 90, 180 + c * 150, 390 - r * 90, rng.choice(['#C9302C', '#2E6AC8', '#E8C04A', '#3A8A4A', '#E88A3A']), grad=0.3, light=LT, rough=0)
    m.tag('stacked containers'); [m.stroke([(40 + c * 150 + j * 14, 300), (40 + c * 150 + j * 14, 390)], '#00000020', 2) for c in range(5) for j in range(10)]
    m.rect(860, 260, 1080, 380, '#E8E4DA', grad=0.3, light=LT, rough=0); m.rect(1080, 300, 1160, 380, '#C9302C', rough=0); [m.ellipse(x, 390, 20, 20, '#1A1A1A') for x in (900, 1040, 1130)]; m.tag('truck loading copra')
    m.rect(1180, 200, 1280, 390, '#F2EEE4', rough=0); m.tag('customs shed'); m.stroke([(-20, 420), (1320, 420)], '#E8C04A', 8); m.tag('safety line'); [m.ellipse(x, 400, 16, 10, '#3A3A40') for x in (600, 640)]; m.tag('mooring bollards')
    m.poly([(700, 420), (720, 330), (800, 330), (820, 420)], '#A88A60', grad=0.3, light=LT); m.tag('sacks of copra'); m.rect(480, 330, 560, 410, '#E8C04A', grad=0.3, light=LT, rough=0); m.stroke([(480, 330), (440, 250)], '#3A3A40', 6); m.tag('forklift'); m.stroke([(240, 420), (240, 180)], '#5A5A60', 6); m.rect(200, 160, 280, 190, '#F2EEE4', rough=0); m.tag('port sign'); s.layer('wharf', m, 'MID', 0.65, (-110, 1100))
    h = new_layer(800, 900, 'tav', krita=True); figure(h, 300, 870, 660, 'tavita', 'point', facing=1, view='34', expr='talk', mouth=0.5, look=(1, -0.1), rng=np.random.default_rng(3)); figure(h, 560, 870, 640, 'sina', 'stand_34', facing=-1, view='34', expr='smile', look=(-1, 0), hold='paper', rng=np.random.default_rng(4))
    h.tag('Tavita and Sina at the wharf'); s.layer('tav', h, 'HERO', 0.85, (120, 930), ['Tavita and Sina at the port'])
    g = new_layer(1300, 900, 'fg'); g.rect(1100, 200, 1300, 900, '#E8B83A', grad=0.3, light=LT, rough=0); [g.stroke([(1100, y), (1300, y + 60)], '#2A2A2E', 18) for y in range(240, 900, 120)]; g.tag('striped bollard, close'); g.poly([(-20, 900), (-20, 600), (400, 640), (500, 900)], '#6A6A68', grad=0.3, light=LT); g.tag('coiled mooring rope, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1100), blur=4)
    s.atmo = ATMO_DAY; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'medium', cam('push', d, 1.3), 'A whole day behind'); rng = np.random.default_rng(77)
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#F2EAD8', grad=0.4, light=LT, rough=0, mottle=0.08); b.tag('shop wall')
    for k in range(3):
        cx = 250 + k * 420; b.poly(ell_pts(cx, 500, 130, 130, 0, 30), '#F4F4F0', grad=0.35, light=LT); b.stroke([(cx + np.cos(a) * 130, 500 + np.sin(a) * 130) for a in np.linspace(0, 6.3, 40)], '#3A3A44', 8)
        for j in range(12): a = j * 0.5236; b.stroke([(cx + np.cos(a) * 110, 500 + np.sin(a) * 110), (cx + np.cos(a) * 122, 500 + np.sin(a) * 122)], '#3A3A44', 4)
        hh = [-1.2, -2.6, -2.2][k]; b.stroke([(cx, 500), (cx + np.cos(hh) * 70, 500 + np.sin(hh) * 70)], '#1A1A1A', 8); b.stroke([(cx, 500), (cx + np.cos(-1.57) * 100, 500 + np.sin(-1.57) * 100)], '#1A1A1A', 5)
        b.rect(cx - 90, 670, cx + 90, 720, ['#3A9A4A', '#E8C04A', '#2E6AC8'][k], rough=0); [b.rect(cx - 70 + j * 30, 680, cx - 50 + j * 30, 710, '#F2EEE4', rough=0) for j in range(5)]
    b.tag('three wall clocks: Apia, Sydney, Auckland'); b.rect(0, 900, BGW, 940, '#8A6A48', rough=0)
    for k in range(14): b.rect(40 + k * 90, 780, 100 + k * 90, 900, rng.choice(['#C9302C', '#E8C04A', '#3A9A4A', '#E88A3A', '#2E6AC8']), grad=0.3, light=LT, rough=0)
    b.tag('shelves of tins and packets'); b.rect(0, 1400, BGW, 1440, '#8A6A48', rough=0); [b.rect(40 + k * 110, 1300, 120 + k * 110, 1400, rng.choice(['#F2EEE4', '#C9302C', '#E8C04A']), rough=0) for k in range(12)]; s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    m = new_layer(1150, 600, 'counter'); m.rect(-20, 300, 1170, 600, '#8A5A3A', grad=0.3, light=LT, rough=0); m.rect(-20, 290, 1170, 310, '#A87A50', rough=0); m.tag('shop counter')
    m.rect(60, 200, 200, 300, '#3A3A40', grad=0.3, light=LT, rough=0); m.rect(80, 210, 180, 250, '#8AE08A', rough=0); m.tag('cash register'); [m.poly(ell_pts(300 + k * 50, 270, 24, 22, 0, 12), '#6A4A2A', grad=0.4, light=LT) for k in range(4)]; m.tag('coconuts')
    m.rect(860, 160, 1000, 300, '#F2EEE4', grad=0.3, light=LT, rough=0); [m.stroke([(870, 180 + k * 18), (990, 180 + k * 18)], '#5A5A6A', 3) for k in range(6)]; m.tag('order book'); m.rect(1020, 220, 1100, 300, '#2E6AC8', rough=0); m.tag('NZ butter box'); m.rect(600, 210, 760, 300, '#E8C04A', grad=0.3, light=LT, rough=0); m.tag('Australian flour sack')
    s.layer('counter', m, 'MID', 0.7, (-40, 1250))
    def phone(L, k): L.rect(720, 640, 790, 790, '#2A2A30', rough=0); L.rect(728, 652, 782, 760, '#8AC8E8', rough=0); hand(L, 760, 760, 150, -1.9, grip=True, col=CAST['sina']['skin']); L.tag('mobile phone')
    portrait_frames(s, 'sina', ('talk', 'worried', 'talk'), (1, 0.0), (40, 500), seed=33, mouths=[0.5, 0.2, 0.6], props=phone)
    g = new_layer(1300, 600, 'fg'); g.poly([(-20, 600), (-20, 220), (1320, 200), (1320, 600)], '#6A4A2E', grad=0.3, light=LT); g.tag('counter edge, close'); g.rect(1000, 80, 1200, 220, '#F2EEE4', rough=0); [g.stroke([(1020, 100 + k * 20), (1180, 100 + k * 20)], '#5A5A6A', 3) for k in range(6)]; g.tag('receipt pad'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=5)
    s.atmo = ATMO_ROOM; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'wide', [[0, 540, 960, 1.06], [d, 540, 920, 1.0]], 'The 4th of July twice'); rng = np.random.default_rng(88)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1000, rng, 'day'); ridge(b, BGW, 1000, rng); lagoon(b, BGW, 990, 1200, rng)
    tallship(b, 380, 1140, 200, rng); tallship(b, 1050, 1110, 140, rng, flag=None); colonial_house(b, 820, 1320, 360, 320, rng); sand(b, BGW, 1200, BGH, rng)
    for x, h in ((80, 640), (1250, 700)): palm(b, x, 1380, h, rng)
    b.rect(0, 0, BGW, BGH, '#C8A070', rough=0, alpha=0.12); b.tag('sepia 1892 wash'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'shore'); fale(m, 220, 420, 360, 280, rng); m.stroke([(1000, 420), (1000, 60)], '#E8E4DA', 6)
    for j in range(7): m.rect(1004, 60 + j * 9, 1100, 69 + j * 9, '#C9302C' if j % 2 == 0 else '#F2EEE4', rough=0)
    m.rect(1004, 60, 1040, 92, '#2E3A7A', rough=0); m.tag('flagpole with the Stars and Stripes'); m.stroke([(0, 120), (1300, 140)], '#5A4A3A', 2); [m.poly([(x, 124 + x * 0.015), (x + 40, 124 + x * 0.015), (x + 20, 160 + x * 0.015)], ['#C9302C', '#F2EEE4', '#2E3A7A'][i % 3]) for i, x in enumerate(range(0, 1300, 50))]; m.tag('bunting')
    canoe(m, 640, 560, 300, rng); [m.rect(560 + k * 40, 400, 590 + k * 40, 440, '#8A6A48', rough=0) for k in range(3)]; m.tag('trade crates'); m.poly(ell_pts(820, 520, 60, 20, 0, 12), '#E8D0A0'); m.tag('kava bowl'); s.layer('shore', m, 'MID', 0.65, (-110, 1080))
    Ls = []
    for k, p in enumerate(('point', 'stand')):
        L = new_layer(1000, 900, f'cel{k}', krita=True)
        figure(L, 260, 870, 660, 'matai1892', p, facing=1, view='34', expr='grin', mouth=0.4, look=(1, -0.2), rng=np.random.default_rng(1), tint=('#C8A070', 0.12))
        figure(L, 520, 860, 600, 'sina', 'stand_34' if k else 'point', facing=-1, view='34', expr='smile', look=(-1, 0), rng=np.random.default_rng(2), tint=('#C8A070', 0.12))
        figure(L, 740, 870, 440, 'losa', 'point' if k else 'stand', facing=-1, view='34', expr='grin', look=(-1, -0.2), rng=np.random.default_rng(3), tint=('#C8A070', 0.12))
        L.tag('villagers celebrating the double 4th of July, 1892'); Ls.append(L)
    s.frames(['cel0', 'cel1'], Ls, 'HERO', 0.85, (40, 930), ['villagers celebrating, 1892'], schedule=[[0, 0], [d * 0.5, 1]])
    s.layer('fg', sand_fg(), 'FG', 1.3, (-120, 1240), blur=4)
    s.atmo = ATMO_DAY; s.save()

if want('s09'):
    d = D['s09']; s = Shot('s09', d, 'medium', cam('push', d, 1.3), 'The day that does not exist'); rng = np.random.default_rng(99)
    s.layer('bg', village_bg('day', horizon=1150, shore=1300), 'BG', 0.3, BGP, blur=4)
    s.layer('village', village_mid(seed=12), 'MID', 0.7, (-110, 1250))
    def cal(L, k): calendar(L, 90, 860, 380, 380, np.random.default_rng(1), missing=True, torn=1.0); hand(L, 120, 1080, 130, -1.2, grip=True, col=CAST['sina']['skin']); hand(L, 450, 1080, 130, -1.9, grip=True, col=CAST['sina']['skin'])
    portrait_frames(s, 'sina', ('smile', 'smile', 'grin'), (1, 0.0), (40, 480), seed=39, props=cal)
    s.layer('fg', sand_fg(frond=True), 'FG', 1.3, (-120, 1320), blur=5)
    s.atmo = ATMO_DAY; s.save()
