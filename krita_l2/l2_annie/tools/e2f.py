"""Annie Moore Short (1 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots E2PROJ=<proj> python e2f.py [sids]"""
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
P = os.environ.get('E2PROJ', '/home/user/e2proj')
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
rng = np.random.default_rng(101)


from env_ellis import *
from rig2 import figure
COLD = [dict(kind='dust', count=90, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.55), dict(kind='haze', y=1000, height=320, color='#D8DEE6', opacity=0.25)]
ATMO_HALL = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF4E0', opacity=0.3), dict(kind='shafts', x=760, angle=-10, count=3, color='#FFF8E8', opacity=0.18)]
SEPIA = ('#C8A070', 0.1)


def harbor_bg(mode='dawn', horizon=980, station=(100, 1120, 1000, 330), lib=(1180, 990, 260), ship=None):
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, horizon + 10, rng, mode); harbor(b, BGW, horizon, BGH, rng, mode)
    for x in (0, 300, 900): b.poly([(x, horizon), (x + 40, horizon - 30), (x + 220, horizon - 34), (x + 260, horizon)], '#7A8494', alpha=0.6)
    b.tag('distant Manhattan and Jersey shores')
    if lib: liberty(b, *lib)
    if ship: steamship(b, *ship, rng)
    if station: station1892(b, *station, rng); pier(b, station[0] - 60, station[0] + station[2] + 60, station[1] + 40, rng)
    snowfall(b, BGW, BGH, rng, 200)
    return b


def boats_mid(name='boats', seed=3):
    r = np.random.default_rng(seed); m = new_layer(1300, 700, name)
    barge(m, 900, 400, 160, r); m.poly([(40, 380), (300, 380), (280, 420), (60, 420)], '#3A3E44', grad=0.3, light=LT); m.stroke([(170, 380), (170, 260)], '#3A2E24', 6); m.poly([(170, 270), (260, 370), (170, 370)], '#E8E0C8'); m.tag('sailing tug')
    for x in (420, 560): m.stroke([(x, 420), (x, 260)], '#4A3E34', 10); m.poly(ell_pts(x, 255, 14, 6, 0, 10), '#F4F6F8'); m.tag('pilings with snow caps')
    m.poly(ell_pts(700, 560, 90, 20, 0, 14), '#F4F6F8', alpha=0.7); m.tag('ice floes'); [m.poly(ell_pts(r.uniform(0, 1300), r.uniform(480, 700), r.uniform(20, 60), r.uniform(6, 12), 0, 10, 0.3, r), '#E8EEF2', alpha=0.7) for _ in range(10)]
    [m.poly([(x, 200), (x + 14, 190), (x + 28, 200)], '#3A3A40') for x in (300, 340, 1000)]; m.tag('gulls'); m.rect(600, 380, 680, 420, '#8A6A48', rough=0); m.tag('floating crates'); m.ellipse(1200, 520, 20, 26, '#C9302C'); m.tag('channel buoy')
    return m


def deck_fg(name='fg'):
    g = new_layer(1300, 900, name)
    g.poly([(-20, 900), (-20, 560), (1320, 520), (1320, 900)], '#6A5A4A', grad=0.3, light=LT); [g.stroke([(-20, y), (1320, y - 40)], '#4A3E34', 3, alpha=0.6) for y in range(600, 900, 50)]; g.tag('wet deck planks, close')
    g.stroke([(-20, 380), (1320, 340)], '#2A2A2E', 16); [g.stroke([(x, 380 - x * 0.03), (x, 560 - x * 0.03)], '#2A2A2E', 10) for x in range(40, 1300, 160)]; g.tag('ship rail, close')
    g.rect(980, 560, 1180, 720, '#6A4A2E', grad=0.35, light=LT, rough=0); g.stroke([(980, 600), (1180, 600)], '#3A2418', 8); g.tag('steamer trunk, close')
    return g


