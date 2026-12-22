"""Trieste Short (23 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python t23f.py [sids]"""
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
P = os.environ.get('JPROJ', '/home/user/j23')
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
rng = np.random.default_rng(1960)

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



from env_trieste import *
from rig2 import figure
SURF_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#E8F0F0', opacity=0.3), dict(kind='birds', count=4, box=[0, 200, 1080, 700], color='#2A2A30', opacity=0.6)]
DEEP_AT = [dict(kind='dust', count=160, box=[0, 0, 1080, 1920], color='#E8E4D8', opacity=0.4), dict(kind='shafts', count=2, color='#FFF4C8', opacity=0.06)]
IN_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFE8C8', opacity=0.25), dict(kind='shafts', count=1, color='#FFE8C8', opacity=0.06)]
GRADE = dict(contrast=1.07, lift=0.02)


def surf_bg(seed):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); psky(b, BGW, 1250, r); sea(b, BGW, 1250, BGH, r); escort(b, 1050, 1260, 180, r); b.tag('a distant squall'); [b.stroke([(x, 700), (x - 40, 1250)], '#8A949E', 3, alpha=0.4) for x in range(150, 420, 30)]; return b


def deep_bg(seed, depth, n=160):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); depth_water(b, BGW, BGH, r, depth); b.tag('the water column'); marine_snow(b, BGW, BGH, r, n); b.tag('marine snow'); b.tag('far-off glows'); [b.ellipse(r.uniform(0, BGW), r.uniform(0, BGH), 4, 4, '#4AE8F4', alpha=0.6) for _ in range(12)]; b.tag('drifting particles'); [b.ellipse(r.uniform(0, BGW), r.uniform(0, BGH), 2, 2, '#FFFFFF', alpha=0.5) for _ in range(30)]; b.tag('deep darkness'); return b


def sphere_bg(seed):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); sphere_inside(b, BGW, BGH, r); b.tag('a small lamp'); b.glow(BGW * 0.8, BGH * 0.2, 120, '#FFE8B0', 0.4); return b


def sphere_mid(seed):
    r = np.random.default_rng(seed); m = new_layer(1300, 800, 'kit'); m.rect(-20, 300, 1320, 800, '#3A4450', rough=0, grad=0.3, light=LT); m.tag('the cramped floor'); m.rect(80, 200, 260, 300, '#C8B898', rough=0); m.tag('a logbook'); m.rect(320, 220, 440, 300, '#3A3A40', rough=0); m.ellipse(380, 210, 30, 12, '#C8C8D0'); m.tag('a thermos'); m.rect(540, 180, 700, 300, '#2A3A30', rough=0); m.poly(ell_pts(620, 240, 50, 40, 0, 16), '#3AE88A', alpha=0.6); m.tag('the sonar'); m.rect(800, 230, 900, 300, '#C9302C', rough=0); m.tag('a chocolate bar'); m.rect(1000, 150, 1200, 300, '#4A5058', rough=0); m.tag('oxygen cylinders'); [m.stroke([(1030 + j * 50, 150), (1030 + j * 50, 300)], '#8A949E', 3) for j in range(4)]
    return m


