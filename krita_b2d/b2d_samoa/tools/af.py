"""Samoa skips a day Short (30 Dec): 10 shots, Buffett method."""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from props import hand
import paint, record
def _wrap(cls):
    f = cls.stroke
    def st(self, *a, tag=None, **k):
        r = f(self, *a, **k)
        if tag: self.tag(tag)
        return r
    cls.stroke = st
_wrap(paint.Layer); _wrap(record.RecLayer)
P = os.environ.get('APROJ', '/home/user/aproj')
S = json.load(open(f'{P}/spec.json')); TM = {x['line']: x for x in json.load(open(f'{P}/audio/timing.json'))}
def durations():
    out, by = {}, {}
    for s in S['shots']: by.setdefault(s['line'], []).append(s)
    for li, ss in by.items():
        x = TM[li]; nx = TM.get(li + 1); span = (nx['start'] if nx else x['end'] + S.get('tail', 0.6)) - x['start']
        tot = sum(s.get('share', 1) for s in ss); t0 = x['start']
        for s in ss: d = span * s.get('share', 1) / tot; out[s['id']] = round(d, 3); t0 += d
    return out
D = durations()
def _save(self):
    m = dict(name=f'{self.sid} {self.title}', size=[1080, 1920], fps=24, duration=self.dur, shot_size=self.size,
             camera=dict(keys=self.camera), layers=self.layers, atmo=self.atmo, grade=self.grade, vignette=self.vignette)
    json.dump(m, open(os.path.join(self.dir, 'shot.json'), 'w'), indent=1); return m
Shot.save = _save
CX, CY = 540, 960
def cam(kind, d, amt=1.0): return shotlib.cam(kind, d, amt, CX, CY)
rng = np.random.default_rng(2011)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY

from samoa2 import *

def apia_bg(name='bg', horizon=1150, night=False, dawn=False):
    L = new_layer(BGW, BGH, name)
    top, low = (NIGHT, '#2E3A6A') if night else (('#F2A47A', '#FFE2B0') if dawn else ('#7AC0EE', '#D8EEF8'))
    L.rect(0, 0, BGW, horizon + 4, top, grad=0.4, light=(0, -1), rough=0); L.glow(BGW / 2, horizon, BGW * 0.8, low, 0.5); L.tag('sky')
    if night: [L.ellipse(rng.uniform(0, BGW), rng.uniform(0, 900), 2.5, 2.5, '#FFFFFF') for _ in range(70)]; L.ellipse(1050, 300, 60, 60, '#F6F2E0'); L.tag('moon')
    else: L.glow(1000 if dawn else 1100, horizon - 40 if dawn else 300, 300, '#FFF2C8', 0.6); L.tag('sun')
    L.poly([(0, horizon), (200, horizon - 260), (500, horizon - 330), (800, horizon - 260), (1100, horizon - 300), (BGW, horizon - 200), (BGW, horizon + 20), (0, horizon + 20)], '#2E5A3A' if not night else '#1E2A2A', grad=0.25); L.tag('Upolu mountains')
    L.rect(0, horizon, BGW, horizon + 200, SEA if not night else '#10204A', grad=0.2); L.tag('Apia harbour'); L.rect(0, horizon + 200, BGW, BGH, SAND if not night else '#5A5A4A', grad=0.2); L.tag('waterfront')
    L.rect(560, horizon - 200, 700, horizon + 10, '#F2F2EE' if not night else '#8A8A8A'); L.poly([(540, horizon - 200), (630, horizon - 320), (720, horizon - 200)], '#C9302C', smooth=False); L.tag('church tower')
    return L
def village_mid(name, y=300, lit=False):
    m = new_layer(1300, 900, name); fale(m, 60, y + 420, 320, 260, lit); fale(m, 860, y + 450, 300, 240, lit); palm(m, 520, y + 500, 520, rng, 0.12)
    m.rect(400, y + 330, 700, y + 470, '#E8DCC0', grad=0.2); m.rect(420, y + 350, 520, y + 420, '#FFD88A' if lit else '#3A4A5A'); m.tag('corner shop')
    for t in ('open fale', 'palm', 'outrigger canoe', 'frangipani tree', 'stone path', 'bus', 'pigs', 'chickens'): m.tag(t)
    m.poly([(700, y + 560), (1000, y + 550), (980, y + 580), (720, y + 585)], '#8A5A3A', smooth=False); m.rect(150, y + 520, 330, y + 580, '#E8B83A', grad=0.2); return m
