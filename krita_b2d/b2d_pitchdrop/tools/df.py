"""Pitch drop Short (3 Jan): 11 shots, Buffett method."""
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
P = os.environ.get('DPROJ', '/home/user/dproj')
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
rng = np.random.default_rng(1927)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY

from pitch2 import *

def lab_bg(name='bg', era=1927):
    b = new_layer(BGW, BGH, name); b.rect(0, 0, BGW, BGH, '#C9B894' if era < 1980 else '#B8C0B8', grad=0.3, light=(1, -1), streak=0.06); b.tag('lab wall')
    chalkboard(b, 120, 500, 820, 1000, rng); b.tag('chalkboard with a funnel sketch')
    b.rect(940, 380, 1240, 1000, '#C9D8E4', grad=0.3); b.stroke([(1090, 380), (1090, 1000)], WOOD2, 10, smooth=False); b.stroke([(940, 690), (1240, 690)], WOOD2, 10, smooth=False); b.tag('tall window')
    b.glow(1090, 600, 300, '#FFF2C8', 0.4); b.tag('window light'); clock(b, 980, 250, 80); b.tag('wall clock')
    b.rect(0, 1150, BGW, 1200, WOOD2); b.tag('dado rail'); return b
def shelf_mid(name, y=300):
    m = new_layer(1300, 900, name); m.rect(0, y + 500, 1300, y + 900, WOOD, grad=0.2, streak=0.12)
    m.rect(60, y + 380, 200, y + 500, GLASS, alpha=0.6); m.rect(240, y + 300, 300, y + 500, GLASS, alpha=0.6); m.ellipse(400, y + 460, 60, 40, '#B8D8E4', alpha=0.7); m.rect(1000, y + 330, 1220, y + 500, '#3A5A4A', grad=0.2)
    books(m, 1000, y + 330, 1220, 160, rng); m.stroke([(800, y + 500), (860, y + 360)], '#8A8A8A', 8); m.ellipse(860, y + 350, 30, 30, '#C9A24A')
    for t in ('flasks', 'test tube', 'retort', 'microscope', 'books', 'brass weights', 'notebook', 'bunsen burner'): m.tag(t)
    m.rect(500, y + 470, 700, y + 500, '#F2ECDC'); return m
def bench_fg(name='fg'):
    g = new_layer(1300, 500, name); g.rect(-40, 260, 420, 500, WOOD, grad=0.2, streak=0.15); g.rect(900, 280, 1340, 500, WOOD, grad=0.2, streak=0.15); g.ellipse(200, 250, 70, 30, '#B8D8E4', alpha=0.7)
    g.tag('bench corner, left'); g.tag('bench corner, right'); return g
ATMO_L = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF4DC', opacity=0.4), dict(kind='shafts', x=900, angle=-14, count=3, color='#FFF2C8', opacity=0.3)]