# ---- s01 wide: two men climb into a steel ball under a float of gasoline
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Surface')
    s.layer('bg', surf_bg(1), 'BG', 0.3, BGP)
    r = np.random.default_rng(2); m = new_layer(1300, 1000, 'sea'); sea(m, 1300, 300, 1000, r); m.tag('heavy swell'); m.poly([(100, 520), (300, 520), (290, 560), (110, 560)], '#3A3A40', smooth=False); m.tag('a rubber boat'); m.tag('a diver'); m.poly(ell_pts(200, 505, 16, 16, 0, 10), '#1A1A1E'); m.tag('spray'); [m.poly(ell_pts(x, 420, 30, 14, 0, 10), '#F4F8F8', alpha=0.7) for x in (500, 900)]; m.tag('a towline'); m.stroke([(1300, 330), (800, 420)], '#C8A878', 4); m.tag('dye marker'); m.poly(ell_pts(1000, 700, 140, 30, 0, 14), '#6AC85A', alpha=0.4); m.tag('a seagull'); m.stroke([(600, 200), (620, 190), (640, 200)], '#F4F4F0', 4); m.tag('foam'); [m.ellipse(r.uniform(0, 1300), r.uniform(350, 1000), 20, 6, '#E8F0F0', alpha=0.6) for _ in range(20)]
    s.layer('sea', m, 'MID', 0.55, (-110, 900))
    fr = []
    for k in range(3):
        L = new_layer(1100, 800, f'tr{k}', krita=True); trieste(L, 550, 300 + k * 8, 440, np.random.default_rng(3)); figure(L, 560, 168, 120, 'piccard', 'stand', rng=np.random.default_rng(4)); L.tag('Trieste on the surface'); fr.append(L)
    d = s.dur; s.frames(['tr0', 'tr1', 'tr2', 'tr1'], fr + [fr[1]], 'HERO', 0.75, (110, 900), ['Trieste on the surface'], schedule=[[round(t, 2), k % 4] for k, t in enumerate(np.arange(0, d, 0.4))])
    g = new_layer(1300, 700, 'fg'); [g.poly([(x - 120, 640), (x, 480 + r.uniform(-30, 30)), (x + 120, 640)], '#2A4A5A', smooth=False) for x in range(0, 1400, 220)]; g.tag('a wave crest, close'); g.tag('spray, close'); [g.ellipse(r.uniform(0, 1300), r.uniform(450, 600), 14, 8, '#F4F8F8', alpha=0.7) for _ in range(12)]
    s.layer('fg', g, 'FG', 1.3, (-110, 1250), blur=3)
    s.atmo = SURF_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Piccard at the hatch
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Hatch')
    s.layer('bg', surf_bg(5), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'piccard', ['focus', 'smile', 'focus'], (1, 0.1), (20, 520), tag='Jacques Piccard at the hatch')
    r = np.random.default_rng(6); m = new_layer(1300, 800, 'deck'); m.rect(-20, 300, 1320, 800, FLOAT, rough=0, grad=0.3, light=LT); m.tag('the top of the float'); m.rect(-20, 300, 1320, 330, '#F4F2EC', rough=0); m.tag('the white deck stripe'); m.poly(ell_pts(1000, 300, 160, 40, 0, 20), '#3A3A40'); m.tag('the entrance hatch'); m.stroke([(200, 300), (200, 120)], '#3A3A40', 6); m.tag('a rail stanchion'); m.stroke([(200, 140), (700, 150)], '#3A3A40', 3); m.tag('a safety line'); [m.rect(x, 340, x + 30, 380, '#5A6470', rough=0) for x in (400, 600, 800)]; m.tag('bolt plates'); m.poly(ell_pts(500, 350, 80, 12, 0, 12), '#E8F0F0', alpha=0.6); m.tag('sea spray')
    s.layer('deck', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A4A5A', rough=0, grad=0.3); g.tag('a wave, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = SURF_AT; s.grade = GRADE; s.save()

# ---- s03 wide: above the Challenger Deep
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('crane_down', D['s03'], 1.1), 'Challenger Deep')
    r = np.random.default_rng(7); b = new_layer(BGW, BGH, 'bg'); psky(b, BGW, 500, r); b.rect(0, 500, BGW, BGH, '#000004', rough=0); depth_water(b, BGW, BGH - 500, r, 0.0); b.tag('the ocean in cross-section'); b.tag('the trench walls')
    b.poly([(-20, 1200), (300, 1300), (500, 2100), (700, 2200), (850, 2100), (1050, 1350), (1340, 1250), (1340, BGH), (-20, BGH)], '#3A3428'); b.tag('the Mariana Trench'); b.tag('the Challenger Deep'); b.poly(ell_pts(700, 2190, 60, 10, 0, 12), '#5A4A3A'); b.tag('the continental shelf'); b.poly([(-20, 900), (200, 1000), (-20, 1100)], '#4A4436', smooth=False)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1300, 'col'); [m.stroke([(1000, 50 + k * 120), (1060, 50 + k * 120)], '#F4F2EC', 3) for k in range(10)]; m.tag('a depth scale'); m.stroke([(1030, 50), (1030, 1250)], '#F4F2EC', 2); m.tag('whales near the top'); m.poly(ell_pts(200, 120, 90, 24, 0, 14), '#2A3A44'); m.tag('a shark'); m.poly(ell_pts(700, 250, 40, 10, 0, 10), '#3A4A54'); m.tag('a squid'); m.poly(ell_pts(300, 600, 20, 50, 0, 12), '#C86A5A', alpha=0.6); glowfish(m, 600, 900, 30, r); m.tag('a lanternfish'); jelly(m, 200, 1000, 40); m.tag('a deep jellyfish'); m.tag('a dotted dive path'); [m.ellipse(650, y, 3, 3, '#F4D03A') for y in range(60, 1250, 40)]; m.tag('Mount Everest for scale'); m.poly([(1150, 1250), (1220, 400), (1290, 1250)], '#8A8A94', alpha=0.4, smooth=False)
    s.layer('col', m, 'MID', 0.55, (-110, 500))
    h = new_layer(700, 400, 'tr', krita=True); trieste(h, 350, 150, 260, np.random.default_rng(8)); h.tag('Trieste above the deepest point'); s.layer('tr', h, 'HERO', 0.75, (190, 300))
    g = new_layer(1300, 700, 'fg'); [g.ellipse(r.uniform(0, 1300), r.uniform(200, 700), 10, 10, '#E8E4D8', alpha=0.5) for _ in range(20)]; g.tag('marine snow, close'); g.poly([(-20, 300), (200, 700), (-20, 700)], '#2A241C', smooth=False); g.tag('the trench wall, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
    s.atmo = DEEP_AT; s.grade = GRADE; s.save()

# ---- s04 medium: gasoline floats and doesn't squash
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Gasoline')
    s.layer('bg', surf_bg(9), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'walsh', ['talk', 'smile', 'talk'], (1, 0), (-60, 520), mouths=[0.5, None, 0.6], tag='Don Walsh explaining the float',
                    props=lambda L, k: trieste(L, 800, 960, 200, np.random.default_rng(10), cut=0.4 + 0.3 * k))
    r = np.random.default_rng(11); m = new_layer(1300, 800, 'deck'); m.rect(-20, 300, 1320, 800, FLOAT, rough=0, grad=0.3, light=LT); m.tag('the float deck'); m.rect(-20, 300, 1320, 330, '#F4F2EC', rough=0); m.tag('the white stripe'); [m.rect(x, 200, x + 70, 300, '#C88A3A', rough=0) for x in (100, 200)]; m.tag('gasoline drums'); m.tag('a fuel hose'); m.stroke([(170, 250), (500, 340)], '#1A1A1E', 10); m.tag('a no-smoking sign'); m.rect(900, 160, 1060, 260, '#F4F2EC', rough=0); m.poly(ell_pts(980, 210, 40, 40, 0, 14), '#C9302C'); m.tag('a pressure valve'); m.poly(ell_pts(1200, 280, 40, 20, 0, 12), '#5A6470')
    s.layer('deck', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A4A5A', rough=0, grad=0.3); g.tag('a wave, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1380), blur=6)
    s.atmo = SURF_AT; s.grade = GRADE; s.save()

