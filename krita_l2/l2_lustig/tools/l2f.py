"""Victor Lustig Short (29 Dec), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots L2PROJ=<proj> python l2f.py [sids]"""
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
P = os.environ.get('L2PROJ', '/home/user/l2proj')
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
rng = np.random.default_rng(2912)


from env_lustig import *
from rig2 import figure
ATMO_STREET = [dict(kind='dust', count=40, box=[0, 700, 1080, 1920], color='#FFF0D8', opacity=0.3), dict(kind='haze', y=1000, height=320, color='#E8DCD0', opacity=0.22)]
ATMO_SALON = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF0D0', opacity=0.32), dict(kind='shafts', x=200, angle=10, count=3, color='#FFF4E0', opacity=0.16)]
NIGHT = ('#1E2A5A', 0.35)


def skyline_bg(mode='gold', horizon=1040, tower=(560, 820), scaffold=True, notice=False, lit=False):
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, horizon + 10, rng, mode)
    rooftops(b, -20, BGW + 20, horizon + 40, 150, rng, n=12, lit=lit)
    if tower: eiffel(b, tower[0], horizon + 40, tower[1], rng, scaffold=scaffold, notice=notice)
    rooftops(b, -60, BGW + 60, horizon + 120, 120, rng, n=8, lit=lit)
    b.rect(0, horizon + 120, BGW, BGH, '#8A8478', grad=0.3, light=LT, rough=0, mottle=0.1)
    for r in range(30):   # cobbles in perspective
        y = horizon + 120 + (r / 30) ** 1.5 * (BGH - horizon - 120); hh = 4 + r * 1.4
        for c in range(int(BGW / (10 + r * 2.4))): x = c * (10 + r * 2.4) + (r % 2) * (5 + r * 1.2); b.poly(ell_pts(x, y, 4 + r * 1.1, hh * 0.45, 0, 8), rng.choice(['#9A9488', '#8A8478', '#7A7468', '#A8A296']), grad=0.3, light=LT)
    b.tag('cobbled street')
    if mode == 'night': b.rect(0, 0, BGW, BGH, '#1A2050', rough=0, alpha=0.25)
    return b


def street_mid(name='street', lit=False, seed=3):
    r = np.random.default_rng(seed); m = new_layer(1300, 900, name)
    facade(m, -40, 700, 520, 680, r, shop=('cafe front', '#2E4A3A'), lit=lit); awning(m, -30, 560, 500, r)
    facade(m, 900, 700, 440, 640, r, shop=('boulangerie', '#6A2A30'), lit=lit); awning(m, 910, 570, 420, r, c1='#2E4A6A')
    kiosk(m, 640, 760, 300, r); lamp_post(m, 560, 780, 300, lit=lit); lamp_post(m, 860, 780, 300, lit=lit)
    car1925(m, 700, 860, 200, r, col='#2A2A30', facing=-1)
    for x in (120, 360): bistro_set(m, x, 840, 150, r)
    for k in range(6): m.poly(ell_pts(r.uniform(0, 1300), r.uniform(800, 890), 18, 5, 0, 10), '#6A6458', alpha=0.4)
    m.tag('puddles'); m.poly([(1150, 860), (1160, 800), (1200, 790), (1210, 860)], '#3A5A3A', grad=0.3, light=LT); m.ellipse(1180, 780, 34, 30, '#4A7A3A'); m.tag('potted bay tree')
    return m


def cafe_fg(name='fg'):
    g = new_layer(1300, 900, name)
    g.poly(ell_pts(1080, 640, 260, 60, 0, 20), '#C8CCD0', grad=0.35, light=LT); g.stroke([(1080, 640), (1080, 900)], '#2A2A2E', 14); g.tag('bistro table top, close')
    g.rect(1000, 560, 1040, 630, '#E8C878', rough=0); g.poly(ell_pts(1160, 620, 50, 12, 0, 12), '#F4F0E8'); g.rect(1150, 590, 1172, 618, '#5A3A2A', rough=0); g.tag('coffee cup and absinthe glass')
    for k in range(5): g.stroke([(40 + k * 22, 900), (60 + k * 22, 380)], '#8A5A3A', 12)
    g.stroke([(40, 420), (150, 400)], '#8A5A3A', 12); g.tag('bentwood chair, close')
    return g