def snow_fg(name='fg'):
    g = new_layer(1300, 900, name)
    g.poly([(-20, 900), (-20, 640)] + [(x, 620 + 24 * np.sin(x / 170)) for x in np.linspace(0, 1300, 20)] + [(1320, 900)], '#E8ECF0', grad=0.3, light=LT, mottle=0.08); g.tag('snow on the pier, close')
    g.rect(1140, 200, 1210, 900, '#4A3E34', grad=0.35, light=LT, rough=0); g.poly(ell_pts(1175, 200, 40, 12, 0, 12), '#F4F6F8'); g.tag('mooring post, close')
    g.stroke([(0, 760), (400, 720), (700, 780)], '#8A7A5A', 14); g.tag('coiled hawser')
    return g


def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Annie', props=None, blinks=(1,)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k in blinks else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])


def trio(L, poses, x0=200, base=None, facing=1, view='34', exprs=('neutral', 'neutral', 'neutral'), hold=('case', None, None), seed=0, tint=None, scale=1.0):
    base = base or L.H - 30 if hasattr(L, 'H') else base
    for k, (w, dx, h) in enumerate((('annie', 0, 640), ('anthony', 200, 560), ('philip', 360, 440))):
        figure(L, x0 + dx * facing, base - (k % 2) * 6, h * scale, w, poses[k], facing=facing, view=view, expr=exprs[k], look=(facing, 0), hold=hold[k], rng=np.random.default_rng(seed + k), tint=tint)


if want('s01') or want('s02'):
    for sid in [x for x in ('s01', 's02') if want(x)]:
        d = D[sid]; s = Shot(sid, d, 'wide', [[0, 540, 1000, 1.06], [d, 560, 950, 1.0]] if sid == 's01' else cam('push', d, 1.2), 'New York Harbor, 1 Jan 1892' if sid == 's01' else 'Ellis Island opens'); rng = np.random.default_rng(11)
        st = (60, 1140, 1080, 360) if sid == 's01' else (-200, 1300, 1500, 520)
        s.layer('bg', harbor_bg('dawn', station=st, lib=(1200, 990, 260) if sid == 's01' else None), 'BG', 0.3, BGP)
        s.layer('boats', boats_mid(), 'MID', 0.65, (-110, 1120))
        if sid == 's01':
            L = new_layer(900, 900, 'trio', krita=True)
            for k, (w, dx, h) in enumerate((('annie', 260, 640), ('anthony', 470, 560), ('philip', 630, 440))): figure(L, dx, 870 - (k % 2) * 6, h, w, 'stand', facing=1, view='back', rng=np.random.default_rng(k))
            L.tag('Annie and her brothers at the rail, seen from behind'); s.layer('trio', L, 'HERO', 0.85, (40, 940), ['Annie and her brothers looking at the new station'])
            s.layer('fg', deck_fg(), 'FG', 1.3, (-120, 1120), blur=4)
        else:
            L = new_layer(1000, 900, 'officials', krita=True); figure(L, 300, 870, 680, 'inspector', 'point', facing=1, view='34', expr='talk', mouth=0.5, look=(1, 0), rng=np.random.default_rng(2))
            figure(L, 620, 870, 660, 'dealer1', 'stand_34', facing=-1, view='34', expr='smile', look=(-1, 0), rng=np.random.default_rng(5))
            L.rect(760, 600, 820, 870, '#5A4A3A', rough=0); L.poly([(740, 600), (840, 600), (830, 560), (750, 560)], '#C8A040'); L.tag('brass band drum on a stand'); L.tag('officials opening the station')
            s.layer('officials', L, 'HERO', 0.85, (40, 940), ['officials opening the station'])
            s.layer('fg', snow_fg(), 'FG', 1.3, (-120, 1160), blur=4)
        s.atmo = COLD; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'wide', cam('pan', d, 0.6), 'First in line'); rng = np.random.default_rng(33)
    s.layer('bg', harbor_bg('winter', station=(-260, 1320, 1600, 560), lib=None), 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'gangway'); m.poly([(0, 400), (1300, 380), (1300, 700), (0, 700)], '#7A6A58', grad=0.3, light=LT); [m.stroke([(x, 390), (x - 40, 700)], '#5A4A3A', 3, alpha=0.6) for x in range(0, 1300, 60)]; m.tag('pier boards with snow')
    crowd2(m, rng, 760, 1280, 420, 2, 120, 160, key='#E8E8F0', haze='#9AA0AA', hats=['cap', None], props=False); m.tag('immigrants queueing behind')
    for x in (100, 260): m.rect(x, 300, x + 120, 400, '#6A4A2E', grad=0.35, light=LT, rough=0); m.stroke([(x, 330), (x + 120, 330)], '#3A2418', 6)
    m.tag('trunks and bundles'); m.stroke([(380, 400), (380, 200)], '#3A3A40', 6); m.rect(330, 160, 520, 220, '#F2EEE4', rough=0); m.rect(340, 170, 510, 186, '#2E3A7A', rough=0); m.tag('station sign')
    [m.stroke([(x, 400), (x, 320)], '#5A5A60', 5) for x in range(560, 760, 40)]; m.stroke([(560, 330), (760, 330)], '#5A5A60', 5); m.tag('gangway rail'); m.poly(ell_pts(640, 640, 90, 16, 0, 12), '#E8ECF0', alpha=0.8); m.tag('snow drift'); m.rect(200, 440, 300, 520, '#8A6A48', grad=0.3, light=LT, rough=0); m.stroke([(200, 470), (300, 470)], '#5A4028', 5); m.tag('wicker hamper'); m.poly([(460, 520), (480, 460), (540, 460), (560, 520)], '#5A3A2A', grad=0.3, light=LT); m.tag('carpet bag')
    s.layer('gangway', m, 'MID', 0.65, (-110, 1060))
    Ls = []
    for k, p in enumerate(('walk_a', 'walk_b')):
        L = new_layer(1000, 900, f'walk{k}', krita=True); q = 'walk_b' if p == 'walk_a' else 'walk_a'
        for j, (w, dx, h) in enumerate((('annie', 420, 640), ('anthony', 230, 560), ('philip', 80, 440))): figure(L, dx, 870 - (j % 2) * 6, h, w, p if j != 1 else q, facing=1, view='34', expr='smile' if j == 0 else 'neutral', look=(1, 0), hold='case' if j < 2 else None, rng=np.random.default_rng(j))
        L.tag('Annie leading her brothers off the gangway'); Ls.append(L)
    s.frames(['walk0', 'walk1'], Ls, 'HERO', 0.85, (0, 940), ['Annie, first in line'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.42))], path=[[0, -40, 940], [d, 140, 930]])
    s.layer('fg', snow_fg(), 'FG', 1.3, (-120, 1160), blur=4)
    s.atmo = COLD; s.save()

