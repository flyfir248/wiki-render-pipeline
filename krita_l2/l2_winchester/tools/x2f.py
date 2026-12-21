"""Winchester house Short (4 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots X2PROJ=<proj> python x2f.py [sids]"""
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
P = os.environ.get('X2PROJ', '/home/user/x2proj')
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
rng = np.random.default_rng(404)

def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Annie', props=None, blinks=(1,)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k in blinks else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])

from env_winchester import *
from env_winchester import sky as wsky
from rig2 import figure
DAY_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF4D8', opacity=0.3), dict(kind='haze', y=900, height=320, color='#F4E8D0', opacity=0.22)]
DUSK_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFD8B0', opacity=0.3), dict(kind='haze', y=900, height=320, color='#C8A0B8', opacity=0.25)]
ROOM_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFE8C0', opacity=0.35), dict(kind='shafts', x=820, angle=-12, count=3, color='#FFF0D8', opacity=0.16)]
SEPIA = dict(contrast=0.96, lift=0.02)


def estate_bg(mode='day', stage=3, hy=1000, lit=0.15, s_=100, cx=660, tower=True, scaffold=False, seed=7, farm=False):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); wsky(b, BGW, hy + 10, r, mode); hills(b, BGW, hy, r, mode)
    orchard(b, BGW, hy, BGH, r, mode=mode)
    if farm: farmhouse(b, cx, hy + 330, s_, r, lit=lit)
    else: mansion(b, cx, hy + 330, s_, r, stage, lit=lit, tower7=tower, scaffold=scaffold)
    return b


def yard_mid(name='yard', seed=3, workers=True, mode='day'):
    r = np.random.default_rng(seed); m = new_layer(1300, 700, name)
    m.rect(-20, 380, 1320, 700, '#A8905A' if mode == 'day' else '#5A4A4A', grad=0.3, light=LT, rough=0, mottle=0.12); m.tag('dirt yard')
    for x in (80, 260): [m.rect(x, 520 - k * 18, x + 180, 538 - k * 18, '#C8A878' if k % 2 else '#B8986A', grad=0.3, light=LT, rough=0) for k in range(5)]
    m.tag('lumber stacks')
    for x in (520, 640): m.stroke([(x, 560), (x + 20, 500), (x + 40, 560)], '#8A6A48', 6); m.stroke([(x + 50, 560), (x + 70, 500), (x + 90, 560)], '#8A6A48', 6); m.rect(x + 10, 496, x + 80, 506, '#A88858', rough=0)
    m.tag('sawhorses'); m.stroke([(1120, 600), (1180, 280)], '#A88858', 7); m.stroke([(1160, 600), (1220, 280)], '#A88858', 7); [m.stroke([(1126 + k * 6, 570 - k * 34), (1166 + k * 6, 570 - k * 34)], '#A88858', 4) for k in range(9)]; m.tag('ladder')
    m.rect(900, 520, 980, 600, '#6A4A2E', grad=0.3, light=LT, rough=0); m.poly(ell_pts(940, 520, 40, 8, 0, 10), '#8A8A90'); m.tag('nail kegs')
    m.poly([(760, 600), (860, 600), (850, 560), (770, 560)], '#5A5A60', grad=0.3, light=LT); m.ellipse(760, 604, 16, 16, '#3A2A1E'); m.tag('wheelbarrow')
    m.poly(ell_pts(450, 640, 100, 14, 0, 12), '#E8D8B0', alpha=0.8); m.tag('sawdust heaps')
    if workers: crowd2(m, r, 360, 1000, 450, 1, 100, 130, key='#FFF0D8', haze='#B8A888', hats=['cap'], props=False); m.tag('carpenters at work')
    return m


def hedge_fg(name='fg', seed=5, mode='day'):
    r = np.random.default_rng(seed); g = new_layer(1300, 700, name); c = '#3A6A30' if mode == 'day' else '#2A3A30'
    for x in np.arange(-40, 1340, 120): g.poly(ell_pts(x, 520, 90, 70, 0, 14, 0.2, r), c, grad=0.45, light=LT)
    g.rect(-20, 520, 1320, 700, shade(c, 0.2), rough=0); g.tag('boxwood hedge, close')
    for _ in range(14): g.poly(ell_pts(r.uniform(0, 1300), r.uniform(420, 600), 10, 8, 0, 8), r.choice(['#F2E0E8', '#E85A6A', '#F2D060']))
    g.tag('roses, close'); return g