# ---- s05 wide: 4 h 47 min down, into the dark
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('crane_down', D['s05'], 1.1), 'Descent')
    s.layer('bg', deep_bg(12, 0.6), 'BG', 0.3, BGP)
    r = np.random.default_rng(13); m = new_layer(1300, 1300, 'life'); glowfish(m, 200, 300, 40, r); glowfish(m, 1100, 900, 30, r, '#F4E84A'); m.tag('lanternfish'); jelly(m, 1000, 300, 60); jelly(m, 300, 1000, 40, '#4AE8F4'); m.tag('glowing jellyfish'); m.tag('a gulper eel'); m.stroke([(600, 1200), (700, 1150), (800, 1180), (900, 1120)], '#1A2A34', 10); m.poly(ell_pts(560, 1200, 50, 30, 0, 12), '#1A2A34'); m.tag('siphonophore chain'); [m.ellipse(150 + j * 20, 700 + j * 6, 6, 6, '#E86AF4', alpha=0.6) for j in range(20)]; m.tag('rising bubbles'); [m.poly(ell_pts(650 + r.uniform(-20, 20), y, 5, 5, 0, 8), '#E8F4FF', alpha=0.5) for y in range(0, 400, 40)]; m.tag('a shrimp'); m.poly(ell_pts(900, 600, 30, 10, 0.3, 10), '#C8402C'); m.tag('drifting krill'); [m.ellipse(r.uniform(0, 1300), r.uniform(0, 1300), 4, 2, '#F4C8A0', alpha=0.6) for _ in range(20)]; m.tag('krill'); m.poly(ell_pts(400, 500, 60, 20, 0.2, 12), '#3A2A34'); m.tag('a vampire squid')
    s.layer('life', m, 'MID', 0.55, (-110, 300))
    fr = []
    for k in range(3):
        L = new_layer(1100, 900, f'tr{k}', krita=True); trieste(L, 550, 300, 380, np.random.default_rng(14), lamp=0.6 + 0.2 * k, surfaced=False); L.tag('Trieste sinking into the dark'); fr.append(L)
    d = s.dur; s.frames(['tr0', 'tr1', 'tr2'], fr, 'HERO', 0.75, (110, 700), ['Trieste sinking into the dark'], schedule=[[round(t, 2), k % 3] for k, t in enumerate(np.arange(0, d, 0.35))], path=[[0, 110, 560], [d, 110, 760]])
    g = new_layer(1300, 700, 'fg'); g.poly(ell_pts(250, 420, 170, 60, 0.1, 16), '#06121A'); g.poly([(80, 420), (0, 360), (0, 480)], '#06121A', smooth=False); g.tag('a big fish silhouette, close'); g.poly(ell_pts(1100, 380, 110, 80, 0, 16), '#0A1820'); g.stroke([(1150, 310), (1220, 230)], '#0A1820', 5); g.ellipse(1222, 228, 12, 12, '#4AE8F4'); g.tag('an anglerfish, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1000), blur=4)
    s.atmo = DEEP_AT; s.grade = GRADE; s.save()

# ---- s06 medium: an outer window cracked
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.25), 'Crack')
    s.layer('bg', sphere_bg(15), 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'piccard', ['focus', 'surprise', 'surprise'], (-1, 0), (60, 520), tag='Piccard as the window cracks',
                    props=lambda L, k: window(L, 160, 480, 120, np.random.default_rng(16), crack=[0, 1.0, 1.2][k]))
    s.layer('kit', sphere_mid(17), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A3038', rough=0, grad=0.3); g.tag('the sphere wall, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s07 wide: about 10,916 m down
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('push', D['s07'], 1.12), 'Bottom')
    s.layer('bg', deep_bg(18, 1.0, 120), 'BG', 0.3, BGP)
    r = np.random.default_rng(19); m = new_layer(1300, 1100, 'bed'); seabed(m, 1300, 700, 1100, r); silt_cloud(m, 650, 760, 300, r, 16); m.tag('a silt cloud'); m.tag('a sea cucumber'); m.poly(ell_pts(1100, 850, 50, 16, 0, 12), '#E8A0A0', alpha=0.8); m.tag('an amphipod'); m.poly(ell_pts(200, 820, 20, 8, 0, 10), '#F4F0E8'); m.tag('rocks'); [m.poly(ell_pts(x, 760, 50, 24, 0, 12, 0.3, r), '#7A6A50') for x in (100, 1200)]; m.tag('a guide rope dangling'); m.stroke([(650, 0), (660, 720)], '#8A7A60', 4); m.tag('the guide rope'); m.poly(ell_pts(900, 980, 30, 30, 0, 14), '#E8C8A0', alpha=0.8); m.tag('a sea anemone')
    s.layer('bed', m, 'MID', 0.55, (-110, 900))
    fr = []
    for k in range(3):
        L = new_layer(1100, 900, f'tr{k}', krita=True); trieste(L, 550, 300, 380, np.random.default_rng(20), lamp=1.0, surfaced=False); L.tag('Trieste settling on the deepest floor'); fr.append(L)
    d = s.dur; s.frames(['tr0', 'tr1', 'tr2'], fr, 'HERO', 0.75, (110, 560), ['Trieste settling on the deepest floor'], schedule=[[round(t, 2), k % 3] for k, t in enumerate(np.arange(0, d, 0.35))], path=[[0, 110, 520], [d, 110, 600]])
    g = new_layer(1300, 700, 'fg'); marine_snow(g, 1300, 700, r, 40); g.tag('marine snow, close'); g.poly(ell_pts(1150, 650, 160, 60, 0, 14), '#2A2418'); g.tag('a boulder, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
    s.atmo = DEEP_AT; s.grade = GRADE; s.save()

# ---- s08 medium: twenty minutes on the bottom, a flatfish?
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Flatfish')
    s.layer('bg', sphere_bg(21), 'BG', 0.3, BGP, blur=4)
    def win(L, k):
        rr = np.random.default_rng(22); window(L, 840, 900, 130, rr, crack=0.6, dark=0.5); flatfish(L, 840, 930, 60, alpha=[0.3, 0.7, 0.9][k])
    portrait_frames(s, 'walsh', ['focus', 'surprise', 'grin'], (1, 0.2), (-80, 520), tag='Walsh peering out of the window', props=win)
    s.layer('kit', sphere_mid(23), 'MID', 0.5, (-110, 1150))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#2A3038', rough=0, grad=0.3); g.tag('the sphere wall, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = IN_AT; s.grade = GRADE; s.save()

# ---- s09 wide: scientists still argue about that fish
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.15), 'Argue')
    s.layer('bg', deep_bg(24, 1.0, 120), 'BG', 0.3, BGP)
    r = np.random.default_rng(25); m = new_layer(1300, 1100, 'bed'); m.poly([(300, 0), (1000, 0), (1300, 1100), (0, 1100)], '#FFF4C8', alpha=0.15, smooth=False); m.tag('the lamp beam'); seabed(m, 1300, 600, 1100, r); m.tag('a sea cucumber'); m.poly(ell_pts(1000, 800, 50, 16, 0, 12), '#E8A0A0', alpha=0.8); m.tag('an amphipod'); m.poly(ell_pts(300, 720, 20, 8, 0, 10), '#F4F0E8'); m.tag('drifting silt'); silt_cloud(m, 700, 650, 200, r, 10); m.tag('a holothurian trail'); m.stroke([(900, 820), (1100, 790), (1250, 830)], '#B8AC8A', 6); m.tag('a trail'); [m.poly(ell_pts(x, 900, 40, 20, 0, 12, 0.3, r), '#7A6A50') for x in (150, 1150)]; m.tag('rocks in the lamplight')
    s.layer('bed', m, 'MID', 0.55, (-110, 900))
    fr = []
    for k, a in enumerate((0.25, 0.85, 0.5)):
        L = new_layer(800, 400, f'ff{k}', krita=True); flatfish(L, 400, 200, 180, a); L.tag('the flatfish they said they saw'); fr.append(L)
    d = s.dur; s.frames(['ff0', 'ff1', 'ff2'], fr, 'HERO', 0.75, (140, 1350), ['the flatfish they said they saw'], schedule=[[0, 0], [d * 0.3, 1], [d * 0.7, 2]])
    g = new_layer(1300, 700, 'fg'); marine_snow(g, 1300, 700, r, 40); g.tag('marine snow, close'); g.poly(ell_pts(150, 650, 180, 60, 0, 14), '#2A2418'); g.tag('a boulder, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1200), blur=4)
    s.atmo = DEEP_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