if want('s04'):
    d = D['s04']; s = Shot('s04', d, 'medium', cam('push', d, 1.3), 'Annie Moore, 17'); rng = np.random.default_rng(44)
    s.layer('bg', harbor_bg('winter', horizon=1200, station=(-300, 1500, 1800, 700), lib=None), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1150, 600, 'queue'); crowd2(m, rng, 0, 1150, 400, 2, 160, 200, key='#E8E8F0', haze='#9AA0AA', hats=['cap', None], props=False); m.tag('the queue behind her'); [m.rect(x, 440, x + 140, 540, '#6A4A2E', grad=0.35, light=LT, rough=0) for x in (60, 900)]; m.tag('trunks'); m.stroke([(-20, 540), (1170, 520)], '#5A5A60', 6); m.tag('rail')
    m.poly(ell_pts(560, 570, 140, 20, 0, 12), '#E8ECF0'); m.tag('snow'); m.poly([(400, 430), (460, 380), (520, 430)], '#8A7A5A'); m.tag('cloth bundle'); m.rect(680, 430, 760, 520, '#5A3A2A', rough=0); m.tag('carpet bag'); s.layer('queue', m, 'MID', 0.7, (-40, 1230))
    portrait_frames(s, 'annie', ('worried', 'worried', 'smile'), (1, -0.1), (40, 470), seed=31)
    s.layer('fg', snow_fg(), 'FG', 1.3, (-120, 1320), blur=5)
    s.atmo = COLD; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'wide', [[0, 540, 960, 1.0], [d, 560, 940, 1.08]], 'Across the Atlantic on the Nevada'); rng = np.random.default_rng(55)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 900, rng, 'storm'); harbor(b, BGW, 900, BGH, rng, 'storm', 2.0); steamship(b, 620, 1240, 260, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'deck'); m.rect(-20, 300, 1320, 700, '#7A6A58', grad=0.3, light=LT, rough=0); [m.stroke([(-20, y), (1320, y - 20)], '#5A4A3A', 3, alpha=0.6) for y in range(320, 700, 40)]; m.tag('steerage deck')
    m.rect(60, 120, 260, 300, '#F2EEE4', grad=0.3, light=LT, rough=0); [m.ellipse(110 + j * 50, 200, 14, 14, '#3A4658') for j in range(3)]; m.tag('deckhouse with portholes'); m.stroke([(400, 300), (400, 40)], '#3A2E24', 12); m.tag('mast foot'); [m.stroke([(400, 60), (x, 300)], '#3A2E24', 2) for x in (300, 520)]; m.tag('rigging')
    m.poly(ell_pts(1000, 260, 90, 30, 0, 14), '#F2EEE4', grad=0.3, light=LT); m.tag('lifeboat'); m.rect(700, 240, 780, 300, '#C8A060', rough=0); m.tag('coiled rope'); m.ellipse(900, 300, 30, 12, '#B8B8B0'); m.tag('ventilator cowl'); m.rect(1150, 200, 1250, 300, '#6A4A2E', grad=0.3, light=LT, rough=0); m.tag('cargo hatch'); s.layer('deck', m, 'MID', 0.65, (-110, 1100))
    L = new_layer(900, 900, 'voyage', krita=True)
    for k, (w, dx, h, p) in enumerate((('annie', 260, 640, 'stand'), ('anthony', 470, 560, 'shade'), ('philip', 640, 440, 'point'))): figure(L, dx, 870 - (k % 2) * 6, h, w, p, facing=1, view='34', expr='worried' if k == 0 else 'surprise', look=(1, -0.2), rng=np.random.default_rng(k))
    L.tag('Annie, Anthony and Philip on deck'); s.layer('voyage', L, 'HERO', 0.85, (40, 950), ['Annie and her brothers on the Nevada'])
    s.layer('fg', deck_fg(), 'FG', 1.3, (-120, 1140), blur=4)
    s.atmo = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#E8F0F4', opacity=0.4), dict(kind='haze', y=900, height=400, color='#8A94A0', opacity=0.3)]; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'medium', cam('push', d, 1.2), 'Anthony and Philip'); rng = np.random.default_rng(66)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1100, rng, 'storm'); harbor(b, BGW, 1100, BGH, rng, 'storm', 2.0); steamship(b, 900, 1180, 120, rng, smoke=True); [b.poly([(x, 600), (x + 14, 590), (x + 28, 600)], '#3A3A40') for x in (300, 360, 700)]; b.tag('gulls following the ship'); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    m = new_layer(1150, 600, 'deck'); m.rect(-20, 300, 1170, 600, '#7A6A58', grad=0.3, light=LT, rough=0); m.tag('deck'); m.stroke([(-20, 280), (1170, 260)], '#2A2A2E', 14); [m.stroke([(x, 280), (x, 380)], '#2A2A2E', 8) for x in range(40, 1150, 140)]; m.tag('rail')
    m.rect(860, 160, 1100, 300, '#6A4A2E', grad=0.35, light=LT, rough=0); m.tag('trunk'); m.poly(ell_pts(200, 260, 80, 30, 0, 12), '#8A7A5A', grad=0.3, light=LT); m.tag('blanket roll'); m.rect(500, 220, 560, 300, '#5A5A60', rough=0); m.tag('tin mug and bucket'); m.ellipse(700, 280, 40, 14, '#B8B8B0'); m.tag('bollard')
    s.layer('deck', m, 'MID', 0.7, (-40, 1230))
    Ls = []
    for k in range(3):
        L = new_layer(1100, 1300, f'bros{k}', krita=True)
        figure(L, 300, 1300, 1150, 'annie', 'stand_34', facing=1, view='34', expr='smile' if k == 2 else 'neutral', look=(1, 0.2), blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(1))
        figure(L, 620, 1300, 980, 'anthony', 'stand', facing=-1, view='34', expr='grin' if k else 'neutral', look=(-1, -0.2), rng=np.random.default_rng(2))
        figure(L, 870, 1300, 780, 'philip', 'point' if k == 2 else 'stand', facing=-1, view='34', expr='grin', look=(-1, -0.3), rng=np.random.default_rng(3))
        L.tag('Annie with Anthony and Philip'); Ls.append(L)
    s.frames(['bros0', 'bros1', 'bros2'], Ls, 'HERO', 0.8, (-10, 620), ['Annie with her brothers'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.7, 2]])
    s.layer('fg', deck_fg(), 'FG', 1.3, (-120, 1400), blur=5)
    s.atmo = [dict(kind='dust', count=80, box=[0, 0, 1080, 1920], color='#E8F0F4', opacity=0.4), dict(kind='haze', y=900, height=400, color='#8A94A0', opacity=0.3)]; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'medium', cam('push', d, 1.3), 'A $10 gold coin'); rng = np.random.default_rng(77)
    b = new_layer(BGW, BGH, 'bg'); registry_room(b, BGW, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 700, 'desk'); inspector_desk(m, 560, 640, 900, rng); m.rect(40, 300, 160, 640, '#3A3A40', rough=0); m.tag('iron stove'); m.rect(980, 360, 1100, 640, '#6A4A2E', grad=0.3, light=LT, rough=0); m.tag('filing cabinet')
    m.tag('stamp and ink pad'); s.layer('desk', m, 'MID', 0.7, (-40, 1160))
    def coin(L, k):
        gold_coin(L, 720, 1000, 120 if k < 2 else 140, np.random.default_rng(3)); hand(L, 840, 1110, 200, -2.6, grip=True, col=CAST['inspector']['skin']); L.rect(860, 1100, 1000, 1300, '#1E2440', rough=0); L.rect(840, 1080, 880, 1130, '#F2F0EA', rough=0); L.tag("inspector's hand with the coin")
    portrait_frames(s, 'annie', ('surprise', 'surprise', 'grin'), (1, 0.25), (40, 480), seed=33, mouths=[0.6, 0.6, None], props=coin)
    g = new_layer(1300, 600, 'fg'); g.poly([(-20, 600), (-20, 260), (1320, 230), (1320, 600)], '#5A3A24', grad=0.3, light=LT); g.tag('desk edge, close'); g.rect(100, 140, 360, 260, '#E8DCC0', rough=0); g.tag('landing card'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=5)
    s.atmo = ATMO_HALL; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'wide', [[0, 540, 960, 1.08], [d, 540, 900, 1.0]], '12 million would follow'); rng = np.random.default_rng(88)
    b = new_layer(BGW, BGH, 'bg'); registry_room(b, BGW, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 800, 'hall'); crowd2(m, rng, 0, 1300, 520, 4, 70, 140, key='#FFF0D8', haze='#B8A888', hats=['cap', None, None], props=False); m.tag('crowds of immigrants in lines')
    for x in (120, 1150): inspector_desk(m, x, 760, 300, rng)
    m.tag('inspection desks'); [m.rect(x, 700, x + 80, 760, '#6A4A2E', grad=0.3, light=LT, rough=0) for x in (400, 820)]; m.tag('trunks'); m.stroke([(0, 640), (1300, 620)], '#5A5A60', 6); m.tag('railing'); m.tag('wooden benches'); [m.rect(x, 740, x + 200, 760, '#8A6A48', rough=0) for x in (300, 800)]
    m.poly([(600, 760), (620, 700), (680, 700), (700, 760)], '#8A7A5A'); m.tag('bundles'); m.tag('chalk-marked coats'); s.layer('hall', m, 'MID', 0.65, (-110, 880))
    h = new_layer(800, 900, 'doc', krita=True); figure(h, 300, 870, 680, 'inspector', 'stand_34', facing=1, view='34', expr='neutral', look=(1, 0), hold='paper', rng=np.random.default_rng(1)); figure(h, 560, 870, 620, 'annie', 'stand', facing=-1, view='34', expr='smile', look=(-1, 0), rng=np.random.default_rng(2))
    h.tag('inspector checking a new arrival'); s.layer('doc', h, 'HERO', 0.85, (140, 940), ['inspector and Annie'])
    g = new_layer(1300, 900, 'fg'); [person_back(g, x, 980, 640, rng, raise_arm=False, female=bool(k), hat='cap' if not k else 'none') for k, x in enumerate((180, 1120))]; g.tag('immigrants, close'); g.rect(500, 700, 760, 900, '#6A4A2E', grad=0.3, light=LT, rough=0); g.tag('trunk, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1140), blur=5)
    s.atmo = ATMO_HALL; s.save()

if want('s09'):
    d = D['s09']; s = Shot('s09', d, 'medium', cam('push', d, 1.2), 'The other Annie, Texas'); rng = np.random.default_rng(99)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1200, rng, 'texas'); texas_plain(b, BGW, 1200, BGH, rng); windpump(b, 1100, 1240, 360); [b.stroke([(x, 1260), (x, 1200)], '#6A5A48', 4) for x in range(0, BGW, 90)]; b.stroke([(0, 1220), (BGW, 1215)], '#6A5A48', 2); b.tag('barbed-wire fence'); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 600, 'yard'); [headstone(m, x, 520, 180, rng, flowers=False) for x in (120, 1000)]; m.tag('older graves'); m.stroke([(-20, 380), (1170, 370)], '#8A8680', 4); [m.stroke([(x, 380), (x, 520)], '#8A8680', 6) for x in range(40, 1150, 100)]; m.tag('cemetery railing')
    m.poly(ell_pts(560, 580, 300, 40, 0, 16), '#A89060', grad=0.3, light=LT); m.tag('dry earth'); m.poly(ell_pts(820, 520, 40, 34, 0, 14, 0.4, rng), '#8A7A48', alpha=0.85); m.tag('tumbleweed'); m.rect(300, 470, 340, 560, '#B8B4AC', rough=0); m.tag('stone cross'); s.layer('yard', m, 'MID', 0.7, (-40, 1220))
    h = new_layer(900, 1000, 'grave', krita=True); headstone(h, 450, 920, 700, rng); h.poly([(60, 980), (840, 980), (820, 940), (80, 940)], '#A89060'); h.tag('the other Annie Moore\'s grave'); s.layer('grave', h, 'HERO', 0.8, (90, 680), ["the Texas Annie Moore's grave"])
    g = new_layer(1300, 600, 'fg'); [g.stroke([(x, 600), (x + rng.uniform(-30, 30), 300)], rng.choice(['#A89050', '#8A7A40']), 6, 2) for x in range(0, 1300, 18)]; g.tag('dry grass, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1460), blur=5)
    s.atmo = [dict(kind='dust', count=60, box=[0, 600, 1080, 1920], color='#F4E4C0', opacity=0.35), dict(kind='haze', y=1100, height=300, color='#F0E0C0', opacity=0.25)]; s.save()

if want('s10'):
    d = D['s10']; s = Shot('s10', d, 'medium', cam('push', d, 1.2), '2006: the real Annie found'); rng = np.random.default_rng(100)
    b = new_layer(BGW, BGH, 'bg'); archive(b, BGW, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 700, 'desk'); m.rect(-20, 360, 1170, 700, '#C8B898', grad=0.3, light=LT, rough=0); m.tag('reading-room table'); microfilm(m, 900, 360, 360, rng)
    m.rect(80, 280, 360, 360, '#E8DCC0', rough=0); [m.stroke([(100, 300 + j * 12), (340, 300 + j * 12)], '#8A8478', 2) for j in range(5)]; m.tag('census printouts'); m.rect(420, 250, 520, 360, '#5A3A2A', grad=0.3, light=LT, rough=0); m.tag('old ledger')
    m.rect(560, 300, 640, 360, '#F2EEE4', rough=0); m.stroke([(600, 300), (620, 240)], '#3A3A40', 5); m.tag('pencil and notepad'); m.poly(ell_pts(700, 350, 30, 10, 0, 10), '#8A5A3A'); m.tag('coffee cup'); s.layer('desk', m, 'MID', 0.7, (-40, 1160))
    def tree(L, k):
        L.rect(80, 900, 520, 1240, '#F2EEE4', grad=0.2, light=LT, rough=0)
        for j, (x, y) in enumerate(((300, 940), (180, 1040), (420, 1040), (120, 1150), (260, 1150), (380, 1150), (480, 1150))): L.rect(x - 40, y - 18, x + 40, y + 18, '#E8D8B8' if j else '#C8A040', rough=0)
        for (a, b_) in (((300, 958), (180, 1022)), ((300, 958), (420, 1022)), ((180, 1058), (120, 1132)), ((180, 1058), (260, 1132)), ((420, 1058), (380, 1132)), ((420, 1058), (480, 1132))): L.stroke([a, b_], '#5A5A6A', 3)
        L.tag('family tree chart')
    portrait_frames(s, 'researcher', ('focus', 'focus', 'grin'), (1, 0.2), (40, 470), seed=37, tag='researcher', props=tree)
    g = new_layer(1300, 600, 'fg'); g.poly([(-20, 600), (-20, 260), (1320, 230), (1320, 600)], '#A89878', grad=0.3, light=LT); g.tag('table edge, close'); g.rect(900, 120, 1200, 240, '#E8DCC0', rough=0); g.tag('photocopies'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=5)
    s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.3), dict(kind='haze', y=900, height=400, color='#E8F0E8', opacity=0.2)]; s.save()

