import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *; from props import hand, LINE, books, newspaper
import numpy as np, json
rng = np.random.default_rng(909)
W, H = 2300, 1250
def can(L, x, y, s=1.0): L.rect(x, y, x + 50 * s, y + 90 * s, '#B8322B', grad=0.3, light=(1, 0)); L.ellipse(x + 25 * s, y, 25 * s, 7 * s, '#C9C0B8')
def save_frames(s, nm, Ls):
    for k, L in enumerate(Ls): (L.save(f'{s.dir}/{nm}{k}.ops.json') if MODE == 'ops' else paint.layer_png(L, f'{s.dir}/{nm}{k}.png'))
    return [f'{nm}{k}.png' for k in range(len(Ls))]

# 9.1 2025 annual meeting: Warren announces he will step down (dramatized staging)
s = Shot('s9_1', 12.0, 'medium', cam('locked', 12.0), 'May 2025: the announcement  [Dramatized]')
s.layers.append(dict(src='../s8_2/bg.png', layer='BG', depth=0.3, pos=[-190, -100], objects=['big screen (blank)', 'stage lights', 'curtains', 'flower arrangements']))
Ls = []
for k, (e, m) in enumerate([('talk', None), ('neutral', 'M')]):
    L = new_layer(1300, 1400, f'w{k}'); bust(L, 600, 430, 560, 'elder', expr=e, look=(1, 0.1), mouth=m); Ls.append(L)
fr = save_frames(s, 'warren', Ls)
s.layers.append(dict(src=fr[0], frames=fr, layer='HERO', depth=0.9, pos=[420, -60], schedule=[[0, 0], [0.8, 1], [1.2, 0], [2.0, 1], [2.4, 0], [3.4, 1], [4.0, 0], [5.0, 1], [7.0, 0], [7.6, 1], [8.2, 0], [9.0, 1]], blinks=[2.5, 6.5, 10.0], objects=['elderly Warren at the microphone']))
tb = new_layer(1920, 420, 'table'); tb.rect(-60, 60, 1980, 420, '#2E2A30', grad=0.15); tb.rect(-60, 50, 1980, 70, '#4A4650'); can(tb, 1100, -40); tb.rect(700, -140, 720, 50, '#1E1E22'); tb.ellipse(710, -150, 26, 30, '#3A3A3E'); tb.rect(1300, 0, 1500, 50, '#F2EDE0'); tb.rect(1550, 0, 1750, 50, '#E9C86A')
s.layer('table', tb, 'MID', 1.0, (0, 760), ['stage table', 'microphone', 'red soda can (no logo)', 'notes', 'box of peanut brittle', 'name card (blank)'])
au = new_layer(W, 600, 'audience'); [au.ellipse(x, 420 + (x % 3) * 20, 80, 110, '#14161C') for x in range(0, W, 140)]; [au.ellipse(x + 20, 300 + (x % 2) * 30, 20, 26, '#14161C') for x in range(60, W, 420)]
s.layer('audience', au, 'FG', 1.4, (-190, 560), ['audience silhouettes, some standing'], blur=3)
s.atmo = [dict(kind='shafts', x=900, angle=0, count=3, color='#FFF6D0', opacity=0.45), dict(kind='haze', y=200, height=500, color='#8EA8C8', opacity=0.1)]
s.grade = {'contrast': 1.06}; s.vignette = 0.4
s.save()