def salon_bg():
    b = new_layer(BGW, BGH, 'bg'); salon(b, BGW, BGH, rng); chandelier(b, BGW / 2, 520, 420, rng); return b


def salon_mid(name='salon', seed=4):
    r = np.random.default_rng(seed); m = new_layer(1300, 700, name)
    meeting_table(m, 200, 520, 900, r)
    for x in (120, 1180):
        m.rect(x - 60, 300, x + 60, 520, CRIMSON, grad=0.35, light=LT, rough=0); m.stroke([(x - 60, 300), (x + 60, 300)], GILT, 8); [m.stroke([(x + d, 520), (x + d, 600)], GILT, 8) for d in (-50, 50)]
    m.tag('gilt bergere chairs')
    m.rect(560, 380, 740, 470, '#3A2418', grad=0.3, light=LT, rough=0); m.rect(570, 360, 730, 384, '#F2EEE4', rough=0); m.tag('leather document case')
    m.poly(ell_pts(1000, 640, 60, 20, 0, 12), '#C8A040', grad=0.3, light=LT); m.stroke([(1000, 640), (1000, 560)], '#3A5A3A', 6); [m.poly(ell_pts(1000 + np.cos(a) * 40, 540 + np.sin(a) * 30, 22, 12, a, 8), '#4A7A3A') for a in np.linspace(0, 6.2, 8)]; m.tag('palm in a brass jardiniere')
    return m


def dealers_layer(name, poses=('stand', 'stand', 'stand'), W_=1100, H_=900, lustig_pose=None, tint=None, seed=0, who=('poisson', 'dealer1', 'dealer2')):
    L = new_layer(W_, H_, name, krita=True); base = H_ - 20
    for k, (w, x) in enumerate(zip(who, (160, 420, 680))):
        figure(L, x, base - (k % 2) * 8, 620, w, poses[k], facing=1, view='back', rng=np.random.default_rng(seed + k), tint=tint)
    if lustig_pose: figure(L, 960, base - 40, 660, 'lustig', lustig_pose, facing=-1, view='34', expr='talk', mouth=0.5, look=(-1, 0), rng=np.random.default_rng(seed + 9), tint=tint)
    L.tag('scrap-metal dealers' + (' and Lustig' if lustig_pose else '')); return L


def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Lustig', props=None, flip=False):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k == 1 else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])


def newspaper(L, k):
    pts = [(120, 1300), (110, 1010), (540, 980), (570, 1300)]; L.rect(110, 990, 570, 1300, '#EEE8D8', grad=0.3, light=LT, rough=0); L.stroke([(325, 995), (345, 1300)], '#C8C0B0', 4); outline(L, pts, 3, alpha=0.5)
    L.rect(140, 1020, 520, 1060, '#2A2A2A', rough=0); L.tag('Le Temps newspaper')
    for j in range(14): L.stroke([(110, 1040 + j * 17), (540 if j % 4 else 320, 1036 + j * 17)], '#8A8478', 4, alpha=0.7)
    L.rect(350, 1080, 540, 1180, '#A89A80', grad=0.3, light=LT, rough=0); eiffel(L, 445, 1176, 92, np.random.default_rng(1), col='#5A5048'); L.tag('article about the tower repairs')
    for xh in (120, 560): hand(L, xh, 1060, 110, -np.pi / 2, grip=True, col=CAST['lustig']['skin'])