if want('s01'):
    d = D['s01']; s = Shot('s01', d, 'wide', [[0, 540, 1000, 1.06], [d, 560, 950, 1.0]], 'Santa Clara Valley, 1886'); rng = np.random.default_rng(11)
    s.layer('bg', estate_bg(farm=True, s_=150, seed=11), 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'lane'); r = np.random.default_rng(1)
    m.rect(-20, 380, 1320, 700, '#9AB060', grad=0.3, light=LT, rough=0, mottle=0.1); m.poly([(500, 380), (700, 380), (1000, 700), (300, 700)], '#D8C090', grad=0.3, light=LT); m.tag('dirt lane')
    for x in (40, 1150): m.stroke([(x, 600), (x, 380)], '#5A4A38', 14); [m.poly(ell_pts(x + r.uniform(-60, 60), 340 + r.uniform(-40, 30), 60, 40, 0, 10, 0.3, r), '#4A7A3A', grad=0.35, light=LT) for _ in range(7)]
    m.tag('apricot trees'); [m.stroke([(x, 420), (x, 470)], '#F2EEE4', 6) for x in range(0, 460, 40)]; m.stroke([(0, 430), (460, 430)], '#F2EEE4', 5); m.stroke([(0, 455), (460, 455)], '#F2EEE4', 5); m.tag('white picket fence')
    m.rect(860, 420, 1000, 500, '#6A4A2E', grad=0.3, light=LT, rough=0); m.ellipse(880, 500, 20, 20, '#3A2A1E'); m.ellipse(980, 500, 20, 20, '#3A2A1E'); m.tag('farm cart'); m.rect(1040, 440, 1070, 500, '#8A6A48', rough=0); m.tag('mailbox post')
    for x in (200, 240): m.poly(ell_pts(x, 650, 16, 10, 0, 10), '#F4F0E8'); m.ellipse(x + 12, 640, 6, 5, '#C83A2A')
    m.tag('hens'); m.poly(ell_pts(700, 600, 50, 18, 0, 12), '#C8A060', grad=0.3, light=LT); m.tag('hay bale'); m.ellipse(620, 470, 30, 30, '#E89A3A'); m.tag('crate of apricots')
    s.layer('lane', m, 'MID', 0.65, (-110, 1100))
    L = new_layer(800, 1000, 'sarah', krita=True); figure(L, 380, 980, 740, 'sarah', 'stand_34', facing=1, view='34', expr='focus', look=(1, -0.1), hold='parasol', rng=np.random.default_rng(1)); L.tag('Sarah Winchester arriving')
    s.layer('sarah', L, 'HERO', 0.85, (0, 880), ['Sarah looking at the farmhouse'])
    s.layer('fg', hedge_fg(), 'FG', 1.3, (-120, 1400), blur=4)
    s.grade = SEPIA; s.atmo = DAY_AT; s.save()

