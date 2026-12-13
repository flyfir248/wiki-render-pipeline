"""Pitch drop Short (3 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots D2PROJ=<proj> python d2f.py [sids]"""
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
P = os.environ.get('D2PROJ', '/home/user/d2proj')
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
rng = np.random.default_rng(303)

def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Annie', props=None, blinks=(1,)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k in blinks else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])

from env_pitch import *
from rig2 import figure
LAB_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFF4D8', opacity=0.35), dict(kind='shafts', x=200, angle=-14, count=3, color='#FFF6E0', opacity=0.16)]
COR_AT = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.25), dict(kind='haze', y=900, height=400, color='#E8ECF0', opacity=0.18)]
NIGHT_AT = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#B8D8F0', opacity=0.3), dict(kind='haze', y=900, height=400, color='#3A4A6A', opacity=0.25)]
SEPIA = dict(contrast=0.96, lift=0.02)


def lab_bg(mode='day', seed=7):
    b = new_layer(BGW, BGH, 'bg'); lab_room(b, BGW, BGH, np.random.default_rng(seed), mode); return b


def microscope(L, x, base, s):
    L.poly(ell_pts(x, base - s * 0.05, s * 0.35, s * 0.08, 0, 12), '#2A2A2E', grad=0.3, light=LT); L.stroke([(x - s * 0.1, base - s * 0.1), (x - s * 0.2, base - s * 0.7)], BRASS, s * 0.12)
    L.stroke([(x - s * 0.05, base - s * 0.5), (x + s * 0.15, base - s * 1.1)], BRASS, s * 0.14, s * 0.1); L.rect(x - s * 0.25, base - s * 0.45, x + s * 0.25, base - s * 0.4, '#2A2A2E', rough=0); L.ellipse(x + s * 0.17, base - s * 1.12, s * 0.07, s * 0.04, '#2A2A2E'); L.tag('brass microscope')


def books_stack(L, x, base, s, rng, n=4):
    y = base
    for k in range(n):
        h = s * rng.uniform(0.1, 0.16); w = s * rng.uniform(0.7, 1.0); c = rng.choice(['#7A2E2A', '#2E4A6A', '#3A5A3A', '#8A6A3A'])
        L.rect(x - w / 2 + rng.uniform(-8, 8), y - h, x + w / 2, y, c, grad=0.3, light=LT, rough=0); L.stroke([(x - w / 2 + 6, y - h / 2), (x + w / 2 - 6, y - h / 2)], '#C8A040', 2, alpha=0.7); y -= h
    L.tag('stack of physics texts')


def bench_mid(name='bench', seed=3, funnel=dict(fill=0.5, cut=False, drop=0.0), pot=False, slab=False, x0=520):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name)
    glass_cabinet(m, 160, 520, 300, 520, r)
    bench(m, x0, 1320, 330, 800, r)
    if funnel: retort_funnel(m, x0 + 200, 330, 380, r, **funnel)
    if pot: pitch_pot(m, x0 + 430, 330, 110, r)
    bunsen(m, x0 + 560, 330, 120, lit=True); microscope(m, x0 + 700, 330, 180); books_stack(m, 1240, 330, 160, r)
    beaker(m, x0 + 330, 330, 60, 80, 0, r, 0.5); m.rect(x0 + 380, 300, x0 + 470, 330, '#F2EEE4', rough=0); [m.stroke([(x0 + 386, 306 + j * 6), (x0 + 464, 306 + j * 6)], '#8A8478', 1.5) for j in range(4)]; m.tag('lab notebook')
    m.poly(ell_pts(x0 + 500, 324, 12, 6, 0, 10), '#1A1A2A'); m.stroke([(x0 + 500, 318), (x0 + 520, 270)], '#E8E2D4', 3); m.tag('inkwell and quill')
    m.stroke([(x0 + 620, 330), (x0 + 640, 200)], '#E8E8EC', 6); m.ellipse(x0 + 620, 328, 6, 6, '#C83A3A'); m.tag('thermometer')
    return m