def bust_shot(sid, who, exprs, look, bg, mid_fn, title, mouth=None, kw=None):
    s = Shot(sid, D[sid], 'medium', cam('push', D[sid], 1.2), title)
    s.layer('bg', bg, 'BG', 0.3, BGP, blur=4)
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'ch{k}'); who(L, 500, 480, 440, expr=e, blink=1.0 if k == 1 else 0, look=look, mouth=(mouth if e == 'talk' else None), **(kw or {})); fr.append(L)
    s.frames([f'ch{k}' for k in range(len(fr))], fr, 'HERO', 0.75, (20, 560), ['the character'], schedule=[[0, 0], [D[sid] * 0.4, 1], [D[sid] * 0.46, 0], [D[sid] * 0.65, 2]])
    s.layer('mid', mid_fn(), 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#3A2E26', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = ATMO_L
    return s
def pour_mid():
    m = new_layer(1300, 800, 'pour'); m.rect(0, 250, 1300, 800, WOOD, grad=0.2, streak=0.12); belljar(m, 900, 520, 360, drop=0.0, drops=1)
    m.rect(200, 200, 360, 330, '#6A6A70', grad=0.2); m.stroke([(360, 220), (600, 160)], PITCH, 30, 10); m.ellipse(280, 190, 60, 20, '#8A8A8A', alpha=0.4)
    for t in ('pot of hot pitch', 'glass funnel', 'stand', 'steam', 'thermometer', 'bench'): m.tag(t)
    m.stroke([(600, 300), (620, 520)], '#C9302C', 6); return m
def watch_mid():
    m = new_layer(1300, 800, 'watch'); m.rect(0, 250, 1300, 800, WOOD, grad=0.2, streak=0.12); belljar(m, 950, 600, 420, drop=0.95)
    m.ellipse(300, 330, 70, 30, '#F2F2EE'); m.ellipse(300, 310, 50, 20, '#8A5A3A'); m.rect(450, 300, 640, 420, '#F2ECDC')
    for t in ('the bell jar', 'teacup', 'logbook', 'pencil', 'reading lamp', 'desk'): m.tag(t)
    m.stroke([(480, 340), (600, 340)], '#8A8478', 3); return m
def jar_mid():
    m = new_layer(1300, 800, 'jar'); m.rect(0, 300, 1300, 800, WOOD, grad=0.2, streak=0.12); m.rect(100, 120, 360, 300, '#3A3A40', grad=0.2); m.rect(130, 150, 330, 270, '#6A8A9A'); m.tag('webcam monitor')
    camera(m, 1060, 300, 240); m.tag('webcam'); for_tags = ('display cabinet', 'logbook', 'brass plaque, no words', 'cables'); [m.tag(t) for t in for_tags]
    m.rect(500, 330, 800, 400, '#C9A24A', grad=0.2); return m

if want('s01'):
    s = Shot('s01', D['s01'], 'wide', [[0, 540, 1000, 1.0], [D['s01'], 540, 1030, 1.1]], 'Brisbane, 1927')
    s.layer('bg', lab_bg(), 'BG', 0.3, BGP)
    s.layer('shelf', shelf_mid('shelf'), 'MID', 0.75, (-110, 800))
    h = new_layer(700, 900, 'jar'); belljar(h, 350, 880, 820, drop=0.0, drops=1, lit=True); h.tag('the funnel under its bell jar'); s.layer('jar', h, 'HERO', 0.85, (190, 900))
    s.layer('fg', bench_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_L; s.save()

if want('s02'): bust_shot('s02', prof, ('focus', 'focus', 'smile'), (0.7, 0.6), lab_bg(), pour_mid, 'The professor').save()

if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.3), 'Shatter it')
    s.layer('bg', lab_bg(), 'BG', 0.3, BGP, blur=3)
    s.layer('shelf', shelf_mid('shelf'), 'MID', 0.75, (-110, 800))
    h = new_layer(1000, 700, 'smash'); h.rect(0, 520, 1000, 700, WOOD, grad=0.2); h.poly([(380, 520), (420, 420), (560, 400), (640, 470), (620, 520)], PITCH, grad=0.3, light=(1, -1), smooth=False)
    for _ in range(14): x, y = rng.uniform(150, 850), rng.uniform(380, 515); h.poly([(x, y), (x + rng.uniform(15, 40), y - rng.uniform(5, 25)), (x + rng.uniform(10, 45), y + rng.uniform(5, 15))], PITCH_HI, smooth=False)
    hammer(h, 760, 160, 300, ang=2.3); h.tag('pitch shattered by a hammer'); s.layer('smash', h, 'HERO', 0.85, (40, 960))
    s.layer('fg', bench_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_L; s.save()

if want('s04'):
    s = Shot('s04', D['s04'], 'wide', cam('push', D['s04'], 1.6), 'The first drop')
    s.layer('bg', lab_bg(), 'BG', 0.3, BGP, blur=3)
    m = shelf_mid('shelf'); [m.rect(80 + k * 140, 120, 190 + k * 140, 260, '#F2ECDC', grad=0.1) for k in range(4)]; m.tag('calendar pages'); s.layer('shelf', m, 'MID', 0.75, (-110, 800))
    fr = []
    for k, dp in enumerate((0.4, 0.7, 1.0)):
        L = new_layer(700, 900, f'jar{k}'); belljar(L, 350, 880, 820, drop=dp, drops=1, lit=True); fr.append(L)
    s.frames([f'jar{k}' for k in range(3)], fr, 'HERO', 0.85, (190, 900), ['the first drop forming'], schedule=[[0, 0], [D['s04'] * 0.35, 1], [D['s04'] * 0.7, 2]])
    s.layer('fg', bench_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_L; s.save()

if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('track', D['s05'], 0.4), 'Thicker than water')
    s.layer('bg', lab_bg(), 'BG', 0.3, BGP, blur=3)
    s.layer('shelf', shelf_mid('shelf'), 'MID', 0.75, (-110, 800))
    h = new_layer(1000, 700, 'pour'); h.rect(0, 560, 1000, 700, WOOD, grad=0.2)
    h.rect(160, 300, 340, 560, GLASS, alpha=0.5); h.rect(170, 400, 330, 555, '#5AA8E0', alpha=0.8); h.stroke([(250, 60), (250, 400)], '#5AA8E0', 26, 18); [h.ellipse(250 + rng.uniform(-90, 90), 390 + rng.uniform(-40, 10), 10, 10, '#8AC8F0') for _ in range(10)]
    h.rect(640, 300, 820, 560, GLASS, alpha=0.5); h.rect(650, 470, 810, 555, PITCH); h.stroke([(730, 60), (730, 200)], PITCH, 30, 22); h.ellipse(730, 215, 24, 30, PITCH, grad=0.3, light=(1, -1))
    h.tag('water pours, pitch barely moves'); s.layer('pour', h, 'HERO', 0.85, (40, 920))
    s.layer('fg', bench_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_L; s.save()

if want('s06'):
    s = Shot('s06', D['s06'], 'wide', cam('crane_up', D['s06'], 1.2), 'Nine drops')
    b = lab_bg(era=1990); s.layer('bg', b, 'BG', 0.3, BGP, blur=3)
    m = new_layer(1300, 900, 'cabinet'); m.rect(100, 100, 1200, 820, WOOD, grad=0.2, streak=0.1); m.rect(140, 140, 1160, 780, GLASS, alpha=0.35); m.rect(100, 780, 1200, 900, WOOD2)
    for k, yr in enumerate(range(9)): m.ellipse(220 + k * 110, 720, 34, 22, PITCH, grad=0.3, light=(1, -1))
    for t in ('display cabinet', 'nine old drops', 'glass shelves', 'brass hinges', 'photographs', 'certificate frame', 'trophy', 'keys'): m.tag(t)
    m.rect(180, 200, 300, 330, '#D8C8A8'); m.rect(1000, 200, 1120, 330, '#D8C8A8'); s.layer('cabinet', m, 'MID', 0.75, (-110, 800))
    h = new_layer(700, 900, 'jar'); belljar(h, 350, 880, 820, drop=0.5, drops=9, lit=True); h.tag('the bell jar today'); s.layer('jar', h, 'HERO', 0.85, (190, 900))
    s.layer('fg', bench_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_L; s.save()

if want('s07'): bust_shot('s07', keeper, ('focus', 'focus', 'neutral'), (0.8, 0.5), lab_bg(era=1988), watch_mid, 'The keeper, 1988').save()

if want('s08'):
    s = Shot('s08', D['s08'], 'wide', cam('push', D['s08'], 1.2), 'Missed it')
    s.layer('bg', lab_bg(era=1988), 'BG', 0.3, BGP, blur=3)
    m = shelf_mid('shelf'); m.rect(700, 500, 960, 860, '#5A3A28', grad=0.2); m.rect(700, 380, 960, 520, '#7A4A30', grad=0.2); m.tag('empty chair'); s.layer('shelf', m, 'MID', 0.75, (-110, 800))
    h = new_layer(700, 900, 'jar'); belljar(h, 350, 880, 820, drop=0.05, drops=8, lit=True); h.ellipse(350, 770, 40, 16, PITCH); h.tag('a drop, just fallen'); s.layer('jar', h, 'HERO', 0.85, (100, 900))
    s.layer('fg', bench_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_L; s.save()

if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Camera failed')
    s.layer('bg', lab_bg(era=2000), 'BG', 0.3, BGP, blur=3)
    s.layer('shelf', shelf_mid('shelf'), 'MID', 0.75, (-110, 800))
    h = new_layer(1000, 900, 'cam'); camera(h, 260, 880, 600, broken=True); h.rect(560, 420, 960, 720, '#2A2A2E', grad=0.2); h.rect(590, 450, 930, 690, '#8A8A90')
    [h.stroke([(600, y), (920, y)], ['#E8E8E8', '#5A5A5E'][int(y) % 2], 4, alpha=0.8) for y in range(460, 690, 14)]; h.tag('the webcam, showing only static'); s.layer('cam', h, 'HERO', 0.85, (40, 920))
    s.layer('fg', bench_fg(), 'FG', 1.35, (-120, 1420), blur=4)
    s.atmo = ATMO_L; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'medium', cam('push', D['s10'], 1.4), 'Drop ten')
    s.layer('bg', lab_bg(era=2026), 'BG', 0.3, BGP, blur=4)
    h = new_layer(1000, 1300, 'jar'); belljar(h, 500, 1250, 1200, drop=0.8, drops=9, lit=True); h.tag('drop ten, forming'); s.layer('jar', h, 'HERO', 0.8, (20, 380))
    s.layer('mid', jar_mid(), 'MID', 0.9, (-110, 1350))
    g = new_layer(1300, 500, 'fg'); g.ellipse(1150, 260, 230, 160, '#3A2E26', alpha=0.9); g.tag('foreground shape, out of focus'); s.layer('fg', g, 'FG', 1.4, (-120, 1520), blur=7)
    s.atmo = ATMO_L; s.save()

if want('s11'):
    s = Shot('s11', D['s11'], 'wide', [[0, 540, 1030, 1.1], [D['s11'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + x for x in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