if want('s01'):
    d = D['s01']; s = Shot('s01', d, 'wide', [[0, 540, 1000, 1.06], [d, 560, 940, 1.0]], 'Paris, 1925'); rng = np.random.default_rng(11)
    s.layer('bg', skyline_bg('gold', horizon=980, tower=(700, 780)), 'BG', 0.3, BGP)
    s.layer('street', street_mid(), 'MID', 0.65, (-110, 820))
    h = new_layer(700, 900, 'lustig', krita=True); figure(h, 300, 860, 640, 'lustig', 'sit', facing=1, view='34', expr='focus', look=(1, 0.2), hold='paper', rng=np.random.default_rng(5)); bistro_set(h, 560, 870, 200, rng); h.tag('Lustig reading the paper at a cafe')
    s.layer('lustig', h, 'HERO', 0.85, (120, 960), ['Lustig reading the paper at a cafe'])
    s.layer('fg', cafe_fg(), 'FG', 1.3, (-120, 1220), blur=4)
    s.atmo = ATMO_STREET; s.save()

if want('s02'):
    d = D['s02']; s = Shot('s02', d, 'medium', cam('push', d, 1.3), 'He read about the repairs'); rng = np.random.default_rng(22)
    s.layer('bg', skyline_bg('gold', horizon=1200, tower=(900, 900)), 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 600, 'cafe'); awning(m, -20, 0, 1180, rng); [bistro_set(m, x, 560, 160, rng) for x in (150, 1000)]; lamp_post(m, 580, 600, 380); m.tag('cafe terrace'); m.poly(ell_pts(800, 560, 30, 12, 0, 10), '#E8E0D0'); m.tag('pigeon')
    m.rect(380, 420, 470, 560, '#3A5A3A', grad=0.3, light=LT, rough=0); m.ellipse(425, 410, 50, 40, '#4A7A3A'); m.tag('potted bay tree'); s.layer('cafe', m, 'MID', 0.7, (-40, 1150))
    portrait_frames(s, 'lustig', ('focus', 'focus', 'smile'), (1, 0.35), (40, 470), seed=31, props=newspaper)
    s.layer('fg', cafe_fg(), 'FG', 1.3, (-120, 1240), blur=5)
    s.atmo = ATMO_STREET; s.save()