def bench_fg(name='fg'):
    g = new_layer(1300, 700, name); g.rect(-20, 300, 1320, 700, TEAK, grad=0.35, light=LT, rough=0); g.stroke([(-20, 304), (1320, 304)], light(TEAK, 0.4), 6); g.tag('bench edge, close')
    g.rect(800, 200, 1100, 310, '#F2EEE4', rough=0); [g.stroke([(820, 220 + j * 16), (1080, 220 + j * 16)], '#8A8478', 3) for j in range(5)]; g.tag('open notebook, close')
    return g


if want('s01'):
    d = D['s01']; s = Shot('s01', d, 'wide', [[0, 540, 1000, 1.06], [d, 560, 950, 1.0]], 'Brisbane, 1927'); rng = np.random.default_rng(11)
    s.layer('bg', lab_bg(), 'BG', 0.3, BGP)
    s.layer('bench', bench_mid(funnel=None, pot=False), 'MID', 0.65, (-110, 1080))
    L = new_layer(1000, 1100, 'pour', krita=True); h_ = 860; u_ = h_ / 7.4
    J = figure(L, 290, 1080, h_, 'prof1927', 'pour', facing=1, view='34', expr='focus', look=(1, 0.4), hold='pot', rng=np.random.default_rng(1))
    c_ = (J['nwr'] + J['fwr']) / 2 + np.array([0.3 * u_, 0.1 * u_]); end = c_ + np.array([0.58 * u_ + 0.45 * u_, -0.58 * u_ + 2.4 * u_])
    fh = 420; fb = end[1] + 0.72 * fh - 0.06 * fh
    L.rect(end[0] - 150, fb, end[0] + 230, fb + 26, TEAK, grad=0.3, light=LT, rough=0); L.rect(end[0] - 130, fb + 26, end[0] - 104, 1100, TEAK_D, rough=0); L.rect(end[0] + 184, fb + 26, end[0] + 210, 1100, TEAK_D, rough=0); L.tag('small work table')
    retort_funnel(L, end[0], fb, fh, np.random.default_rng(2), fill=0.3, cut=False); bunsen(L, end[0] + 160, fb, 110, lit=True)
    figure(L, 290, 1080, h_, 'prof1927', 'pour', facing=1, view='34', expr='focus', look=(1, 0.4), hold='pot', rng=np.random.default_rng(1))
    L.tag('the professor pouring hot pitch'); s.layer('pour', L, 'HERO', 0.85, (0, 830), ['professor pouring hot pitch into the funnel'])
    s.layer('fg', bench_fg(), 'FG', 1.3, (-120, 1500), blur=4)
    s.grade = SEPIA; s.atmo = LAB_AT; s.save()