if want('s11'):
    d = D['s11']; s = Shot('s11', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 1000, 1.08]], 'Lower East Side'); rng = np.random.default_rng(111)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 700, rng, 'city'); tenements(b, -40, BGW + 40, 1300, 800, rng); b.rect(0, 1300, BGW, BGH, '#7A7468', grad=0.3, light=LT, rough=0); [b.poly(ell_pts(x, y, 16, 7, 0, 8), '#8A8478', alpha=0.8) for x, y in zip(rng.uniform(0, BGW, 120), rng.uniform(1310, BGH, 120))]; b.tag('cobbled street'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'street'); pushcart(m, 200, 440, 260, rng); pushcart(m, 1100, 430, 240, rng, goods='bread'); crowd2(m, rng, 380, 920, 420, 2, 110, 150, key='#FFF0D8', haze='#9A9488', hats=['cap', None], props=False); m.tag('street crowd')
    m.rect(600, 470, 680, 540, '#5A5A60', rough=0); m.tag('ash can'); m.stroke([(1240, 540), (1240, 200)], '#2A3A34', 8); m.poly([(1220, 180), (1260, 180), (1250, 210), (1230, 210)], '#F2EEE4'); m.tag('gas lamp'); m.poly(ell_pts(800, 520, 60, 14, 0, 10), '#8A8478', alpha=0.85); m.tag('puddle'); m.tag('horse-drawn wagon'); m.rect(940, 360, 1060, 420, '#6A4A2E', rough=0); m.rect(20, 520, 120, 560, '#C8A060', rough=0); m.tag('crate of cabbages'); m.poly(ell_pts(720, 560, 30, 14, 0, 10), '#8A8A90'); m.tag('pigeon'); m.ellipse(960, 430, 18, 18, '#3A2A1E'); m.ellipse(1040, 430, 18, 18, '#3A2A1E')
    s.layer('street', m, 'MID', 0.65, (-110, 1100))
    L = new_layer(1000, 900, 'family', krita=True); figure(L, 300, 870, 640, 'annie_old', 'stand_34', facing=1, view='34', expr='smile', look=(1, 0), rng=np.random.default_rng(1))
    for j, (w, x, h, p) in enumerate((('philip', 520, 420, 'point'), ('annie_girl', 680, 360, 'stand'), ('philip', 820, 320, 'walk_a'))): figure(L, x, 870, h, w, p, facing=-1, view='34', expr='grin', look=(-1, 0), rng=np.random.default_rng(10 + j))
    L.tag('Annie with her children on the Lower East Side'); s.layer('family', L, 'HERO', 0.85, (40, 940), ['Annie and her children'])
    g = new_layer(1300, 900, 'fg'); g.rect(-20, 200, 160, 900, BRICK, grad=0.35, light=LT, rough=0); [g.stroke([(-20, y), (160, y)], BRICK_S, 3, alpha=0.6) for y in range(220, 900, 26)]; g.tag('brick stoop, close'); g.rect(1100, 600, 1300, 900, '#5A4A3A', grad=0.3, light=LT, rough=0); g.tag('barrel of pickles, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1100), blur=4)
    s.atmo = [dict(kind='dust', count=40, box=[0, 600, 1080, 1920], color='#FFF0D8', opacity=0.3), dict(kind='haze', y=1000, height=300, color='#D8D0C0', opacity=0.25)]; s.save()