if want('s03'):
    d = D['s03']; s = Shot('s03', d, 'wide', cam('pan', d, 0.6), 'Hotel de Crillon'); rng = np.random.default_rng(33)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 900, rng, 'day')
    for k, x in enumerate((-40, 440, 880)): facade(b, x, 1080, 460, 760, rng)
    for x in np.arange(0, BGW, 60): b.rect(x, 1060, x + 30, 1080, STONE_S, rough=0)
    b.tag('Crillon colonnade'); [b.poly([(x, 380), (x + 14, 340), (x + 28, 380)], '#2E4A8A') for x in (200, 640, 1080)]; b.tag('tricolour flags')
    b.rect(0, 1080, BGW, BGH, '#A8A090', grad=0.3, light=LT, rough=0); obelisk(b, 1100, 1300, 520); fountain(b, 300, 1360, 360); b.tag('Place de la Concorde'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'place'); car1925(m, 220, 360, 240, rng, col='#2A2A30'); car1925(m, 1050, 330, 200, rng, col='#5A2A2A', facing=-1)
    for x in (80, 640, 1240): lamp_post(m, x, 420, 360)
    m.rect(560, 240, 760, 400, CRIMSON, rough=0, alpha=0.85); m.tag('red carpet at the door'); m.rect(520, 160, 800, 240, '#2E2A2A', rough=0); m.tag('glass canopy'); [m.stroke([(x, 420), (x, 340)], GILT, 6) for x in (480, 840)]; m.tag('brass stanchions')
    m.poly([(900, 420), (910, 360), (960, 360), (970, 420)], '#C8A060'); m.tag('luggage trolley'); s.layer('place', m, 'MID', 0.65, (-110, 1080))
    Ls = []
    for k, p in enumerate(('walk_a', 'walk_b')):
        L = new_layer(1000, 900, f'arr{k}', krita=True)
        for j, (w, x) in enumerate((('poisson', 220), ('dealer1', 480), ('dealer2', 740))): figure(L, x, 870 - j * 6, 620, w, p if j % 2 == 0 else ('walk_b' if p == 'walk_a' else 'walk_a'), facing=1, view='34', expr='neutral', look=(1, 0), rng=np.random.default_rng(j))
        L.tag('scrap dealers arriving at the hotel'); Ls.append(L)
    s.frames(['arr0', 'arr1'], Ls, 'HERO', 0.85, (0, 920), ['scrap dealers arriving'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.42))], path=[[0, -20, 920], [d, 120, 910]])
    g = new_layer(1300, 900, 'fg'); lamp_post(g, 1220, 900, 860); g.poly([(-20, 900), (-20, 700), (300, 680), (320, 900)], '#4A5A3A', grad=0.3, light=LT); [g.poly(ell_pts(x, 680, 60, 40, 0, 12, 0.2, rng), '#5A7A3A', grad=0.4, light=LT) for x in (40, 160, 260)]; g.tag('clipped hedge, close'); g.tag('lamp post, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1100), blur=4)
    s.atmo = ATMO_STREET; s.save()

if want('s04') or want('s09'):
    for sid in [x for x in ('s04', 's09') if want(x)]:
        d = D[sid]; s = Shot(sid, d, 'medium' if sid == 's04' else 'wide', cam('push', d, 1.2), 'The secret meeting' if sid == 's04' else 'He tried to sell it again'); rng = np.random.default_rng(44)
        s.layer('bg', salon_bg(), 'BG', 0.3, BGP, blur=2 if sid == 's04' else 0)
        s.layer('salon', salon_mid(), 'MID', 0.7, (-110, 1060))
        who = ('poisson', 'dealer1', 'dealer2') if sid == 's04' else ('dealer2', 'dealer1', 'dealer1')
        Ls = [dealers_layer(f'meet{k}', lustig_pose=p, seed=7 if sid == 's04' else 17, who=who) for k, p in enumerate(('point', 'stand_34'))]
        s.frames(['meet0', 'meet1'], Ls, 'HERO', 0.85, (-10, 900), ['Lustig pitching to the dealers'], schedule=[[0, 0], [d * 0.55, 1]])
        g = new_layer(1300, 800, 'fg'); g.poly([(-20, 800), (-20, 200), (200, 160), (240, 800)], CRIMSON, grad=0.35, light=LT); g.stroke([(200, 160), (240, 800)], GILT, 10); g.tag('crimson drape, close')
        g.poly(ell_pts(1150, 560, 140, 40, 0, 16), '#C8C0B0', grad=0.3, light=LT); g.rect(1100, 480, 1130, 560, '#C8E0F0', rough=0); g.tag('silver tray with glasses'); s.layer('fg', g, 'FG', 1.3, (-120, 1240), blur=5)
        s.atmo = ATMO_SALON; s.save()

if want('s05'):
    d = D['s05']; s = Shot('s05', d, 'wide', [[0, 540, 980, 1.0], [d, 540, 880, 1.1]], 'Sold for scrap'); rng = np.random.default_rng(55)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1200, rng, 'day'); rooftops(b, -20, BGW + 20, 1260, 140, rng, n=12); eiffel(b, 660, 1300, 1180, rng, scaffold=True, notice=True)
    b.rect(0, 1300, BGW, BGH, '#B8A888', grad=0.3, light=LT, rough=0, mottle=0.12); b.tag('Champ de Mars gravel'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'scrap'); scrap_yard(m, 0, 1300, 560, rng)
    for x in (300, 1000): m.rect(x, 300, x + 160, 400, '#B8B0A0', grad=0.3, light=LT, rough=0); m.stroke([(x + 20, 330), (x + 140, 330)], CRIMSON, 4); m.tag('weighing scales')
    m.stroke([(640, 560), (680, 220)], '#6A5038', 10); m.rect(600, 180, 760, 260, '#F2EEE4', rough=0); m.rect(610, 190, 750, 206, CRIMSON, rough=0); m.tag('auction notice on a post'); [m.rect(x, 420, x + 90, 480, '#8A6A48', grad=0.3, light=LT, rough=0.5) for x in (480, 820)]; m.tag('rivets and bolts in crates'); m.poly([(150, 560), (170, 470), (260, 470), (280, 560)], '#5A5A60', grad=0.3, light=LT); m.stroke([(260, 500), (320, 460)], '#3A3A40', 6); m.tag('handcart'); m.stroke([(1150, 560), (1180, 300)], '#5A5A60', 8); m.stroke([(1180, 300), (1260, 320)], '#5A5A60', 6); m.tag('chain hoist'); m.poly(ell_pts(900, 560, 60, 18, 0, 12), '#B8A060', alpha=0.85); m.tag('coiled rope')
    s.layer('scrap', m, 'MID', 0.65, (-110, 1180))
    Ls = dealers_layer('look', poses=('stand', 'shade', 'stand'), seed=3)
    s.layer('look', Ls, 'HERO', 0.85, (0, 1000), ['dealers sizing up the tower'])
    g = new_layer(1300, 800, 'fg'); [g.stroke([(x, 800), (x + 200, 300)], '#7A5A44', 24) for x in (-40, 1100)]; [g.stroke([(x, 700 - k * 80), (x + 140, 640 - k * 80)], '#5A4636', 8) for x in (-20, 1110) for k in range(5)]; g.tag('rusted girder, close'); g.poly(ell_pts(640, 780, 300, 50, 0, 16), '#8A7A60', grad=0.3, light=LT); g.tag('gravel heap, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1240), blur=4)
    s.atmo = ATMO_STREET; s.save()

if want('s06'):
    d = D['s06']; s = Shot('s06', d, 'medium', cam('push', d, 1.3), 'Poisson pays'); rng = np.random.default_rng(66)
    s.layer('bg', salon_bg(), 'BG', 0.3, BGP, blur=4)
    s.layer('salon', salon_mid(seed=8), 'MID', 0.7, (-110, 1240))
    Ls = []
    for k in range(3):
        L = new_layer(1100, 1300, f'pay{k}', krita=True)
        figure(L, 280, 1300, 1150, 'poisson', 'stand_34', facing=1, view='34', expr='neutral' if k < 2 else 'smile', look=(1, 0), hold='envelope', blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(2))
        figure(L, 830, 1300, 1180, 'lustig_bare', 'stand_34', facing=-1, view='34', expr='smile' if k else 'neutral', look=(-1, 0.1), rng=np.random.default_rng(3))
        L.tag('Poisson handing Lustig the money'); Ls.append(L)
    s.frames(['pay0', 'pay1', 'pay2'], Ls, 'HERO', 0.8, (-10, 620), ['Poisson handing over the money'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.7, 2]])
    g = new_layer(1300, 700, 'fg'); g.poly([(-20, 700), (-20, 300), (1320, 280), (1320, 700)], '#5A3424', grad=0.3, light=LT); g.tag('table edge, close'); g.rect(900, 200, 1060, 290, '#F2EEE4', rough=0); g.stroke([(930, 240), (1040, 236)], '#3A3A4A', 4); g.tag('signed bill of sale'); g.stroke([(1080, 280), (1180, 200)], '#1A1A1A', 10); g.tag('fountain pen'); s.layer('fg', g, 'FG', 1.3, (-120, 1520), blur=5)
    s.atmo = ATMO_SALON; s.save()