if want('s02'):
    d = D['s02']; s = Shot('s02', d, 'medium', cam('push', d, 1.3), '...and waited'); rng = np.random.default_rng(22)
    s.layer('bg', lab_bg(seed=8), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1150, 700, 'shelf'); r = np.random.default_rng(2); m.rect(-20, 420, 1170, 450, TEAK, grad=0.3, light=LT, rough=0); m.tag('shelf')
    retort_funnel(m, 900, 420, 360, r, fill=0.85, cut=False); m.stroke([(860, 120), (870, 60), (850, 0)], '#F4F4F0', 6, 2, alpha=0.35); m.tag('pitch cooling in the funnel')
    m.rect(80, 300, 200, 420, '#E8DCC0', rough=0); m.tag('labelled jar'); m.poly(ell_pts(300, 400, 40, 20, 0, 12), BRASS, grad=0.4, light=LT); m.tag('brass weights'); calendar_years(m, 500, 260, 140, 1927, r); clock_ = m.poly(ell_pts(680, 330, 50, 50, 0, 20), TEAK_D, grad=0.4, light=LT); m.poly(ell_pts(680, 330, 40, 40, 0, 20), '#F4F0E4'); m.tag('desk clock')
    s.layer('shelf', m, 'MID', 0.7, (-40, 1000))
    def watch(L, k):
        L.poly(ell_pts(760, 1120, 70, 70, 0, 20), BRASS, grad=0.5, light=LT); L.poly(ell_pts(760, 1120, 56, 56, 0, 20), '#F4F0E4'); L.stroke([(760, 1120), (760, 1080 + k * 10)], '#1A1A1A', 4); L.stroke([(760, 1120), (790 - k * 20, 1130)], '#1A1A1A', 4); L.stroke([(760, 1050), (740, 1000)], BRASS, 4)
        hand(L, 760, 1180, 170, -1.6, grip=True, col=CAST['prof1927']['skin']); L.tag('pocket watch')
    portrait_frames(s, 'prof1927', ('focus', 'focus', 'smile'), (1, 0.15), (40, 470), seed=31, tag='the professor', props=watch)
    s.layer('fg', bench_fg(), 'FG', 1.3, (-120, 1400), blur=5)
    s.grade = SEPIA; s.atmo = LAB_AT; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'wide', cam('push', d, 1.1), 'Shatters like glass'); rng = np.random.default_rng(33)
    s.layer('bg', lab_bg(seed=9), 'BG', 0.3, BGP)
    s.layer('bench', bench_mid('bench', 4, funnel=dict(fill=0.85, cut=False), x0=640), 'MID', 0.65, (-110, 1080))
    Ls = []
    for k, (p, br) in enumerate((('raise', 0.0), ('strike', 1.0))):
        L = new_layer(1000, 1100, f'ham{k}', krita=True); r = np.random.default_rng(5)
        L.rect(380, 760, 900, 790, TEAK, grad=0.3, light=LT, rough=0); L.rect(400, 790, 430, 1060, TEAK_D, rough=0); L.rect(850, 790, 880, 1060, TEAK_D, rough=0); L.tag('small work table')
        pitch_slab(L, 650, 740, 170, r, br)
        figure(L, 280, 1090, 860, 'prof1927', p, facing=1, view='34', expr='focus' if k == 0 else 'grin', look=(1, 0.4), hold='hammer', rng=np.random.default_rng(1))
        L.tag('the professor hammering a slab of pitch'); Ls.append(L)
    s.frames(['ham0', 'ham1'], Ls, 'HERO', 0.85, (0, 820), ['pitch shattering under a hammer'], schedule=[[0, 0], [d * 0.45, 1]])
    s.layer('fg', bench_fg(), 'FG', 1.3, (-120, 1560), blur=4)
    s.grade = SEPIA; s.atmo = LAB_AT; s.save()

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 900, 1.1]], 'The first drop, 1938'); rng = np.random.default_rng(44)
    s.layer('bg', lab_bg(seed=10), 'BG', 0.3, BGP, blur=2)
    m = new_layer(1300, 800, 'store'); r = np.random.default_rng(4)
    m.rect(-20, 520, 1320, 560, TEAK, grad=0.3, light=LT, rough=0); m.tag('long shelf'); calendar_years(m, 180, 300, 180, 1938, r)
    for x in (380, 470): m.rect(x, 420, x + 80, 520, '#B8A080', grad=0.3, light=LT, rough=0); m.stroke([(x, 450), (x + 80, 450)], '#8A7050', 3)
    m.tag('cardboard boxes'); m.stroke([(1100, 300), (1180, 380), (1260, 300)], '#E8E8E8', 1.5, alpha=0.6); m.stroke([(1180, 300), (1180, 380)], '#E8E8E8', 1.5, alpha=0.6); m.tag('cobweb')
    m.poly([(1000, 520), (1060, 380), (1160, 400), (1220, 520)], '#E8E2D4', grad=0.3, light=LT); m.tag('dust sheet'); m.rect(560, 460, 620, 520, '#3A4A3A', rough=0); m.tag('old tin'); m.poly(ell_pts(720, 490, 40, 30, 0, 12), '#8A6A48', grad=0.3, light=LT); m.tag('rolled chart')
    m.rect(820, 560, 880, 800, TEAK_D, rough=0); m.rect(780, 540, 920, 570, TEAK, rough=0); m.tag('stool')
    s.layer('store', m, 'MID', 0.65, (-110, 860))
    Ls = []
    for k, t in enumerate((0.3, 0.75, 1.0)):
        L = new_layer(800, 1000, f'drop{k}', krita=False); r = np.random.default_rng(6)
        sb = retort_funnel(L, 420, 980, 880, r, fill=0.8, cut=True, drop=t if k < 2 else 0.0)
        beaker(L, 420, 980, 160, 170, 1 if k == 2 else 0, r); L.tag('the first drop' if k == 2 else 'a drop stretching'); Ls.append(L)
    s.frames(['drop0', 'drop1', 'drop2'], Ls, 'HERO', 0.8, (140, 820), ['the cut funnel and the first drop'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.75, 2]])
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 300, 1320, 600, TEAK, grad=0.35, light=LT, rough=0); g.tag('shelf edge, close'); g.poly(ell_pts(1100, 300, 120, 30, 0, 12), '#C8C0B0', alpha=0.6); g.tag('dust, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1420), blur=5)
    s.grade = SEPIA; s.atmo = LAB_AT; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'wide', cam('push', d, 1.1), 'Thicker than water'); rng = np.random.default_rng(55)
    s.layer('bg', lab_bg(seed=11), 'BG', 0.3, BGP, blur=2)
    m = bench_mid('bench', 5, funnel=None, x0=-20); s.layer('bench', m, 'MID', 0.65, (-110, 1080))
    Ls = []
    for k in range(2):
        L = new_layer(1000, 1000, f'cmp{k}'); r = np.random.default_rng(7)
        sb = retort_funnel(L, 280, 960, 640, r, fill=0.6 - 0.1 * k, cut=True, drop=0.0, liquid='#7AB8E0')
        L.rect(272, sb, 288, 820, '#7AB8E0', rough=0, alpha=0.85); [L.ellipse(280 + r.uniform(-30, 30), 820 + r.uniform(-20, 10), 6, 6, '#BFE4F8', alpha=0.8) for _ in range(8 + k * 3)]; beaker(L, 280, 960, 160, 160, 0, r, 0.4 + 0.3 * k); L.tag('water pouring straight through')
        sb2 = retort_funnel(L, 720, 960, 640, r, fill=0.85, cut=True, drop=0.08 + 0.02 * k); beaker(L, 720, 960, 160, 160, 0, r); L.tag('pitch barely moving')
        Ls.append(L)
    s.frames(['cmp0', 'cmp1'], Ls, 'HERO', 0.85, (40, 860), ['water vs pitch, side by side'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.25))])
    s.layer('fg', bench_fg(), 'FG', 1.3, (-120, 1580), blur=4)
    s.grade = SEPIA; s.atmo = LAB_AT; s.save()


