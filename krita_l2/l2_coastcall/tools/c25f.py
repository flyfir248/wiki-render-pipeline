"""Coast-to-coast call Short (25 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python c25f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j25')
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
rng = np.random.default_rng(1915)

def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Annie', props=None, blinks=(1,)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k in blinks else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])

def walker_frames(s, who, poses, pos, h=520, view='back', facing=1, sched=None, path=None, depth=0.85, objects=None, hold=None, tint=None, W=520, H=760, fps=None, key=None):
    Ls = []; key = key or who[:3]
    for k, p in enumerate(poses):
        L = new_layer(W, H, f'{key}{k}', krita=True); figure(L, W / 2, H - 30, h, who, p, facing=facing, view=view, hold=hold, tint=tint, rng=np.random.default_rng(40 + k))
        L.tag(objects[0] if objects else who); Ls.append(L)
    extra = {}
    if sched: extra['schedule'] = sched
    if path: extra['path'] = path
    if fps: extra['fps'] = fps
    s.frames([f'{key}{k}' for k in range(len(Ls))], Ls, 'HERO', depth, pos, objects or [who], **extra)


def walk_sched(d, step=0.42, n=2):
    return [[round(t, 2), k % n] for k, t in enumerate(np.arange(0, d, step))]


def walk_sched(d, step=0.42, n=2):
    return [[round(t, 2), k % n] for k, t in enumerate(np.arange(0, d, step))]



from env_call import *
from rig2 import figure
from crowd2 import crowd2
import crowd2 as C2
C2.COATS = ['#2A2A30', '#3A3A44', '#4A4038', '#2A3040', '#3A2E28', '#1E2228']
ROOM_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE8C8', opacity=0.3), dict(kind='shafts', count=3, color='#FFF0D8', opacity=0.12)]
OUT_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF4D8', opacity=0.3), dict(kind='birds', count=6, box=[0, 150, 1080, 700], color='#2A2A30', opacity=0.7)]
GRADE = dict(contrast=1.06, lift=0.02, warm=0.04)


def room_bg(seed, city='ny'):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); office(b, BGW, BGH, r, city); b.tag('a coat stand'); b.stroke([(BGW * 0.92, BGH * 0.75), (BGW * 0.92, BGH * 0.45)], WALNUT, 8); b.poly(ell_pts(BGW * 0.92, BGH * 0.48, 40, 70, 0, 12), '#2A2A30'); return b


def desk_mid(seed, lifted=0.0):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, 'desk'); desk(m, 1300, 300, 800, r); candlestick(m, 300, 300, 260, lift=lifted); m.tag('a candlestick telephone')
    m.rect(500, 250, 700, 300, '#F2EAD6', rough=0); m.tag('telegrams'); m.rect(760, 230, 820, 300, '#2A2A30', rough=0); m.tag('an inkwell'); m.rect(880, 220, 1000, 300, '#2A4A2A', rough=0); m.tag('a desk lamp'); m.poly([(860, 220), (940, 160), (1020, 220)], '#3A6A3A', smooth=False); m.glow(940, 230, 80, '#FFF0C8', 0.4); m.rect(1080, 240, 1240, 300, '#8A2A2A', rough=0); m.tag('a leather folder'); m.poly(ell_pts(150, 290, 40, 10, 0, 12), BRASS); m.tag('a brass bell push')
    return m


# ---- s01 wide: 25 Jan 1915, Bell picks up a phone in New York
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'New York')
    s.layer('bg', room_bg(1), 'BG', 0.3, BGP)
    r = np.random.default_rng(2); m = new_layer(1300, 1100, 'room'); crowd2(m, r, 0, 1300, 380, 1, 170, 200, key='#FFE8C8', haze='#6A4A30', hats=['none'], props=False); m.tag('AT&T officials watching'); desk(m, 1300, 640, 1100, r); candlestick(m, 750, 640, 200); m.tag('the telephone'); m.rect(900, 590, 1050, 640, '#F2EAD6', rough=0); m.tag('telegrams'); m.rect(150, 600, 210, 640, '#2A2A30', rough=0); m.tag('an inkwell'); m.tag('a press camera'); m.rect(1150, 400, 1240, 470, '#1A1A1E', rough=0); m.stroke([(1195, 470), (1170, 640)], '#3A3A40', 4); m.stroke([(1195, 470), (1225, 640)], '#3A3A40', 4); m.tag('a flag of the USA'); m.stroke([(60, 640), (60, 300)], BRASS, 5); m.rect(60, 300, 200, 380, '#C9302C', rough=0); m.rect(60, 300, 120, 340, '#2A4A8A', rough=0); m.tag('the flag'); m.poly(ell_pts(1000, 600, 50, 30, 0, 12), '#E8E0D0'); m.rect(970, 560, 1030, 600, '#C8C4BC', rough=0); m.tag('a water jug')
    s.layer('room', m, 'MID', 0.55, (-110, 640))
    walker_frames(s, 'bell1915', ['stand', 'stand_34', 'stand_34'], (380, 1020), h=440, view='34', facing=1, sched=[[0, 0], [D['s01'] * 0.45, 1]], depth=0.75, objects=['Alexander Graham Bell picking up the phone'], key='bel')
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, WALNUT, rough=0, grad=0.3); g.tag('a chair back, close'); g.poly(ell_pts(1150, 420, 120, 90, 0, 14), '#1A1A1E'); g.tag('a reporter\'s hat, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Bell at the telephone
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Bell')
    s.layer('bg', room_bg(3), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'bell1915', ['focus', 'smile', 'focus'], (1, 0), (-40, 520), tag='Alexander Graham Bell, 67', props=lambda L, k: earpiece(L, 760, 620, 220))
    s.layer('desk', desk_mid(4, lifted=1.0), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, shade(WALNUT, 0.3), rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s03 medium: Thomas Watson in San Francisco
if want('s03'):
    s = Shot('s03', D['s03'], 'medium', cam('push', D['s03'], 1.2), 'Watson')
    s.layer('bg', room_bg(5, 'sf'), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'watson1915', ['focus', 'smile', 'smile'], (-1, 0), (60, 520), tag='Thomas Watson in San Francisco', props=lambda L, k: earpiece(L, 230, 620, 220))
    s.layer('desk', desk_mid(6, lifted=1.0), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, shade(WALNUT, 0.3), rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s04 wide: across America, 3,400 miles
if want('s04'):
    s = Shot('s04', D['s04'], 'wide', cam('push', D['s04'], 1.1), 'Map')
    r = np.random.default_rng(7); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#2A4A5A', rough=0); b.tag('a wall map room'); [b.stroke([(0, y), (BGW, y)], '#3A5A6A', 2) for y in range(0, BGH, 120)]; [b.stroke([(x, 0), (x, BGH)], '#3A5A6A', 2) for x in range(0, BGW, 120)]; b.tag('a grid of latitude lines'); b.poly(ell_pts(BGW * 0.15, BGH * 0.15, 90, 90, 0, 24), '#C8B888', alpha=0.5); b.tag('a compass rose'); b.rect(BGW * 0.75, BGH * 0.08, BGW * 0.95, BGH * 0.2, '#C8B888', alpha=0.4, rough=0); b.tag('a legend box'); b.tag('ocean blue')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'charts'); m.tag('a desk of charts'); m.rect(-20, 900, 1320, 1300, WALNUT, rough=0); [m.rect(x, 880, x + 200, 960, '#F2EAD6', rough=0) for x in (100, 500, 900)]; m.tag('rolled maps'); m.poly(ell_pts(300, 950, 120, 20, 0, 12), '#E8DCC0'); m.tag('pins'); [m.ellipse(x, 940, 6, 6, '#C9302C') for x in (200, 700, 1100)]; m.tag('a ruler'); m.rect(600, 980, 1000, 1000, BRASS, rough=0); m.tag('a magnifier'); m.poly(ell_pts(1150, 1000, 50, 50, 0, 16), '#B8D8E8', alpha=0.6); m.tag('city labels'); m.tag('New York'); m.tag('San Francisco')
    s.layer('charts', m, 'MID', 0.55, (-110, 500))
    fr = []
    for k in range(4):
        L = new_layer(1100, 800, f'map{k}', krita=True); map_us(L, 50, 150, 1000, np.random.default_rng(8), prog=(k + 1) / 4); L.tag('the line across America'); fr.append(L)
    d = s.dur; s.frames([f'map{k}' for k in range(4)], fr, 'HERO', 0.75, (100, 700), ['the line across America'], schedule=[[d * k / 4, k] for k in range(4)])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, shade(WALNUT, 0.3), rough=0); g.tag('desk edge, close'); g.poly(ell_pts(1150, 420, 80, 100, 0, 14), '#1A1A1E'); g.tag('a lamp, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s05 wide: 4,750 miles of line strung
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('track', D['s05'], 0.5), 'Poles')
    r = np.random.default_rng(9); b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1300, r, '#5A8AC8', '#F4E8D0'); rockies(b, BGW, 1300, r); b.rect(0, 1250, BGW, BGH, '#D8B080', rough=0); b.tag('the plains')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'line'); desert(m, 1300, 500, 1100, r); mesas(m, 1300, 520, r); poles(m, 1200, -100, 800, 520, r, 7, 4, persp=0.6); m.tag('telephone poles across the desert'); m.tag('copper wires'); wire_spool(m, 1000, 900, 140); m.tag('a wire spool'); m.tag('a supply wagon'); m.rect(150, 700, 330, 780, '#8A6A44', rough=0); [m.poly(ell_pts(x, 790, 24, 24, 0, 12), '#3A2A1E') for x in (180, 300)]; m.tag('a mule team'); m.poly(ell_pts(80, 760, 50, 24, 0, 12), '#6A5A4A'); m.tag('a work camp'); m.poly([(450, 720), (500, 670), (550, 720)], '#E8DCC0', smooth=False)
    s.layer('line', m, 'MID', 0.55, (-110, 640))
    fr = []
    for k in range(3):
        L = new_layer(600, 1000, f'lm{k}', krita=True); L.stroke([(300, 1000), (300, 60)], '#6A4A30', 22); L.stroke([(180, 120), (420, 120)], '#6A4A30', 14); [L.poly(ell_pts(x, 105, 10, 14, 0, 10), '#7AB0C8') for x in (200, 260, 340, 400)]; [L.stroke([(0, 110 + j * 6), (600, 118 + j * 6)], COPPER, 3) for j in range(2)]
        lineman(L, 330, 260 + k * 60, 220); L.tag('a lineman stringing the wire'); fr.append(L)
    d = s.dur; s.frames(['lm0', 'lm1', 'lm2'], fr, 'HERO', 0.75, (300, 500), ['a lineman stringing the wire'], schedule=[[0, 2], [d * 0.33, 1], [d * 0.66, 0]])
    g = new_layer(1300, 700, 'fg'); [g.poly(ell_pts(x, 620, 110, 60, 0, 12, 0.3, r), '#6A7A4A') for x in (100, 1200)]; g.tag('sagebrush, close'); g.poly(ell_pts(700, 660, 160, 40, 0, 12), '#A87A50'); g.tag('a rock, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = OUT_AT; s.grade = GRADE; s.save()

# ---- s06 medium: repeating his first words of 1876
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.25), 'Words')
    s.layer('bg', room_bg(10), 'BG', 0.3, BGP, blur=5)
    def old_phone(L, k):
        L.rect(680, 880, 1000, 1100, '#C8A048', grad=0.3, light=LT, rough=0); L.rect(700, 900, 980, 1080, '#2A2A30', rough=0)
        L.rect(800, 960, 880, 1060, WALNUT, rough=0); L.poly([(780, 960), (900, 960), (870, 920), (810, 920)], '#3A3A40', smooth=False); L.poly(ell_pts(840, 920, 40, 12, 0, 12), '#5A5A60')
    portrait_frames(s, 'bell1915', ['talk', 'smile', 'talk'], (1, 0), (-40, 520), mouths=[0.6, None, 0.7], tag='Bell speaking into the phone', props=old_phone)
    s.layer('desk', desk_mid(11, lifted=1.0), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, shade(WALNUT, 0.3), rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s07 wide: "Mr Watson, come here. I want you."
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Come here')
    r = np.random.default_rng(12); b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, BGH, r, '#2A3A5A', '#E8D0B0'); b.tag('a split view of the country'); poles(b, BGW + 100, -100, 1500, 600, r, 9, 3, persp=0.0); b.tag('the wire overhead'); b.poly([(-20, 1500), (BGW * 0.3, 1300), (BGW * 0.6, 1450), (BGW + 20, 1250), (BGW + 20, BGH), (-20, BGH)], '#8A7A5A'); b.tag('hills along the route')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'pair'); m.rect(0, 300, 620, 900, '#6A4A30', rough=0); m.tag('the New York office'); m.rect(680, 300, 1300, 900, '#8A6A40', rough=0); m.tag('the San Francisco office'); m.rect(20, 320, 300, 520, '#B8C4D0', rough=0); m.tag('Manhattan window'); m.rect(1000, 320, 1280, 520, '#F4D8A8', rough=0); m.poly([(1000, 470), (1140, 420), (1280, 460), (1280, 520), (1000, 520)], '#8A9A6A'); m.tag('a window on the bay'); desk(m, 620, 800, 900, r); m.rect(680, 800, 1300, 900, WALNUT, rough=0); m.tag('two desks'); candlestick(m, 450, 800, 160, 1); candlestick(m, 860, 800, 160, 1); m.tag('two telephones')
    figure(m, 250, 800, 380, 'bell1915', 'stand_34', facing=1, rng=np.random.default_rng(13)); figure(m, 1060, 800, 380, 'watson1915', 'stand_34', facing=-1, rng=np.random.default_rng(14)); m.tag('Bell and Watson')
    s.layer('pair', m, 'MID', 0.55, (-110, 640))
    fr = []
    for k in range(3):
        L = new_layer(1100, 400, f'wave{k}', krita=True)
        for j in range(5): a = (j + k * 0.33) / 5; L.stroke([(100 + a * 900 + np.cos(t) * 30, 200 + np.sin(t) * 60) for t in np.linspace(-1.2, 1.2, 10)], '#F4D03A', 6, alpha=0.9)
        L.stroke([(80, 200), (1020, 200)], COPPER, 3); L.tag('his voice travelling down the wire'); fr.append(L)
    d = s.dur; s.frames(['wave0', 'wave1', 'wave2'], fr, 'HERO', 0.75, (100, 1000), ['his voice travelling down the wire'], schedule=[[round(t, 2), k % 3] for k, t in enumerate(np.arange(0, d, 0.15))])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, shade(WALNUT, 0.3), rough=0); g.tag('a desk edge, close'); g.rect(600, 300, 700, 700, '#2A2A30', rough=0); g.tag('the dividing frame')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s08 medium: Watson answered
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Answer')
    s.layer('bg', room_bg(15, 'sf'), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'watson1915', ['grin', 'talk', 'grin'], (-1, 0), (60, 520), mouths=[None, 0.6, None], tag='Watson answering', props=lambda L, k: earpiece(L, 230, 620, 220))
    s.layer('desk', desk_mid(16, lifted=1.0), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, shade(WALNUT, 0.3), rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s09 wide: "It will take me five days to get there now!"
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Five days')
    s.layer('bg', room_bg(17, 'sf'), 'BG', 0.3, BGP)
    r = np.random.default_rng(18); m = new_layer(1300, 1100, 'room'); crowd2(m, r, 0, 1300, 380, 1, 170, 200, key='#FFE8C8', haze='#8A6A40', hats=['none'], props=False); m.tag('officials laughing'); desk(m, 1300, 640, 1100, r); candlestick(m, 750, 640, 200, 1); m.tag('the telephone'); m.rect(900, 590, 1050, 640, '#F2EAD6', rough=0); m.tag('telegrams'); m.rect(100, 320, 330, 560, '#F4ECD8', rough=0); m.rect(120, 340, 310, 440, '#2A4A2A', rough=0); m.poly([(140, 420), (180, 380), (290, 380), (300, 420)], '#1A1A1E', smooth=False); m.tag('a railway poster'); m.tag('a calendar'); m.rect(1100, 320, 1250, 500, '#F4F2EC', rough=0); [m.rect(1110 + (j % 5) * 28, 360 + (j // 5) * 26, 1130 + (j % 5) * 28, 378 + (j // 5) * 26, '#C9302C' if j < 5 else '#8A8A90', rough=0) for j in range(25)]; m.tag('five days marked'); m.tag('a fern'); m.poly(ell_pts(60, 600, 50, 60, 0, 14), '#3A6A3A')
    s.layer('room', m, 'MID', 0.55, (-110, 640))
    walker_frames(s, 'watson1915', ['stand_34', 'stand', 'point'], (420, 1020), h=440, view='34', facing=-1, sched=[[0, 0], [D['s09'] * 0.4, 2]], depth=0.75, objects=['Watson laughing down the line'], key='wat')
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, WALNUT, rough=0, grad=0.3); g.tag('a chair back, close'); g.poly(ell_pts(150, 420, 120, 90, 0, 14), '#1A1A1E'); g.tag('a hat, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