if want('s07'):
    d = D['s07']; s = Shot('s07', d, 'wide', cam('pan', d, 0.6), 'He left town'); rng = np.random.default_rng(77)
    b = new_layer(BGW, BGH, 'bg'); station(b, BGW, BGH, 1100, rng); train(b, 900, 1100, 300, rng, facing=1); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'platform'); [m.rect(x, 300, x + 100, 380, '#7A4A2A', grad=0.4, light=LT, rough=0) for x in (100, 160)]; m.tag('steamer trunks'); m.rect(1050, 240, 1200, 400, '#5A4A3A', rough=0); m.rect(1060, 250, 1190, 300, '#F2EEE4', rough=0); m.tag('departures board')
    m.stroke([(800, 400), (800, 150)], '#2A2A2E', 8); m.ellipse(800, 140, 40, 40, '#F4F0E4'); m.tag('platform clock'); m.poly([(380, 400), (420, 300), (520, 300), (540, 400)], '#4A5A6A'); m.tag('porter trolley')
    for k, x in enumerate((600, 950)): person_back(m, x, 420, 220, rng, raise_arm=False, female=bool(k))
    m.tag('travellers'); m.tag('pigeons on the platform'); m.rect(250, 200, 330, 400, '#2A3A34', rough=0); m.rect(256, 210, 324, 300, '#E8C04A', rough=0); m.tag('poster kiosk'); m.stroke([(0, 420), (1300, 430)], '#E8E0C8', 8); m.tag('platform edge line'); m.poly(ell_pts(1250, 400, 30, 40, 0, 10), '#3A5A3A'); m.tag('newspaper boy satchel'); [m.poly(ell_pts(x, 480, 14, 8, 0, 8), '#8A8A90') for x in (300, 330, 700)]; s.layer('platform', m, 'MID', 0.65, (-110, 1100))
    Ls = []
    for k, p in enumerate(('walk_a', 'walk_b')):
        L = new_layer(700, 900, f'go{k}', krita=True); figure(L, 340, 870, 660, 'lustig', p, facing=1, view='34', expr='smile', look=(1, 0), hold='case', rng=np.random.default_rng(5)); L.tag('Lustig leaving with a suitcase'); Ls.append(L)
    s.frames(['go0', 'go1'], Ls, 'HERO', 0.85, (60, 960), ['Lustig leaving with a suitcase'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.4))], path=[[0, 40, 960], [d, 260, 950]])
    g = new_layer(1300, 900, 'fg'); [g.poly(ell_pts(x, 300 + j * 60, 200, 100, 0, 16, 0.25, rng), '#F4F2EE', grad=0.3, light=LT, alpha=0.85) for j, x in enumerate((100, 300, 1100))]; g.tag('steam, close'); g.stroke([(1220, 900), (1220, 100)], '#2A2A2E', 30); g.tag('iron column, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1100), blur=6)
    s.atmo = [dict(kind='haze', y=900, height=500, color='#F0F0EC', opacity=0.3), dict(kind='dust', count=40, box=[0, 600, 1080, 1920], color='#FFFFFF', opacity=0.3)]; s.save()

if want('s08'):
    d = D['s08']; s = Shot('s08', d, 'medium', cam('push', d, 1.3), 'Too embarrassed'); rng = np.random.default_rng(88)
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#C8B898', grad=0.4, light=LT, rough=0, mottle=0.1); b.tag('office wall')
    b.rect(620, 300, 1200, 1000, '#9AB0C8', rough=0); b.rect(620, 700, 1200, 1000, '#B8C8D8', rough=0, alpha=0.6); scrap_yard(b, 620, 1200, 1000, rng); b.rect(600, 280, 1220, 300, '#5A4A3A', rough=0); b.rect(600, 1000, 1220, 1030, '#5A4A3A', rough=0); [b.stroke([(x, 300), (x, 1000)], '#5A4A3A', 10) for x in (810, 1010)]; b.tag('window onto the scrap yard')
    b.rect(80, 300, 480, 420, '#F2EEE4', rough=0); b.rect(100, 320, 460, 350, '#2E4A3A', rough=0); b.tag('Poisson et Cie sign'); b.rect(100, 600, 420, 1200, '#6A4A2A', grad=0.3, light=LT, rough=0); [b.rect(120, 640 + k * 140, 400, 760 + k * 140, '#7A5A38', rough=0) for k in range(4)]; b.tag('filing cabinet')
    b.rect(0, 1300, BGW, BGH, '#6A5038', rough=0); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1150, 600, 'desk'); m.rect(-20, 300, 1170, 600, '#5A3A24', grad=0.3, light=LT, rough=0); m.tag('oak desk'); m.rect(100, 220, 360, 300, '#F2EEE4', rough=0); m.tag('ledger'); m.rect(800, 200, 900, 300, '#1A1A1A', rough=0); m.stroke([(850, 200), (880, 140)], '#1A1A1A', 8); m.tag('candlestick telephone')
    m.poly(ell_pts(560, 280, 60, 14, 0, 12), '#C8C0B0'); m.tag('ashtray'); m.rect(950, 230, 1050, 300, '#B8A060', rough=0); m.tag('brass scales'); m.rect(420, 250, 520, 300, '#E8DCC0', rough=0); m.tag('empty envelope'); s.layer('desk', m, 'MID', 0.7, (-40, 1250))
    portrait_frames(s, 'poisson', ('worried', 'worried', 'worried'), (-1, 0.3), (40, 480), seed=41, tag='Poisson')
    g = new_layer(1300, 600, 'fg'); g.poly([(-20, 600), (-20, 200), (1320, 180), (1320, 600)], '#4A2E1C', grad=0.3, light=LT); g.tag('desk edge, close'); g.rect(1000, 60, 1180, 200, '#F2EEE4', rough=0); g.tag('receipt'); s.layer('fg', g, 'FG', 1.3, (-120, 1500), blur=5)
    s.atmo = ATMO_SALON; s.save()