def cor_bg(night=False, seed=7):
    b = new_layer(BGW, BGH, 'bg'); corridor(b, BGW, BGH, np.random.default_rng(seed), night); return b


if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 940, 1.08]], 'Nine drops in a century'); rng = np.random.default_rng(66)
    s.layer('bg', cor_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'hall'); r = np.random.default_rng(6)
    crowd2(m, r, 0, 1300, 700, 2, 150, 220, key='#FFFFFF', haze='#C8C8D0', hats=['none'], props=False); m.tag('students passing')
    m.rect(40, 520, 180, 700, '#3A6A9A', grad=0.3, light=LT, rough=0); m.tag('recycling bin'); m.rect(1100, 380, 1260, 700, '#C8302C', grad=0.3, light=LT, rough=0); m.rect(1120, 400, 1240, 520, '#F4F2EC', rough=0); m.tag('vending machine')
    m.rect(500, 300, 800, 360, '#2A3A5A', rough=0); m.rect(510, 310, 790, 350, '#E8C040', rough=0, alpha=0.9); m.tag('sign: The Pitch Drop Experiment'); m.poly(ell_pts(400, 690, 60, 10, 0, 10), '#A8A49A', alpha=0.6); m.tag('scuffs on the floor')
    m.rect(900, 560, 1000, 700, '#8A8A90', grad=0.3, light=LT, rough=0); m.tag('bench seat'); m.poly(ell_pts(950, 550, 30, 14, 0, 10), '#E8C040'); m.tag('backpack left on the seat'); m.stroke([(240, 700), (240, 500)], '#5A5A60', 6); m.poly(ell_pts(240, 480, 50, 30, 0, 12), '#3A7A3A', grad=0.3, light=LT); m.tag('potted plant')
    s.layer('hall', m, 'MID', 0.65, (-110, 1060))
    L = new_layer(900, 1000, 'cab', krita=False); r = np.random.default_rng(3); glass_cabinet(L, 450, 980, 620, 940, r, modern=True, shelves=False); bell_jar(L, 450, 700, 560, r, drop=0.5, drops=9, glow=True); L.tag('nine fallen drops')
    s.layer('cab', L, 'HERO', 0.85, (90, 860), ['the display cabinet with nine drops'])
    g = new_layer(1300, 600, 'fg'); r = np.random.default_rng(16); g.rect(-20, 200, 140, 600, '#C8C4BA', grad=0.3, light=LT, rough=0); g.tag('doorframe, close'); g.rect(1100, 300, 1320, 600, '#5A5A60', grad=0.3, light=LT, rough=0); g.tag('railing, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=5)
    s.atmo = COR_AT; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'medium', cam('push', d, 1.3), 'The keeper, 1988'); rng = np.random.default_rng(77)
    s.layer('bg', cor_bg(seed=8), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1150, 700, 'office'); r = np.random.default_rng(7); m.rect(-20, 400, 1170, 440, '#8A6A48', grad=0.3, light=LT, rough=0); m.tag('desk')
    bell_jar(m, 900, 400, 340, r, drop=0.9, drops=6); m.rect(80, 280, 260, 400, '#E8E4DA', grad=0.3, light=LT, rough=0); m.rect(100, 300, 240, 380, '#3A6A5A', rough=0); m.tag('1980s computer'); m.rect(300, 360, 420, 400, '#F4F2EC', rough=0); m.tag('logbook'); m.poly(ell_pts(500, 390, 30, 10, 0, 10), '#C8A040'); m.tag('biscuit tin'); m.rect(560, 330, 600, 400, '#3A3A40', rough=0); m.tag('desk lamp')
    s.layer('office', m, 'MID', 0.7, (-40, 1100))
    def mug(L, k):
        L.rect(700, 1060, 830, 1210, '#C9502C', grad=0.4, light=LT, rough=0); L.stroke([(830, 1100), (870, 1110), (870, 1160), (830, 1170)], '#C9502C', 14); [L.stroke([(730 + j * 30, 1050), (740 + j * 30, 990), (725 + j * 30, 940)], '#FFFFFF', 6, 2, alpha=0.35) for j in range(3)]
        hand(L, 700, 1150, 160, 0.0, grip=True, col=CAST['custodian']['skin']); L.tag('mug of tea')
    portrait_frames(s, 'custodian', ('smile', 'neutral', 'surprise'), (-1, 0.05), (40, 470), seed=35, tag='the keeper', props=mug, mouths=[None, None, 0.6])
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 300, 1320, 600, '#8A6A48', grad=0.35, light=LT, rough=0); g.tag('desk edge, close'); g.poly(ell_pts(1100, 300, 140, 40, 0, 12), '#E8E4DA'); g.tag('saucer, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=5)
    s.atmo = COR_AT; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'wide', cam('pan', d, 0.5), 'Missed it'); rng = np.random.default_rng(88)
    s.layer('bg', cor_bg(seed=9), 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'hall'); r = np.random.default_rng(8)
    m.rect(40, 420, 180, 600, '#3A6A9A', grad=0.3, light=LT, rough=0); m.tag('bin'); m.rect(220, 300, 420, 600, '#8A8A90', grad=0.3, light=LT, rough=0); m.tag('filing cabinet'); m.rect(460, 500, 560, 600, '#8A8A90', grad=0.3, light=LT, rough=0); m.tag('step stool')
    m.stroke([(1240, 600), (1240, 400)], '#5A5A60', 6); m.poly(ell_pts(1240, 380, 50, 30, 0, 12), '#3A7A3A', grad=0.3, light=LT); m.tag('pot plant'); m.rect(600, 200, 760, 280, '#F4F2EC', rough=0); m.tag('exit sign'); m.rect(800, 520, 900, 600, '#C8A040', grad=0.3, light=LT, rough=0); m.tag('box of drop records'); m.rect(280, 100, 400, 200, '#2A2A2E', rough=0); m.tag('noticeboard clock'); m.poly(ell_pts(700, 590, 80, 10, 0, 10), '#A8A49A', alpha=0.6); m.tag('floor mat')
    s.layer('hall', m, 'MID', 0.6, (-110, 1180))
    Ls = []
    for k in range(2):
        L = new_layer(700, 1000, f'cab{k}'); r = np.random.default_rng(3); glass_cabinet(L, 350, 980, 520, 900, r, modern=True, shelves=False); bell_jar(L, 350, 700, 480, r, drop=0.95 if k == 0 else 0.0, drops=7 if k == 0 else 8, glow=True); L.tag('the drop falls'); Ls.append(L)
    s.frames(['cab0', 'cab1'], Ls, 'HERO', 0.7, (480, 900), ['the eighth drop falls'], schedule=[[0, 0], [d * 0.6, 1]])
    Ws = []
    for k, p in enumerate(('walk_a', 'walk_b')):
        L = new_layer(700, 1000, f'walk{k}', krita=True); figure(L, 350, 970, 700, 'custodian', p, facing=-1, view='34', expr='smile', look=(-1, 0), hold='mug', rng=np.random.default_rng(2)); L.tag('the keeper stepping out for tea'); Ws.append(L)
    s.frames(['walk0', 'walk1'], Ws, 'HERO', 0.85, (240, 900), ['the keeper walking away'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.42))], path=[[0, 240, 900], [d, -140, 910]])
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 100, 160, 600, '#C8C4BA', grad=0.3, light=LT, rough=0); g.tag('doorframe, close'); g.rect(1200, 200, 1320, 600, '#8A6A48', grad=0.3, light=LT, rough=0); g.tag('open door, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=5)
    s.atmo = COR_AT; s.save()

if want('s09'):
    d = D['s09']; s = Shot('s09', d, 'wide', cam('push', d, 1.1), 'Then the camera failed, 2000'); rng = np.random.default_rng(99)
    s.layer('bg', cor_bg(night=True, seed=10), 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'night'); r = np.random.default_rng(9)
    m.rect(-20, 520, 1320, 560, '#4A4A52', grad=0.3, light=LT, rough=0); m.tag('desk'); m.rect(60, 400, 200, 520, '#2A2A2E', rough=0); m.tag('VHS recorder stack'); [m.ellipse(80 + j * 30, 430, 4, 4, '#3AE83A') for j in range(3)]; m.tag('status lights')
    m.rect(240, 460, 340, 520, '#1A1A1E', rough=0); m.tag('tapes'); m.stroke([(400, 520), (500, 380)], '#2A2A2E', 4); m.tag('cables'); m.rect(1100, 440, 1240, 520, '#3A3A40', rough=0); m.tag('desk lamp, off'); m.poly(ell_pts(700, 510, 40, 12, 0, 10), '#C9502C'); m.tag('cold mug'); m.rect(820, 470, 960, 520, '#E8E4DA', rough=0); m.tag('logbook open at 2000')
    s.layer('night', m, 'MID', 0.65, (-110, 1100))
    Ls = []
    for k in range(3):
        L = new_layer(1000, 1100, f'cam{k}'); r = np.random.default_rng(4)
        cctv(L, 160, 160, 260, rec=k == 0)
        monitor(L, 300, 560, 380, 280, r, static=k > 0, content=(lambda L_, x, y, w, h: bell_jar(L_, x, y + h * 0.45, h * 0.85, np.random.default_rng(1), drop=0.9, drops=8)) if k == 0 else None)
        bell_jar(L, 760, 1060, 520, r, drop=0.9 if k < 2 else 0.0, drops=8 if k < 2 else 9, glow=True); L.tag('the ninth drop falls unseen'); Ls.append(L)
    s.frames(['cam0', 'cam1', 'cam2'], Ls, 'HERO', 0.85, (40, 760), ['camera fails as the ninth drop falls'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.65, 2]])
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 300, 1320, 600, '#3A3A42', grad=0.35, light=LT, rough=0); g.tag('desk edge, close'); g.rect(900, 200, 1200, 310, '#E8E4DA', rough=0); g.tag('maintenance report, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1560), blur=5)
    s.atmo = NIGHT_AT; s.save()

if want('s10'):
    d = D['s10']; s = Shot('s10', d, 'medium', cam('push', d, 1.2), 'Watching live'); rng = np.random.default_rng(100)
    s.layer('bg', cor_bg(seed=11), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1150, 700, 'desk'); r = np.random.default_rng(10); m.rect(-20, 420, 1170, 460, '#C8B898', grad=0.3, light=LT, rough=0); m.tag('desk')
    m.rect(60, 320, 200, 420, '#E8E4DA', rough=0); m.tag('textbooks'); m.poly(ell_pts(300, 410, 34, 12, 0, 10), '#3A8A6A'); m.tag('water bottle'); m.rect(900, 340, 1060, 420, '#2A2A2E', rough=0); m.tag('headphones on the desk'); m.poly(ell_pts(760, 410, 40, 12, 0, 10), '#E8C040'); m.tag('sticky notes'); m.rect(480, 380, 560, 420, '#C9302C', rough=0); m.tag('coffee cup')
    s.layer('desk', m, 'MID', 0.7, (-40, 1200))
    def laptop(L, k):
        L.poly([(560, 1060), (1000, 1060), (1040, 1300), (520, 1300)], '#B8BCC4', grad=0.4, light=LT); L.rect(590, 780, 980, 1060, '#1E2A30', rough=0)
        bell_jar(L, 785, 1040, 220, np.random.default_rng(1), drop=0.4 + 0.1 * k, drops=9, glow=True); L.rect(610, 795, 690, 830, '#E83A3A', rough=0); L.rect(622, 805, 678, 820, '#FFFFFF', rough=0, alpha=0.9); L.tag('live stream of the pitch drop')
    portrait_frames(s, 'student', ('focus', 'focus', 'grin'), (1, 0.3), (-60, 470), seed=39, tag='a student watching', props=laptop)
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 300, 1320, 600, '#C8B898', grad=0.35, light=LT, rough=0); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1420), blur=5)
    s.atmo = COR_AT; s.save()