# 9.2 Newspaper on the desk (headline lettered in edit)
s = Shot('s9_2', 10.0, 'close', cam('drift', 10.0), 'Headline: Abel succeeds Buffett (lettered in edit)')
dk = new_layer(W, H, 'desk'); dk.rect(0, 0, W, H, '#5A3A22', grad=0.25, streak=0.08, rough=0); dk.tag('desk wood')
s.layer('desk', dk, 'BG', 0.4, (-190, -100), blur=2)
np_ = new_layer(W, H, 'paper'); np_.poly([(500, 120), (1700, 160), (1660, 1080), (460, 1040)], '#ECE4D0', smooth=False, grad=0.1)
np_.rect(560, 220, 1620, 260, '#3A3A3A', alpha=0.15); np_.rect(560, 420, 1100, 760, '#B8B0A0', grad=0.2)
[np_.stroke([(1140, 440 + r * 36), (1600, 445 + r * 36)], '#8A8274', 3, smooth=False) for r in range(9)]; [np_.stroke([(580, 800 + r * 36), (1580, 810 + r * 36)], '#8A8274', 3, smooth=False) for r in range(6)]
s.layer('paper', np_, 'HERO', 0.95, (-190, -100), ['newspaper (headline added in edit)'])
md = new_layer(W, H, 'props'); md.ellipse(1900, 300, 130, 130, '#F2EDE0'); md.ellipse(1900, 300, 90, 90, '#5A3A22'); md.tag('coffee cup'); md.stroke([(200, 800), (420, 900)], '#1E1E22', 16, 8); md.tag('pen'); md.ellipse(300, 300, 120, 50, '#2E2A2A', alpha=0.9); md.tag('reading glasses')
s.layer('props', md, 'MID', 1.05, (-190, -100), ['coffee cup', 'pen', 'reading glasses'], blur=2)
s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1920, 1080], color='#FFF0D0', opacity=0.35)]
s.save()

# 9.3 Office at sunset: Warren at the window, Greg Abel at the door (distant)
s = Shot('s9_3', 13.0, 'medium', cam('push', 13.0, 0.8), 'Passing the torch')
bg = new_layer(W, H, 'office'); bg.rect(0, 0, W, H, '#8A6E58', grad=0.25, light=(1, -1), rough=0)
window(bg, 1100, 120, 2100, 780, '#F2A868'); [building(bg, 1120 + k * 160, 780, 130, 200 + (k * 61) % 260, '#6E5A5A', win='#FFD890', rng=rng, cornice=False) for k in range(6)]; bg.tag('sunset window'); bg.tag('Omaha skyline')
bg.rect(150, 200, 450, 900, '#4A3020'); bg.rect(180, 230, 420, 880, '#3A2416'); bg.tag('open door'); bg.tag('framed newspaper clippings'); [bg.rect(550 + k * 160, 250, 680 + k * 160, 400, '#C9A86A') for k in range(3)]; bg.rect(0, 900, W, H, '#5A4436', rough=0); bg.tag('carpet')
s.layer('bg', bg, 'BG', 0.3, (-190, -100))
ab = new_layer(400, 800, 'abel'); person(ab, 200, 780, 640, '#2E3440', skin=AGE['abel']['skin'], hair=AGE['abel']['hair'])
s.layer('abel', ab, 'MID', 0.32, (0, 120), ['Greg Abel at the door (distant)'])
mid = new_layer(W, H, 'mid'); mid.rect(500, 820, 1100, 880, '#4A3020'); mid.rect(520, 880, 560, 1050, '#3A2416'); mid.rect(1040, 880, 1080, 1050, '#3A2416'); mid.tag('desk'); stack(mid, 600, 820, 220, 5, cols=('#2E4A52', '#7A2E2A', '#E9E2D2')); mid.tag('annual reports'); mid.tag('telephone'); mid.rect(900, 780, 1000, 820, '#1E1E22'); mid.tag('desk lamp'); mid.tag('coat stand'); mid.rect(1000, 500, 1020, 900, '#3A2416')
s.layer('mid', mid, 'MID', 0.7, (-190, -100))
war = new_layer(1100, 1400, 'warren'); bust(war, 520, 420, 440, 'elder', expr='smile', look=(1, -0.2))
s.layer('warren', war, 'HERO', 0.9, (900, 200), ['elderly Warren at the window'], blinks=[2.5, 7.0, 11.0])
fg = new_layer(500, 1100, 'plant'); [fg.ellipse(250 + 160 * np.cos(a), 400 + 160 * np.sin(a), 120, 50, '#3E5A3A') for a in np.linspace(0, 6.2, 10)]; fg.rect(150, 700, 350, 1100, '#6E4E36')
s.layer('plant', fg, 'FG', 1.45, (1800, 350), ['potted plant'], blur=5)
s.atmo = [dict(kind='shafts', x=1500, angle=-20, count=4, color='#FFC890', opacity=0.6), dict(kind='dust', count=60, box=[700, 100, 1900, 900], color='#FFD890', opacity=0.45)]
s.grade = {'contrast': 1.05}; s.vignette = 0.38
s.save()

