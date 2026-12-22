"""Cook and the Antarctic Circle Short (17 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python k17f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j17')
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
rng = np.random.default_rng(1773)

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



from env_cook import *
from rig2 import figure
ICE_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#F4F8FA', opacity=0.35), dict(kind='leaves', count=50, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.4)]
CAB_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE8C0', opacity=0.3), dict(kind='shafts', count=2, color='#FFF0D0', opacity=0.12)]
GRADE = dict(contrast=1.06, lift=0.03)


def sea_bg(seed, bergs=3):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); psky(b, BGW, 1200, r); ocean(b, BGW, 1200, BGH, r)
    for k in range(bergs): iceberg(b, r.uniform(0, BGW), 1230, r.uniform(80, 180), r.uniform(60, 120), r, tabular=k % 2 == 0)
    b.tag('distant icebergs'); return b


def cabin_bg(seed=9):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH * 0.62, WOOD, grad=0.3, light=LT, rough=0); [b.stroke([(x, 0), (x, BGH * 0.62)], WOOD_D, 6, alpha=0.6, smooth=False) for x in range(0, BGW, 90)]; b.tag('Cook\'s great cabin')
    for k in range(4): wx = BGW * (0.08 + k * 0.23); b.rect(wx, BGH * 0.1, wx + BGW * 0.18, BGH * 0.32, '#C8D8E0', rough=0); [b.stroke([(wx + j * BGW * 0.06, BGH * 0.1), (wx + j * BGW * 0.06, BGH * 0.32)], WOOD_D, 4, smooth=False) for j in range(1, 3)]
    b.tag('stern windows onto the ice'); b.tag('bookshelf'); b.rect(BGW * 0.85, BGH * 0.36, BGW * 0.98, BGH * 0.6, WOOD_D, rough=0); b.rect(0, BGH * 0.62, BGW, BGH, WOOD_D, rough=0); b.tag('cabin floor'); return b


def deck_mid(seed, name='deck'):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); m.rect(-20, 300, 1320, 800, WOOD_D, rough=0, grad=0.3); m.tag('the rail')
    m.stroke([(100, 300), (300, 0)], '#3A3028', 4); m.stroke([(1100, 300), (950, 0)], '#3A3028', 4); m.tag('shrouds'); m.poly(ell_pts(500, 290, 60, 20, 0, 14), '#8A7A5A'); m.tag('coiled rope'); m.rect(800, 220, 900, 300, '#5A4228', rough=0); m.tag('a water cask'); m.ellipse(1200, 260, 40, 40, '#3A3A40'); m.tag('a belaying pin rack'); [m.stroke([(1150 + k * 20, 300), (1150 + k * 20, 240)], WOOD, 6) for k in range(5)]; m.tag('icicles on the rail'); [m.poly([(x - 8, 300), (x + 8, 300), (x, 360)], ICE, smooth=False) for x in range(0, 1300, 70)]
    return m


# ---- s01 wide: 17 Jan 1773, Resolution in the ice
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Southern Ocean')
    s.layer('bg', sea_bg(2, 4), 'BG', 0.3, BGP)
    r = np.random.default_rng(3); m = new_layer(1300, 1100, 'sea'); ocean(m, 1300, 300, 1100, r); floes(m, 1300, 300, 1100, r, 30); iceberg(m, 1050, 520, 220, 200, r); iceberg(m, 150, 460, 160, 220, r, tabular=False)
    ship(m, 700, 380, 90, r, roll=0.02); m.tag('Adventure, in company'); albatross(m, 300, 120, 60); spout(m, 980, 700, 120); m.tag('penguins on a floe'); [penguin(m, 300 + k * 30, 760, 50) for k in range(4)]
    s.layer('sea', m, 'MID', 0.55, (-110, 860))
    fr = []
    for k in range(3):
        L = new_layer(800, 800, f'res{k}', krita=True); ship(L, 400, 620, 240, np.random.default_rng(4), roll=(k - 1) * 0.04, frost=0.3); L.tag('HMS Resolution'); fr.append(L)
    d = s.dur; s.frames(['res0', 'res1', 'res2', 'res1'], fr + [fr[1]], 'HERO', 0.75, (140, 760), ['HMS Resolution'], schedule=[[0, 0], [d * 0.25, 1], [d * 0.5, 2], [d * 0.75, 1]])
    g = new_layer(1300, 700, 'fg'); floes(g, 1300, 420, 700, r, 8); g.tag('ice floes, close'); g.tag('spray')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Captain James Cook
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Cook')
    s.layer('bg', sea_bg(5), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'cook', ['focus', 'neutral', 'focus'], (1, -0.1), (20, 520), tag='Captain James Cook, 44')
    s.layer('deck', deck_mid(6), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(960, 700), (1060, 0)], '#3A3028', 14); g.stroke([(1010, 700), (1110, 0)], '#3A3028', 10); g.tag('a shroud, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=6)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

# ---- s03 wide: with Adventure, across the Antarctic Circle
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('track', D['s03'], 0.4), 'The circle')
    s.layer('bg', sea_bg(7, 5), 'BG', 0.3, BGP)
    r = np.random.default_rng(8); m = new_layer(1300, 1100, 'sea'); ocean(m, 1300, 300, 1100, r); floes(m, 1300, 300, 1100, r, 36); iceberg(m, 200, 560, 200, 180, r); iceberg(m, 1180, 480, 140, 160, r, tabular=False)
    m.tag('the Antarctic Circle, 66.5 degrees south'); [m.stroke([(x, 820), (x + 40, 820)], '#F4D03A', 6) for x in range(-20, 1300, 80)]; albatross(m, 900, 160, 50); m.tag('snow petrels'); [m.stroke([(x - 14, y), (x, y - 6), (x + 14, y)], '#FFFFFF', 4) for x, y in ((600, 200), (680, 240), (760, 190))]
    s.layer('sea', m, 'MID', 0.55, (-110, 860))
    fr = []
    for k in range(3):
        L = new_layer(1000, 700, f'two{k}', krita=True); ship(L, 300, 560, 170, np.random.default_rng(9), roll=(k - 1) * 0.04, frost=0.4); ship(L, 760, 420, 100, np.random.default_rng(10), roll=-(k - 1) * 0.03, frost=0.4); L.tag('Resolution and Adventure crossing'); fr.append(L)
    d = s.dur; s.frames(['two0', 'two1', 'two2', 'two1'], fr + [fr[1]], 'HERO', 0.75, (40, 760), ['Resolution and Adventure crossing'], schedule=[[0, 0], [d * 0.25, 1], [d * 0.5, 2], [d * 0.75, 1]])
    g = new_layer(1300, 700, 'fg'); floes(g, 1300, 420, 700, r, 8); g.tag('ice floes, close'); g.tag('brash ice')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

# ---- s04 medium: hunting for a great southern continent
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Southern continent')
    s.layer('bg', cabin_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'wales', ['focus', 'talk', 'focus'], (1, 0.2), (20, 520), mouths=[None, 0.5, None], tag='astronomer William Wales at the chart')
    r = np.random.default_rng(11); m = new_layer(1300, 800, 'chart'); chart_table(m, 1300, 300, 800, r); s.layer('chart', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, WOOD_D, rough=0, grad=0.3); g.tag('table edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = CAB_AT; s.grade = GRADE; s.save()

# ---- s05 wide: from the masthead, nothing but ice
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('crane_down', D['s05'], 1.0), 'Masthead')
    r = np.random.default_rng(12); b = new_layer(BGW, BGH, 'bg'); psky(b, BGW, 900, r); b.rect(0, 900, BGW, BGH, ICE, rough=0, grad=0.3); [b.stroke([(r.uniform(0, BGW), y), (r.uniform(0, BGW), y + 4)], ICE_D, 3, alpha=0.5) for y in range(900, BGH, 40)]; b.tag('ice to the horizon'); b.tag('pressure ridges'); b.tag('ice blink in the sky')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'pack'); floes(m, 1300, 0, 1100, r, 60); [iceberg(m, x, y, 90, 80, r) for x, y in ((200, 200), (700, 140), (1100, 260))]; m.tag('leads of open water'); [m.stroke([(r.uniform(0, 1300), r.uniform(0, 1100)), (r.uniform(0, 1300), r.uniform(0, 1100))], SEA_D, 14, alpha=0.6) for _ in range(4)]; m.tag('seals on the ice'); [m.poly(ell_pts(x, y, 30, 10, 0, 10), '#5A5A64') for x, y in ((400, 600), (900, 800))]; m.tag('a penguin line'); [penguin(m, 600 + k * 24, 700, 34) for k in range(5)]; m.tag('a distant ice cliff'); m.rect(-20, 20, 1320, 60, ICE_S, rough=0); m.tag('Adventure far astern'); ship(m, 1100, 500, 40, r, frost=0.5)
    s.layer('pack', m, 'MID', 0.55, (-110, 860))
    h = new_layer(800, 900, 'nest', krita=True); h.stroke([(400, 900), (400, 100)], WOOD_D, 24); h.rect(250, 380, 550, 460, WOOD, rough=0); h.stroke([(150, 900), (400, 380)], '#3A3028', 4); h.stroke([(650, 900), (400, 380)], '#3A3028', 4)
    figure(h, 400, 400, 300, 'sailor1773', 'point', facing=1, rng=np.random.default_rng(13)); h.tag('a lookout at the masthead')
    s.layer('nest', h, 'HERO', 0.75, (140, 240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(100, 700), (600, 0)], '#3A3028', 8); g.stroke([(1200, 700), (700, 0)], '#3A3028', 8); g.tag('ratlines, close'); [g.stroke([(200 + k * 40, 560 - k * 80), (1100 - k * 40, 560 - k * 80)], '#3A3028', 4) for k in range(6)]; g.tag('frosted rope')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

# ---- s06 medium: he crossed the circle twice more
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Twice more')
    s.layer('bg', sea_bg(14), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'sailor1773', ['worried', 'neutral', 'worried'], (1, 0.0), (20, 520), tag='a frozen sailor on watch')
    s.layer('deck', deck_mid(15), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(960, 700), (1060, 0)], '#3A3028', 14); g.stroke([(1010, 700), (1110, 0)], '#3A3028', 10); g.tag('a shroud, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=6)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

# ---- s07 wide: 1774, 71 degrees south, 97 ice mountains
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('pull', D['s07'], 1.1), '71 south')
    r = np.random.default_rng(16); b = new_layer(BGW, BGH, 'bg'); psky(b, BGW, 1100, r); ocean(b, BGW, 1100, BGH, r); [iceberg(b, x, 1120, r.uniform(40, 90), r.uniform(40, 80), r) for x in np.linspace(0, BGW, 14)]; b.tag('a horizon of ice mountains')
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'bergs'); ocean(m, 1300, 300, 1100, r); [iceberg(m, x, y, w, h, r, tabular=k % 3 != 1) for k, (x, y, w, h) in enumerate(((150, 520, 200, 260), (560, 440, 140, 180), (900, 560, 240, 300), (1200, 420, 120, 140), (400, 760, 160, 120)))]
    floes(m, 1300, 300, 1100, r, 24); m.tag('bergy bits'); m.tag('a calving ice face'); m.poly(ell_pts(900, 600, 120, 20, 0, 12), '#FFFFFF', alpha=0.6); albatross(m, 700, 120, 40)
    s.layer('bergs', m, 'MID', 0.55, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(600, 500, f'res{k}', krita=True); ship(L, 300, 420, 140, np.random.default_rng(17), roll=(k - 1) * 0.04, frost=0.6); L.tag('Resolution, tiny among the bergs'); fr.append(L)
    d = s.dur; s.frames(['res0', 'res1', 'res2'], fr, 'HERO', 0.75, (240, 1040), ['Resolution, tiny among the bergs'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); floes(g, 1300, 420, 700, r, 8); g.tag('ice floes, close'); g.tag('spray')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

# ---- s08 medium: he predicted land beyond the ice
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Land beyond')
    s.layer('bg', sea_bg(18), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'cook', ['focus', 'talk', 'smile'], (1, -0.2), (20, 520), mouths=[None, 0.5, None], tag='Cook, sure there is land',
                    props=lambda L, k: (L.stroke([(700, 1150), (960, 980)], '#C8A048', 26), L.stroke([(700, 1150), (760, 1110)], '#5A4228', 30)))
    s.layer('deck', deck_mid(19), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(960, 700), (1060, 0)], '#3A3028', 14); g.stroke([(1010, 700), (1110, 0)], '#3A3028', 10); g.tag('a shroud, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1250), blur=6)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

# ---- s09 wide: Antarctica, just 75 miles away
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Antarctica')
    r = np.random.default_rng(20); b = new_layer(BGW, BGH, 'bg'); psky(b, BGW, 900, r); antarctica(b, BGW, 1100, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'shore'); m.rect(-20, 0, 1320, 300, ICE, rough=0, grad=0.2); ocean(m, 1300, 300, 1100, r); floes(m, 1300, 300, 1100, r, 20)
    m.tag('an emperor penguin colony'); [penguin(m, x, 280, 40) for x in range(100, 1200, 40)]; m.tag('seals hauled out'); [m.poly(ell_pts(x, 290, 40, 12, 0, 10), '#5A5A64') for x in (300, 900)]; m.tag('skuas'); [m.stroke([(x - 14, 100), (x, 94), (x + 14, 100)], '#4A3A2A', 4) for x in (500, 560)]; iceberg(m, 1100, 700, 180, 160, r)
    m.tag('75 miles of ice between'); [m.stroke([(x, 900), (x + 30, 900)], '#F4D03A', 6) for x in range(200, 1100, 60)]; spout(m, 400, 800, 120)
    s.layer('shore', m, 'MID', 0.55, (-110, 900))
    fr = []
    for k in range(3):
        L = new_layer(600, 600, f'emp{k}', krita=True); [penguin(L, 180 + j * 140, 560, 300 - j * 40, f=1 if (j + k) % 2 else -1) for j in range(3)]; L.tag('emperor penguins on the coast Cook never saw'); fr.append(L)
    d = s.dur; s.frames(['emp0', 'emp1', 'emp2'], fr, 'HERO', 0.75, (240, 1170), ['emperor penguins on the coast Cook never saw'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 460, 1320, 700, ICE, rough=0, grad=0.2); g.tag('snow, close'); [g.ellipse(x, 470, 60, 12, ICE_S) for x in range(0, 1300, 160)]; g.tag('wind-carved sastrugi')
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=4)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
