"""First radio broadcast Short (13 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python m13f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j13')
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
rng = np.random.default_rng(1910)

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



from env_met import *
from env_met import nsky
from rig2 import figure
from crowd2 import crowd2
NIGHT_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE8C0', opacity=0.3), dict(kind='leaves', count=50, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.4)]
STAGE_AT = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#FFE8B0', opacity=0.35), dict(kind='shafts', count=3, color='#FFE0A0', opacity=0.14)]
CAB_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFE8C0', opacity=0.3), dict(kind='shafts', count=2, color='#FFE0A0', opacity=0.1)]
GRADE = dict(contrast=1.06, lift=0.02)


def stage_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); stage(b, BGW, BGH, r); return b


def cabin_bg(seed=9):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); cabin(b, BGW, BGH, r); return b


def desk_mid(seed, name='desk', crackle=0.0):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); m.rect(-20, 300, 1320, 800, '#5A3A1E', rough=0, grad=0.3); m.tag('operator\'s desk')
    receiver(m, 300, 300, 200, r, crackle); m.rect(700, 220, 900, 300, '#F8F4E8', rough=0); [m.stroke([(710, 235 + k * 12), (890, 235 + k * 12)], '#4A4A54', 2, smooth=False) for k in range(5)]; m.tag('a message pad')
    m.stroke([(1000, 300), (1060, 120)], '#2A2A30', 6); m.poly(ell_pts(1080, 110, 60, 30, 0, 12), '#2E6A4A'); m.ellipse(1080, 130, 30, 12, AMBER, alpha=0.6); m.tag('green desk lamp')
    m.rect(1150, 230, 1230, 300, '#F4F0E8', rough=0); m.tag('a mug of cocoa'); m.stroke([(560, 300), (600, 220)], '#C9302C', 5); m.tag('a pencil')
    return m


# ---- s01 wide: the Metropolitan Opera House on Broadway, January 1910
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'The Met, 1910')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); nsky(b, BGW, 1200, r); skyline(b, BGW, 1250, r)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'met'); met_house(m, 40, 1260, 700, 560, r); broadway(m, 1300, 700, 1100, r)
    for x in (60, 640, 1240): lamp(m, x, 740, 420)
    brougham(m, 280, 960, 200); motorcar(m, 1000, 1000, 220)
    import crowd2 as C2; _old = C2.COATS; C2.COATS = ['#16161C', '#1E1E28', '#2A2A34', '#3A1A24', '#1A2430', '#F0EEE8']
    crowd2(m, r, 300, 1000, 640, 2, 80, 110, key=AMBER, haze='#1E2440', hats=['bowler', 'none', 'none'], props=False); C2.COATS = _old; m.tag('opera-goers in evening dress')
    s.layer('met', m, 'MID', 0.55, (-110, 600))
    walker_frames(s, 'deforest', ['walk_a', 'walk_b'], (420, 1060), h=400, view='back', sched=walk_sched(D['s01']), path=[[0, 420, 1100], [D['s01'], 480, 1030]], depth=0.75, objects=['Lee de Forest heading in'], key='lee')
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#E8EEF4', rough=0, grad=0.2); [g.ellipse(r.uniform(0, 1300), r.uniform(420, 700), r.uniform(40, 100), r.uniform(10, 24), '#FFFFFF') for _ in range(12)]; g.tag('snowbank, close'); g.stroke([(1220, 700), (1220, 0)], '#1A1A22', 14); g.tag('lamp post')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Lee de Forest, inventor
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Lee de Forest')
    s.layer('bg', stage_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'deforest', ['neutral', 'smile', 'focus'], (1, 0.1), (20, 520), tag='inventor Lee de Forest, 36')
    r = np.random.default_rng(10); m = new_layer(1300, 800, 'wings'); m.rect(-20, 300, 1320, 800, '#3A2414', rough=0, grad=0.3); m.tag('backstage boards')
    receiver(m, 250, 330, 160, r); m.tag('his transmitter'); m.rect(600, 200, 760, 320, '#2A2A30', rough=0); [m.ellipse(630 + k * 40, 240, 12, 12, BRASS) for k in range(3)]; m.tag('valve box'); m.stroke([(760, 300), (1000, 340), (1300, 320)], '#1A1A1E', 5); m.tag('coiled cable'); m.rect(1050, 220, 1200, 320, '#E8D8B0', rough=0); m.tag('wiring diagram')
    s.layer('wings', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(120, 0, 300, 700, VELVET, grad=0.5, light=LT, rough=0); g.tag('curtain edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1200), blur=6)
    s.atmo = STAGE_AT; s.grade = GRADE; s.save()

# ---- s03 wide: send opera through the air: antennas on the opera house roof
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('crane_up', D['s03'], 1.0), 'Through the air')
    r = np.random.default_rng(11); b = new_layer(BGW, BGH, 'bg'); nsky(b, BGW, 1400, r); skyline(b, BGW, 1450, r, lit=0.6)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'roof'); roof(m, 1300, 600, 1100, r); mast(m, 200, 600, 560, r); mast(m, 1100, 600, 560, r); aerial(m, 200, 1100, 50, r)
    m.stroke([(650, 650), (650, 1100)], '#C8C8D0', 3); m.tag('lead-in wire down to the stage'); m.rect(600, 700, 700, 760, '#6A5040', rough=0); m.tag('a roof hatch'); m.tag('water tank'); m.rect(900, 380, 1020, 600, '#5A4030', rough=0); m.poly([(890, 380), (960, 330), (1030, 380)], '#4A3424', smooth=False)
    s.layer('roof', m, 'MID', 0.6, (-110, 820))
    fr = []
    for k in range(3):
        L = new_layer(1100, 800, f'wav{k}', krita=True); waves(L, 550, 700, 120 + k * 60, 4); L.ellipse(550, 700, 30, 30, AMBER); L.tag('opera sent through the air'); fr.append(L)
    d = s.dur; s.frames(['wav0', 'wav1', 'wav2'], fr, 'HERO', 0.75, (-10, 300), ['opera sent through the air'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#C8A870', rough=0, grad=0.3); g.tag('parapet, close'); [g.ellipse(x, 400, 50, 12, '#FFFFFF') for x in range(0, 1300, 130)]; g.tag('snow on the parapet')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s04 medium: 12 Jan, the Tosca test
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Tosca')
    s.layer('bg', stage_bg(12), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'soprano1910', ['talk', 'focus', 'talk'], (1, -0.1), (20, 520), mouths=[0.8, None, 0.9], tag='a soprano singing Tosca')
    r = np.random.default_rng(13); m = new_layer(1300, 800, 'foot'); m.rect(-20, 300, 1320, 800, '#5A3A24', rough=0, grad=0.3); m.tag('stage boards')
    for x in np.arange(30, 1300, 70): m.ellipse(x, 320, 14, 7, AMBER)
    m.tag('footlights'); microphone(m, 900, 320, 200); m.tag('a fan'); m.poly(ell_pts(300, 280, 80, 40, 3.14, 10), '#E8D8B0'); m.tag('a candlestick prop'); m.stroke([(500, 320), (500, 200)], GOLD, 10)
    s.layer('foot', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(1140, 0, 1320, 700, VELVET, grad=0.5, light=LT, rough=0); g.tag('curtain edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1200), blur=6)
    s.atmo = STAGE_AT; s.grade = GRADE; s.save()

# ---- s05 wide: 13 Jan, Enrico Caruso on stage
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Caruso')
    s.layer('bg', stage_bg(14), 'BG', 0.3, BGP)
    r = np.random.default_rng(15); m = new_layer(1300, 1000, 'cast'); m.rect(-20, 700, 1320, 1000, '#5A3A24', rough=0)
    for k, x in enumerate((140, 260, 1040, 1160)): figure(m, x, 760, 340, 'soprano1910' if k % 2 else 'gent1863', 'stand', facing=1 if x < 600 else -1, rng=np.random.default_rng(20 + k))
    m.tag('the chorus'); m.tag('a village cart prop'); m.rect(380, 620, 560, 720, '#7A5A3A', rough=0); m.ellipse(420, 730, 40, 40, '#3A2A1A'); m.tag('stage lanterns'); [m.ellipse(x, 500, 18, 24, AMBER) for x in (420, 880)]
    microphone(m, 650, 900, 260); boxes(m, 1300, 0, r)
    s.layer('cast', m, 'MID', 0.6, (-110, 960))
    walker_frames(s, 'caruso', ['stand', 'point', 'stand'], (290, 780), h=560, view='34', sched=[[0, 0], [D['s05'] * 0.35, 1], [D['s05'] * 0.75, 2]], depth=0.75, objects=['Enrico Caruso singing'], key='car')
    g = new_layer(1300, 700, 'fg'); [g.ellipse(x, 480, 16, 8, AMBER) for x in range(0, 1300, 60)]; g.rect(-20, 480, 1320, 700, '#2A1A10', rough=0); g.tag('footlight rail, close'); crowd2(g, r, 0, 1300, 560, 1, 200, 240, key=AMBER, haze='#1A1010', hats=['none'], props=False); g.tag('heads in the stalls')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = STAGE_AT; s.grade = GRADE; s.save()

# ---- s06 medium: a wireless operator listening, the first public broadcast
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Listening')
    s.layer('bg', cabin_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'operator1910', ['focus', 'surprise', 'smile'], (1, 0.1), (20, 520), tag='a wireless operator listening in',
                    props=lambda L, k: headphones(L, 500, 520, 300))
    s.layer('desk', desk_mid(16), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#4A2A16', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = CAB_AT; s.grade = GRADE; s.save()

# ---- s07 wide: but the result wasn't great: crackle and hiss
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.1), 'Static')
    s.layer('bg', cabin_bg(17), 'BG', 0.3, BGP)
    r = np.random.default_rng(18); m = new_layer(1300, 1000, 'room'); m.rect(-20, 600, 1320, 1000, '#5A3A1E', rough=0); m.tag('desk')
    for k, x in enumerate((180, 1120)): figure(m, x, 900, 400, 'operator1910' if k == 0 else 'deforest', 'stand', facing=1 if k == 0 else -1, rng=np.random.default_rng(30 + k))
    m.tag('listeners frowning'); m.tag('a wall telephone'); m.rect(1220, 300, 1280, 420, '#3A2414', rough=0); m.tag('coiled headphone cords'); m.stroke([(300, 600), (420, 700), (520, 600)], '#1A1A1E', 4); m.tag('a log book'); m.rect(900, 560, 1040, 600, '#E8D8B0', rough=0); m.tag('a clock'); m.ellipse(650, 200, 40, 40, '#F4F0E8'); m.tag('a stool'); m.rect(380, 760, 460, 900, '#4A2A16', rough=0); m.tag('spare valves'); [m.ellipse(820 + k * 30, 590, 10, 16, '#C8E0EC') for k in range(3)]
    s.layer('room', m, 'MID', 0.6, (-110, 880))
    fr = []
    for k in range(3):
        L = new_layer(1000, 800, f'rx{k}', krita=True); receiver(L, 500, 760, 380, np.random.default_rng(40 + k), crackle=0.6 + 0.2 * k); headphones(L, 330, 560, 90); L.tag('the receiver crackling'); fr.append(L)
    d = s.dur; s.frames(['rx0', 'rx1', 'rx2'], fr, 'HERO', 0.75, (40, 900), ['the receiver crackling'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#4A2A16', rough=0, grad=0.3); g.tag('desk edge, close'); g.stroke([(100, 420), (300, 300), (500, 420)], '#1A1A1E', 6); g.tag('cable loop')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=4)
    s.atmo = CAB_AT; s.grade = GRADE; s.save()

# ---- s08 medium: not ready yet
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Not ready')
    s.layer('bg', stage_bg(19), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'deforest', ['worried', 'talk', 'worried'], (1, 0.1), (20, 520), mouths=[None, 0.5, None], tag='de Forest, disappointed')
    s.layer('desk', desk_mid(20, crackle=0.5), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(120, 0, 300, 700, VELVET, grad=0.5, light=LT, rough=0); g.tag('curtain edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1200), blur=6)
    s.atmo = STAGE_AT; s.grade = GRADE; s.save()

# ---- s09 wide: today, the Met live in a cinema
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Today')
    r = np.random.default_rng(21); b = new_layer(BGW, BGH, 'bg'); cinema_now(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    h = new_layer(1120, 680, 'scr', krita=True); screen_stage(h, 0, 0, 1120, 680, r)
    for k, x in enumerate((380, 560, 740)): figure(h, x, 560, 260, ['caruso', 'soprano1910', 'gent1863'][k], 'stand', facing=1 if k else -1, rng=np.random.default_rng(50 + k))
    h.tag('the Met, live on screen'); s.layer('scr', h, 'HERO', 0.6, (-20, 90))
    m = new_layer(1300, 1000, 'seats'); [m.rect(x, 500 + j * 150, x + 110, 600 + j * 150, '#2A3A8A', rough=0) for j in range(3) for x in range(-20 + j * 30, 1300, 130)]; m.tag('rows of seats')
    crowd2(m, r, 0, 1300, 420, 3, 110, 170, key='#BFD8FF', haze='#0E1226', hats=['none', 'none', 'beanie'], props=False); m.tag('an audience watching'); m.tag('popcorn tubs'); [m.rect(x, 860, x + 40, 900, '#F4E8C8', rough=0) for x in (200, 700, 1100)]; m.tag('cup holders'); m.tag('phone glow'); m.ellipse(500, 780, 20, 12, '#BFD8FF'); m.tag('exit sign'); m.rect(1180, 300, 1260, 340, '#2EA04A', rough=0); m.tag('aisle steps'); [m.rect(560, 500 + j * 150, 640, 520 + j * 150, '#3A4A9A', rough=0) for j in range(3)]; m.tag('armrests'); [m.ellipse(x, 640, 8, 8, '#3A6AF4') for x in (100, 400, 900)]; m.tag('seat-row lights'); m.rect(-20, 380, 1320, 1000, '#0A0E1E', alpha=0.4, rough=0)
    s.layer('seats', m, 'MID', 0.6, (-110, 900))
    g = new_layer(1300, 700, 'fg'); crowd2(g, r, 0, 1300, 520, 1, 260, 300, key='#BFD8FF', haze='#0E1226', hats=['none'], props=False); g.rect(-20, -20, 1320, 720, '#0A0E1E', alpha=0.55, rough=0); g.tag('heads, close'); g.tag('seat backs')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=5)
    s.atmo = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#DDE8FF', opacity=0.3), dict(kind='shafts', count=2, color='#E8F0FF', opacity=0.12)]; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
