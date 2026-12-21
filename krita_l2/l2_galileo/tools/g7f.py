"""Galileo moons Short (7 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python g7f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j07')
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
rng = np.random.default_rng(1610)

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


from env_gal import *
from rig2 import figure
NIGHT_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#C8D0FF', opacity=0.3), dict(kind='haze', y=1100, height=500, color='#3A3A6A', opacity=0.25)]
CANDLE_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE0B0', opacity=0.35), dict(kind='haze', y=400, height=700, color='#E8B870', opacity=0.18)]
SPACE_AT = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.3), dict(kind='haze', y=600, height=900, color='#3A2A6A', opacity=0.2)]
GRADE = dict(contrast=1.06, lift=0.03)


def padua_bg(seed=7, hy=1350, jupiter=(0.7, 0.28)):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); night_sky(b, BGW, hy, r, jupiter=jupiter); padua_roofs(b, BGW, hy, r); return b


def study_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); study(b, BGW, BGH, r); return b


# ---- s01 wide: 7 Jan 1610, Galileo at his telescope on the Padua roof terrace
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Padua, 1610')
    s.layer('bg', padua_bg(), 'BG', 0.3, BGP)
    r = np.random.default_rng(2); m = new_layer(1300, 900, 'terrace'); terrace(m, 1300, 300, 900, r); lantern(m, 200, 330, 70); star_chart(m, 420, 420, 200, 140, r); m.rect(360, 460, 520, 520, '#5A3A22', rough=0); m.tag('stool'); m.ellipse(560, 470, 26, 12, BRASS); m.tag('brass cup'); m.rect(880, 360, 960, 420, '#4A3A2A', rough=0); m.tag('lens case')
    s.layer('terrace', m, 'MID', 0.55, (-110, 1150))
    h = new_layer(900, 1000, 'galileo', krita=True); telescope(h, 520, 430, 380, r, ang=-0.55)
    figure(h, 420, 960, 560, 'galileo', 'binos', facing=1, expr='focus', rng=np.random.default_rng(3)); h.tag('Galileo at his telescope')
    s.layer('galileo', h, 'HERO', 0.75, (110, 560), bob=[2, 4])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, mix(TERRA, NIGHT, 0.4), rough=0, grad=0.3); [g.poly(ell_pts(x, 330, 24, 90, 0, 12), mix('#D8B898', NIGHT, 0.4), grad=0.4, light=LT) for x in range(20, 1300, 90)]
    g.tag('balusters, close'); g.tag('parapet coping'); s.layer('fg', g, 'FG', 1.3, (-110, 1400), blur=4)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Galileo, eye to the glass
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), '20x')
    s.layer('bg', padua_bg(9, 1500), 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'galileo', ['focus', 'focus', 'surprise'], (1, -0.3), (20, 520), tag='Galileo Galilei, 45',
                    props=lambda L, k: telescope(L, 820, 420, 600, np.random.default_rng(4), ang=-0.6, stand=False))
    r = np.random.default_rng(5); m = new_layer(1300, 800, 'parapet'); terrace(m, 1300, 300, 800, r); lantern(m, 1150, 330, 70); star_chart(m, 250, 400, 220, 150, r, -0.2); m.ellipse(600, 380, 30, 12, BRASS); m.tag('spare eyepiece')
    s.layer('parapet', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, mix(TERRA, NIGHT, 0.4), rough=0, grad=0.3); g.tag('parapet, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s03 wide: through the eyepiece, three little stars in a line beside Jupiter
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.25), 'Three little stars')
    s.layer('bg', padua_bg(10), 'BG', 0.3, BGP, blur=6)
    r = np.random.default_rng(11); m = new_layer(1300, 2200, 'eyepiece')
    m.rect(-20, -20, 1320, 2220, '#0A0A14', alpha=0.85, rough=0)
    m.poly(ell_pts(650, 1000, 560, 560, 0, 80), BRASS_D, grad=0.5, light=LT); m.poly(ell_pts(650, 1000, 520, 520, 0, 80), BRASS, grad=0.5, light=LT); m.poly(ell_pts(650, 1000, 470, 470, 0, 80), '#3A2A14')
    for k in range(48): a = k / 48 * 6.283; m.stroke([(650 + np.cos(a) * 525, 1000 + np.sin(a) * 525), (650 + np.cos(a) * 555, 1000 + np.sin(a) * 555)], BRASS_D, 3)
    for t in ('brass eyepiece rim', 'knurled ring', 'dark lens mount', 'leather tube wrap', 'dew on the glass', 'rim glint', 'tooling marks', 'tube shadow'): m.tag(t)
    m.poly([(650 - 300, 1000 - 420), (650 - 100, 1000 - 480), (650 - 250, 1000 - 380)], '#FFFFFF', alpha=0.25); [m.ellipse(650 + np.cos(a) * 480, 1000 + np.sin(a) * 480, 5, 5, '#C8E0FF', alpha=0.6) for a in r.uniform(0, 6.3, 12)]
    m.rect(-20, 1700, 1320, 2220, LEATHER, grad=0.3, rough=0, alpha=0.9); [m.stroke([(x, 1700), (x, 2220)], BRASS, 1.5, alpha=0.5) for x in range(0, 1300, 50)]
    s.layer('eyepiece', m, 'MID', 0.6, (-110, -140))
    fr = []
    for k in range(3):
        L = new_layer(1000, 1000, f'ep{k}', krita=True); eyepiece_view(L, 500, 500, 460, np.random.default_rng(12), night=0, n_moons=3); L.tag('Jupiter and three little stars'); fr.append(L)
    s.frames(['ep0', 'ep1', 'ep2'], fr, 'HERO', 0.65, (40, 360), ['Jupiter and three little stars'], schedule=[[0, 0]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 300, 1320, 700, '#0A0A14', rough=0); g.tag('dark vignette, close'); g.ellipse(200, 300, 300, 80, '#1A1A24'); g.tag('sleeve edge')
    s.layer('fg', g, 'FG', 1.3, (-110, 1500), blur=6)
    s.atmo = NIGHT_AT; s.grade = GRADE; s.save()

# ---- s04 medium: night after night, the sketches in his notebook change
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Night after night')
    s.layer('bg', study_bg(), 'BG', 0.3, BGP, blur=5)
    r = np.random.default_rng(13); m = new_layer(1300, 1300, 'table'); work_table(m, 1300, 300, 1300, r); candle(m, 1150, 340, 120); m.rect(40, 330, 200, 360, '#4A3A2A', rough=0); m.tag('candle snuffer')
    s.layer('table', m, 'MID', 0.5, (-110, 880))
    fr = []
    for k in range(3):
        L = new_layer(1000, 800, f'nb{k}', krita=True); notebook(L, 500, 400, 900, 700, np.random.default_rng(14), nights=2 + k)
        L.stroke([(700 + k * 30, 650), (900 + k * 30, 380)], '#F4ECD8', 6); L.tag('his notebook of nightly sketches'); fr.append(L)
    d = s.dur; s.frames(['nb0', 'nb1', 'nb2'], fr, 'HERO', 0.75, (40, 700), ['his notebook of nightly sketches'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.ellipse(1150, 500, 220, 200, '#2A2420', grad=0.3, light=LT); g.tag('his sleeve, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = CANDLE_AT; s.grade = GRADE; s.save()

# ---- s05 wide: 13 January, a fourth moon, and the four circling Jupiter
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('pull', D['s05'], 1.15), 'A fourth')
    r = np.random.default_rng(15); b = new_layer(BGW, BGH, 'bg'); space(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'orbits')
    for k, rr in enumerate((240, 330, 450, 600)): m.stroke([(650 + np.cos(t) * rr, 650 + np.sin(t) * rr * 0.32) for t in np.linspace(0, 6.3, 80)], '#E8C870', 2.5, alpha=0.55)
    for t in ('orbit of Io', 'orbit of Europa', 'orbit of Ganymede', 'orbit of Callisto', 'orbit ticks', 'faint ring glow', 'background galaxies', 'star twinkles'): m.tag(t)
    [m.stroke([(650 + np.cos(a) * 600, 650 + np.sin(a) * 192 - 8), (650 + np.cos(a) * 600, 650 + np.sin(a) * 192 + 8)], '#E8C870', 2) for a in np.linspace(0, 6.3, 24)]
    s.layer('orbits', m, 'MID', 0.55, (-110, 320))
    fr = []
    for k in range(4):
        L = new_layer(1300, 1300, f'jm{k}', krita=True); rr = np.random.default_rng(16); jupiter(L, 650, 650, 150, rr)
        for j, (kind, R) in enumerate((('io', 240), ('europa', 330), ('ganymede', 450), ('callisto', 600))):
            a = 0.4 + j * 1.3 + k * (0.5 - j * 0.1); x, y = 650 + np.cos(a) * R, 650 + np.sin(a) * R * 0.32
            if np.sin(a) < 0 and abs(np.cos(a) * R) < 150: continue
            moon_body(L, x, y, 22 + j * 4, kind, rr)
        L.tag('Jupiter and its four moons'); fr.append(L)
    d = s.dur; s.frames([f'jm{k}' for k in range(4)], fr, 'HERO', 0.75, (-110, 320), ['Jupiter and its four moons'], schedule=[[round(t, 2), int(t / d * 4) % 4] for t in np.arange(0, d, d / 4)])
    g = new_layer(1300, 700, 'fg'); [g.ellipse(r.uniform(0, 1300), r.uniform(0, 700), r.uniform(3, 8), r.uniform(3, 8), '#FFFFFF', alpha=0.7) for _ in range(30)]; g.tag('near star glints'); g.tag('lens bloom')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

# ---- s06 medium: 15 January, he understands
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Moons')
    s.layer('bg', study_bg(17), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'galileo', ['focus', 'surprise', 'smile'], (1, 0.1), (20, 520), tag='Galileo realises', blinks=(0,))
    r = np.random.default_rng(18); m = new_layer(1300, 800, 'table'); work_table(m, 1300, 300, 800, r); candle(m, 160, 340, 110); notebook(m, 700, 470, 360, 260, r, 5)
    m.tag('open notebook'); s.layer('table', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#4A2E1E', rough=0, grad=0.3); g.tag('table edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = CANDLE_AT; s.grade = GRADE; s.save()

# ---- s07 wide: the armillary sphere, with Jupiter's moons breaking its rule
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Not everything goes around Earth')
    s.layer('bg', study_bg(19), 'BG', 0.3, BGP)
    r = np.random.default_rng(20); m = new_layer(1300, 900, 'table'); work_table(m, 1300, 300, 900, r); candle(m, 1180, 340, 120); [star_chart(m, 200 + k * 160, 420 + k * 20, 180, 120, r, -0.2 + k * 0.2) for k in range(2)]
    s.layer('table', m, 'MID', 0.6, (-110, 1150))
    fr = []
    for k in range(3):
        L = new_layer(1000, 1100, f'arm{k}', krita=True); armillary(L, 500, 480, 380, np.random.default_rng(21), tilt=0.05 * k, jovian=0.2 + k * 0.3); L.tag('armillary sphere with Jupiter\'s moons'); fr.append(L)
    d = s.dur; s.frames(['arm0', 'arm1', 'arm2'], fr, 'HERO', 0.75, (40, 430), ['armillary sphere with Jupiter\'s moons'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#4A2E1E', rough=0, grad=0.3); g.tag('table edge, close'); [g.poly(ell_pts(150 + k * 60, 380, 24, 9, 0, 12), '#AAC8D8', alpha=0.9) for k in range(3)]; g.tag('lenses, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=4)
    s.atmo = CANDLE_AT; s.grade = GRADE; s.save()

# ---- s08 medium: March 1610, the Starry Messenger comes off a Venetian press
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Starry Messenger')
    r = np.random.default_rng(22); b = new_layer(BGW, BGH, 'bg'); study(b, BGW, BGH, r); press(b, BGW * 0.5, BGH * 0.62, 420, r); b.tag('print shop'); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    h = new_layer(900, 1100, 'book', krita=True); bk = np.random.default_rng(23)
    h.poly([(80, 120), (820, 100), (840, 1000), (100, 1020)], PARCH, grad=0.3, light=LT, smooth=False); outline(h, [(80, 120), (820, 100), (840, 1000), (100, 1020)], 4, INK, 0.7)
    for k, w in enumerate((520, 600, 380)): h.rect(450 - w / 2, 200 + k * 70, 450 + w / 2, 230 + k * 70, '#2A1E14', rough=0)
    for k in range(6): h.stroke([(200, 470 + k * 30), (700, 470 + k * 30)], '#5A4A3A', 3, alpha=0.6)
    jupiter(h, 450, 790, 60, bk, spot=False); [h.ellipse(450 + dx, 790, 7, 7, '#2A1E14') for dx in (-170, -110, 120, 190)]
    h.tag('Sidereus Nuncius title page'); s.layer('book', h, 'HERO', 0.75, (90, 380))
    m = new_layer(1300, 800, 'bench'); m.rect(-20, 200, 1320, 800, '#5A3A26', grad=0.3, light=LT, rough=0)
    for k in range(4): m.rect(60 + k * 40, 260 - k * 6, 400 + k * 40, 300 - k * 6, PARCH, rough=0)
    m.tag('stack of printed sheets'); m.rect(900, 220, 1200, 330, '#3A3A40', rough=0); [m.rect(910 + i * 14, 230 + j * 18, 920 + i * 14, 244 + j * 18, '#8A8A94', rough=0) for i in range(20) for j in range(5)]; m.tag('case of metal type')
    m.ellipse(700, 280, 60, 30, '#1A1A1E'); m.tag('ink ball'); m.stroke([(450, 400), (600, 360)], '#5A3A22', 10); m.tag('composing stick'); m.tag('ink smudges'); m.tag('drying line of pages'); m.stroke([(-20, 40), (1320, 20)], '#8A7A5A', 2); [m.rect(100 + k * 220, 30, 200 + k * 220, 120, PARCH, rough=0) for k in range(5)]
    s.layer('bench', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#3A2418', rough=0, grad=0.3); g.tag('press bed, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = CANDLE_AT; s.grade = GRADE; s.save()

# ---- s09 wide: today, the four Galilean moons in a row beside Jupiter
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('track', D['s09'], 0.4), 'The Galilean moons')
    r = np.random.default_rng(24); b = new_layer(BGW, BGH, 'bg'); space(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'giant'); jupiter(m, 1150, 650, 600, r)
    for t in ('cloud belts', 'zones', 'storm ovals', 'polar haze', 'limb darkening', 'faint ring', 'terminator shadow', 'cloud swirls'): m.tag(t)
    m.poly(ell_pts(1150, 650, 600, 30, 0.05, 40), '#E8C870', alpha=0.15); m.poly([(700, 0), (1300, 0), (1300, 1300), (900, 1300)], '#05061A', alpha=0.35, smooth=False)
    s.layer('giant', m, 'MID', 0.45, (-110, 320))
    h = new_layer(1000, 1300, 'moons', krita=True); mr = np.random.default_rng(25)
    for k, (kind, R) in enumerate((('io', 70), ('europa', 62), ('ganymede', 100), ('callisto', 92))): moon_body(h, 260 + (k % 2) * 380, 200 + k * 280, R, kind, mr)
    h.tag('Io, Europa, Ganymede and Callisto'); s.layer('moons', h, 'HERO', 0.75, (0, 320))
    g = new_layer(1300, 700, 'fg'); [g.ellipse(r.uniform(0, 1300), r.uniform(0, 700), r.uniform(3, 8), r.uniform(3, 8), '#FFFFFF', alpha=0.7) for _ in range(30)]; g.tag('near star glints'); g.tag('lens bloom')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=3)
    s.atmo = SPACE_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
