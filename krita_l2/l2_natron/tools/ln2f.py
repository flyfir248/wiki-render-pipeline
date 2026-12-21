"""Lake Natron Short (16 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots LN2PROJ=<proj> python ln2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('LN2PROJ', '/home/user/ln2proj')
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
rng = np.random.default_rng(1216)





from env_natron import *
ATMO_HAZE = [dict(kind='haze', y=900, height=320, color='#F4D6C0', opacity=0.28), dict(kind='dust', count=40, box=[0, 900, 1080, 1900], color='#FFE6D0', opacity=0.35)]


def shore_bg(mode='haze', horizon=1000, lake_to=1500, volc=(880, 1000, 460, 400), crust_from=None, swirl=1.0):
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, horizon + 10, rng, mode)
    escarpment(b, BGW, horizon - 90, 100, rng, col='#9A8A88' if mode != 'gold' else '#8A6A6A')
    if volc: volcano(b, *volc, rng, col='#7A6A72' if mode != 'gold' else '#5A4652')
    lake(b, BGW, horizon, lake_to, rng, swirl=swirl); b.tag('distant shoreline')
    crust(b, BGW, crust_from or lake_to, BGH, rng); return b


def shore_mid(name='shore'):
    m = new_layer(1300, 700, name)
    m.poly([(x, 280 + 30 * np.sin(x / 140) + rng.uniform(-10, 10)) for x in np.linspace(-20, 1320, 30)] + [(1320, 720), (-20, 720)], TRONA, grad=0.3, light=LT, mottle=0.12)
    for _ in range(40):
        x, y = rng.uniform(0, 1300), rng.uniform(300, 700); s = 20 + (y - 300) / 400 * 60
        pts = ell_pts(x, y, s, s * 0.35, 0, 6, 0.3, rng); m.poly(pts, mix(TRONA, '#FFFFFF', 0.4), grad=0.3, light=LT); m.stroke(pts + [pts[0]], TRONA_S, 2, alpha=0.7)
    m.tag('salt crust plates'); soda_mud(m, 60, 440, 420, 560, rng); reeds(m, 1150, 420, 180, rng, n=12); reeds(m, 80, 380, 120, rng, n=7)
    pebbles(m, 450, 900, 520, 660, rng, n=30); pebbles(m, 700, 1100, 360, 460, rng, n=20, crusted=True)
    salt_pillar(m, 980, 360, 110, rng); salt_pillar(m, 1040, 370, 70, rng); branch(m, 560, 420, 260, rng, ang=-0.15)
    for x, y, w in ((300, 330, 120), (800, 600, 160)): m.poly(ell_pts(x, y, w, w * 0.18, 0, 16, 0.2, rng), '#D84A3A', grad=0.3, light=LT, alpha=0.85); m.poly(ell_pts(x - w * 0.3, y - 3, w * 0.3, w * 0.04, 0, 10), '#F4C8B0', alpha=0.5)
    m.tag('red pools'); return m


def salt_fg(name='fg'):
    g = new_layer(1300, 900, name)
    g.poly([(-20, 900), (-20, 560), (200, 500), (520, 540), (700, 620), (760, 900)], TRONA, grad=0.4, light=LT, mottle=0.16)
    for k in range(14): x = rng.uniform(0, 680); g.stroke([(x, 560 + rng.uniform(0, 60)), (x + rng.uniform(40, 120), 600 + rng.uniform(0, 80))], TRONA_S, 3, alpha=0.6)
    g.tag('salt slab'); reeds(g, 1120, 900, 600, rng, n=6, col='#A89870'); g.tag('dead reed'); return g


def stone_bird_layer(name='bird'):
    h = new_layer(520, 620, name, krita=True)
    h.poly([(60, 620), (80, 470), (200, 420), (360, 430), (470, 500), (480, 620)], '#5A5258', grad=0.45, light=LT, mottle=0.16); h.poly(ell_pts(280, 440, 160, 24, 0, 16), TRONA, alpha=0.7)   # the rock, crusted
    u = 26; x, base = 260, 440
    body = [(x - 120, base - 20), (x - 160, base - 120), (x - 110, base - 220), (x - 10, base - 260), (x + 70, base - 210), (x + 80, base - 100), (x + 30, base - 10)]
    h.poly(body, STONE, grad=0.45, light=LT, mottle=0.25); outline(h, body, 3, alpha=0.5)
    h.poly([(x - 140, base - 120), (x - 260, base - 40), (x - 240, base - 20), (x - 120, base - 60)], STONE_S, grad=0.3, light=LT)   # tail
    h.poly([(x - 150, base - 190), (x - 60, base - 250), (x + 20, base - 120), (x - 40, base - 40)], shade(STONE, 0.12), grad=0.35, light=LT); [h.stroke([(x - 120 + k * 18, base - 200 + k * 10), (x - 70 + k * 18, base - 60 + k * 4)], STONE_S, 3, alpha=0.6) for k in range(5)]   # folded wing, feather lines
    hd = ell_pts(x + 50, base - 280, 70, 62, 0, 16); h.poly(hd, STONE, grad=0.45, light=LT, mottle=0.22); outline(h, hd, 3, alpha=0.5)
    h.poly([(x + 110, base - 290), (x + 170, base - 276), (x + 112, base - 262)], STONE_S); h.ellipse(x + 70, base - 292, 11, 9, '#CFC6B8'); h.stroke([(x + 60, base - 292), (x + 82, base - 292)], STONE_S, 2)   # beak, sealed eye
    for d in (-30, 10): h.stroke([(x + d, base - 20), (x + d, base + 2)], STONE_S, 8); [h.stroke([(x + d, base), (x + d + t, base + 8)], STONE_S, 4) for t in (-14, 0, 14)]
    pitting(h, body, 180, 3.0, rng); pitting(h, hd, 50, 2.6, rng)
    h.tag('calcified bird statue'); return h


if want('s01') or want('s10'):
    for sid in [x for x in ('s01', 's10') if want(x)]:
        d = D[sid]; cam1 = [[0, 540, 900, 1.14], [d, 540, 960, 1.02]] if sid == 's01' else [[0, 540, 960, 1.02], [d, 540, 900, 1.12]]
        s = Shot(sid, d, 'wide', cam1, 'A bird turned to stone' if sid == 's01' else 'Loop'); s.grade = {'contrast': 1.06, 'lift': -0.01}
        rng = np.random.default_rng(101)
        s.layer('bg', shore_bg('haze', 1000, 1480), 'BG', 0.3, BGP)
        s.layer('shore', shore_mid(), 'MID', 0.65, (-110, 1050))
        if sid == 's10':
            fl = new_layer(1300, 500, 'flock'); flyers_far(fl, 1300, 400, rng, n=16); s.layer('flock', fl, 'MID', 0.5, (-110, 320), ['flamingos crossing'], path=[[0, -300, 340], [d, 0, 300]])
        s.layer('bird', stone_bird_layer(), 'HERO', 0.95, (300, 780), ['calcified bird statue'])
        s.layer('fg', salt_fg(), 'FG', 1.35, (-160, 1300), blur=3)
        s.atmo = ATMO_HAZE; s.save()


def window_fg(name='frame'):
    g = new_layer(1320, 2300, name)
    outer = [(0, 0), (1320, 0), (1320, 2300), (0, 2300)]
    g.rect(0, 0, 1320, 2300, '#3A3E44', rough=0); g.rect(150, 220, 1170, 2080, '#000000', rough=0, alpha=0.0)
    return g


if want('s02'):
    d = D['s02']; s = Shot('s02', d, 'wide', [[0, 540, 820, 1.0], [d, 540, 1000, 1.07]], 'From above')
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 560, rng, 'haze'); escarpment(b, BGW, 460, 120, rng); volcano(b, 1000, 560, 300, 260, rng)
    lake(b, BGW, 560, 1500, rng, swirl=4.0); b.tag('red water swirls')
    crust(b, BGW, 1500, BGH, rng); b.tag('salt flats')
    for _ in range(26): x, y = rng.uniform(0, BGW), rng.uniform(700, 1500); b.poly(ell_pts(x, y, rng.uniform(40, 160), rng.uniform(8, 30), 0, 14, 0.3, rng), TRONA, grad=0.3, light=LT, alpha=0.9)
    s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'flats'); m.poly([(x, 330 + 40 * np.sin(x / 160) + rng.uniform(-10, 10)) for x in np.linspace(-20, 1320, 30)] + [(1320, 720), (-20, 720)], '#E8DCCC', grad=0.3, light=LT, mottle=0.12)
    for _ in range(8): x, y = rng.uniform(0, 1300), rng.uniform(0, 300); m.poly(ell_pts(x, y, rng.uniform(60, 140), rng.uniform(14, 30), 0, 14, 0.3, rng), TRONA, grad=0.3, light=LT)
    m.tag('salt islands'); m.stroke([(0, 420), (300, 380), (600, 460), (900, 400), (1300, 440)], '#7A6A5A', 16, 6); m.stroke([(0, 420), (300, 380), (600, 460), (900, 400), (1300, 440)], '#C86A4A', 6, 2); m.tag('river channels')
    for k in range(6): y = 500 + k * 30; m.stroke([(0, y), (1300, y + rng.uniform(-20, 20))], TRONA_S, 3, alpha=0.6)
    m.tag('crust ridges'); m.stroke([(100, 700), (500, 520), (1200, 480)], '#B8A888', 8); m.tag('dirt track')
    for x in (200, 900, 1150): acacia(m, x, 640, 90, rng)
    m.poly(ell_pts(700, 600, 70, 26, 0, 20), '#6A5A40', alpha=0.9); m.poly(ell_pts(700, 600, 56, 20, 0, 20), '#C8B898'); [m.poly(ell_pts(700 + rng.uniform(-30, 30), 600 + rng.uniform(-8, 8), 10, 6, 0, 8), '#5A4A3A') for _ in range(4)]; m.tag('boma'); m.tag('acacia')
    pebbles(m, 300, 600, 600, 690, rng, n=20); m.tag('rocks'); s.layer('flats', m, 'MID', 0.6, (-110, 1050))
    c = new_layer(900, 360, 'cloud'); [c.poly(ell_pts(450 + rng.uniform(-300, 300), 180 + rng.uniform(-60, 40), rng.uniform(120, 200), rng.uniform(50, 80), 0, 18, 0.2, rng), '#FFFFFF', grad=0.35, light=LT, alpha=0.75) for _ in range(9)]
    c.tag('drifting cloud'); s.layer('cloud', c, 'HERO', 0.8, (-100, 500), ['drifting cloud'], path=[[0, -160, 520], [d, 40, 480]])
    g = new_layer(1400, 2400, 'frame')
    g.poly([(0, 0), (1400, 0), (1400, 2400), (0, 2400), (0, 1200), (60, 1200)] + [(700 + np.cos(a) * 600, 1220 + np.sin(a) * 1060) for a in np.linspace(np.pi, -np.pi, 60)] + [(60, 1200), (0, 1200)], '#2E3238', grad=0.3, light=LT, smooth=False)
    for a in np.linspace(0, 2 * np.pi, 48, endpoint=False): g.ellipse(700 + np.cos(a) * 640, 1220 + np.sin(a) * 1100, 9, 9, '#8A8E96')
    g.tag('window frame'); g.tag('rivets'); g.poly([(900, -40), (1400, 140), (1400, 260), (860, 60)], '#C8CCD4', grad=0.4, light=LT); g.tag('aircraft wing strut')
    s.layer('frame', g, 'FG', 1.0, (-160, -250))
    s.atmo = [dict(kind='haze', y=600, height=300, color='#F4D6C0', opacity=0.25), dict(kind='dust', count=20, box=[100, 300, 1000, 1600], color='#FFFFFF', opacity=0.2)]; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'medium', cam('push', D['s03'], 1.6), 'pH above 12')
    b = shore_bg('haze', 820, 1700, volc=(1000, 820, 300, 260), swirl=2.0)
    for _ in range(40): b.poly(ell_pts(rng.uniform(0, BGW), rng.uniform(1100, 1700), rng.uniform(20, 70), rng.uniform(6, 14), 0, 12, 0.4, rng), '#F4E8DC', alpha=0.8)
    b.tag('alkaline foam'); b.tag('white crystals'); b.tag('mud bank'); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    m = new_layer(1150, 600, 'edge'); soda_mud(m, -20, 270, 1170, 620, rng); m.tag('mud plates')
    for _ in range(18): x, y = rng.uniform(0, 1150), rng.uniform(250, 560); [m.poly([(x, y), (x + rng.uniform(-14, 14), y - rng.uniform(20, 50)), (x + rng.uniform(6, 16), y)], '#FFFFFF', grad=0.3, light=LT, alpha=0.9) for _ in range(3)]
    m.tag('soda crystals'); [m.poly(ell_pts(rng.uniform(0, 1150), rng.uniform(240, 300), rng.uniform(30, 60), 10, 0, 12, 0.4, rng), '#F8F0E8', alpha=0.85) for _ in range(9)]; m.tag('foam clumps')
    reeds(m, 1050, 400, 220, rng); bone(m, 300, 480, 70); salt_pillar(m, 120, 380, 120, rng); s.layer('edge', m, 'MID', 0.8, (-40, 1150))
    h = new_layer(440, 720, 'jar', krita=True); sample_jar(h, 170, 690, 520, rng); s.layer('jar', h, 'HERO', 0.85, (330, 640), ['sample bottle and pH strip'])
    g = new_layer(1300, 900, 'fg'); g.poly([(-20, 900), (-20, 600), (400, 560), (900, 640), (1320, 600), (1320, 900)], TRONA, grad=0.4, light=LT, mottle=0.16); [g.stroke([(rng.uniform(0, 1300), 640), (rng.uniform(0, 1300), 700)], TRONA_S, 3, alpha=0.5) for _ in range(12)]
    g.tag('salt ledge'); s.layer('fg', g, 'FG', 1.35, (-160, 1220), blur=3)
    s.atmo = [dict(kind='haze', y=900, height=300, color='#F4D6C0', opacity=0.25), dict(kind='dust', count=40, box=[100, 900, 1000, 1700], color='#FFFFFF', opacity=0.35)]; s.save()

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'medium', [[0, 540, 980, 1.0], [d, 540, 940, 1.09]], 'Sixty degrees')
    b = shore_bg('hot', 900, 1900, volc=(300, 900, 260, 200), swirl=1.5); b.tag('heat shimmer'); b.tag('red shallows'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1150, 600, 'shallows'); m.poly([(x, 190 + 26 * np.sin(x / 120) + rng.uniform(-8, 8)) for x in np.linspace(-20, 1170, 26)] + [(1170, 620), (-20, 620)], '#C84A36', grad=0.3, light=LT, mottle=0.12)
    for _ in range(14): m.poly(ell_pts(rng.uniform(0, 1150), rng.uniform(250, 580), rng.uniform(20, 50), rng.uniform(8, 14), 0, 12, 0.3, rng), MUD_S, alpha=0.8)
    m.tag('mud pockets')
    for _ in range(10): x, y = rng.uniform(0, 1150), rng.uniform(220, 560); pts = ell_pts(x, y, rng.uniform(40, 90), rng.uniform(10, 20), 0, 6, 0.3, rng); m.poly(pts, TRONA, grad=0.3, light=LT); m.stroke(pts + [pts[0]], TRONA_S, 2)
    m.tag('salt plates'); reeds(m, 80, 300, 200, rng); m.stroke([(700, 520), (1100, 470)], '#D8D0C4', 30, 22); m.tag('bleached log'); pebbles(m, 400, 700, 450, 580, rng, n=12); m.tag('rocks')
    for x in (950, 250): m.poly(ell_pts(x, 560, 70, 12, 0, 14), '#E86A4A', alpha=0.9); m.poly(ell_pts(x, 556, 74, 16, 0, 14), TRONA, alpha=0.4)
    m.tag('crusted pools'); s.layer('shallows', m, 'MID', 0.75, (-40, 1150))
    h = new_layer(400, 900, 'probe', krita=True); field_thermo(h, 200, 860, 900); h.poly(ell_pts(200, 860, 60, 12, 0, 12), MUD_S); s.layer('probe', h, 'HERO', 0.8, (360, 560), ['field thermometer'])
    g = new_layer(1300, 900, 'fg'); g.stroke([(1300, 300), (1000, 420), (700, 460)], '#4A3A30', 18, 6); [g.stroke([(x, 420 - (x - 700) * 0.15), (x + rng.uniform(-30, 30), 360 - (x - 700) * 0.15 + rng.uniform(-30, 30))], '#4A3A30', 4) for x in np.linspace(720, 1280, 14)]
    [g.stroke([(x, 400 - (x - 700) * 0.15), (x + 12, 380 - (x - 700) * 0.15)], '#E8E0D0', 2) for x in np.linspace(720, 1280, 30)]; g.tag('thorn branch'); s.layer('fg', g, 'FG', 1.35, (-160, 1300), blur=3)
    s.atmo = [dict(kind='haze', y=900, height=420, color='#FFF0E0', opacity=0.35), dict(kind='dust', count=40, box=[0, 900, 1080, 1900], color='#FFF0E0', opacity=0.3)]; s.save()


def flight_frames(s, n, box, size, seed, name='flock', depth=0.8, pos=(200, 520), path=None, objects=None):
    Ls = []
    for k, pose in enumerate(('fly', 'land')):
        L = new_layer(*box, f'{name}{k}', krita=True); r = np.random.default_rng(seed)
        for j in range(n): flamingo(L, r.uniform(80, box[0] - 160), r.uniform(80, box[1] - 60), size * r.uniform(0.7, 1.1), r, pose='fly' if (k + j) % 2 == 0 else 'land')
        L.tag('flamingos flying'); Ls.append(L)
    s.frames([f'{name}0', f'{name}1'], Ls, 'HERO', depth, pos, objects or ['flamingos flying'], fps=5, **({'path': path} if path else {}))

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'wide', [[0, 540, 960, 1.08], [d, 560, 920, 1.0]], 'Why it is red')
    b = new_layer(BGW, BGH, 'bg'); lake(b, BGW, 0, BGH, rng, swirl=6.0, pal=['#A8202A', '#D8502A', '#F08A3A', '#F0A8B0']); b.tag('red microbial mats'); b.tag('orange swirls'); b.tag('pink shallows')
    for _ in range(60): x, y = rng.uniform(0, BGW), rng.uniform(0, BGH); pts = ell_pts(x, y, rng.uniform(30, 90), rng.uniform(20, 60), 0, 6, 0.3, rng); b.stroke(pts + [pts[0]], '#F4E4D4', 3, alpha=0.6)
    b.tag('salt polygons'); b.tag('white crust'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'mats')
    for _ in range(10): m.poly(ell_pts(rng.uniform(0, 1300), rng.uniform(0, 800), rng.uniform(40, 120), rng.uniform(16, 40), rng.uniform(0, 3), 12, 0.35, rng), TRONA, grad=0.3, light=LT)
    m.tag('salt rafts'); [m.stroke([(rng.uniform(0, 1300), y), (rng.uniform(0, 1300), y + rng.uniform(-60, 60))], '#FFF4EC', 3, alpha=0.7) for y in rng.uniform(0, 800, 10)]; m.tag('foam lines')
    m.poly(ell_pts(300, 400, 180, 80, 0.3, 18, 0.2, rng), '#E8DCCC', grad=0.3, light=LT); m.tag('crust islands')
    for _ in range(8): x, y = rng.uniform(0, 1300), rng.uniform(0, 800); m.stroke([(x, y), (x + 30, y - 8)], '#F8C8D0', 6, 1)
    m.tag('feathers'); [m.stroke([(x, 600 + k * 12) for x in np.linspace(700, 1200, 6)], '#F8D8C8', 2, alpha=0.5) for k in range(6)]; m.tag('ripples')
    [m.stroke([(x, y), (x + rng.uniform(-40, 40), y + rng.uniform(-10, 10))], '#8A7A5A', 3) for x, y in zip(rng.uniform(0, 1300, 14), rng.uniform(0, 800, 14))]; m.tag('reed debris')
    [m.poly([(x, y), (x + 20, y - 30), (x + 40, y)], '#FFFFFF', alpha=0.8) for x, y in zip(rng.uniform(0, 1300, 20), rng.uniform(0, 800, 20))]; m.tag('crystal plates')
    m.stroke([(0, 700), (400, 620), (900, 720), (1300, 640)], '#5A1A1E', 30, 12, alpha=0.8); m.tag('dark channel'); s.layer('mats', m, 'MID', 0.6, (-110, 900))
    flight_frames(s, 4, (800, 560), 200, 55, pos=(200, 520), path=[[0, 120, 560], [d, 320, 480]])
    g = new_layer(1400, 2400, 'frame')
    g.poly([(0, 0), (1400, 0), (1400, 2400), (0, 2400), (0, 1200), (60, 1200)] + [(700 + np.cos(a) * 600, 1220 + np.sin(a) * 1060) for a in np.linspace(np.pi, -np.pi, 60)] + [(60, 1200), (0, 1200)], '#2E3238', grad=0.3, light=LT, smooth=False)
    for a in np.linspace(0, 2 * np.pi, 48, endpoint=False): g.ellipse(700 + np.cos(a) * 640, 1220 + np.sin(a) * 1100, 9, 9, '#8A8E96')
    g.tag('window frame'); g.tag('rivets'); s.layer('frame', g, 'FG', 1.0, (-160, -250))
    s.atmo = [dict(kind='haze', y=300, height=300, color='#F4D6C0', opacity=0.2), dict(kind='dust', count=20, box=[100, 300, 1000, 1600], color='#FFFFFF', opacity=0.2)]; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'medium', [[0, 500, 960, 1.04], [d, 580, 960, 1.04]], 'The statues')
    b = shore_bg('grey', 900, 1400, volc=None); b.rect(0, 1300, BGW, BGH, '#5A5258', grad=0.3, light=LT, rough=1.0, mottle=0.14); b.tag('stone ledge'); b.tag('overcast sky'); reeds(b, 200, 1320, 160, rng); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    m = new_layer(1150, 700, 'ledge'); m.poly([(-20, 700), (-20, 420), (300, 380), (800, 400), (1170, 360), (1170, 700)], '#6A6268', grad=0.4, light=LT, mottle=0.16); m.poly(ell_pts(560, 400, 560, 30, 0, 20), TRONA, alpha=0.6); m.tag('mineral crusts')
    stone_animal(m, 'bat', 150, 400, 150, rng); stone_animal(m, 'swallow', 420, 395, 120, rng); stone_animal(m, 'dove', 1000, 375, 140, rng)
    for x in (300, 800): branch(m, x, 410, 120, rng, ang=-0.3, col='#C8C0B4')
    m.tag('dead twigs'); s.layer('ledge', m, 'MID', 0.7, (-40, 820))
    h = new_layer(560, 700, 'eagle', krita=True); eagle_stone(h, 260, 690, 640, rng); s.layer('eagle', h, 'HERO', 0.8, (300, 520), ['calcified fish eagle'])
    g = new_layer(1300, 900, 'fg'); g.poly([(-20, 900), (-20, 500), (300, 460), (520, 560), (600, 900)], '#3A3438', grad=0.4, light=LT, mottle=0.18); g.tag('dark stone'); reeds(g, 1100, 900, 500, rng, n=7); s.layer('fg', g, 'FG', 1.35, (-160, 1300), blur=3)
    s.atmo = [dict(kind='haze', y=900, height=300, color='#E4DCD4', opacity=0.25), dict(kind='dust', count=30, box=[100, 600, 1000, 1500], color='#FFFFFF', opacity=0.3)]; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'medium', [[0, 540, 980, 1.0], [d, 540, 940, 1.08]], 'One living bird lands')
    b = shore_bg('gold', 980, 2300, volc=(860, 980, 420, 360), swirl=1.2); b.tag('reflections'); b.tag('volcano silhouette'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1150, 600, 'flock')
    for j in range(9): flamingo(m, 60 + j * 120 + rng.uniform(-30, 30), 300 + rng.uniform(-20, 40), 220 * rng.uniform(0.8, 1.1), rng, pose=['stand', 'feed', 'walk'][j % 3], facing=rng.choice([-1, 1]))
    m.tag('flamingo group'); m.tag('feeding flamingos'); [m.stroke([(x - 40, 330), (x + 40, 330)], '#F8C8A0', 2, alpha=0.6) for x in rng.uniform(0, 1150, 20)]; m.tag('ripples')
    m.poly([(0, 480), (1150, 450), (1150, 600), (0, 600)], TRONA, grad=0.3, light=LT); m.tag('salt crust'); reeds(m, 1100, 480, 160, rng); nest_mound(m, 200, 560, 90, rng); nest_mound(m, 500, 580, 70, rng, egg=True)
    s.layer('flock', m, 'MID', 0.7, (-40, 1000))
    Ls = []
    for k, pose in enumerate(('land', 'land', 'stand')):
        L = new_layer(720, 720, f'fla{k}', krita=True); flamingo(L, 300, 690 if pose == 'stand' else 600, 600, np.random.default_rng(7), pose=pose); L.tag('landing flamingo'); Ls.append(L)
    s.frames(['fla0', 'fla1', 'fla2'], Ls, 'HERO', 0.85, (180, 420), ['landing flamingo'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.7, 2]], path=[[0, 60, 380], [d * 0.7, 200, 760], [d, 200, 760]])
    g = new_layer(1300, 900, 'fg'); g.rect(0, 500, 1300, 900, '#D8603A', grad=0.3, light=LT, rough=0, mottle=0.1); [g.stroke([(x - 80, y), (x + 80, y)], '#FFD8B0', 3, alpha=0.7) for x, y in zip(rng.uniform(0, 1300, 30), rng.uniform(520, 900, 30))]; g.tag('ripples')
    g.poly([(-20, 900), (-20, 700), (400, 680), (520, 900)], TRONA, grad=0.4, light=LT); g.tag('salt crust'); s.layer('fg', g, 'FG', 1.35, (-160, 1150), blur=3)
    s.atmo = [dict(kind='haze', y=1000, height=300, color='#F8C890', opacity=0.25), dict(kind='dust', count=30, box=[0, 800, 1080, 1800], color='#FFE8C0', opacity=0.35)]; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'wide', [[0, 540, 1000, 1.12], [d, 540, 920, 1.0]], 'The nursery')
    b = shore_bg('gold', 960, 1180, volc=(900, 960, 420, 360), crust_from=1180); flock_far(b, 0, BGW, 1180, 1700, rng, n=600); b.tag('golden sky'); b.tag('salt flats'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'nests'); m.rect(0, 200, 1300, 700, '#D8CCBC', grad=0.3, light=LT, rough=0, mottle=0.12); m.tag('salt flat')
    for k in range(10): x = 60 + k * 130 + rng.uniform(-20, 20); y = 360 + (k % 3) * 90; nest_mound(m, x, y, 60, rng, egg=(k % 4 == 0))
    m.tag('eggs')
    for k in range(14): chick(m, rng.uniform(40, 1260), rng.uniform(420, 680), rng.uniform(40, 60), rng)
    m.tag('grey chicks'); m.tag('chick crèche')
    for k in range(4): flamingo(m, rng.uniform(100, 1200), rng.uniform(320, 420), 200, rng, pose=rng.choice(['stand', 'walk']), facing=rng.choice([-1, 1]))
    m.tag('adult flamingos'); [m.stroke([(x, y), (x + 24, y - 6)], '#F8C8D0', 5, 1) for x, y in zip(rng.uniform(0, 1300, 12), rng.uniform(300, 700, 12))]; m.tag('feathers')
    [m.poly([(x, y), (x - 8, y - 10), (x, y - 4), (x + 8, y - 10)], MUD_S, alpha=0.7) for x, y in zip(rng.uniform(0, 1300, 30), rng.uniform(300, 700, 30))]; m.tag('footprints')
    s.layer('nests', m, 'MID', 0.65, (-110, 1000))
    fr = []
    for k in range(2):
        L = new_layer(420, 520, f'ch{k}', krita=True); chick(L, 180, 500, 420, np.random.default_rng(3)); nest_mound(L, 200, 520, 200, np.random.default_rng(4))
        if k: L.ellipse(330, 155, 12, 3, '#9A9894')   # blink: eyelid closes
        L.tag('flamingo chick'); fr.append(L)
    s.frames(['ch0', 'ch1'], fr, 'HERO', 0.85, (360, 820), ['flamingo chick'], blinks=[1.0, 3.0])
    g = new_layer(1300, 900, 'fg'); flamingo(g, 1060, 1300, 1400, rng, pose='stand'); g.tag('flamingo bodies')
    g.poly([(-20, 900), (-20, 680), (300, 640), (560, 700), (600, 900)], TRONA, grad=0.4, light=LT); g.tag('salt slab'); reeds(g, 120, 900, 260, rng, n=4); g.tag('dead reed'); s.layer('fg', g, 'FG', 1.35, (-160, 1250), blur=4)
    s.atmo = [dict(kind='haze', y=1000, height=300, color='#F8C890', opacity=0.25), dict(kind='dust', count=40, box=[0, 900, 1080, 1900], color='#FFE8C0', opacity=0.35)]; s.save()

if want('s09'):
    d = D['s09']; s = Shot('s09', d, 'medium', [[0, 520, 960, 1.0], [d, 580, 960, 1.05]], 'Predators stop at the water')
    b = shore_bg('haze', 900, 1500, volc=(1050, 900, 260, 220), swirl=1.5)
    b.poly(ell_pts(560, 1080, 260, 40, 0, 20), TRONA, grad=0.3, light=LT); flock_far(b, 340, 780, 1050, 1090, rng, n=80); [nest_mound(b, 400 + k * 40, 1100, 14, rng) for k in range(8)]
    b.tag('red lagoon'); b.tag('salt island'); b.tag('flamingo nests'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1150, 600, 'bank'); soda_mud(m, -20, 220, 1170, 620, rng)
    for x, y in zip(np.linspace(100, 700, 10), np.linspace(560, 300, 10)): [m.ellipse(x + dx, y + dy, 6, 5, MUD_S) for dx, dy in ((0, 0), (-8, -9), (0, -12), (8, -9))]; m.ellipse(x, y + 10, 10, 8, MUD_S)
    m.tag('paw prints'); reeds(m, 1050, 300, 200, rng); pebbles(m, 800, 1100, 450, 560, rng, n=15, crusted=True); bone(m, 900, 360, 60)
    m.stroke([(0, 210), (400, 190), (800, 220), (1150, 200)], '#F8F0E8', 6, 2, alpha=0.8); m.tag('foam lines'); s.layer('bank', m, 'MID', 0.75, (-40, 1150))
    fr = []
    for k in range(2):
        L = new_layer(560, 520, f'ja{k}', krita=True); jackal(L, 200 + k * 10, 480, 400, np.random.default_rng(5), facing=1); L.tag('jackal at the water edge'); fr.append(L)
    s.frames(['ja0', 'ja1'], fr, 'HERO', 0.85, (60, 900), ['jackal at water edge'], schedule=[[0, 0], [d * 0.5, 1]])
    g = new_layer(1300, 900, 'fg')
    for k in range(30): a = rng.uniform(-2.8, -0.3); g.stroke([(1150, 900), (1150 + np.cos(a) * rng.uniform(150, 400), 900 + np.sin(a) * rng.uniform(200, 500))], '#3A2E26', 6, 2)
    [g.stroke([(1150 + rng.uniform(-300, 200), 900 - rng.uniform(100, 450)), (1150 + rng.uniform(-300, 200) + 10, 900 - rng.uniform(100, 450) - 14)], '#E8E0D0', 2) for _ in range(40)]; g.tag('thorn bush'); s.layer('fg', g, 'FG', 1.35, (-160, 1300), blur=3)
    s.atmo = ATMO_HAZE; s.save()
