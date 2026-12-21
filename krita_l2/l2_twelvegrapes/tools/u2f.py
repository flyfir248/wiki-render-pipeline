"""Twelve Grapes Short (31 Dec), Level-2 rebuild. Hybrid: environment plates are cloud-painted PNGs; character layers
(krita=True) also get Krita paint programs. Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots U2PROJ=<proj> python u2f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from env31 import *
from crowd2 import crowd2, person_back
from bust2 import portrait
from vine31 import vineyard_bg, vine_rows, pickers, vine_fg
from figure2 import hand
P = os.environ.get('U2PROJ', '/home/user/u2proj')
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
rng = np.random.default_rng(3112)

# ---------------- Puerta del Sol ----------------
HOR_P = 1180 + OY
def plaza_bg(name='bg'):
    L = new_layer(BGW, BGH, name); night_sky(L, BGW, BGH, HOR_P, rng)
    for (x, y, r, c) in ((200, 330, 150, '#E84A6A'), (820, 240, 190, '#4AC4E8'), (560, 520, 110, '#E8C04A'), (950, 600, 90, '#8AE84A'), (1180, 420, 120, '#E84A6A')): firework(L, x + OX, y + OY, r, c, rng)
    L.tag('fireworks')
    for (xa, xb, hh, col) in ((-40, 170, 560, '#C9A07A'), (900, 1120, 600, '#D8B88A'), (-160, -40, 500, '#B8886A'), (1120, 1240, 520, '#C8A890')):
        L.rect(xa + OX, HOR_P - hh, xb + OX, HOR_P, col, grad=0.3, light=(0.6, -0.8), rough=0)
        for f in range(5):
            for xx in np.linspace(xa + 20, xb - 60, max(1, int((xb - xa) / 70))): window(L, xx + OX, HOR_P - hh + 40 + f * 105, 34, 62, rng.random() < 0.7, rng)
        L.rect(xa + OX, HOR_P - hh, xb + OX, HOR_P, '#1A2040', alpha=0.18, rough=0)
    L.tag('apartment blocks with balconies')
    casa_de_correos(L, 130 + OX, 950 + OX, HOR_P, 430, rng)
    L.rect(130 + OX, HOR_P - 430, 950 + OX, HOR_P - 215, '#1A2040', alpha=0.16, rough=0)   # night falls off up the facade
    clock_tower2(L, 540 + OX, HOR_P - 430, 520, rng)
    paving(L, 0, BGW, HOR_P, BGH, rng)
    for x in (80, 1000): street_lamp(L, x + OX, HOR_P + 30, 330, rng)
    L.rect(150 + OX, HOR_P + 10, 930 + OX, HOR_P + 34, '#C8C8D0', rough=0); [L.stroke([(150 + OX + k * 26, HOR_P + 10), (150 + OX + k * 26, HOR_P + 34)], '#8A8A94', 2) for k in range(31)]   # crowd barriers
    L.tag('crowd barriers'); L.tag('granite paving')
    return L
def crowd_mid(name='crowd'):
    m = new_layer(1300, 900, name); crowd2(m, rng, -60, 1360, 220, 5, 70, 200)
    for _ in range(40): x, y = rng.uniform(0, 1300), rng.uniform(0, 500); m.rect(x, y, x + 12, y + 7, rng.choice([GOLD, '#E84A6A', '#4AC4E8', '#8AE84A']), rough=0)
    for t in ('the crowd', 'party hats', 'confetti', 'bags of grapes', 'cava glasses', 'phones filming', 'beanies', 'scarves'): m.tag(t)
    return m
def crowd_hero(name='front'):
    h = new_layer(1300, 800, name, krita=True)
    for k, (x, raise_) in enumerate(((180, 'grapes'), (430, None), (690, 'glass'), (930, 'phone'), (1160, 'grapes'))):
        person_back(h, x, 820, 330, rng, raise_arm=raise_, hat='party' if k % 2 == 0 else None)
    h.tag('friends with grapes ready'); return h
def street_fg(name='fg'):
    g = new_layer(1300, 600, name)
    for k, x in enumerate(np.linspace(-40, 1340, 6)): person_back(g, x + rng.uniform(-30, 30), 760, 520, rng, line=True)
    for x in (60, 1240): g.stroke([(x, 760), (x, 40)], '#22222A', 26, 20, smooth=False); g.stroke([(x + 6, 760), (x + 6, 60)], '#5A4A44', 4, alpha=0.6); g.glow(x, 40, 90, LAMP, 0.7); g.poly([(x - 30, 10), (x + 30, 10), (x + 22, 70), (x - 22, 70)], '#FFF0C0', smooth=False)
    g.tag('heads of the crowd, close'); g.tag('lamp posts, close'); return g
ATMO_P = [dict(kind='dust', count=70, box=[0, 0, 1080, 1920], color='#FFE6A0', opacity=0.45), dict(kind='haze', y=1300, height=400, color='#6A5A8A', opacity=0.2)]
ATMO_V = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='birds', count=4, y=500)]
ATMO_H = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFE6A0', opacity=0.3), dict(kind='haze', y=200, height=900, color='#FFD8A0', opacity=0.12)]

def plaza_shot(sid, camera, title, hero_fn, hero_pos, hero_tags=None):
    s = Shot(sid, D[sid], 'wide', camera, title)
    s.layer('bg', plaza_bg(), 'BG', 0.3, BGP)
    s.layer('crowd', crowd_mid(), 'MID', 0.75, (-110, 1080))
    hero_fn(s)
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1500), blur=4)
    s.atmo = ATMO_P; s.grade = {'contrast': 1.04, 'saturation': 1.05}; return s

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 'Midnight, 31 December')
    s.layer('bg', plaza_bg(), 'BG', 0.3, BGP)
    s.layer('crowd', crowd_mid(), 'MID', 0.75, (-110, 1080))
    s.layer('front', crowd_hero(), 'HERO', 0.9, (-110, 1200))
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1500), blur=4)
    s.atmo = ATMO_P; s.grade = {'contrast': 1.04, 'saturation': 1.05}; s.save()

# ---------------- home: Lucia ----------------
def lucia_frames(s, exprs, kws=None, look=(1, 0.2)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}', krita=True)
        kw = dict(kws[k]) if kws else {}
        portrait(L, 500, 470, 440, 'lucia', e, look=look, blink=1.0 if (k == 1 and not kws) else kw.pop('blink', 0.0), rng=np.random.default_rng(5), **kw)
        L.tag('Lucia'); fr.append(L)
    d = s.dur
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (40, 520), ['Lucia'], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.65, 2]])
def home_shot(sid, exprs, title, eaten=0, kws=None, look=(1, 0.2)):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    b = new_layer(BGW, BGH, 'bg'); living_room(b, BGW, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    lucia_frames(s, exprs, kws, look)
    m = new_layer(1300, 900, 'table'); party_table(m, 1300, 900, rng, eaten=eaten); s.layer('table', m, 'MID', 0.9, (-110, 1330))
    g = new_layer(1300, 600, 'fg')
    g.poly([(1000, 600), (1040, 120), (1180, 120), (1220, 600)], '#F2E6B0', alpha=0.55, smooth=False); g.stroke([(1060, 160), (1080, 560)], '#FFFFFF', 12, alpha=0.6); [g.ellipse(rng.uniform(1050, 1170), rng.uniform(150, 560), 6, 6, '#FFFFFF', alpha=0.8) for _ in range(12)]; g.tag('cava flute, close')
    for k in range(5): g.poly(ell_pts(80 + k * 50, 520 - (k % 2) * 40, 34, 36, 0, 14), '#B8C85A', grad=0.35, light=(0.6, -0.8)); g.ellipse(90 + k * 50, 505 - (k % 2) * 40, 8, 6, '#F2F6D0')
    g.tag('grapes, close'); s.layer('fg', g, 'FG', 1.4, (-120, 1380), blur=7)
    s.atmo = ATMO_H; s.grade = {'contrast': 1.03, 'saturation': 1.05}; return s

if want('s02'): home_shot('s02', ('smile', 'smile', 'focus'), 'Ready with 12 grapes').save()

# ---------------- the clock ----------------
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.3), 'One per chime')
    s.layer('bg', plaza_bg(), 'BG', 0.3, BGP, blur=3)
    fr = []
    for k, e in enumerate((0, 4, 8, 12)):
        L = new_layer(1000, 1000, f'clock{k}'); big_clock2(L, 500, 500, 330, np.random.default_rng(9), hour=11.98 + k * 0.005, lit=True, ring=12, eaten=e); L.tag('the clock ringed by grapes'); fr.append(L)
    s.frames([f'clock{k}' for k in range(4)], fr, 'HERO', 0.75, (40, 480), ['the clock ringed by grapes'], schedule=[[0, 0], [D['s03'] * 0.25, 1], [D['s03'] * 0.5, 2], [D['s03'] * 0.75, 3]])
    s.layer('crowd', crowd_mid(), 'MID', 0.8, (-110, 1180))
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1500), blur=4)
    s.atmo = ATMO_P; s.save()

# ---------------- Alicante, 1909 ----------------
HOR_V = 760 + OY
def vine_bg(name='bg'): L = new_layer(BGW, BGH, name); vineyard_bg(L, BGW, BGH, rng, HOR_V, ox=OX); return L
if want('s04'):
    s = Shot('s04', D['s04'], 'wide', cam('crane_up', D['s04'], 1.0), 'Alicante, 1909')
    s.layer('bg', vine_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'rows'); vine_rows(m, 1300, 0, rng, 1300 * 0.56, cart=(60, 300, 210)); s.layer('rows', m, 'MID', 0.7, (-110, 900))
    h = new_layer(1300, 1300, 'pickers', krita=True); pickers(h, ((630, 1000, 640), (930, 640, 230), (1090, 610, 200)), rng); s.layer('pickers', h, 'HERO', 0.85, (-110, 560))
    g = new_layer(1300, 700, 'fg'); vine_fg(g, 1300, 700, rng, 80); s.layer('fg', g, 'FG', 1.35, (-120, 1350), blur=3)
    s.atmo = ATMO_V; s.grade = {'contrast': 1.03, 'saturation': 1.0}; s.save()

if want('s05'):
    s = Shot('s05', D['s05'], 'medium', cam('push', D['s05'], 1.2), 'Too many grapes')
    s.layer('bg', vine_bg(), 'BG', 0.3, BGP, blur=4)
    m = new_layer(1300, 1100, 'rows'); vine_rows(m, 1300, -200, rng, 1300 * 0.4, rows=4); s.layer('rows', m, 'MID', 0.6, (-110, 820), blur=2)
    fr = []
    for k, e in enumerate(('focus', 'neutral', 'smile')):
        L = new_layer(1000, 1300, f'ch{k}', krita=True); portrait(L, 500, 520, 440, 'grower', e, look=(1, 0.3), blink=1.0 if k == 1 else 0.0, rng=np.random.default_rng(6))
        grape_cluster(L, 820, 1060, 300, np.random.default_rng(8), n=50); hand(L, 790, 840, 150, -0.9, grip=True, col='#C68A60')   # lifts the bunch into view
        L.tag('the grower'); L.tag('a heavy bunch'); fr.append(L)
    s.frames(['ch0', 'ch1', 'ch2'], fr, 'HERO', 0.75, (40, 520), ['the grower'], schedule=[[0, 0], [D['s05'] * 0.4, 1], [D['s05'] * 0.46, 0], [D['s05'] * 0.62, 2]])
    g = new_layer(1300, 700, 'fg'); vine_fg(g, 1300, 700, rng, 160); s.layer('fg', g, 'FG', 1.4, (-120, 1330), blur=6)
    s.atmo = ATMO_V; s.save()

# ---------------- the 1890s ----------------
if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('push', D['s06'], 1.2), 'Already in the 1890s')
    b = new_layer(BGW, BGH, 'bg'); dining_1890(b, BGW, BGH, rng); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    h = new_layer(1300, 900, 'family', krita=True)
    fam = [(200, 'grower', dict(top='#F2ECDC', top2='#2A2430', hat=None, stubble=False, skin='#E0A882'), 'smile'),
           (470, 'lucia', dict(top_kind='dress', top='#3A2E4A', top2='#3A2E4A', long_hair=False, bun=True, hair='#3A2418', skin='#ECC0A0', lips='#B8605A'), 'smile'),
           (760, 'lucia', dict(top_kind='dress', top='#7A2E3A', top2='#7A2E3A', long_hair=True, skin='#F0C8A8', hair='#5A3A22'), 'surprise'),
           (1060, 'grower', dict(top='#F2ECDC', top2='#4A3A2A', hat=None, moustache=False, stubble=False, skin='#E8B890', hair='#2A1A12'), 'grin')]
    for k, (x, who, ex, e) in enumerate(fam):
        sz = 230 if k in (0, 1) else 190
        portrait(h, x, 360 - (sz - 190) * 0.4, sz, who, e, look=(1 if x < 650 else -1, 0.3), flip=x > 650, rng=np.random.default_rng(20 + k), extra=ex)
    h.rect(0, 620, 1300, 900, '#F2ECDC', grad=0.25, light=(0.6, -0.8), rough=0); h.rect(0, 620, 1300, 636, light('#F2ECDC', 0.4), rough=0)
    for k in range(int(1300 / 30)): h.ellipse(15 + k * 30, 880, 10, 10, shade('#F2ECDC', 0.12), alpha=0.6)
    for k, x in enumerate((200, 470, 760, 1060)):
        h.poly(ell_pts(x, 680, 110, 30, 0, 24), '#FFFFFF', grad=0.3, light=(0.6, -0.8)); h.stroke([(x - 100, 688), (x + 100, 688)], '#B8963A', 2, alpha=0.5)
        for j in range(12): a = j * 2 * np.pi / 12; grape(h, x + np.cos(a) * 60, 676 + np.sin(a) * 14, 12, '#B8C85A', rng)
    h.poly([(620, 560), (680, 560), (670, 640), (630, 640)], '#2E4A3A', grad=0.4, smooth=False); h.rect(640, 520, 660, 560, '#2E4A3A', rough=0); h.rect(630, 590, 670, 615, '#E8DCC4', rough=0)   # wine bottle
    for t in ('a family at the table', 'bowls of grapes', 'lace tablecloth', 'wine bottle'): h.tag(t)
    s.layer('family', h, 'HERO', 0.8, (-110, 900))
    m = new_layer(1300, 900, 'room')
    m.rect(40, 300, 360, 620, '#4A2A18', grad=0.3, light=(0.6, -0.8), rough=0); [m.rect(60 + k * 100, 380, 140 + k * 100, 600, shade('#4A2A18', 0.15), rough=0) for k in range(3)]; m.rect(30, 290, 370, 310, '#3A2010', rough=0)   # sideboard
    for k in range(3): m.poly(ell_pts(110 + k * 90, 270, 34, 12, 0, 14), '#D8DCE0', grad=0.4, light=(0.6, -0.8)); m.poly([(90 + k * 90, 270), (130 + k * 90, 270), (126 + k * 90, 220), (94 + k * 90, 220)], '#C8CCD0', grad=0.4, smooth=False)   # silver dishes and jugs
    m.rect(1020, 60, 1150, 640, '#5A3A22', grad=0.3, light=(0.6, -0.8), rough=0); m.poly(ell_pts(1085, 160, 50, 50, 0, 20), '#F2EAD6'); m.stroke([(1085, 160), (1085, 125)], '#1A1410', 4); m.stroke([(1085, 160), (1110, 165)], '#1A1410', 4); m.stroke([(1085, 260), (1085, 470)], '#B8963A', 4); m.ellipse(1085, 480, 22, 22, '#C8A040')   # grandfather clock
    m.poly([(560, 640), (580, 560), (620, 560), (640, 640)], '#C86A4A', smooth=False); [m.stroke([(600, 560), (600 + np.cos(a) * 90, 470 + np.sin(a) * 50)], '#3A6A30', 6, 2) for a in np.linspace(-2.8, -0.3, 9)]   # potted palm
    m.stroke([(800, 640), (800, 300)], '#3A2414', 8); [m.stroke([(800, 310), (800 + d * 40, 340)], '#3A2414', 6) for d in (-1, 1)]; m.poly(ell_pts(840, 350, 40, 18, 0, 12), '#2A2430')   # hat stand with a bowler
    for t in ('sideboard', 'silver dishes', 'grandfather clock', 'potted palm', 'hat stand', 'bowler hat', 'wine jug', 'pendulum'): m.tag(t)
    s.layer('room', m, 'MID', 0.65, (-110, 520))
    g = new_layer(1300, 600, 'fg')
    for x in (60, 1180):
        g.rect(x - 70, 100, x + 70, 600, '#4A2A18', grad=0.35, light=(0.6, -0.8), rough=0); g.poly([(x - 90, 100), (x, 40), (x + 90, 100)], '#4A2A18', smooth=True); [g.stroke([(x - 50 + j * 25, 130), (x - 50 + j * 25, 560)], shade('#4A2A18', 0.35), 6) for j in range(5)]
    g.tag('chair back, left'); g.tag('chair back, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=5)
    s.atmo = ATMO_H; s.grade = {'contrast': 1.02, 'saturation': 0.85}; s.save()

# ---------------- Sol on TV ----------------
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('crane_up', D['s07'], 1.0), 'Puerta del Sol')
    s.layer('bg', plaza_bg(), 'BG', 0.3, BGP)
    s.layer('crowd', crowd_mid(), 'MID', 0.75, (-110, 1080))
    h = new_layer(1300, 900, 'tv', krita=True)
    tx, ty = 900, 420
    for d in (-1, 0, 1): h.stroke([(tx, ty + 60), (tx + d * 110, ty + 420)], '#2A2A30', 10)
    h.rect(tx - 120, ty - 70, tx + 110, ty + 60, '#2A2A30', grad=0.35, light=(0.6, -0.8), rough=0); h.rect(tx - 210, ty - 50, tx - 120, ty + 40, '#3A3A40', grad=0.3, rough=0); h.poly(ell_pts(tx - 215, ty - 5, 18, 44, 0, 14), '#6A8AB8', grad=0.4)
    h.rect(tx + 40, ty - 110, tx + 100, ty - 70, '#1E1E24', rough=0); h.ellipse(tx + 70, ty - 20, 14, 14, '#E84A4A'); h.glow(tx + 70, ty - 20, 30, '#E84A4A', 0.6)   # tally light
    person_back(h, tx + 70, 900, 330, np.random.default_rng(77), hat='cap', raise_arm=None)
    person_back(h, 260, 900, 320, np.random.default_rng(78), raise_arm='phone')
    person_back(h, 520, 920, 340, np.random.default_rng(79), raise_arm='glass', hat='party')
    for t in ('TV camera on a tripod', 'camera operator', 'tally light', 'people filming'): h.tag(t)
    s.layer('tv', h, 'HERO', 0.9, (-110, 1150))
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1500), blur=4)
    s.atmo = ATMO_P; s.save()

# ---------------- around the world ----------------
if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('pull', D['s08'], 1.2), 'From Mexico to the Philippines')
    b = new_layer(BGW, BGH, 'bg'); night_sky(b, BGW, BGH, BGH, rng, stars=160)
    for (x, y, r, c) in ((250, 400, 170, '#E84A6A'), (1050, 300, 200, '#4AC4E8'), (300, 1700, 150, '#E8C04A'), (1080, 1600, 180, '#8AE84A'), (700, 2050, 130, '#E84A6A')): firework(b, x, y, r, c, rng)
    b.ellipse(1150, 700, 50, 50, '#F6F2E0'); b.glow(1150, 700, 140, '#F6F2E0', 0.4); b.tag('moon'); b.tag('fireworks')
    x = 0
    while x < BGW:   # city skyline: towers, domes, lit windows
        w = rng.uniform(60, 140); h = rng.uniform(150, 420); b.rect(x, BGH - h, x + w, BGH, '#0E1424', rough=0)
        if rng.random() < 0.25: b.poly(ell_pts(x + w / 2, BGH - h, w * 0.4, w * 0.35, 0, 16), '#0E1424')
        for _ in range(int(w * h / 1800)): wx, wy = rng.uniform(x + 6, x + w - 12), rng.uniform(BGH - h + 12, BGH - 10); b.rect(wx, wy, wx + 6, wy + 9, LAMP, alpha=rng.uniform(0.4, 0.9), rough=0)
        x += w + rng.uniform(0, 20)
    b.tag('city skyline'); b.tag('lit windows')
    s.layer('bg', b, 'BG', 0.3, BGP)
    h = new_layer(1000, 1000, 'globe'); globe2(h, 500, 500, 360, rng)
    for k in range(30): a = k * 2 * np.pi / 30; grape(h, 500 + np.cos(a) * 430, 500 + np.sin(a) * 430, 26, '#B8C85A', rng)
    h.tag('a globe ringed with grapes'); s.layer('globe', h, 'HERO', 0.7, (40, 480))
    m = new_layer(1300, 900, 'confetti')
    for k in range(90): x, y = rng.uniform(0, 1300), rng.uniform(0, 880); m.poly([(x, y), (x + 14, y + 4), (x + 12, y + 12), (x - 2, y + 8)], rng.choice([GOLD, '#E84A6A', '#4AC4E8', '#8AE84A']), grad=0.3, smooth=False)
    for k in range(6): y0 = rng.uniform(0, 800); m.stroke([(rng.uniform(0, 1300), y0), (rng.uniform(0, 1300), y0 + 120), (rng.uniform(0, 1300), y0 + 60)], rng.choice([GOLD, '#E84A6A', '#4AC4E8']), 6, 3)
    for t in ('confetti', 'streamers', 'party poppers', 'sparklers', 'balloons', 'paper lanterns', 'bells', 'stars'): m.tag(t)
    s.layer('confetti', m, 'MID', 0.75, (-110, 700))
    s.layer('fg', street_fg(), 'FG', 1.35, (-120, 1500), blur=4)
    s.atmo = ATMO_P; s.save()

if want('s09'): home_shot('s09', ('cheeks', 'cheeks', 'grin'), 'Mouth full', eaten=12, kws=[{'cheeks': True}, {'cheeks': True, 'blink': 1.0}, {}]).save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
