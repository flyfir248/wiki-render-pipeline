"""Wright Brothers Short (17 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots W2PROJ=<proj> python w2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from figure2 import hand
P = os.environ.get('W2PROJ', '/home/user/w2proj')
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
rng = np.random.default_rng(1703)



from env_wright import *
ATMO_WIND = [dict(kind='dust', count=70, box=[0, 900, 1080, 1920], color='#EEE2C4', opacity=0.35), dict(kind='haze', y=1050, height=380, color='#DCE2E8', opacity=0.22)]
ATMO_HALL = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF8E8', opacity=0.3), dict(kind='shafts', x=560, angle=-6, count=3, color='#FFFFFF', opacity=0.2)]


def kitty_bg(name='bg', hill=True):
    b = new_layer(BGW, BGH, name); winter_sky(b, BGW, 1080, rng); sea_strip(b, BGW, 1020, 1090, rng)
    dunes(b, BGW, 1060, 1300, rng, big_hill=(300, 1080, 260) if hill else None)
    shed(b, 1000, 1150, 150, 70, rng); shed(b, 1170, 1160, 110, 60, rng, door=False); b.tag('camp hangar'); b.tag('living shed')
    b.stroke([(560, 1150), (566, 1060)], PINE_D, 3); b.poly([(566, 1060), (600, 1066), (566, 1074)], '#C9302C'); b.tag('wind flag')
    sand_flat(b, BGW, 1290, BGH, rng); return b


def watchers_layer(name, n, x0, x1, base, h, seed=3, run_idx=None):
    L = new_layer(1300, 600, name, krita=True); r = np.random.default_rng(seed)
    for k, x in enumerate(np.linspace(x0, x1, n)):
        man_standing(L, x + r.uniform(-20, 20), base + r.uniform(-10, 10), h * r.uniform(0.9, 1.1), r, coat=r.choice(['#1E2A3A', '#2A2A30', '#3A3430', '#4A3E30']),
                     hat=r.choice(['lifesaver', 'derby', 'cap']), skin=r.choice(['#E8B494', '#D8A07A', '#C68A60']), arm='wave' if k == 1 else None)
    L.tag('lifesaving station men watching'); return L


def portrait_frames(s, who, exprs, look, pos, seed=31):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:2]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(seed))
        L.tag('Orville Wright' if who == 'orville' else 'Wilbur Wright'); fr.append(L)
    d = s.dur; s.frames([f'{who[:2]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, ['Orville Wright' if who == 'orville' else 'Wilbur Wright'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]])


def sand_fg(name='fg', grass=True):
    g = new_layer(1300, 700, name)
    g.poly([(-20, 700), (-20, 380)] + [(x, 360 + 40 * np.sin(x / 220)) for x in np.linspace(0, 1300, 20)] + [(1320, 700)], SAND_L, grad=0.3, light=LT)
    if grass: [g.stroke([(x, 460), (x + rng.uniform(-40, 40), 460 - rng.uniform(80, 220))], '#8A8A5A', 5, 1) for x in list(rng.uniform(0, 260, 18)) + list(rng.uniform(1050, 1300, 18))]
    g.tag('dune grass, close'); g.tag('sand, close'); return g


if want('s01') or want('s10'):
    for sid in [x for x in ('s01', 's10') if want(x)]:
        cam1 = [[0, 540, 1000, 1.0], [D[sid], 560, 940, 1.08]] if sid == 's01' else [[0, 560, 940, 1.08], [D[sid], 540, 1000, 1.0]]
        s = Shot(sid, D[sid], 'wide', cam1, 'The machine leaves the ground' if sid == 's01' else 'Loop')
        s.layer('bg', kitty_bg(), 'BG', 0.3, BGP)
        m = new_layer(1300, 900, 'launch'); rail(m, 200, 520, 1200, 470, 8)
        m.poly([(160, 540), (240, 520), (260, 560), (180, 576)], PINE, grad=0.3, light=LT); m.tag('starting truck'); m.rect(1080, 430, 1110, 480, PINE_D, rough=0); m.tag('wing rest bench')
        m.poly(ell_pts(1000, 600, 60, 14, 0, 12), '#3A3A3E'); m.stroke([(960, 600), (1040, 600)], '#5A5A60', 3); m.tag('tool box'); m.stroke([(300, 640), (360, 560)], PINE_D, 6); m.tag('shovel in the sand')
        for x in (420, 760): m.poly(ell_pts(x, 610, 26, 8, 0, 10), SAND_S, alpha=0.7)
        m.tag('footprints'); sand_drift(m, 0, 1300, 700, rng); m.stroke([(900, 500), (1300, 520)], '#5A5A60', 2, alpha=0.6); m.tag('tether rope')
        s.layer('launch', m, 'MID', 0.75, (-110, 1100))
        s.layer('watchers', watchers_layer('watchers', 3, 900, 1200, 560, 150, seed=5), 'MID', 0.7, (-110, 860))
        h = new_layer(1300, 700, 'flyer'); flyer(h, 650, 350, 88, rng, yaw=0.55, pitch=0.2, roll=0.02); s.layer('flyer', h, 'HERO', 0.85, (-110, 980), path=[[0, -130, 1020], [D[sid], -70, 940]])
        w = new_layer(300, 300, 'wilbur_run', krita=True); man_standing(w, 150, 290, 240, rng, coat='#34302E', hat='cap', run=0.5); w.tag('Wilbur running beside the wing'); s.layer('wilbur_run', w, 'MID', 0.85, (760, 1300), path=[[0, 740, 1300], [D[sid], 800, 1300]])
        s.layer('fg', sand_fg(), 'FG', 1.3, (-120, 1420), blur=4)
        s.atmo = ATMO_WIND; s.save()

if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.4), 'Twelve seconds')
    b = new_layer(BGW, BGH, 'bg'); winter_sky(b, BGW, 1500, rng); dunes(b, BGW, 1480, 1700, rng); sand_flat(b, BGW, 1690, BGH, rng, puddles=False); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    h = new_layer(1300, 800, 'flyer'); flyer(h, 650, 400, 85, rng, yaw=-0.35, pitch=0.12, roll=-0.03); s.layer('flyer', h, 'HERO', 0.8, (-110, 700), path=[[0, -150, 720], [D['s02'], -60, 690]])
    m = new_layer(1300, 700, 'stopwatch'); stopwatch(m, 1050, 380, 150); m.stroke([(1050, 230), (1100, 60)], '#8A7A5A', 4); m.tag('watch chain')
    wind_streaks(m, 1300, 700, rng, 30); m.poly([(0, 640), (300, 600), (500, 700), (0, 700)], SAND, grad=0.3, light=LT); m.tag('dune lip'); sand_drift(m, 0, 900, 600, rng); m.tag('cold glare')
    s.layer('stopwatch', m, 'MID', 0.85, (-110, 1240))
    g = new_layer(1300, 600, 'fg'); [g.stroke([(x, 600), (x + rng.uniform(-40, 40), 600 - rng.uniform(150, 360))], '#8A8A5A', 6, 1) for x in rng.uniform(0, 300, 20)]; g.tag('dune grass, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=5)
    s.atmo = ATMO_WIND; s.save()


def wing_frame_mid(name='wing'):
    m = new_layer(1300, 800, name)
    m.poly([(-20, 420), (1320, 380), (1320, 520), (-20, 560)], MUSLIN, grad=0.35, light=LT); [m.stroke([(x, 420 - x * 0.03), (x, 560 - x * 0.03)], shade(MUSLIN, 0.18), 3, alpha=0.6) for x in range(0, 1300, 60)]; m.tag('lower wing muslin'); m.tag('spruce ribs')
    for x in (120, 1160): m.stroke([(x, 420 - x * 0.03), (x + 10, -20)], SPRUCE, 14); m.tag('wing upright')
    m.poly([(520, 520), (820, 510), (800, 640), (540, 650)], '#8A6A48', grad=0.3, light=LT); m.tag('hip cradle'); m.stroke([(560, 560), (300, 440), (120, 420)], '#5A5A60', 2); m.stroke([(780, 560), (1000, 430), (1160, 400)], '#5A5A60', 2); m.tag('wing-warping wires')
    m.stroke([(640, 520), (700, 300)], SPRUCE, 10); m.ellipse(700, 300, 18, 18, '#5A4A3A'); m.tag('elevator lever')
    m.rect(860, 440, 1040, 540, '#4A4A50', grad=0.4, light=LT, rough=0); [m.stroke([(866, 450 + k * 16), (1034, 450 + k * 16)], '#7A7A80', 2) for k in range(6)]; m.tag('engine')
    return m

if want('s03'):
    s = Shot('s03', D['s03'], 'medium', [[0, 520, 980, 1.06], [D['s03'], 580, 940, 1.12]], 'Orville flat on the lower wing')
    b = new_layer(BGW, BGH, 'bg'); winter_sky(b, BGW, 1300, rng); dunes(b, BGW, 1280, 1500, rng); sand_flat(b, BGW, 1490, BGH, rng, puddles=False); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    s.layer('wing', wing_frame_mid(), 'MID', 0.85, (-110, 1220))
    portrait_frames(s, 'orville', ('focus', 'focus', 'smile'), (1, 0.1), (-40, 470), seed=33)
    g = new_layer(1300, 2200, 'fg'); g.stroke([(1140, 2200), (1090, -20)], SPRUCE, 40); g.stroke([(150, 2200), (190, -20)], SPRUCE, 34); g.tag('upright, close, right'); g.tag('upright, close, left'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=5)
    s.atmo = ATMO_WIND; s.save()

if want('s04'):
    s = Shot('s04', D['s04'], 'close', [[0, 540, 900, 1.0], [D['s04'], 540, 880, 1.1]], 'Into the wind')
    b = new_layer(BGW, BGH, 'bg'); winter_sky(b, BGW, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    h = new_layer(1300, 1300, 'flyer'); flyer(h, 650, 650, 200, rng, yaw=0.15, pitch=0.35, roll=0.04); s.layer('flyer', h, 'HERO', 0.85, (-110, 300))
    m = new_layer(1300, 900, 'air'); wind_streaks(m, 1300, 900, rng, 60); sand_drift(m, 0, 1300, 700, rng); m.tag('cold air'); s.layer('air', m, 'MID', 0.9, (-110, 900))
    s.atmo = ATMO_WIND; s.save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', [[0, 470, 960, 1.04], [D['s05'], 610, 960, 1.04]], '120 feet')
    s.layer('bg', kitty_bg(hill=False), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'ground'); rail(m, 60, 430, 500, 410, 7)
    for k, x in enumerate(np.linspace(520, 1240, 7)): m.stroke([(x, 420), (x, 360)], PINE_D, 5); m.poly([(x, 360), (x + 24, 366), (x, 374)], '#C9302C'); m.tag('distance stake') if k == 0 else None
    m.stroke([(500, 430), (1250, 420)], '#E8DCC0', 3, alpha=0.9); m.tag('measuring line'); m.poly(ell_pts(1250, 430, 30, 10, 0, 10), SAND_S); m.tag('skid marks at landing')
    m.stroke([(500, 450), (1250, 444)], SAND_S, 6, alpha=0.4); m.tag('track in the sand'); sand_drift(m, 0, 1300, 600, rng); m.poly(ell_pts(200, 600, 50, 12, 0, 10), '#3A3A3E'); m.tag('camera on tripod'); m.stroke([(180, 600), (160, 680)], PINE_D, 3); m.stroke([(220, 600), (240, 680)], PINE_D, 3)
    s.layer('ground', m, 'MID', 0.75, (-110, 1080))
    s.layer('watchers', watchers_layer('watchers', 4, 120, 520, 560, 160, seed=9), 'MID', 0.8, (-110, 1080))
    h = new_layer(1100, 500, 'flyer'); flyer(h, 550, 250, 40, rng, yaw=0.9, pitch=0.08); s.layer('flyer', h, 'HERO', 0.8, (-200, 1000), path=[[0, -260, 1020], [D['s05'], 200, 1000]])
    s.layer('fg', sand_fg(), 'FG', 1.3, (-120, 1420), blur=4)
    s.atmo = ATMO_WIND; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('crane_down', D['s06'], 1.2), 'They took turns')
    s.layer('bg', kitty_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'camp'); shed(m, 900, 420, 420, 200, rng); m.tag('Flyer hangar, doors open'); rail(m, 100, 560, 1200, 540, 8)
    for k in range(4): m.stroke([(120 + k * 40, 640), (120 + k * 40, 720)], '#2A2A2A', 8); m.tag('four flights, tally') if k == 0 else None
    m.stroke([(110, 690), (290, 660)], '#2A2A2A', 8); woodpile_like = [m.rect(1100 + k * 30, 640, 1124 + k * 30, 700, PINE, rough=0) for k in range(4)]; m.tag('spare spruce struts')
    m.poly(ell_pts(500, 700, 70, 18, 0, 12), '#5A5A60', grad=0.3, light=LT); m.tag('fuel can'); sand_drift(m, 0, 1300, 780, rng); m.tag('footprints'); m.stroke([(340, 760), (560, 740)], SAND_S, 10, alpha=0.5)
    s.layer('camp', m, 'MID', 0.75, (-110, 1050))
    h = new_layer(1100, 600, 'flyer'); flyer(h, 560, 300, 50, rng, yaw=-0.5, pitch=0.25, prop_blur=False, pilot=False); s.layer('flyer', h, 'HERO', 0.8, (-330, 1120))
    s.layer('watchers', watchers_layer('crew', 5, 200, 1100, 560, 170, seed=13), 'MID', 0.85, (-110, 1150))
    s.layer('fg', sand_fg(), 'FG', 1.3, (-120, 1280), blur=4)
    s.atmo = ATMO_WIND; s.save()

if want('s07'):
    s = Shot('s07', D['s07'], 'medium', [[0, 520, 980, 1.06], [D['s07'], 580, 940, 1.12]], '59 seconds')
    b = new_layer(BGW, BGH, 'bg'); winter_sky(b, BGW, 1300, rng); dunes(b, BGW, 1280, 1500, rng); sand_flat(b, BGW, 1490, BGH, rng, puddles=False); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    s.layer('wing', wing_frame_mid(), 'MID', 0.85, (-110, 1220))
    portrait_frames(s, 'wilbur', ('focus', 'focus', 'smile'), (1, -0.1), (-40, 470), seed=37)
    g = new_layer(1300, 2200, 'fg'); g.stroke([(1140, 2200), (1090, -20)], SPRUCE, 40); g.tag('upright, close'); [g.stroke([(x, y), (x + 200, y - 8)], '#FFFFFF', 3, 0.5, alpha=0.5) for x, y in zip(rng.uniform(0, 1300, 20), rng.uniform(0, 2200, 20))]; g.tag('wind, close'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=4)
    s.atmo = ATMO_WIND; s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'medium', [[0, 540, 960, 1.1], [D['s08'], 500, 990, 1.0]], 'The gust')
    s.layer('bg', kitty_bg(), 'BG', 0.3, BGP, blur=2)
    h = new_layer(1300, 900, 'flyer'); flyer(h, 650, 450, 70, rng, yaw=0.3, pitch=-0.6, roll=0.9, prop_blur=False, pilot=False); s.layer('flyer', h, 'HERO', 0.8, (-110, 800), path=[[0, -110, 840], [D['s08'], -40, 760]])
    m = new_layer(1300, 700, 'gust'); wind_streaks(m, 1300, 700, rng, 50); sand_drift(m, 0, 1300, 400, rng)
    for x in (200, 400): man_standing(m, x, 640, 200, rng, coat='#34302E', hat='cap', run=0.8)
    m.tag('men chasing the Flyer'); m.poly([(1000, 700), (1300, 640), (1300, 700)], SAND, grad=0.3, light=LT); m.tag('dune edge'); [m.poly(ell_pts(rng.uniform(600, 1200), rng.uniform(300, 650), rng.uniform(10, 30), 4, rng.uniform(-1, 1), 8), MUSLIN, alpha=0.9) for _ in range(6)]; m.tag('torn muslin')
    [m.stroke([(x, y), (x + rng.uniform(-30, 30), y + rng.uniform(20, 50))], SPRUCE, 5) for x, y in zip(rng.uniform(600, 1200, 8), rng.uniform(300, 650, 8))]; m.tag('broken ribs'); m.ellipse(820, 600, 30, 20, '#2A2420'); m.tag('a cap blown off')
    s.layer('gust', m, 'MID', 0.85, (-110, 1240))
    g = new_layer(1300, 600, 'fg'); [g.stroke([(x, 600), (x + 120, 600 - rng.uniform(150, 360))], '#8A8A5A', 6, 1) for x in rng.uniform(0, 1300, 30)]; g.tag('grass flattened by the gust'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=5)
    s.atmo = ATMO_WIND; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('crane_up', D['s09'], 1.0), 'Hanging in the Smithsonian')
    b = new_layer(BGW, BGH, 'bg'); museum_hall(b, BGW, BGH, rng, floor_y=1650)
    b.poly([(900, 640), (1180, 600), (1200, 620), (920, 662)], '#B8B0A0', grad=0.3, light=LT); b.poly([(1010, 560), (1060, 560), (1090, 700), (1000, 700)], '#A8A090', alpha=0.9); b.tag('another historic aircraft, far')
    b.rect(0, 0, BGW, BGH, '#C8B898', alpha=0.12, rough=0); s.layer('bg', b, 'BG', 0.3, BGP)
    h = new_layer(1300, 800, 'flyer'); flyer(h, 650, 400, 70, rng, yaw=0.45, pitch=0.35, prop_blur=False, pilot=False)
    for x in (300, 1000): h.stroke([(x, 300), (x - 20, -20)], '#5A5A60', 2)
    h.tag('suspension cables'); s.layer('flyer', h, 'HERO', 0.7, (-110, 540))
    m = new_layer(1300, 900, 'visitors')
    for x in (60, 1240): m.rect(x - 8, 260, x + 8, 420, '#B8963A', rough=0); m.ellipse(x, 256, 14, 14, '#D8B860')
    m.stroke([(68, 280), (650, 330), (1232, 280)], '#7A1E22', 10); m.tag('brass stanchions'); m.tag('velvet rope')
    m.rect(100, 300, 1200, 330, '#8A8070', rough=0); [m.rect(120 + k * 80, 330, 130 + k * 80, 420, '#6A6458', rough=0) for k in range(14)]; m.tag('barrier rail')
    m.rect(980, 360, 1160, 480, '#2A2A30', rough=0); m.rect(990, 370, 1150, 470, '#E8E0C8', rough=0); [m.stroke([(1000, 390 + k * 16), (1140, 390 + k * 16)], '#5A5A5A', 2, alpha=0.6) for k in range(5)]; m.tag('information panel')
    for x in (200, 360, 520, 700, 880): person_back(m, x, 840, rng.uniform(150, 190), rng, rim=1, key='#FFF4E0', raise_arm=False, hat='none')
    m.tag('visitors from behind'); m.poly(ell_pts(650, 860, 500, 30, 0, 20), '#9A8E7A', alpha=0.4); m.tag('floor shadow')
    m.rect(60, 560, 300, 600, '#6A5A48', grad=0.3, light=LT, rough=0); m.rect(80, 600, 96, 660, '#4A3E30', rough=0); m.rect(264, 600, 280, 660, '#4A3E30', rough=0); m.tag('gallery bench')
    man_standing(m, 1180, 700, 260, rng, coat='#2A3A5A', hat='cap'); m.tag('museum guard')
    s.layer('visitors', m, 'MID', 0.8, (-110, 960))
    g = new_layer(1300, 2200, 'fg'); g.rect(-40, 0, 120, 2200, '#D8D2C4', grad=0.4, light=(1, 0), rough=0); g.rect(1180, 0, 1340, 2200, '#D8D2C4', grad=0.4, light=(-1, 0), rough=0); g.tag('column, left'); g.tag('column, right'); s.layer('fg', g, 'FG', 1.3, (-120, -100), blur=4)
    s.atmo = ATMO_HALL; s.save()

if __name__ == '__main__': print(json.dumps(D))
