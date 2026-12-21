"""Insulin Short (11 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python i11f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j11')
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
rng = np.random.default_rng(1922)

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


from env_ins import *
from env_ins import sky as isky
from rig2 import figure
from crowd2 import crowd2
SNOW_AT = [dict(kind='leaves', count=80, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.6), dict(kind='haze', y=1100, height=500, color='#D8DCE0', opacity=0.25)]
WARD_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF8E0', opacity=0.3), dict(kind='shafts', count=3, color='#FFF8E0', opacity=0.12)]
LAB_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.25), dict(kind='haze', y=500, height=800, color='#E8F0F0', opacity=0.18)]
GRADE = dict(contrast=1.05, lift=0.02)


def ward_bg(seed=8, beds=True):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); ward(b, BGW, BGH, r)
    if beds:
        for k, x in enumerate((180, 620, 1060)): bed(b, x, BGH * 0.66, 200, r)
    return b


def lab_bg(seed=9):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); lab(b, BGW, BGH, r); return b


def bench_mid(seed, name='bench', murky=False):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, name); bench(m, 1300, 300, 800, r)
    for k, x in enumerate((150, 300, 900, 1050)): flask(m, x, 300, 130, '#8A5A2A' if murky and k % 2 == 0 else '#E8E0C0', r, 'erlen' if k % 2 else 'round')
    retort_stand(m, 600, 300, 220, r); centrifuge(m, 1220, 300, 130); m.tag('flasks of extract'); m.tag('filter funnels'); m.stroke([(450, 300), (480, 200)], '#C8C8D0', 4); m.tag('notebook'); m.rect(700, 250, 820, 290, '#F4ECD8', rough=0)
    return m


# ---- s01 wide: 11 Jan 1922, Toronto General Hospital in the snow
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Toronto, 1922')
    r = np.random.default_rng(2); b = new_layer(BGW, BGH, 'bg'); isky(b, BGW, 1250, r); [b.rect(x, 1250 - r.uniform(300, 500), x + 180, 1250, mix(BRICK, '#C8C8CC', 0.5), rough=0) for x in range(-40, BGW, 200)]; b.tag('Toronto rooftops'); b.tag('chimney smoke'); b.tag('church tower'); b.rect(1100, 600, 1160, 1250, '#8A8A90', rough=0)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'hosp'); hospital(m, 20, 1280, 700, 520, r); snow_street(m, 1300, 720, 1100, r); streetcar(m, 250, 900, 150, r); model_t(m, 1050, 950, 150, r)
    s.layer('hosp', m, 'MID', 0.55, (-110, 640))
    walker_frames(s, 'nurse1922', ['walk_a', 'walk_b'], (420, 1080), h=380, view='back', sched=walk_sched(D['s01']), path=[[0, 420, 1100], [D['s01'], 470, 1040]], depth=0.75, objects=['a nurse hurrying in'], key='nur')
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#E8EEF4', rough=0, grad=0.2); [g.ellipse(r.uniform(0, 1300), r.uniform(400, 700), r.uniform(40, 100), r.uniform(10, 24), '#FFFFFF') for _ in range(12)]; g.tag('snowbank, close'); g.stroke([(1200, 700), (1200, 0)], '#2A2A2E', 14); g.tag('lamp post')
    s.layer('fg', g, 'FG', 1.3, (-110, 1400), blur=3)
    s.atmo = SNOW_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Leonard Thompson, 14, in the diabetes ward
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Leonard')
    s.layer('bg', ward_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'leonard', ['worried', 'neutral', 'worried'], (1, 0.1), (20, 520), tag='Leonard Thompson, 14')
    r = np.random.default_rng(10); m = new_layer(1300, 800, 'bed'); m.rect(-20, 300, 1320, 800, '#FFFFFF', grad=0.3, light=LT, rough=0); m.tag('white counterpane'); m.stroke([(-20, 300), (1320, 300)], '#E8E8E4', 20); m.tag('iron bed rail')
    trolley(m, 1150, 600, 120, r); m.rect(60, 330, 200, 460, '#F4ECD8', rough=0); m.tag('temperature chart')
    s.layer('bed', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.stroke([(-20, 380), (1320, 380)], '#E8E8E4', 30); g.tag('bed rail, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = WARD_AT; s.grade = GRADE; s.save()

# ---- s03 wide: the first dose drawn into a glass syringe beside his bed
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.15), 'The first dose')
    s.layer('bg', ward_bg(11), 'BG', 0.3, BGP)
    r = np.random.default_rng(12); m = new_layer(1300, 900, 'ward'); bed(m, 300, 700, 260, r); trolley(m, 900, 700, 160, r)
    figure(m, 1100, 760, 420, 'nurse1922', 'stand', facing=-1, rng=np.random.default_rng(1)); figure(m, 700, 760, 430, 'banting', 'stand', facing=-1, rng=np.random.default_rng(2))
    m.tag('a nurse'); m.tag('the doctors'); m.tag('screens round the bed'); m.rect(40, 300, 60, 760, '#E8E8E4', rough=0); m.tag('ward screen')
    s.layer('ward', m, 'MID', 0.6, (-110, 960))
    fr = []
    for k in range(3):
        L = new_layer(900, 600, f'syr{k}', krita=True); syringe(L, 450, 300, 700, np.random.default_rng(13), fill=0.3 + k * 0.3); flask(L, 760, 560, 160, '#C8A878', np.random.default_rng(14), 'round'); L.tag('the first insulin, drawn into a syringe'); fr.append(L)
    d = s.dur; s.frames(['syr0', 'syr1', 'syr2'], fr, 'HERO', 0.75, (90, 760), ['the first insulin, drawn into a syringe'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.stroke([(-20, 400), (1320, 400)], '#E8E8E4', 30); g.tag('bed rail, close'); g.rect(1000, 300, 1300, 700, '#FFFFFF', rough=0); g.tag('counterpane')
    s.layer('fg', g, 'FG', 1.3, (-110, 1400), blur=4)
    s.atmo = WARD_AT; s.grade = GRADE; s.save()

# ---- s04 medium: Frederick Banting in the lab
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Banting and Best')
    s.layer('bg', lab_bg(), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'banting', ['focus', 'talk', 'neutral'], (1, 0.1), (20, 520), mouths=[None, 0.5, None], tag='Frederick Banting, 30')
    s.layer('bench', bench_mid(15), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); flask(g, 1150, 700, 400, '#E8E0C0', np.random.default_rng(16)); g.tag('a flask, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

# ---- s05 wide: the first batch, murky and impure
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.2), 'Impure')
    s.layer('bg', lab_bg(17), 'BG', 0.3, BGP)
    m = bench_mid(18, murky=True); m.tag('brown residue'); s.layer('bench', m, 'MID', 0.6, (-110, 1150))
    h = new_layer(700, 900, 'murky', krita=True); flask(h, 350, 860, 700, '#7A4A22', np.random.default_rng(19), 'erlen', 0.95); [h.ellipse(350 + np.random.default_rng(k).uniform(-150, 150), 760 + np.random.default_rng(k).uniform(-60, 60), 10, 10, '#5A3418') for k in range(14)]; h.tag('the cloudy first extract')
    s.layer('murky', h, 'HERO', 0.75, (190, 520))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#2A2A2E', rough=0, grad=0.3); g.tag('bench top, close'); [g.ellipse(200 + k * 300, 420, 30, 8, '#7A4A22', alpha=0.6) for k in range(4)]; g.tag('spills')
    s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=4)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

# ---- s06 medium: James Collip refines it clear
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Refined')
    s.layer('bg', lab_bg(20), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'collip', ['focus', 'smile', 'smile'], (1, 0.2), (20, 520), tag='biochemist James Collip',
                    props=lambda L, k: flask(L, 860, 1250, 260, '#EEF6F4', np.random.default_rng(21), 'erlen', 0.7))
    s.layer('bench', bench_mid(22), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A2A2E', rough=0, grad=0.3); g.tag('bench top, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

# ---- s07 wide: twelve days later, Leonard sitting up
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Twelve days')
    s.layer('bg', ward_bg(23), 'BG', 0.3, BGP)
    r = np.random.default_rng(24); m = new_layer(1300, 900, 'ward'); bed(m, 1000, 700, 240, r); trolley(m, 200, 700, 150, r); figure(m, 1150, 760, 420, 'nurse1922', 'stand', facing=-1, rng=np.random.default_rng(3))
    m.tag('a nurse smiling'); m.tag('flowers in a jar'); m.poly(ell_pts(560, 520, 40, 50, 0, 12), '#E8A0B0'); m.rect(540, 540, 580, 620, GLASS, alpha=0.7, rough=0); m.tag('breakfast tray'); m.rect(500, 620, 700, 660, '#E8E8E4', rough=0); m.tag('calendar, 23 January'); m.rect(40, 200, 160, 340, '#F4ECD8', rough=0)
    s.layer('ward', m, 'MID', 0.6, (-110, 960))
    h = new_layer(900, 900, 'leo', krita=True); bed(h, 450, 860, 380, np.random.default_rng(25), occupied=False); figure(h, 380, 760, 420, 'leonard', 'sit', facing=1, expr='smile', rng=np.random.default_rng(26)); h.tag('Leonard sitting up, getting better')
    s.layer('leo', h, 'HERO', 0.75, (40, 860))
    g = new_layer(1300, 700, 'fg'); g.stroke([(-20, 400), (1320, 400)], '#E8E8E4', 30); g.tag('bed rail, close'); g.tag('a jar of barley sugar'); g.rect(1100, 300, 1180, 400, GLASS, alpha=0.7, rough=0)
    s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=4)
    s.atmo = WARD_AT; s.grade = GRADE; s.save()

# ---- s08 medium: 1923, Banting with the Nobel medal
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Nobel Prize')
    r = np.random.default_rng(27); b = new_layer(BGW, BGH, 'bg'); lab(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'banting', ['smile', 'talk', 'smile'], (1, 0.0), (20, 520), mouths=[None, 0.5, None], tag='Banting with the Nobel Prize',
                    props=lambda L, k: nobel_medal(L, 840, 1150 - k * 6, 90, np.random.default_rng(28)))
    s.layer('bench', bench_mid(29), 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A2A2E', rough=0, grad=0.3); g.tag('bench top, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

# ---- s09 wide: today, an insulin pen and a glucose meter on a kitchen counter
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Ever since')
    r = np.random.default_rng(30); b = new_layer(BGW, BGH, 'bg'); kitchen(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'counter'); m.rect(-20, 300, 1320, 900, '#C8B898', rough=0, grad=0.3)
    for t in ('wooden worktop', 'a mug of tea', 'a phone', 'test strips', 'a lunchbox', 'keys', 'an apple', 'sharps box'): m.tag(t)
    m.rect(1000, 250, 1080, 340, '#C8302C', rough=0); m.rect(100, 360, 220, 420, '#1A1A1E', rough=0); m.rect(300, 360, 360, 380, '#E8E8E4', rough=0); m.rect(800, 380, 1000, 460, '#5AA0C8', rough=0); m.ellipse(1150, 420, 30, 30, '#C8302C'); m.rect(560, 250, 640, 330, '#E8A030', rough=0)
    s.layer('counter', m, 'MID', 0.6, (-110, 1150))
    h = new_layer(900, 600, 'pen', krita=True); insulin_pen(h, 380, 300, 600); vial(h, 760, 500, 220); glucose_meter(h, 160, 560, 200); h.tag('an insulin pen, vial and meter')
    s.layer('pen', h, 'HERO', 0.75, (90, 1100))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 450, 1320, 700, '#B8A888', rough=0); g.tag('worktop edge, close'); g.poly(ell_pts(1150, 400, 120, 60, 0, 14), '#F4F0EA'); g.tag('a plate')
    s.layer('fg', g, 'FG', 1.3, (-110, 1300), blur=4)
    s.atmo = LAB_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