if want('s10'):
    d = D['s10']; s = Shot('s10', d, 'wide', [[0, 540, 960, 1.0], [d, 520, 940, 1.08]], 'The police were told'); rng = np.random.default_rng(100)
    s.layer('bg', skyline_bg('night', horizon=980, tower=(980, 760), scaffold=False, lit=True), 'BG', 0.3, BGP)
    s.layer('street', street_mid(lit=True, seed=9), 'MID', 0.65, (-110, 820))
    Ls = []
    for k, p in enumerate(('walk_a', 'walk_b')):
        L = new_layer(1100, 900, f'cops{k}', krita=True)
        figure(L, 760, 860, 620, 'gendarme', 'point' if k == 0 else 'walk_b', facing=-1, view='34', expr='talk', mouth=0.6, look=(-1, 0), rng=np.random.default_rng(1), tint=NIGHT)
        figure(L, 960, 870, 640, 'gendarme', 'walk_b' if k == 0 else 'walk_a', facing=-1, view='34', expr='neutral', look=(-1, 0), rng=np.random.default_rng(2), tint=NIGHT)
        figure(L, 180, 880, 640, 'lustig', 'walk_a' if k == 0 else 'walk_b', facing=-1, view='34', expr='worried', look=(1, 0), rng=np.random.default_rng(3), tint=NIGHT)
        L.tag('gendarmes chasing Lustig'); Ls.append(L)
    s.frames(['cops0', 'cops1'], Ls, 'HERO', 0.85, (0, 940), ['gendarmes chasing Lustig'], schedule=[[round(t, 2), k % 2] for k, t in enumerate(np.arange(0, d, 0.32))], path=[[0, 40, 940], [d, -60, 940]])
    g = new_layer(1300, 900, 'fg'); lamp_post(g, 60, 900, 860, lit=True); g.tag('lamp post, close'); [g.poly(ell_pts(x, 860, 160, 30, 0, 14), '#2A2A40', alpha=0.6) for x in (600, 1100)]; g.tag('wet cobbles, close'); g.poly(ell_pts(700, 900, 420, 90, 0, 20), '#1E1E2A', grad=0.3, light=LT); g.tag('kerb in shadow, close'); s.layer('fg', g, 'FG', 1.3, (40, 1000), blur=4)
    s.atmo = [dict(kind='haze', y=1000, height=320, color='#3A4A7A', opacity=0.3), dict(kind='dust', count=30, box=[0, 600, 1080, 1920], color='#FFE6A0', opacity=0.25)]; s.save()