# 9.4 Empty chair, books and reading glasses on the desk
s = Shot('s9_4', 13.0, 'medium', [[0, 960, 540, 1.0], [13, 960, 540, 1.03]], 'The empty chair')
s.layers.append(dict(src='../s9_3/bg.png', layer='BG', depth=0.3, pos=[-190, -100], objects=['sunset window', 'Omaha skyline', 'framed newspaper clippings', 'carpet', 'door']))
ch = new_layer(900, 1100, 'chair'); ch.rect(150, 100, 750, 700, '#6E2E2A', grad=0.3, light=(1, -1)); ch.rect(100, 600, 800, 760, '#5A2420', grad=0.2); ch.rect(140, 760, 180, 1100, '#2E2420'); ch.rect(720, 760, 760, 1100, '#2E2420')
s.layer('chair', ch, 'HERO', 0.8, (500, 120), ['empty leather chair'])
dk = new_layer(1920, 420, 'desk'); desk(dk, 80, '#4A3020'); books(dk, 200, 90, 700, 140, rng); dk.ellipse(1100, 60, 70, 28, '#2E2A2A', alpha=0.9); dk.ellipse(1220, 60, 70, 28, '#2E2A2A', alpha=0.9); dk.stroke([(1170, 60), (1150, 60)], '#2E2A2A', 6)
can(dk, 1500, 0); newspaper(dk, [(1300, 100), (1600, 90), (1620, 200), (1280, 210)], rng)
s.layer('desk', dk, 'MID', 1.0, (0, 860), ['desk', 'stack of books', 'reading glasses', 'red soda can (no logo)', 'folded newspaper', 'annual report'])
s.layers.append(dict(src='../t2/lamp.png', layer='FG', depth=1.25, pos=[-170, -150], blur=3, objects=['desk lamp']))
s.atmo = [dict(kind='shafts', x=1500, angle=-20, count=4, color='#FFC890', opacity=0.55), dict(kind='dust', count=70, box=[300, 100, 1900, 900], color='#FFD890', opacity=0.45)]
s.grade = {'contrast': 1.05}; s.vignette = 0.42
s.save()

# 9.5 Omaha skyline at sunset, lights coming on
s = Shot('s9_5', 14.0, 'wide', cam('pan', 14.0, 1.0), 'Omaha at dusk')
bg = new_layer(W, H, 'sky'); sky(bg, '#4E4A7A', '#F2A868'); clouds(bg, rng, 6, 80, 320, col='#E88A70', alpha=0.5); bg.ellipse(1600, 640, 120, 120, '#FFD890', alpha=0.8); bg.tag('setting sun'); bg.tag('far plains'); bg.tag('evening clouds'); bg.tag('first stars'); bg.tag('distant hills')
s.layer('bg', bg, 'BG', 0.25, (-190, -110))
Ls = []
for lit in (0.0, 0.8):
    L = new_layer(W, H, 'city')
    for i in range(12): building(L, i * 195, 900, 170, 260 + (i * 97) % 420, ['#4A4658', '#5A5068', '#3E3A4E'][i % 3], win='#FFD890' if lit else '#6E6A80', rng=rng, cornice=False, lit=lit)
    L.tag('office towers'); L.tag('bank tower'); L.tag('church spire'); L.tag('bridge over the river'); L.stroke([(0, 960), (W, 940)], '#3E3A4E', 20); L.rect(0, 900, W, H, '#2E2A3A', rough=0); L.tag('river'); L.tag('streets'); L.tag('water tower'); L.tag('rail yard')
    Ls.append(L)
fr = save_frames(s, 'city', Ls)
s.layers.append(dict(src=fr[0], frames=fr, layer='MID', depth=0.6, pos=[-190, -80], schedule=[[0, 0], [7, 1]], objects=['office towers', 'bank tower', 'church spire', 'bridge over the river', 'river', 'streets', 'water tower', 'rail yard']))
hr = new_layer(1000, 600, 'car'); car(hr, 200, 560, 500, '#2E2A30', era=2000); hr.ellipse(720, 500, 40, 20, '#FFF6D0')
s.layer('car', hr, 'HERO', 0.8, (-200, 560), ['car heading home, headlights on'], path=[[0, -200, 560], [14, 900, 560]])
tr = new_layer(700, 1300, 'tree'); tree(tr, 350, 1280, 1100, '#2E3A2E')
s.layer('tree', tr, 'FG', 1.5, (-400, -100), ['tree silhouette'], blur=4, sway=[0.6, 5])
fn = new_layer(W, 400, 'rail'); fn.rect(0, 150, W, 180, '#1E1C22'); [fn.rect(x, 150, x + 16, 400, '#1E1C22') for x in range(0, W, 120)]
s.layer('rail', fn, 'FG', 1.5, (-190, 860), ['overlook railing'], blur=4)
s.atmo = [dict(kind='birds', count=6, y=250), dict(kind='haze', y=600, height=400, color='#F2A868', opacity=0.18)]
s.grade = {'contrast': 1.05}
s.save()