def sand_fg(name='fg'):
    g = new_layer(1300, 500, name); [g.ellipse(60 + k * 140, 470, 140, 60, SAND, grad=0.25, light=(0, -1)) for k in range(10)]; g.stroke([(1150, 480), (1180, 220), (1260, 140)], PALM2, 18, 4); g.stroke([(140, 480), (110, 240)], PALM, 14, 3)
    g.tag('sand, left'); g.tag('palm frond'); return g

def bust_shot(sid, exprs, look, bg, mid, title, mouth=None):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    s.layer('bg', bg, 'BG', 0.3, BGP, blur=4)
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}'); sina(L, 500, 480, 440, expr=e, blink=1.0 if k == 1 else 0, look=look, mouth=(mouth if e == 'talk' else None)); fr.append(L)
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (20, 560), ['Sina, a shopkeeper'], schedule=[[0, 0], [D[sid] * 0.4, 1], [D[sid] * 0.46, 0], [D[sid] * 0.65, 2]])
    s.layer('mid', mid, 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#E84A5A', alpha=0.85); g.tag('hibiscus, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='shafts', x=900, angle=-14, count=3, color='#FFF2C8', opacity=0.3)]
    return s
def counter_mid(cal=True):
    m = new_layer(1300, 800, 'counter'); m.rect(0, 150, 1300, 800, '#8A5A3A', grad=0.2, streak=0.1)
    if cal: calendar(m, 820, 0, 360, 300, missing=False)
    for t in ('shop counter', 'jar of sweets', 'coconut', 'radio', 'cash tin', 'wall calendar'): m.tag(t)
    m.ellipse(200, 160, 70, 70, '#7A5A3A', grad=0.3); m.rect(400, 80, 520, 160, '#E8E2D6', alpha=0.7); m.rect(600, 100, 720, 160, '#3A3A3E'); return m

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 'Thursday night')
    s.layer('bg', apia_bg(night=True), 'BG', 0.3, BGP)
    s.layer('village', village_mid('village', lit=True), 'MID', 0.7, (-110, 1000))
    h = new_layer(400, 500, 'walker'); person(h, 200, 480, 380, '#2E8A8A', skin='#B87A54', hair='#1A1210'); h.tag('Sina heading home'); s.layer('walker', h, 'HERO', 0.85, (360, 1200), path=[[0, 300, 1200], [D['s01'], 420, 1210]], bob=[3, 2.0])
    s.layer('fg', sand_fg(), 'FG', 1.35, (-120, 1420), blur=3)
    s.atmo = [dict(kind='haze', y=1150, height=300, color='#2E3A6A', opacity=0.3), dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFE6A0', opacity=0.3)]; s.save()

if want('s02'): bust_shot('s02', ('smile', 'neutral', 'smile'), (1, 0.4), apia_bg(night=True), counter_mid(), 'Off to bed').save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('crane_up', D['s03'], 1.2), 'Saturday morning')
    s.layer('bg', apia_bg(dawn=True), 'BG', 0.3, BGP)
    s.layer('village', village_mid('village'), 'MID', 0.7, (-110, 1000))
    h = new_layer(600, 400, 'people'); crowd(h, rng, 4, 60, 540, 380, 260, palette=('#2E8A8A', '#E8B83A', '#C9302C', '#F2F2EE')); h.tag('villagers out early'); s.layer('people', h, 'HERO', 0.85, (240, 1300))
    s.layer('fg', sand_fg(), 'FG', 1.35, (-120, 1420), blur=3)
    s.atmo = [dict(kind='birds', count=4, y=500), dict(kind='haze', y=1100, height=300, color='#FFE2B0', opacity=0.3)]; s.save()