if want('s11'):
    d = D['s11']; s = Shot('s11', d, 'wide', [[0, 540, 960, 1.0], [d, 540, 940, 1.1]], 'Alcatraz'); rng = np.random.default_rng(111)
    b = new_layer(BGW, BGH, 'bg'); sky(b, BGW, 1100, rng, 'dusk'); alcatraz(b, BGW, 1100, rng); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 700, 'bay'); [m.poly([(x, 300), (x + 30, 240), (x + 60, 300)], '#F2EEE4') for x in (200, 900)]; m.tag('sailboats'); m.rect(860, 150, 960, 180, '#3A3A40', rough=0); m.tag('patrol boat')
    [m.stroke([(x, y), (x + 80, y)], '#8AB0C8', 3, alpha=0.6) for x, y in zip(rng.uniform(0, 1300, 30), rng.uniform(320, 700, 30))]; m.tag('wave glints'); m.poly([(1000, 500), (1010, 470), (1040, 460), (1060, 480)], '#F4F4F4'); m.tag('gull on the water'); m.tag('buoy'); m.poly(ell_pts(150, 500, 14, 20, 0, 10), '#C9302C'); m.tag('harbour marker'); m.tag('mist over the bay'); m.rect(1150, 200, 1300, 260, '#5A4A3A', rough=0); [m.stroke([(1160 + k * 30, 260), (1160 + k * 30, 330)], '#3A2E24', 8) for k in range(5)]; m.tag('wooden jetty')
    s.layer('bay', m, 'MID', 0.65, (-110, 1120))
    h = new_layer(1000, 700, 'launch', krita=True)
    h.poly([(40, 520), (960, 500), (900, 640), (120, 650)], '#2E3A44', grad=0.35, light=LT, smooth=False); h.rect(40, 500, 960, 522, '#E8E4DA', rough=0); h.tag('prison launch hull')
    h.rect(560, 360, 820, 505, '#D8D0C0', grad=0.3, light=LT, rough=0); [h.rect(580 + k * 70, 380, 630 + k * 70, 430, '#3A4A5A', rough=0) for k in range(3)]; h.stroke([(700, 360), (700, 260)], '#3A3A40', 8); h.tag('wheelhouse')
    for x in range(60, 560, 50): h.stroke([(x, 500), (x, 450)], '#B8B0A0', 4)
    h.stroke([(60, 450), (560, 450)], '#B8B0A0', 5); h.tag('deck rail')
    figure(h, 300, 505, 250, 'lustig_bare', 'stand', facing=1, view='back', rng=np.random.default_rng(3), tint=('#2A3A6A', 0.25))
    h.stroke([(285, 400), (315, 400)], '#B8B8C0', 4); h.tag('handcuffs')
    [h.stroke([(x, 650), (x + 120, 660)], '#E8F0F4', 4, alpha=0.8) for x in (60, 300, 700)]; h.tag('wake')
    h.tag('Lustig taken to Alcatraz by launch'); s.layer('launch', h, 'HERO', 0.85, (40, 1080), ['Lustig on the prison launch'])
    g = new_layer(1300, 800, 'fg'); g.poly([(-20, 800), (-20, 300), (500, 360), (700, 800)], '#3A3430', grad=0.35, light=LT, mottle=0.2); g.tag('shore rocks, close'); g.stroke([(1000, 800), (1100, 0)], '#2A2A2E', 14); [g.stroke([(1060 + k * 8, 100 + k * 120), (1240, 140 + k * 120)], '#3A3A40', 3) for k in range(6)]; g.tag('barbed-wire fence, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1240), blur=4)
    s.atmo = [dict(kind='haze', y=1000, height=360, color='#C8A0A8', opacity=0.28), dict(kind='birds', count=5, y=500)]; s.save()
