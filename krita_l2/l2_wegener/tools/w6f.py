"""Continental drift Short (6 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python w6f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j06')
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
rng = np.random.default_rng(1912)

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


from env_weg import *
from env_weg import sky as wsky
from rig2 import figure
SNOW_AT = [dict(kind='leaves', count=90, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.7), dict(kind='haze', y=1100, height=500, color='#C8B8C8', opacity=0.25)]
HALL_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE0B0', opacity=0.35), dict(kind='haze', y=300, height=600, color='#E8C890', opacity=0.18)]
SEA_AT = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.25), dict(kind='haze', y=1000, height=360, color='#E8F0F4', opacity=0.3)]
ICE_AT = [dict(kind='leaves', count=120, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.8, drift=200), dict(kind='haze', y=900, height=700, color='#EEF4F8', opacity=0.4)]
GRADE = dict(contrast=1.05, lift=0.02)


def frankfurt_bg(seed=7, sy=1260):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg')
    wsky(b, BGW, sy, r, 'dusk')
    for k in range(9):   # roofline of the Senckenberganlage behind
        x = k * 160 - 40; h = r.uniform(380, 520); b.rect(x, sy - h, x + 150, sy, mix('#7A6A7A', '#A88A8A', r.uniform(0, 1)), rough=0, grad=0.2)
        b.poly([(x - 6, sy - h), (x + 75, sy - h - 70), (x + 156, sy - h)], '#4A4458', smooth=False)
        for j in range(3):
            for i in range(3): b.rect(x + 20 + i * 44, sy - h + 60 + j * 110, x + 46 + i * 44, sy - h + 110 + j * 110, GAS if r.random() < 0.5 else '#4A5068', rough=0)
        b.rect(x + 100, sy - h - 60, x + 118, sy - h - 10, '#5A4A4A', rough=0)
    b.tag('Frankfurt townhouses'); b.tag('lit windows'); b.tag('chimneys')
    b.poly([(500, sy - 640), (540, sy - 820), (580, sy - 640)], '#4A4458', smooth=False); b.rect(505, sy - 640, 575, sy - 300, '#5A5068', rough=0); b.tag('church spire')
    for x in (60, 1240): bare_tree(b, x, sy, 600, r)
    b.tag('bare plane trees')
    return b


# ---- s01 wide: 6 Jan 1912, dusk in Frankfurt, Wegener walks up to the Senckenberg Museum
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Frankfurt, 1912')
    s.layer('bg', frankfurt_bg(), 'BG', 0.3, BGP)
    r = np.random.default_rng(2); m = new_layer(1300, 1300, 'museum')
    museum_front(m, 40, 1260, 1000, 720, r); street(m, 1300, 1000, 1300, r)
    for x in (90, 1210): gas_lamp(m, x, 1060, 300)
    m.tag('gas lamps'); horse_cab(m, 1080, 1180, 110, r, -1); tram(m, 200, 1080, 160, r)
    s.layer('museum', m, 'MID', 0.55, (-110, 380))
    walker_frames(s, 'wegener', ['walk_a', 'walk_b'], (380, 1050), h=360, view='back', sched=walk_sched(D['s01']), path=[[0, 380, 1080], [D['s01'], 420, 1000]], depth=0.75, objects=['Alfred Wegener walking in'])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 380, 1320, 700, '#6A6A74', rough=0, grad=0.3)
    for _ in range(40): g.ellipse(r.uniform(0, 1300), r.uniform(380, 700), r.uniform(20, 60), r.uniform(6, 14), '#F4F6F8', alpha=0.8)
    g.tag('slushy kerb'); gas_lamp(g, 1180, 700, 640); g.tag('gas lamp, close'); g.stroke([(0, 360), (1300, 340)], '#2A2A30', 10); g.tag('iron railing')
    s.layer('fg', g, 'FG', 1.3, (-110, 1380), blur=3)
    s.atmo = SNOW_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Wegener at the lectern under the gaslight
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'The lecture')
    r = np.random.default_rng(3); b = new_layer(BGW, BGH, 'bg'); lecture_hall(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'wegener', ['talk', 'focus', 'talk'], (1, 0.1), (20, 520), mouths=[0.5, None, 0.6], tag='Alfred Wegener, 31')
    m = new_layer(1300, 800, 'lectern'); lectern(m, 1050, 780, 360)
    m.rect(-20, 600, 1320, 800, '#4A3428', rough=0); m.tag('lecture platform')
    for k in range(3): fossil_slab(m, 120 + k * 150, 560, 130, 80, r, 'leaf')
    m.tag('fossil samples on the bench'); m.rect(40, 600, 520, 640, '#7A5236', rough=0); m.tag('specimen bench'); m.stroke([(800, 600), (880, 300)], '#5A3A26', 8); m.tag('map pointer'); m.ellipse(980, 560, 30, 14, '#8AA0B0', alpha=0.8); m.tag('water glass')
    s.layer('lectern', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#5A3E30', rough=0, grad=0.3); g.tag('bench back, close'); g.ellipse(200, 380, 120, 40, '#1E1E26'); g.tag('a listener\'s shoulder'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = HALL_AT; s.grade = GRADE; s.save()

# ---- s03 wide: in the study the globe's continents pull apart
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.15), 'Drifting apart')
    r = np.random.default_rng(4); b = new_layer(BGW, BGH, 'bg'); study_wall(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'desk'); desk(m, 1300, 300, 900, r); m.rect(500, 330, 640, 350, '#C8A84A', rough=0); m.tag('brass ruler'); m.poly(ell_pts(720, 360, 40, 14, 0, 12), '#E8E0D0'); m.tag('teacup'); m.rect(560, 380, 700, 470, '#E8DCC0', rough=0); m.tag('handwritten notes'); s.layer('desk', m, 'MID', 0.6, (-110, 1200))
    fr = []
    for k in range(4):
        L = new_layer(900, 1100, f'gl{k}', krita=True); globe(L, 450, 450, 330, np.random.default_rng(5), stage=k / 3); L.tag('globe with drifting continents'); fr.append(L)
    d = s.dur; s.frames([f'gl{k}' for k in range(4)], fr, 'HERO', 0.75, (90, 380), ['globe with drifting continents'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.55, 2], [d * 0.78, 3]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 300, 1320, 700, '#5A3620', rough=0, grad=0.3); g.tag('desk edge, close'); [g.rect(100 + k * 50, 200 - k * 30, 500 + k * 40, 300 - k * 30, ['#7A2E2A', '#2E4A3A', '#3A3A5A'][k], rough=0, grad=0.3, light=LT) for k in range(3)]; g.tag('stacked books')
    s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=4)
    s.atmo = HALL_AT; s.grade = GRADE; s.save()

# ---- s04 medium: his hands slide paper South America into paper Africa
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Like a jigsaw')
    r = np.random.default_rng(6); b = new_layer(BGW, BGH, 'bg'); study_wall(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    m = new_layer(1300, 1300, 'desktop'); desk(m, 1300, 0, 1300, r, lamp=False); m.rect(100, 100, 1200, 1200, '#9AC4D4', rough=0, grad=0.15); m.tag('blank sea chart'); [m.stroke([(100, 100 + k * 110), (1200, 100 + k * 110)], '#6A9AAA', 1.5, alpha=0.5, smooth=False) for k in range(11)]; m.tag('chart grid')
    s.layer('desktop', m, 'MID', 0.5, (-110, 420))
    fr = []
    for k in range(3):
        L = new_layer(1100, 1100, f'jig{k}', krita=True); g = (2 - k) * 90
        sp = continent(L, SAM, 330 - g, 560, 330, 520, np.random.default_rng(7), '#D8C890')
        ap = continent(L, AFR, 720 + g, 520, 470, 520, np.random.default_rng(8), '#E8D8A0')
        L.poly([(-40, 1100), (-40, 900), (150 - g, 800), (230 - g, 880), (60, 1100)], '#2E3440', grad=0.3, light=LT); L.ellipse(150 - g, 812, 36, 14, '#F4F2EC'); hand(L, 170 - g, 800, 30, -0.4, col='#ECBC9C')
        L.tag('paper South America and Africa'); fr.append(L)
    d = s.dur; s.frames(['jig0', 'jig1', 'jig2'], fr, 'HERO', 0.75, (-10, 420), ['paper South America and Africa'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.7, 2]])
    g = new_layer(1300, 700, 'fg'); g.ellipse(1100, 500, 260, 220, '#2E3440', grad=0.3, light=LT); g.tag('his sleeve, close'); g.ellipse(200, 600, 200, 60, PARCH, alpha=0.9); g.tag('paper offcut, close')
    s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = HALL_AT; s.grade = GRADE; s.save()

# ---- s05 wide: the matching cliffs and fossils on both sides of the Atlantic
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('crane_down', D['s05'], 1.1), 'Both sides match')
    r = np.random.default_rng(9); b = new_layer(BGW, BGH, 'bg'); wsky(b, BGW, 900, r, 'sea'); ocean_between(b, 0, BGW, 900, BGH, r)
    b.tag('open ocean horizon'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'coasts'); coast_pair(m, 1300, 1100, 800, r); ocean_between(m, 300, 1000, 800, 1100, r)
    for side in (180, 1120): [glossopteris(m, side + r.uniform(-60, 60), r.uniform(450, 700), 60, r.uniform(0, 3), r, '#3A2A22', True) for _ in range(3)]
    m.tag('fossil leaves in both cliffs'); m.tag('surf at the cliff foot'); [m.poly(ell_pts(x, 805, 90, 10, 0, 12), '#FFFFFF', alpha=0.6) for x in (330, 970)]; m.tag('seabirds on the cliffs'); [m.stroke([(x, 330), (x + 10, 322), (x + 20, 330)], '#2A2A30', 2) for x in (120, 1180, 1220)]
    s.layer('coasts', m, 'MID', 0.6, (-110, 640))
    h = new_layer(900, 600, 'slab', krita=True); fossil_slab(h, 450, 300, 760, 440, np.random.default_rng(10)); h.tag('Mesosaurus and Glossopteris slab')
    s.layer('slab', h, 'HERO', 0.8, (90, 1100))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 300, 1320, 700, '#C8A878', rough=0, grad=0.3); [g.ellipse(r.uniform(0, 1300), r.uniform(300, 700), r.uniform(20, 60), r.uniform(10, 24), r.choice(['#8A7A6A', '#A89878']), grad=0.4, light=LT) for _ in range(20)]
    g.tag('beach pebbles'); g.tag('field hammer'); g.stroke([(900, 400), (1100, 320)], '#6A4A30', 12); g.rect(1080, 290, 1140, 340, '#5A5A64', rough=0)
    s.layer('fg', g, 'FG', 1.3, (-110, 1220), blur=3)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

# ---- s06 medium: the Urkontinent on parchment, Wegener's pointer on it
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Urkontinent')
    r = np.random.default_rng(11); b = new_layer(BGW, BGH, 'bg'); lecture_hall(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    m = new_layer(1300, 900, 'easel'); m.stroke([(200, 900), (400, 0)], '#6A4A30', 22); m.stroke([(1100, 900), (900, 0)], '#6A4A30', 22); m.stroke([(650, 0), (650, 900)], '#5A3A26', 18)
    m.rect(150, 700, 1150, 740, '#6A4A30', rough=0); m.tag('wooden easel'); m.tag('easel ledge'); m.rect(300, 660, 380, 700, '#E8E8E0', rough=0); m.tag('chalk box'); m.ellipse(1000, 690, 40, 14, '#3A3A40'); m.tag('spectacle case')
    m.stroke([(1300, 300), (980, 450)], '#2E3440', 40); m.tag('pointer hand'); m.tag('pointer stick')
    s.layer('easel', m, 'MID', 0.5, (-110, 1100))
    h = new_layer(1000, 900, 'pangaea', krita=True); parchment_map(h, 500, 450, 900, 800, np.random.default_rng(12)); s.layer('pangaea', h, 'HERO', 0.75, (40, 320))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#5A3E30', rough=0, grad=0.3); g.tag('bench back, close'); g.ellipse(1150, 380, 140, 50, '#1E1E26'); g.tag('a listener\'s shoulder')
    s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = HALL_AT; s.grade = GRADE; s.save()

# ---- s07 wide: the hall turns on him, two professors on their feet
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.15), 'Withering criticism')
    r = np.random.default_rng(13); b = new_layer(BGW, BGH, 'bg'); lecture_hall(b, BGW, BGH, r, crowd=True); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'benches')
    from crowd2 import crowd2
    crowd2(m, r, 0, 1300, 200, 3, 110, 170, key='#FFE2A0', haze='#4A3428', hats=['none', 'none', 'bowler'], props=False)
    for k in range(3): m.rect(-20, 320 + k * 150, 1320, 350 + k * 150, '#7A5236', grad=0.3, light=LT, rough=0)
    for t in ('rows of seated scientists', 'bench rails', 'papers waved', 'bowler hats', 'gaslit heads', 'scattered notes', 'walking canes', 'top hat on the bench'): m.tag(t)
    [m.rect(x, 300, x + 40, 316, '#F4ECD8', rough=0) for x in (160, 520, 900)]; m.stroke([(1000, 470), (1040, 330)], '#3A2A1A', 6); m.rect(260, 440, 320, 470, '#1A1A1E', rough=0)
    [m.rect(r.uniform(0, 1300), r.uniform(150, 600), r.uniform(0, 1300) * 0 + 40, 0, '#F4ECD8', rough=0) for _ in range(0)]
    s.layer('benches', m, 'MID', 0.6, (-110, 1150))
    h = new_layer(900, 900, 'critics', krita=True)
    figure(h, 300, 860, 640, 'critic1', 'point', facing=1, expr='focus', rng=np.random.default_rng(1))
    figure(h, 640, 860, 600, 'critic2', 'raise', facing=-1, expr='worried', rng=np.random.default_rng(2))
    h.tag('two professors objecting'); s.layer('critics', h, 'HERO', 0.75, (90, 560))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#5A3E30', rough=0, grad=0.3); g.tag('front bench, close'); [g.ellipse(200 + k * 400, 380, 120, 50, '#1E1E26') for k in range(3)]; g.tag('heads in the front row')
    s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=4)
    s.atmo = HALL_AT; s.grade = GRADE; s.save()

# ---- s08 medium: Greenland, 1930, frost in his beard
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Greenland, 1930')
    r = np.random.default_rng(14); b = new_layer(BGW, BGH, 'bg'); wsky(b, BGW, 1200, r, 'polar'); ice_sheet(b, BGW, 1200, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'wegener_ice', ['focus', 'focus', 'neutral'], (1, 0.2), (20, 520), tag='Wegener on the ice, 1930', extra=dict(frost=0.8, breath=1.0))
    m = new_layer(1300, 800, 'camp'); ice_sheet(m, 1300, 300, 800, r); tent(m, 1050, 420, 120); dog_sled(m, 160, 520, 120, r, 4); flag_pole(m, 820, 440, 180); flag_pole(m, 1240, 400, 120, '#2E5AA8')
    s.layer('camp', m, 'MID', 0.5, (-110, 1200))
    g = new_layer(1300, 700, 'fg'); ice_sheet(g, 1300, 300, 700, r); g.tag('snow drift, close'); [g.ellipse(r.uniform(0, 1300), r.uniform(320, 700), r.uniform(40, 100), r.uniform(14, 30), '#FFFFFF') for _ in range(10)]; g.tag('boot prints')
    s.layer('fg', g, 'FG', 1.3, (-120, 1420), blur=5)
    s.atmo = ICE_AT; s.grade = GRADE; s.save()

# ---- s09 wide: the 1960s, a survey ship maps the ridge and its mirrored stripes
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('crane_down', D['s09'], 1.2), 'The ridge')
    r = np.random.default_rng(15); b = new_layer(BGW, BGH, 'bg'); wsky(b, BGW, 700, r, 'sea'); seafloor_section(b, BGW, 700, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 600, 'surface'); ocean_between(m, -20, 1320, 200, 600, r); m.tag('sonar pings'); [m.stroke([(650 + np.cos(a) * rr, 300 + np.sin(a) * rr * 0.4) for a in np.linspace(0.3, 2.8, 20)], '#E8F8FF', 3, alpha=0.6) for rr in (80, 140, 200)]
    m.tag('wake'); m.tag('survey buoy'); m.poly(ell_pts(1050, 330, 14, 20, 0, 10), '#E8902A'); m.tag('second ship on the horizon'); m.rect(150, 205, 230, 215, '#8A8A94', rough=0); m.tag('swell lines'); m.poly([(400, 260), (900, 250), (880, 270), (420, 275)], '#FFFFFF', alpha=0.5, smooth=False); m.tag('seabirds'); [m.stroke([(x, 120), (x + 12, 112), (x + 24, 120)], '#2A2A30', 2) for x in (200, 260, 1100)]
    s.layer('surface', m, 'MID', 0.6, (-110, 540))
    h = new_layer(900, 600, 'ship', krita=True); survey_ship(h, 450, 380, 320, np.random.default_rng(16)); s.layer('ship', h, 'HERO', 0.75, (90, 470))
    g = new_layer(1300, 700, 'fg'); g.poly([(-20, 700), (-20, 300), (200, 260), (400, 340), (420, 700)], '#3A2E2A', grad=0.3, light=LT); g.tag('ridge rock, close'); g.ellipse(300, 500, 40, 60, '#E86A2A', alpha=0.6); g.tag('vent glow')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=3)
    s.atmo = SEA_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