if want('s11'):
    d = D['s11']; s = Shot('s11', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 900, 1.12]], 'Drop ten is forming'); rng = np.random.default_rng(111)
    s.layer('bg', cor_bg(night=True, seed=12), 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'hall'); r = np.random.default_rng(11)
    m.rect(40, 420, 180, 600, '#2A3A5A', grad=0.3, light=LT, rough=0); m.tag('bin'); m.rect(1100, 280, 1260, 600, '#8A2A2A', grad=0.3, light=LT, rough=0); m.rect(1120, 300, 1240, 420, '#C8D8E8', rough=0, alpha=0.8); m.glow(1180, 360, 120, '#C8D8E8', 0.3); m.tag('vending machine glowing')
    m.rect(600, 200, 760, 260, '#3AE83A', rough=0, alpha=0.8); m.glow(680, 230, 100, '#3AE83A', 0.3); m.tag('exit sign'); m.stroke([(240, 600), (240, 420)], '#3A3A40', 6); m.poly(ell_pts(240, 400, 50, 30, 0, 12), '#2A4A2A', grad=0.3, light=LT); m.tag('pot plant'); m.rect(900, 540, 1000, 600, '#4A4A52', rough=0); m.tag('bench seat'); m.poly(ell_pts(500, 590, 120, 10, 0, 10), '#6A7A9A', alpha=0.5); m.tag('moonlight on the floor'); m.rect(300, 120, 420, 200, '#2A2A2E', rough=0); m.tag('clock'); cctv(m, 820, 120, 120, rec=True)
    s.layer('hall', m, 'MID', 0.6, (-110, 1180))
    L = new_layer(900, 1000, 'cab10', krita=False); r = np.random.default_rng(3); glass_cabinet(L, 450, 980, 620, 940, r, modern=True, shelves=False); bell_jar(L, 450, 700, 560, r, drop=0.85, drops=9, glow=True); L.tag('drop ten forming')
    s.layer('cab10', L, 'HERO', 0.85, (90, 860), ['the tenth drop forming'])
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 100, 160, 600, '#3A3E4A', grad=0.3, light=LT, rough=0); g.tag('doorframe, close'); g.rect(1100, 300, 1320, 600, '#2A2A32', grad=0.3, light=LT, rough=0); g.tag('railing, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=5)
    s.atmo = NIGHT_AT; s.save()