if want('s02'):
    d = D['s02']; s = Shot('s02', d, 'medium', cam('push', d, 1.3), 'Sarah Winchester'); rng = np.random.default_rng(22)
    b = new_layer(BGW, BGH, 'bg'); interior(b, BGW, BGH, np.random.default_rng(2)); fireplace(b, 300, BGH * 0.8, 360, np.random.default_rng(2)); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    m = new_layer(1150, 700, 'desk'); r = np.random.default_rng(2); m.rect(-20, 420, 1170, 460, '#5A3A22', grad=0.3, light=LT, rough=0); m.tag('writing desk')
    m.rect(80, 300, 300, 420, '#E8E0F0', rough=0); [m.stroke([(100, 320 + j * 18), (280, 320 + j * 18)], '#3A4A8A', 2) for j in range(5)]; m.tag('house plans'); m.poly(ell_pts(400, 410, 30, 10, 0, 10), '#1A1A2A'); m.stroke([(400, 400), (430, 340)], '#E8E2D4', 3); m.tag('inkwell')
    m.rect(500, 330, 560, 420, '#C8A040', grad=0.3, light=LT, rough=0); m.poly(ell_pts(530, 320, 40, 14, 0, 10), '#F4F0D0'); m.glow(530, 320, 80, '#FFE0A0', 0.4); m.tag('oil lamp'); m.rect(700, 360, 800, 420, '#8A2A2A', grad=0.3, light=LT, rough=0); m.tag('ledger of accounts'); m.poly(ell_pts(950, 400, 60, 20, 0, 12), '#E8E2D4'); m.tag('tea cup')
    s.layer('desk', m, 'MID', 0.7, (-40, 1120))
    def plans(L, k):
        L.poly([(560, 1040), (980, 1010), (1000, 1300), (540, 1300)], '#3A5A9A', grad=0.3, light=LT); [L.stroke([(600, 1060 + j * 40), (960, 1040 + j * 40)], '#E8F0FF', 2, alpha=0.8) for j in range(6)]
        L.rect(640, 1080, 760, 1180, '#3A5A9A', rough=0); L.stroke([(640, 1080), (760, 1080), (760, 1180), (640, 1180), (640, 1080)], '#E8F0FF', 3); L.rect(780, 1100, 900, 1230, '#3A5A9A', rough=0); L.stroke([(780, 1100), (900, 1100), (900, 1230), (780, 1230), (780, 1100)], '#E8F0FF', 3); L.tag('blueprint of a new wing')
    portrait_frames(s, 'sarah', ('focus', 'focus', 'smile'), (1, 0.25), (40, 470), seed=31, tag='Sarah', props=plans)
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 300, 1320, 600, '#5A3A22', grad=0.35, light=LT, rough=0); g.tag('desk edge, close'); g.poly(ell_pts(1100, 300, 100, 30, 0, 12), '#E8E2D4'); g.tag('lace doily, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=5)
    s.grade = SEPIA; s.atmo = ROOM_AT; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 960, 1.04]], 'Then she kept building'); rng = np.random.default_rng(33)
    b = new_layer(BGW, BGH, 'bg'); r = np.random.default_rng(3); wsky(b, BGW, 1010, r); hills(b, BGW, 1000, r); orchard(b, BGW, 1000, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    Ls = []
    for k in range(3):
        L = new_layer(1300, 900, f'grow{k}'); mansion(L, 650, 860, 90, np.random.default_rng(4), stage=k + 1, lit=0.0, tower7=False, scaffold=True); Ls.append(L)
    s.frames(['grow0', 'grow1', 'grow2'], Ls, 'HERO', 0.6, (-110, 640), ['the house growing wing by wing'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    s.layer('yard', yard_mid(), 'MID', 0.65, (-110, 1160))
    s.layer('fg', hedge_fg('fg', 6), 'FG', 1.3, (-120, 1420), blur=4)
    s.grade = SEPIA; s.atmo = DAY_AT; s.save()

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'wide', [[0, 470, 1000, 1.12], [d, 610, 940, 1.0]], '160 rooms by 1922'); rng = np.random.default_rng(44)
    b = new_layer(BGW, BGH, 'bg'); r = np.random.default_rng(4); wsky(b, BGW, 900, r); hills(b, BGW, 900, r); garden(b, BGW, 900, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    L = new_layer(1400, 1100, 'mansion'); mansion(L, 700, 1000, 108, np.random.default_rng(5), stage=3, lit=0.2); s.layer('mansion', L, 'HERO', 0.6, (-160, 560), ['the sprawling mansion, 1922'])
    m = new_layer(1300, 700, 'grounds'); r = np.random.default_rng(14)
    palm(m, 80, 640, 620, r); palm(m, 1220, 620, 560, r)
    m.poly(ell_pts(650, 560, 120, 30, 0, 16), '#B8B4AC', grad=0.3, light=LT); m.poly(ell_pts(650, 550, 90, 20, 0, 14), '#7AB8E0'); m.stroke([(650, 540), (650, 470)], '#E8F4FF', 6, 2, alpha=0.7); m.tag('fountain')
    m.rect(900, 480, 1100, 560, '#DCEEF4', rough=0, alpha=0.7); m.poly([(900, 480), (1000, 420), (1100, 480)], '#DCEEF4', alpha=0.7); [m.stroke([(x, 420 + abs(x - 1000) * 0.6), (x, 560)], '#F2EEE4', 3) for x in range(910, 1100, 30)]; m.tag('glass conservatory')
    for x in (300, 420, 880): m.poly(ell_pts(x, 600, 40, 50, 0, 12), '#2E5A30', grad=0.4, light=LT)
    m.tag('topiary'); [m.poly(ell_pts(r.uniform(200, 1100), r.uniform(600, 690), 8, 6, 0, 8), r.choice(['#E85A6A', '#F2D060', '#F2E0E8'])) for _ in range(40)]; m.tag('flower beds')
    m.stroke([(500, 690), (520, 600), (560, 560)], '#E8D8B0', 30, 20); m.tag('carriage drive'); m.rect(160, 560, 230, 600, '#E8E2D4', rough=0); m.tag('garden bench'); m.poly(ell_pts(1150, 680, 60, 12, 0, 10), '#5A5A60'); m.tag('stone urn')
    s.layer('grounds', m, 'MID', 0.65, (-110, 1220))
    s.layer('fg', hedge_fg('fg', 7), 'FG', 1.3, (-120, 1330), blur=4)
    s.atmo = DAY_AT; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'wide', cam('push', d, 1.1), 'A door onto thin air'); rng = np.random.default_rng(55)
    b = new_layer(BGW, BGH, 'bg'); r = np.random.default_rng(5); wsky(b, BGW, 1600, r); hills(b, BGW, 1600, r); b.rect(0, 1600, BGW, BGH, '#7AA050', rough=0); b.tag('lawn'); s.layer('bg', b, 'BG', 0.3, BGP)
    Ls = []
    for k in range(2):
        L = new_layer(1200, 1500, f'wall{k}'); r = np.random.default_rng(6)
        wing(L, 80, 1150, 1500, 3, r, fh=420, roof='flat', nwin=4); door_to_nowhere(L, 700, 900, 300, open_=0.0 if k == 0 else 0.8)
        L.tag('the side of the house'); Ls.append(L)
    s.frames(['wall0', 'wall1'], Ls, 'HERO', 0.75, (-60, 280), ['door to nowhere swinging open'], schedule=[[0, 0], [d * 0.45, 1]])
    m = new_layer(1300, 700, 'below'); r = np.random.default_rng(15)
    for x in np.arange(-20, 1320, 110): m.poly(ell_pts(x, 520, 80, 60, 0, 12, 0.2, r), '#3A6A30', grad=0.4, light=LT)
    m.tag('hedge below the door'); m.rect(200, 300, 260, 560, '#A88858', rough=0); m.tag('downpipe'); [m.poly(ell_pts(r.uniform(0, 1300), r.uniform(460, 560), 9, 7, 0, 8), '#E85A6A') for _ in range(20)]; m.tag('roses'); m.poly(ell_pts(800, 600, 60, 16, 0, 10), '#B8B4AC'); m.tag('stepping stones')
    m.stroke([(1000, 560), (1000, 380)], '#5A5A60', 6); m.poly(ell_pts(1000, 370, 18, 24, 0, 10), '#F4F0D0'); m.tag('garden lamp'); m.rect(450, 520, 560, 570, '#6A4A2E', rough=0); m.tag('watering can'); m.stroke([(1150, 560), (1250, 300)], '#A88858', 6); m.tag('leaning rake'); m.poly(ell_pts(650, 480, 40, 30, 0, 10), '#8AA868', alpha=0.9); m.tag('ivy')
    s.layer('below', m, 'MID', 0.7, (-110, 1320))
    g = new_layer(1300, 600, 'fg'); g.poly([(-20, 600), (-20, 260), (300, 240), (360, 600)], '#3A6A30', grad=0.4, light=LT); g.tag('shrub, close'); g.rect(1100, 100, 1180, 600, '#5A4A38', grad=0.35, light=LT, rough=0); g.tag('tree trunk, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1460), blur=5)
    s.atmo = DAY_AT; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'wide', [[0, 540, 1000, 1.0], [d, 540, 880, 1.08]], 'Stairs into the ceiling'); rng = np.random.default_rng(66)
    b = new_layer(BGW, BGH, 'bg'); interior(b, BGW, BGH, np.random.default_rng(6)); s.layer('bg', b, 'BG', 0.3, BGP)
    L = new_layer(1100, 1500, 'stairs'); stairs_to_ceiling(L, 160, 1480, 13, 90, 62, 220, np.random.default_rng(1)); L.tag('stairs ending at the ceiling')
    s.layer('stairs', L, 'HERO', 0.7, (40, 380), ['the staircase to nowhere'])
    m = new_layer(1300, 700, 'room'); r = np.random.default_rng(16)
    fireplace(m, 1050, 640, 260, r, lit=False); m.rect(80, 500, 280, 640, '#6A2E3A', grad=0.4, light=LT, rough=0); m.rect(60, 470, 300, 510, '#7A3A4A', rough=0); m.tag('velvet settee'); m.rect(320, 560, 400, 640, '#5A3A22', rough=0); m.poly(ell_pts(360, 548, 50, 14, 0, 10), '#5A3A22'); m.tag('side table')
    m.poly(ell_pts(360, 520, 20, 30, 0, 10), '#E8D8C0'); m.tag('vase of lilies'); m.poly(ell_pts(650, 680, 300, 30, 0, 16), '#8A3A3A', alpha=0.85); m.tag('Persian rug'); m.rect(560, 200, 700, 320, '#C8A040', rough=0); m.rect(575, 215, 685, 305, '#6A7A5A', rough=0); m.tag('gilt-framed painting'); m.rect(760, 520, 800, 640, '#3A2A22', rough=0); m.tag('umbrella stand'); m.stroke([(860, 640), (860, 400)], '#C8A040', 4); m.tag('brass floor lamp')
    s.layer('room', m, 'MID', 0.75, (-110, 1300))
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 0, 120, 600, '#5A3A22', grad=0.35, light=LT, rough=0); g.tag('door jamb, close'); g.poly(ell_pts(1150, 500, 160, 120, 0, 14), '#3A6A3A', grad=0.4, light=LT); g.tag('potted palm, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1340), blur=5)
    s.atmo = ROOM_AT; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'medium', cam('push', d, 1.3), 'The legend'); rng = np.random.default_rng(77)
    b = new_layer(BGW, BGH, 'bg'); r = np.random.default_rng(7); interior(b, BGW, BGH, r, mode='night')
    for x, y, k in ((260, 700, 1), (1000, 500, -1), (700, 1100, 1)): ghost(b, x, y, 220, r, 0.4, k)
    s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    m = new_layer(1150, 700, 'table'); r = np.random.default_rng(17); seance(m, 575, 700, 520, r); m.rect(60, 300, 200, 700, '#3A2A2A', rough=0); m.tag('tall clock'); m.poly(ell_pts(1000, 420, 60, 60, 0, 16), '#C8A040', alpha=0.8); m.tag('bell'); m.rect(880, 560, 960, 640, '#5A3A22', rough=0); m.tag('spirit cabinet'); [m.ellipse(r.uniform(100, 1100), r.uniform(100, 300), 3, 3, '#E8F0FF', alpha=0.7) for _ in range(20)]; m.tag('drifting motes')
    s.layer('table', m, 'MID', 0.7, (-40, 1180))
    portrait_frames(s, 'sarah', ('worried', 'worried', 'surprise'), (-1, -0.1), (40, 470), seed=33, tag='Sarah at midnight', mouths=[None, None, 0.6])
    g = new_layer(1300, 600, 'fg'); g.poly(ell_pts(650, 500, 800, 160, 0, 20), '#2A1A22', grad=0.3, light=LT); g.tag('table edge, close'); g.poly([(1080, 300), (1090, 180), (1100, 300)], '#FFD060'); g.glow(1090, 220, 120, '#FFC870', 0.5); g.tag('candle, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1420), blur=5)
    s.grade = dict(contrast=1.02, lift=-0.02); s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#C8D8FF', opacity=0.35), dict(kind='haze', y=700, height=500, color='#4A4A7A', opacity=0.25)]; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'wide', cam('push', d, 1.08), '18 April 1906'); rng = np.random.default_rng(88)
    b = new_layer(BGW, BGH, 'bg'); r = np.random.default_rng(8); wsky(b, BGW, 1000, r, 'storm'); hills(b, BGW, 1000, r); orchard(b, BGW, 1000, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    Ls = []
    for k, (ang, fallen) in enumerate(((0.0, False), (0.25, False), (0.0, True))):
        L = new_layer(1300, 1300, f'quake{k}'); r = np.random.default_rng(9)
        mansion(L, 650, 1260, 92, r, stage=2, lit=0.0, tower7=False)
        if not fallen:
            tx, tb, tw, th = 520, 1260 - 260 * 0.92, 66, 700
            pts_base = (tx, tb)
            c, s_ = np.cos(ang), np.sin(ang)
            def R(px, py): dx, dy = px - tx, py - tb; return (tx + dx * c - dy * s_, tb + dx * s_ + dy * c)
            body = [R(tx - tw / 2, tb), R(tx - tw / 2, tb - th), R(tx + tw / 2, tb - th), R(tx + tw / 2, tb)]
            L.poly(body, SIDING, grad=0.45, light=LT, smooth=False)
            for j in range(7): yy = tb - 60 - j * 95; L.poly([R(tx - 14, yy - 30), R(tx + 14, yy - 30), R(tx + 14, yy + 20), R(tx - 14, yy + 20)], '#3A4A5A', smooth=False); L.poly([R(tx - 20, yy - 36), R(tx + 20, yy - 36), R(tx + 20, yy - 30), R(tx - 20, yy - 30)], TRIM, smooth=False)
            L.poly([R(tx - tw * 0.6, tb - th), R(tx, tb - th - 110), R(tx + tw * 0.6, tb - th)], ROOF_D, smooth=False); L.tag('the seven-storey tower')
            if k == 1: [L.stroke([(tx - 200 + j * 80, tb + 20), (tx - 180 + j * 80, tb - 30)], '#5A4A38', 3, alpha=0.7) for j in range(6)]; L.tag('the ground shaking')
        else:
            rubble(L, 420, 1240, 220, r); [L.poly(ell_pts(r.uniform(250, 650), r.uniform(950, 1200), r.uniform(60, 120), r.uniform(40, 80), 0, 12, 0.3, r), '#C8B8A0', alpha=0.45) for _ in range(10)]; L.tag('dust cloud')
        L.tag('the 1906 earthquake'); Ls.append(L)
    s.frames(['quake0', 'quake1', 'quake2'], Ls, 'HERO', 0.6, (-110, 560), ['the tower toppling in 1906'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.6, 2]])
    s.layer('yard', yard_mid('yard', 8, workers=True), 'MID', 0.65, (-110, 1180))
    s.layer('fg', hedge_fg('fg', 8), 'FG', 1.3, (-120, 1380), blur=4)
    s.grade = SEPIA; s.atmo = [dict(kind='dust', count=120, box=[0, 600, 1080, 1920], color='#D8C8A8', opacity=0.45), dict(kind='haze', y=1000, height=400, color='#C8B8A0', opacity=0.3)]; s.save()

if want('s09'):
    d = D['s09']; s = Shot('s09', d, 'wide', cam('pan', d, 0.6), 'Rooms added onto rooms'); rng = np.random.default_rng(99)
    b = new_layer(BGW, BGH, 'bg'); r = np.random.default_rng(10); wsky(b, BGW, 700, r); hills(b, BGW, 700, r); orchard(b, BGW, 700, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    L = new_layer(1400, 1400, 'jumble'); r = np.random.default_rng(11)
    for (x0, x1, base, fl, rf) in ((0, 300, 1380, 3, 'gable'), (280, 520, 1300, 2, 'mansard'), (500, 760, 1380, 4, 'gable'), (740, 960, 1250, 2, 'flat'), (940, 1180, 1380, 3, 'gable'), (1160, 1400, 1320, 2, 'mansard'), (120, 360, 980, 2, 'gable'), (620, 840, 860, 2, 'gable'), (1000, 1220, 1000, 1, 'gable')):
        wing(L, x0, x1, base, fl, r, fh=120, roof=rf, lit=0.1)
    turret(L, 460, 1100, 60, 400, r); turret(L, 980, 1100, 54, 360, r, cupola=True); window(L, 880, 720, 40, 70, stained=True); L.rect(400, 700, 440, 760, '#7A2E2A', rough=0); L.tag('a window looking into another room'); L.tag('rooms stacked onto rooms')
    s.layer('jumble', L, 'HERO', 0.7, (-160, 520), ['a maze of rooftops and wings'])
    m = yard_mid('yard', 9, workers=True); s.layer('yard', m, 'MID', 0.75, (-110, 1300))
    s.layer('fg', hedge_fg('fg', 9), 'FG', 1.3, (-120, 1460), blur=4)
    s.atmo = DAY_AT; s.save()

if want('s10'):
    d = D['s10']; s = Shot('s10', d, 'medium', cam('push', d, 1.2), 'The easy-riser stairs'); rng = np.random.default_rng(100)
    b = new_layer(BGW, BGH, 'bg'); interior(b, BGW, BGH, np.random.default_rng(12)); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 1000, 'stair'); r = np.random.default_rng(12); tiny_stairs(m, 120, 1000, 14, r, rise=18, run=44); m.rect(900, 600, 1100, 1000, '#6A2E3A', grad=0.3, light=LT, rough=0); m.tag('velvet curtain'); m.rect(60, 300, 200, 400, '#C8A040', rough=0); m.tag('framed photograph'); m.stroke([(1050, 0), (1050, 300)], '#C8A040', 4); m.poly(ell_pts(1050, 320, 30, 40, 0, 12), '#FFF2C0'); m.glow(1050, 320, 120, '#FFE8A0', 0.4); m.tag('wall sconce'); m.poly(ell_pts(560, 990, 400, 20, 0, 16), '#8A3A3A', alpha=0.8); m.tag('stair runner'); m.stroke([(760, 0), (760, 560)], '#5A3A22', 10); m.tag('banister post'); m.stroke([(980, 560), (980, 300)], '#3A2A22', 6); [m.stroke([(980, 320), (980 + d * 40, 360)], '#3A2A22', 4) for d in (-1, 1)]; m.poly(ell_pts(1020, 370, 30, 12, 0, 10), '#2A2A2E'); m.tag('hat stand with a bonnet')
    s.layer('stair', m, 'MID', 0.7, (-40, 900))
    Ls = []
    for k, p in enumerate(('climb', 'stand_34', 'climb')):
        L = new_layer(800, 1100, f'climb{k}', krita=True); figure(L, 380, 1080 - k * 16, 820, 'sarah_old', p, facing=1, view='34', expr='focus' if k < 2 else 'smile', look=(1, -0.3), hold='cane', rng=np.random.default_rng(1)); L.tag('Sarah climbing the tiny steps'); Ls.append(L)
    s.frames(['climb0', 'climb1', 'climb2'], Ls, 'HERO', 0.85, (180, 820), ['Sarah, older, on the easy-riser stairs'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.65, 2]], path=[[0, 180, 820], [d, 300, 760]])
    g = new_layer(1300, 600, 'fg'); g.rect(-20, 0, 120, 600, '#5A3A22', grad=0.35, light=LT, rough=0); g.tag('newel post, close'); g.rect(-20, 400, 1320, 600, '#5A3A22', grad=0.35, light=LT, rough=0); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=5)
    s.grade = SEPIA; s.atmo = ROOM_AT; s.save()