# 9.6 The walk through time: child -> teen -> young -> middle -> elder along the 1940 street
t1 = json.load(open('/home/user/b2d/shots/t1/shot.json'))
s = Shot('s9_6', 13.0, 'wide', cam('track', 13.0, 0.8), 'A lifetime in one walk')
for l in t1['layers']:
    if l['layer'] in ('BG', 'MID') and 'kid' not in l['src'] and 'hero' not in l['src']:
        l = json.loads(json.dumps(l)); l['src'] = '../t1/' + l['src']; s.layers.append(l)
Ls = []
for age in ('child', 'teen', 'young', 'middle', 'elder'):
    L = new_layer(900, 1100, f'w_{age}'); bust(L, 450, 360, 300 if age == 'child' else 340, age, expr='smile', look=(1, 0)); Ls.append(L)
fr = save_frames(s, 'walk', Ls)
s.layers.append(dict(src=fr[0], frames=fr, layer='HERO', depth=0.9, pos=[200, 200], path=[[0, 200, 200], [13, 1100, 200]], schedule=[[0, 0], [2.6, 1], [5.2, 2], [7.8, 3], [10.4, 4]], blinks=[1.5, 4.0, 6.5, 9.0, 11.5], bob=[6, 2.2], objects=['Warren walking through the decades']))
hd = new_layer(W + 600, 500, 'hedge'); [hd.ellipse(x, 260 + 40 * np.sin(x / 90), 150, 150, '#4E6040') for x in range(0, W + 600, 110)]; hd.rect(0, 300, W + 600, 500, '#4E6040')
s.layer('hedge', hd, 'FG', 1.35, (-400, 760), ['garden hedge'], blur=2.5)
s.layers.append(dict(src='../t1/lamp.png', layer='FG', depth=1.5, pos=[1400, -100], blur=4, objects=['lamp post']))
s.atmo = [dict(kind='leaves', count=16, color='#C87A3A', drift=200, life=6), dict(kind='shafts', x=1700, angle=30, count=4, color='#FFD9A0', opacity=0.6), dict(kind='haze', y=700, height=300, color='#F6D0A0', opacity=0.12)]
s.save()

# 9.7 Title on painted paper (text set in edit)
s = Shot('s9_7', 5.0, 'close', cam('push', 5.0, 0.4), 'Warren Buffett · 1930–2026 (title in edit)')
pp = new_layer(W, H, 'paper'); pp.rect(0, 0, W, H, '#EFE6D2', grad=0.2, rough=0); [pp.ellipse(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(80, 300), rng.uniform(40, 160), '#E2D6BC', alpha=0.35) for _ in range(30)]; pp.tag('painted paper')
s.layer('paper', pp, 'BG', 0.4, (-190, -100))
fr2 = new_layer(W, H, 'frame'); fr2.rect(560, 380, 1740, 820, '#F6F0E2', grad=0.1); fr2.stroke([(600, 860), (1700, 860)], '#6E4E36', 4, smooth=False)
s.layer('frame', fr2, 'HERO', 0.8, (-190, -100), ['title card panel (type set in edit)'])
md = new_layer(W, H, 'props'); md.ellipse(300, 1050, 120, 60, '#C8963A', alpha=0.85); md.tag('pressed autumn leaf'); md.stroke([(1800, 1000), (2100, 900)], '#1E1E22', 14, 6); md.tag('fountain pen'); md.ellipse(2000, 250, 70, 30, '#2E2A2A', alpha=0.8); md.tag('reading glasses')
s.layer('props', md, 'MID', 0.9, (-190, -100), ['pressed autumn leaf', 'fountain pen', 'reading glasses'], blur=1.5)
s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1920, 1080], color='#FFF6E0', opacity=0.35)]
s.vignette = 0.45
s.save()
print('scene 9 ok')
