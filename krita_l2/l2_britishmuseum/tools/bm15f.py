"""British Museum Short (15 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python bm15f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j15')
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
rng = np.random.default_rng(1759)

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



from env_bm import *
from rig2 import figure
from crowd2 import crowd2
import crowd2 as C2
WIN_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#F4F0E8', opacity=0.3), dict(kind='leaves', count=40, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.35)]
IN_AT = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#FFE8C0', opacity=0.35), dict(kind='shafts', count=3, color='#FFF0D0', opacity=0.14)]
GRADE = dict(contrast=1.05, lift=0.02)
GEORGIAN = ['#3A4A6A', '#5A1A1A', '#2A3A2A', '#6A4A2A', '#1E1A1A', '#4A7A8A', '#8A6A3A']


def gcrowd(L, r, *a, **k):
    old = C2.COATS; C2.COATS = GEORGIAN; crowd2(L, r, *a, **k); C2.COATS = old


def gal_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); gallery(b, BGW, BGH, r)
    for k, (x, kind) in enumerate(((60, 'jars'), (360, 'books'), (660, 'shells'), (960, 'fossils'))): cabinet(b, x, BGH * 0.62, 260, 700, r, kind)
    return b


def gal_mid(seed, name='gal'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); m.rect(-20, 300, 1320, 800, MAHOG, rough=0, grad=0.3); m.tag('a mahogany display table')
    m.poly(ell_pts(250, 280, 70, 40, 0, 14), '#8A8478', grad=0.3, light=LT); m.tag('an ammonite'); m.ellipse(500, 270, 40, 40, '#5A7AA0', alpha=0.8); m.tag('a celestial globe'); m.stroke([(460, 270), (540, 270)], GOLD, 3)
    m.rect(700, 220, 900, 300, '#E8DCC0', rough=0); m.tag('an open catalogue'); m.stroke([(920, 300), (980, 200)], '#F4F0E8', 4); m.tag('a quill and ink'); m.ellipse(1000, 290, 20, 12, '#1A1A1E')
    m.rect(1100, 200, 1180, 300, '#C8D8C0', alpha=0.8, rough=0); m.tag('a specimen jar')
    return m


# ---- s01 wide: 15 Jan 1759, Montagu House opens
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Montagu House')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); gsky(b, BGW, 1250, r); london1759(b, BGW, 1250, r)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1200, 'house'); montagu(m, 60, 1240, 620, 400, r); courtyard(m, 1300, 620, 900, r); gatehouse(m, -20, 1320, 1100, 340, r)
    gcrowd(m, r, 300, 1000, 640, 2, 70, 100, key='#F4E8D0', haze='#8A94A4', hats=['none'], props=False); m.tag('the first visitors at the door')
    sedan_chair(m, 200, 860, 160); coach(m, 1000, 880, 200, f=-1)
    s.layer('house', m, 'MID', 0.55, (-110, 520))
    walker_frames(s, 'gent1759', ['walk_a', 'walk_b'], (420, 1080), h=400, view='back', sched=walk_sched(D['s01']), path=[[0, 420, 1110], [D['s01'], 470, 1050]], depth=0.75, objects=['a visitor arriving'], key='gen')
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#9A9282', rough=0, grad=0.2); g.tag('cobbles, close'); g.stroke([(1220, 700), (1220, 60)], '#1A1A1E', 14); g.ellipse(1220, 60, 30, 36, CANDLE, alpha=0.8); g.tag('an oil lamp post')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = WIN_AT; s.grade = GRADE; s.save()

# ---- s02 medium: a visitor with her ticket
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'A visitor')
    r = np.random.default_rng(9); b = new_layer(BGW, BGH, 'bg'); staircase(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'lady1759', ['surprise', 'smile', 'grin'], (1, -0.2), (20, 520), tag='one of the first visitors',
                    props=lambda L, k: (L.rect(760, 1080, 920, 1180, '#F8F0DC', rough=0), L.stroke([(780, 1110), (900, 1110)], '#4A3A2A', 3), L.stroke([(780, 1140), (880, 1140)], '#4A3A2A', 3)))
    s.layer('gal', gal_mid(10), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(-20, 500), (1320, 420)], MAHOG, 30); g.tag('handrail, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1300), blur=6)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s03 wide: inside, the painted staircase
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('crane_up', D['s03'], 0.8), 'Staircase')
    r = np.random.default_rng(11); b = new_layer(BGW, BGH, 'bg'); staircase(b, BGW, BGH, r); b.stroke([(BGW * 0.5, BGH * 0.2), (BGW * 0.5, BGH * 0.3)], GOLD, 5); b.poly(ell_pts(BGW * 0.5, BGH * 0.32, 50, 70, 0, 14), CANDLE, alpha=0.85); b.tag('a great hanging lantern'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'stair'); stairs(m, 1300, 200, 1000, r)
    for k, (x, y) in enumerate(((420, 520), (820, 600), (980, 760))): figure(m, x, y, 260 + k * 40, ['lady1759', 'gent1759', 'gent1759'][k], 'stand', facing=-1 if k else 1, rng=np.random.default_rng(20 + k))
    m.tag('visitors climbing'); m.tag('a lantern on the newel'); m.ellipse(90, 160, 26, 34, CANDLE, alpha=0.9); m.tag('a bust on a plinth'); m.rect(1180, 80, 1260, 200, PSTONE, rough=0); m.poly(ell_pts(1220, 50, 34, 40, 0, 12), PSTONE)
    figure(m, 620, 420, 220, 'lady1759', 'stand', facing=1, rng=np.random.default_rng(25)); figure(m, 680, 420, 200, 'gent1759', 'stand', facing=1, rng=np.random.default_rng(26)); m.tag('a couple at the top of the stair'); m.tag('a porter with a candle'); figure(m, 1080, 300, 230, 'librarian1759', 'stand', facing=-1, rng=np.random.default_rng(27)); m.ellipse(1060, 160, 10, 16, CANDLE)
    s.layer('stair', m, 'MID', 0.6, (-110, 900))
    walker_frames(s, 'librarian1759', ['stand', 'point', 'point'], (240, 1000), h=480, view='34', sched=[[0, 0], [D['s03'] * 0.3, 1], [D['s03'] * 0.7, 2]], depth=0.75, objects=['a museum officer leading the tour'], key='lib')
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 0, 120, 700, '#E8DCC0', grad=0.4, light=LT, rough=0); g.tag('a stone column, close'); g.stroke([(-20, 500), (1320, 440)], MAHOG, 26); g.tag('handrail')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s04 medium: the world's first public national museum
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'First public museum')
    s.layer('bg', gal_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'librarian1759', ['talk', 'smile', 'talk'], (1, 0.1), (20, 520), mouths=[0.5, None, 0.6], tag='an under-librarian of the museum')
    s.layer('gal', gal_mid(12), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, MAHOG_D, rough=0, grad=0.3); g.tag('table edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s05 wide: Sir Hans Sloane's collection
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Sloane')
    s.layer('bg', gal_bg(13), 'BG', 0.3, BGP)
    r = np.random.default_rng(14); m = new_layer(1300, 1000, 'room'); m.rect(-20, 700, 1320, 1000, '#8A6A4A', rough=0)
    cabinet(m, -10, 960, 240, 620, r, 'jars'); cabinet(m, 1070, 960, 240, 620, r, 'shells'); crocodile(m, 650, 120, 300)
    m.tag('a narwhal tusk'); m.stroke([(260, 940), (330, 420)], '#F4F0E6', 12); m.tag('a suit of Japanese armour'); m.rect(900, 700, 1000, 940, '#3A2A2A', rough=0); m.poly(ell_pts(950, 680, 40, 30, 0, 10), '#3A2A2A')
    m.tag('a globe'); m.ellipse(380, 900, 50, 50, '#5A7AA0'); m.tag('a herbarium volume'); m.rect(780, 880, 880, 940, '#3A4A2A', rough=0)
    s.layer('room', m, 'MID', 0.6, (-110, 820))
    h = new_layer(760, 960, 'sloane', krita=True); h.rect(0, 0, 760, 960, GOLD, grad=0.4, light=LT, rough=0); h.rect(40, 40, 720, 920, '#3A2A1E', rough=0)
    portrait(h, 380, 420, 380, 'sloane', 'neutral', look=(1, 0), rng=np.random.default_rng(15)); h.tag('a portrait of Sir Hans Sloane')
    s.layer('sloane', h, 'HERO', 0.75, (160, 500))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, MAHOG_D, rough=0, grad=0.3); g.tag('cabinet top, close'); [g.rect(200 + k * 260, 340, 260 + k * 260, 420, '#C8D8C0', alpha=0.8, rough=0) for k in range(4)]; g.tag('jars, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s06 medium: around 71,000 objects
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), '71,000 objects')
    s.layer('bg', gal_bg(16), 'BG', 0.3, BGP, blur=5)
    fr = []
    for k in range(3):
        L = new_layer(1000, 760, f'drw{k}', krita=True); drawer(L, 40, 40 + (2 - k) * 40, 920, 620, np.random.default_rng(17), fill=0.6 + k * 0.2); L.tag('a drawer of Sloane\'s objects'); fr.append(L)
    d = s.dur; s.frames(['drw0', 'drw1', 'drw2'], fr, 'HERO', 0.75, (40, 600), ['a drawer of Sloane\'s objects'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    s.layer('gal', gal_mid(18), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, MAHOG_D, rough=0, grad=0.3); g.tag('cabinet edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s07 wide: left to the nation for 20,000 pounds
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.1), 'Twenty thousand pounds')
    r = np.random.default_rng(19); b = new_layer(BGW, BGH, 'bg'); office(b, BGW, BGH, r); cabinet(b, BGW * 0.36, BGH * 0.62, 280, 800, r, 'books'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1000, 'desk'); m.rect(-20, 600, 1320, 1000, MAHOG, rough=0, grad=0.3); m.tag('a trustees\' desk')
    figure(m, 180, 600, 420, 'gent1759', 'stand', facing=1, rng=np.random.default_rng(31)); figure(m, 1120, 600, 420, 'librarian1759', 'point', facing=-1, rng=np.random.default_rng(32)); m.tag('the trustees')
    m.rect(400, 560, 600, 600, '#E8DCC0', rough=0); m.tag('Sloane\'s will'); m.rect(700, 540, 900, 600, '#F4E8C8', rough=0); m.stroke([(720, 560), (880, 560)], '#3A2A1E', 2); m.tag('the Act of Parliament, 1753'); m.ellipse(860, 590, 18, 18, '#C9302C'); m.tag('a wax seal')
    m.stroke([(950, 600), (1000, 500)], '#F4F0E8', 4); m.tag('a quill'); m.rect(330, 520, 360, 600, CANDLE, rough=0); m.tag('candles'); m.rect(970, 560, 1040, 600, '#3A2A1E', rough=0); m.tag('a ledger')
    s.layer('desk', m, 'MID', 0.6, (-110, 820))
    fr = []
    for k in range(3):
        L = new_layer(800, 600, f'box{k}', krita=True); strongbox(L, 400, 560, 280, np.random.default_rng(33), open_=0.2 + k * 0.4); L.tag('a strongbox of gold guineas'); fr.append(L)
    d = s.dur; s.frames(['box0', 'box1', 'box2'], fr, 'HERO', 0.75, (140, 1080), ['a strongbox of gold guineas'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 450, 1320, 700, MAHOG_D, rough=0, grad=0.3); g.tag('desk edge, close'); [g.ellipse(200 + k * 90, 440, 22, 10, GOLD) for k in range(5)]; g.tag('spilled guineas')
    s.layer('fg', g, 'FG', 1.3, (-110, 1280), blur=4)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s08 medium: today, in the Great Court
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Great Court')
    r = np.random.default_rng(20); b = new_layer(BGW, BGH, 'bg'); great_court(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'visitor_now', ['surprise', 'smile', 'grin'], (1, -0.3), (20, 520), tag='a visitor today')
    m = new_layer(1300, 800, 'court'); C2c = crowd2(m, r, 0, 1300, 360, 2, 110, 150, key='#F4F4F8', haze='#C8D0D8', hats=['none', 'cap'], props=False); m.tag('crowds in the Great Court'); m.tag('a museum map'); m.rect(900, 480, 1060, 600, '#F4F0E8', rough=0); m.tag('a phone held up'); m.rect(300, 300, 340, 360, '#1A1A1E', rough=0); m.tag('a school group'); m.tag('information desk'); m.rect(560, 520, 820, 600, '#3A3A44', rough=0); m.tag('a café counter'); m.rect(1100, 500, 1300, 600, '#8A6A4A', rough=0); m.tag('audio guides'); [m.rect(600 + k * 40, 480, 620 + k * 40, 520, '#1A1A1E', rough=0) for k in range(4)]
    s.layer('court', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, '#E0D8C8', rough=0, grad=0.3); g.tag('stone bench, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=6)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s09 wide: still free
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Still free')
    r = np.random.default_rng(21); b = new_layer(BGW, BGH, 'bg'); gsky(b, BGW, 1250, r); london1759(b, BGW, 1250, r); b.tag('modern Bloomsbury'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1200, 'bm'); portico(m, 40, 1260, 640, 420, r); forecourt(m, 1300, 720, 1200, r)
    crowd2(m, r, 200, 1100, 760, 2, 90, 120, key='#F4F4F8', haze='#C8C8CC', hats=['none', 'cap', 'beanie'], props=False); m.tag('visitors on the steps'); m.tag('a red double-decker bus'); m.rect(-20, 900, 300, 1100, '#C9302C', rough=0); [m.rect(10 + k * 70, 920, 60 + k * 70, 980, '#5A6A7A', rough=0) for k in range(4)]
    s.layer('bm', m, 'MID', 0.6, (-110, 500))
    walker_frames(s, 'visitor_now', ['walk_a', 'walk_b'], (420, 1100), h=420, view='back', sched=walk_sched(D['s09']), path=[[0, 420, 1130], [D['s09'], 460, 1090]], depth=0.75, objects=['a visitor walking in, free'], key='vis')
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, '#B0ACA4', rough=0, grad=0.2); g.tag('pavement, close'); g.rect(1000, 120, 1240, 380, '#1A1A1E', rough=0); g.rect(1010, 130, 1230, 370, '#F4F0E8', rough=0); [g.stroke([(1030, 170 + k * 40), (1210, 170 + k * 40)], '#1A1A1E', 6) for k in range(4)]; g.tag('a sign: free entry')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = WIN_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