if want('s11'):
    d = D['s11']; s = Shot('s11', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 1000, 1.06]], 'Winchester House today'); rng = np.random.default_rng(111)
    b = new_layer(BGW, BGH, 'bg'); r = np.random.default_rng(13); wsky(b, BGW, 900, r, 'dusk'); hills(b, BGW, 900, r, 'dusk'); garden(b, BGW, 900, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    L = new_layer(1400, 1100, 'mansion'); mansion(L, 700, 1000, 104, np.random.default_rng(5), stage=3, lit=0.6, tower7=False); s.layer('mansion', L, 'HERO', 0.6, (-160, 560), ['the house at dusk, windows lit'])
    m = new_layer(1300, 700, 'visitors'); r = np.random.default_rng(13); m.rect(-20, 380, 1320, 700, '#5A7A4A', grad=0.3, light=LT, rough=0); m.tag('lawn at dusk')
    crowd2(m, r, 200, 1100, 480, 2, 150, 200, key='#FFD8B0', haze='#8A7A9A', hats=['none'], props=False); m.tag('tour group')
    palm(m, 80, 600, 500, r); m.stroke([(1200, 600), (1200, 380)], '#2A2A2E', 6); m.poly(ell_pts(1200, 370, 18, 24, 0, 10), '#FFE8A0'); m.glow(1200, 370, 100, '#FFE0A0', 0.5); m.tag('lamp post'); m.rect(1000, 480, 1160, 540, '#2A2A2E', rough=0); m.tag('tour sign'); m.poly(ell_pts(650, 640, 200, 20, 0, 14), '#D8C8A8'); m.tag('path')
    m.rect(140, 420, 260, 540, '#7A2E2A', grad=0.3, light=LT, rough=0); m.rect(160, 440, 240, 490, '#FFE8A0', rough=0); m.tag('ticket booth'); m.rect(900, 560, 980, 620, '#E8E2D4', rough=0); m.tag('garden bench')
    s.layer('visitors', m, 'MID', 0.65, (-110, 1220))
    s.layer('fg', hedge_fg('fg', 11, 'dusk'), 'FG', 1.3, (-120, 1440), blur=4)
    s.atmo = DUSK_AT; s.save()