if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.6), 'A missing Friday')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#E8DCC0', grad=0.3, light=(1, -1), streak=0.06); b.tag('shop wall'); b.tag('wooden planks'); b.tag('nail'); s.layer('bg', b, 'BG', 0.3, BGP, blur=2)
    h = new_layer(1000, 900, 'cal'); calendar(h, 80, 60, 840, 780); h.tag('December 2011 calendar, one day crossed out'); s.layer('cal', h, 'HERO', 0.8, (40, 500))
    m = new_layer(1300, 600, 'shelf'); m.rect(0, 200, 1300, 260, '#7A5A3A'); [m.rect(80 + k * 200, 60, 200 + k * 200, 200, ['#E8B83A', '#2E8A8A', '#C9302C'][k % 3], grad=0.2) for k in range(6)]
    for t in ('shelf', 'tins', 'rice bags', 'string of shells', 'flower lei', 'pencil'): m.tag(t)
    s.layer('shelf', m, 'MID', 0.9, (-110, 1400))
    g = new_layer(1300, 500, 'fg'); g.ellipse(150, 260, 230, 160, '#E84A5A', alpha=0.85); g.tag('hibiscus, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.35), dict(kind='shafts', x=900, angle=-14, count=3, color='#FFF2C8', opacity=0.3)]; s.save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.2), 'Across the line')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, BGH, '#0A1030', rough=0); [b.ellipse(rng.uniform(0, BGW), rng.uniform(0, BGH), 2.5, 2.5, '#FFFFFF') for _ in range(120)]; b.tag('space'); b.tag('stars'); b.tag('moon'); b.ellipse(150, 300, 60, 60, '#E8E2D6'); b.tag('sun glow'); b.glow(1200, 200, 300, '#FFF2C8', 0.4); b.glow(700, 1100, 420, '#5A3A9A', 0.35); b.ellipse(700, 1100, 160, 60, '#7A5AB8'); b.tag('nebula'); b.ellipse(450, 700, 40, 14, '#C8B8F0'); b.tag('distant galaxy')
    s.layer('bg', b, 'BG', 0.3, BGP)
    fr = []
    for k, sh in enumerate((0.0, 0.5, 1.0)):
        L = new_layer(1100, 1100, f'gl{k}'); globe(L, 550, 550, 500, rng, sh); fr.append(L)
    s.frames(['gl0', 'gl1', 'gl2'], fr, 'HERO', 0.7, (-10, 400), ['Pacific globe with the date line'], schedule=[[0, 0], [D['s05'] * 0.4, 1], [D['s05'] * 0.7, 2]])
    m = new_layer(1300, 1300, 'labels'); m.ellipse(650, 650, 620, 620, '#8AC8F0', alpha=0.15); m.tag('atmosphere glow')
    for t in ('Australia', 'New Zealand', 'Samoa dot', 'Hawaii', 'clouds', 'ocean currents', 'equator'): m.tag(t)
    [m.ellipse(rng.uniform(200, 1100), rng.uniform(200, 1100), 80, 24, '#FFFFFF', alpha=0.6) for _ in range(6)]; s.layer('labels', m, 'MID', 0.7, (-110, 300))
    g = new_layer(1300, 2200, 'fg'); g.ellipse(0, 1800, 300, 500, '#1E2A4A', alpha=0.9); g.ellipse(1300, 300, 300, 500, '#1E2A4A', alpha=0.9); g.tag('dark vignette, left'); g.tag('dark vignette, right'); s.layer('fg', g, 'FG', 1.3, (-120, -140), blur=8)
    s.atmo = [dict(kind='dust', count=30, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.3), dict(kind='haze', y=1500, height=400, color='#2E4A8A', opacity=0.2)]; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('track', D['s06'], 0.3), 'Trading partners')
    s.layer('bg', apia_bg(), 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'port'); [m.rect(80 + (k % 5) * 160, 400 - (k // 5) * 70, 220 + (k % 5) * 160, 460 - (k // 5) * 70, ['#C9302C', '#2E6AB0', '#E8B83A', '#4A8A3A'][k % 4], grad=0.2) for k in range(10)]
    m.stroke([(1000, 470), (1000, 100), (1250, 100)], '#E8B83A', 16, smooth=False); m.rect(0, 470, 1300, 520, '#8A8E92')
    for t in ('shipping containers', 'port crane', 'wharf', 'forklift', 'trucks', 'bollards', 'cargo nets', 'flags'): m.tag(t)
    s.layer('port', m, 'MID', 0.7, (-110, 900))
    h = new_layer(800, 400, 'ship'); h.poly([(0, 260), (760, 250), (700, 360), (60, 360)], '#3A4A5A', smooth=False); [h.rect(100 + k * 100, 190, 190 + k * 100, 250, ['#C9302C', '#2E6AB0', '#E8B83A'][k % 3]) for k in range(6)]; h.rect(620, 120, 720, 250, '#F2F2EE')
    h.tag('a cargo ship to Australia'); s.layer('ship', h, 'HERO', 0.75, (140, 1150), path=[[0, 140, 1150], [D['s06'], 220, 1150]])
    s.layer('fg', sand_fg(), 'FG', 1.35, (-120, 1420), blur=3)
    s.atmo = [dict(kind='birds', count=4, y=500), dict(kind='haze', y=1100, height=300, color='#D8EEF8', opacity=0.3)]; s.save()

if want('s07'):
    s = bust_shot('s07', ('talk', 'smile', 'talk'), (1, 0.1), apia_bg(), counter_mid(False), 'A day behind', mouth='A')
    s.save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('push', D['s08'], 1.2), '1892')
    b = new_layer(BGW, BGH, 'bg'); b.rect(0, 0, BGW, 1150, '#E8D8B0', grad=0.4, light=(0, 1), rough=0); b.tag('sepia sky'); [b.ellipse(x, y, 140, 40, '#F2E6C8') for x, y in ((300, 380), (800, 300), (1100, 520))]; b.tag('clouds'); b.poly([(0, 1150), (300, 900), (700, 950), (BGW, 880), (BGW, 1170), (0, 1170)], '#8A7A5A'); b.tag('hills')
    b.rect(0, 1150, BGW, BGH, '#9A8A6A', grad=0.2); b.tag('harbour'); b.tag('old jetty'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 900, 'harbour'); [m.stroke([(x, 900), (x, 600)], '#5A4A3A', 12, smooth=False) for x in range(60, 1300, 140)]; m.rect(0, 600, 1300, 640, '#6E5A44')
    for t in ('wooden pier', 'barrels', 'crates', 'traders', 'rowing boats', 'flags', 'bunting', 'warehouse'): m.tag(t)
    crowd(m, rng, 6, 100, 1200, 600, 180, palette=('#F2ECDC', '#5A4A3A', '#2E3A5A')); s.layer('harbour', m, 'MID', 0.7, (-110, 900))
    h = new_layer(900, 600, 'ships'); ship(h, 250, 560, 420); ship(h, 650, 540, 360); h.tag('trading ships, 1892'); s.layer('ships', h, 'HERO', 0.7, (40, 700))
    g = new_layer(1300, 500, 'fg'); [g.ellipse(80 + k * 1100, 400, 240, 160, '#5A4A3A') for k in (0, 1)]; g.tag('barrels, left'); g.tag('rope coil, right'); s.layer('fg', g, 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1080, 1920], color='#F2E2C0', opacity=0.35), dict(kind='birds', count=3, y=400)]; s.grade = {'saturation': 0.6, 'contrast': 1.04}; s.save()

if want('s09'):
    m = new_layer(1300, 800, 'counter2'); m.rect(0, 150, 1300, 800, '#8A5A3A', grad=0.2, streak=0.1); calendar(m, 760, 0, 420, 340)
    for t in ('shop counter', 'wall calendar', 'coconut', 'radio', 'cash tin', 'shell lei'): m.tag(t)
    bust_shot('s09', ('smile', 'smile', 'talk'), (1, 0.3), apia_bg(dawn=True), m, 'It simply does not exist', mouth='A').save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
