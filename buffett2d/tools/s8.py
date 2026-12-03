import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *; from props import hand, LINE, books, newspaper
import numpy as np
rng = np.random.default_rng(808)
W, H = 2300, 1250
AGE['munger_old'] = {**AGE['munger'], 'hair': '#E2DED8', 'hair_hi': '#FFFFFF', 'brow': '#CFCAC2', 'skin': '#E8A88A'}
def can(L, x, y, s=1.0): L.rect(x, y, x + 50 * s, y + 90 * s, '#B8322B', grad=0.3, light=(1, 0)); L.ellipse(x + 25 * s, y, 25 * s, 7 * s, '#C9C0B8')

# 8.1 Annual meeting: crowds arrive in Omaha
s = Shot('s8_1', 12.0, 'wide', cam('crane_down', 12.0, 1.2), 'Woodstock for Capitalists')
bg = new_layer(W, H, 'city'); sky(bg, '#9EC0D8', '#F4E6C4'); clouds(bg, rng, 6, 60, 300)
for i in range(9): building(bg, i * 260, 760, 220, 260 + (i * 83) % 300, ['#B8B0A8', '#C9BCA4', '#9AA4A8'][i % 3], rng=rng, cornice=False)
bg.tag('Omaha skyline'); bg.tag('office towers'); bg.tag('bridge'); bg.stroke([(1600, 700), (2300, 690)], '#6E7A80', 14); bg.tag('river'); bg.tag('flags')
s.layer('bg', bg, 'BG', 0.3, (-190, -110))
mid = new_layer(W, H, 'arena'); mid.rect(300, 480, 2000, 900, '#C9CED0', grad=0.2, light=(1, -1)); mid.ellipse(1150, 480, 850, 110, '#B8C0C4'); mid.tag('arena')
for x in range(400, 1900, 300): mid.rect(x, 560, x + 220, 640, '#F2EDE0'); 
mid.tag('blank banners'); [mid.rect(x, 860, x + 300, 960, '#E9C86A', grad=0.2) for x in (100, 1800)]; mid.tag('buses'); mid.rect(0, 900, W, H, '#9A9A96', rough=0); mid.tag('plaza')
crowd(mid, rng, 26, 100, 2200, 1080, 200, palette=('#5E6E8A', '#C87A3A', '#3E4A5A', '#8E9A58', '#B8322B', '#E9DCC2'), tag='shareholders arriving'); mid.tag('lamp posts'); mid.tag('ticket line'); mid.tag('food stands')
s.layer('arena', mid, 'MID', 0.7, (-190, -100))
hr = new_layer(W, 600, 'crowdfront'); crowd(hr, rng, 10, 300, 2000, 560, 380, palette=('#3E4A5A', '#C87A3A', '#5E6E8A', '#B8322B'))
s.layer('crowdfront', hr, 'HERO', 0.95, (-190, 560), ['crowd of shareholders walking in'], path=[[0, -190, 560], [12, -60, 560]])
fl = new_layer(400, 1300, 'flag'); fl.rect(180, 0, 200, 1300, '#8A8A8E'); fl.poly([(200, 60), (400, 90), (390, 220), (200, 200)], '#3E5A7A')
s.layer('flag', fl, 'FG', 1.5, (1650, -120), ['flag pole'], blur=4)
tr = new_layer(700, 1300, 'tree'); tree(tr, 350, 1280, 1100, '#6E8048')
s.layer('tree', tr, 'FG', 1.5, (-400, -100), ['tree'], blur=4, sway=[0.6, 5])
s.atmo = [dict(kind='birds', count=6, y=200), dict(kind='haze', y=500, height=400, color='#F4E6C4', opacity=0.15), dict(kind='dust', count=40, box=[0, 400, 1920, 1000], color='#FFF0D0', opacity=0.35)]
s.save()

# 8.2 Warren and Charlie on stage (Q&A)
s = Shot('s8_2', 11.0, 'medium', cam('locked', 11.0), 'Warren and Charlie on stage')
bg = new_layer(W, H, 'stage'); bg.rect(0, 0, W, H, '#2E3A52', grad=0.3, rough=0); bg.rect(200, 80, 2100, 600, '#3E4E6A', grad=0.2); bg.tag('big screen (blank)'); [bg.ellipse(x, 30, 90, 30, '#FFF6D0', alpha=0.8) for x in range(200, W, 380)]; bg.tag('stage lights'); bg.tag('curtains'); bg.rect(0, 0, 160, H, '#5A2430'); bg.rect(W - 160, 0, W, H, '#5A2430'); bg.tag('flower arrangements')
s.layer('bg', bg, 'BG', 0.3, (-190, -100))
TALK = [[0, 1], [1.0, 0], [1.5, 1], [2.0, 0], [2.6, 1], [3.3, 0], [3.8, 1], [4.6, 0], [5.0, 1], [8.0, 0], [8.4, 1]]
for nm, age, pos, look, flip, sched in (('warren', 'elder', (220, 0), (1, 0.2), False, TALK), ('munger', 'munger_old', (1000, 0), (-1, 0.2), True, [[0, 1], [5.2, 0], [5.6, 1], [6.1, 0], [6.6, 1], [7.4, 0], [7.8, 1]])):
    names = []
    for k, (e, m) in enumerate([('talk', None), ('smile' if nm == 'warren' else 'neutral', 'M')]):
        L = new_layer(1100, 1300, f'{nm}{k}'); bust(L, 520, 420, 470, age, expr=e, look=look, flip=flip, mouth=m)
        n = f'{nm}{k}'; names.append(n); (L.save(f'{s.dir}/{n}.ops.json') if MODE == 'ops' else paint.layer_png(L, f'{s.dir}/{n}.png'))
    s.layers.append(dict(src=names[0] + '.png', frames=[n + '.png' for n in names], layer='HERO', depth=0.9, pos=list(pos), schedule=sched, blinks=[2.0, 6.0, 9.5], objects=['elderly Warren' if nm == 'warren' else 'elderly Charlie Munger']))
tb = new_layer(1920, 420, 'table'); tb.rect(-60, 60, 1980, 420, '#2E2A30', grad=0.15); tb.rect(-60, 50, 1980, 70, '#4A4650')
can(tb, 600, -40); can(tb, 680, -40); can(tb, 1300, -40); tb.rect(800, 0, 1000, 50, '#E9C86A', grad=0.2); tb.rect(810, 10, 990, 40, '#C8963A'); tb.rect(350, -100, 370, 50, '#1E1E22'); tb.ellipse(360, -110, 26, 30, '#3A3A3E'); tb.rect(1450, -100, 1470, 50, '#1E1E22'); tb.ellipse(1460, -110, 26, 30, '#3A3A3E')
tb.rect(1550, 0, 1750, 50, '#F2EDE0')
s.layer('table', tb, 'MID', 1.0, (0, 760), ['stage table', 'red soda cans (no logo)', 'box of peanut brittle', 'microphones', 'notes', 'water glass'])
au = new_layer(W, 500, 'audience'); [au.ellipse(x, 400 + (x % 3) * 20, 80, 110, '#14161C') for x in range(0, W, 140)]; au.tag('audience silhouettes')
s.layer('audience', au, 'FG', 1.4, (-190, 640), ['audience silhouettes'], blur=3)
s.atmo = [dict(kind='shafts', x=900, angle=0, count=3, color='#FFF6D0', opacity=0.45), dict(kind='haze', y=200, height=500, color='#8EA8C8', opacity=0.1)]
s.grade = {'contrast': 1.06}; s.vignette = 0.4
s.save()

# 8.3 The modest house he bought in 1958, at dusk
s = Shot('s8_3', 10.0, 'wide', cam('track', 10.0, 0.7), 'Still in the house he bought in 1958')
bg = new_layer(W, H, 'dusk'); sky(bg, '#4E5A7A', '#E9A878'); clouds(bg, rng, 4, 80, 260, col='#D88A70', alpha=0.5)
for i in range(5): house(bg, i * 480, 800, 380, 260, '#8A8090', rng=rng, lit=0.4, porch=False)
bg.tag('neighbour houses'); bg.tag('dusk sky'); bg.tag('evening star'); bg.ellipse(1900, 120, 6, 6, '#FFFFFF'); bg.tag('distant trees'); bg.tag('street lights')
s.layer('bg', bg, 'BG', 0.3, (-190, -110))
mid = new_layer(W, H, 'house'); house(mid, 700, 960, 800, 480, '#C9B8A0', roofcol='#4E3A30', rng=rng, lit=0.8, tag='the Buffett house (bought 1958)')
mid.ellipse(1050, 700, 24, 24, '#FFD890'); mid.tag('porch light'); [tree(mid, x, 980, 520, '#4E6040') for x in (300, 1800, 2200)]; mid.tag('trees'); mid.rect(0, 980, W, H, '#3E4A3E', rough=0); mid.tag('lawn')
car(mid, 1500, 1000, 380, '#6E6A66', era=2000, tag='parked car'); mid.tag('mailbox'); mid.rect(620, 900, 640, 990, '#3A2E26'); mid.rect(590, 880, 670, 910, '#2E3436'); mid.tag('basketball hoop'); mid.tag('sidewalk')
s.layer('house', mid, 'MID', 0.7, (-190, -100))
wd = new_layer(400, 400, 'window'); wd.rect(40, 40, 360, 300, '#FFD890', grad=0.3); person(wd, 200, 300, 220, '#3E4658', skin=AGE['elder']['skin'], hair=AGE['elder']['hair'])
s.layer('window', wd, 'HERO', 0.72, (820, 520), ['elderly Warren in the lit window'])
hd = new_layer(W, 500, 'hedge'); [hd.ellipse(x, 300 + 40 * np.sin(x), 160, 140, '#2E3E2E') for x in range(0, W, 120)]
s.layer('hedge', hd, 'FG', 1.45, (-190, 860), ['hedge'], blur=4)
fl = new_layer(300, 1300, 'pole'); fl.rect(120, 0, 170, 1300, '#2E2A2A')
s.layer('pole', fl, 'FG', 1.6, (1600, -100), ['street light pole'], blur=5)
s.atmo = [dict(kind='haze', y=500, height=400, color='#E9A878', opacity=0.15), dict(kind='dust', count=40, box=[600, 400, 1400, 900], color='#FFD890', opacity=0.4)]
s.grade = {'contrast': 1.04}; s.vignette = 0.4
s.save()

# 8.4 Breakfast: elderly Warren, burger and soda (humour beat)
s = Shot('s8_4', 10.0, 'medium', cam('locked', 10.0), 'Breakfast of a billionaire')
bg = new_layer(W, H, 'kitchen'); bg.rect(0, 0, W, H, '#E2D6BC', grad=0.25, light=(1, -1), rough=0)
window(bg, 1400, 120, 2000, 620, '#BFD6E0'); bg.tag('kitchen window'); bg.rect(100, 120, 600, 1000, '#E9E6E0', grad=0.2, light=(1, 0)); bg.rect(560, 400, 580, 560, '#9A9A9E'); bg.tag('fridge')
bg.rect(650, 140, 1300, 400, '#8A6A4A', grad=0.2); bg.tag('cabinets'); bg.rect(650, 600, 1300, 680, '#C9BCA4'); bg.tag('counter'); bg.rect(900, 520, 1000, 600, '#3E3A3A'); bg.tag('coffee maker'); bg.tag('wall clock'); bg.ellipse(1200, 480, 50, 50, '#F2EDE0')
s.layer('bg', bg, 'BG', 0.3, (-190, -100))
war = new_layer(1300, 1400, 'warren'); bust(war, 600, 430, 460, 'elder', expr='smile', look=(1, 0.6))
hand(war, 960, 1010, 150, AGE['elder']['skin'], AGE['elder']['sh'], angle=200, flip=True, grip=True)
s.layer('warren', war, 'HERO', 0.95, (250, -40), ['elderly Warren at breakfast'], blinks=[2.0, 6.0, 8.5])
tb = new_layer(1920, 400, 'table'); desk(tb, 80, '#C9A878'); tb.ellipse(1100, 110, 160, 40, '#F2EDE0'); tb.ellipse(1100, 70, 110, 40, '#C8963A'); tb.rect(990, 74, 1210, 96, '#6E3A2A'); tb.ellipse(1100, 58, 104, 30, '#D9A84A')
can(tb, 1350, 10); tb.ellipse(500, 110, 80, 30, '#F2EDE0'); newspaper(tb, [(200, 120), (520, 100), (560, 220), (180, 240)], rng)
s.layer('table', tb, 'MID', 1.0, (0, 880), ['kitchen table', 'burger on a plate', 'red soda can (no logo)', 'newspaper', 'coffee cup', 'napkin'])
fg = new_layer(500, 800, 'chair'); fg.rect(100, 0, 140, 800, '#6E4E36'); fg.rect(360, 0, 400, 800, '#6E4E36'); [fg.rect(100, y, 400, y + 30, '#6E4E36') for y in (60, 200)]
s.layer('chair', fg, 'FG', 1.45, (1550, 450), ['chair back'], blur=4)
s.atmo = [dict(kind='shafts', x=1600, angle=-25, count=4, color='#FFF6E0', opacity=0.6), dict(kind='dust', count=60, box=[600, 0, 1900, 900], color='#FFFFFF', opacity=0.4)]
s.save()

# 8.5 Bridge cards fanned in his hand
s = Shot('s8_5', 10.0, 'close', cam('push', 10.0, 0.6), 'Bridge night')
bg = new_layer(W, H, 'felt'); bg.rect(0, 0, W, H, '#3E6A4E', grad=0.3, rough=0); [bg.ellipse(rng.uniform(0, W), rng.uniform(0, H), 40, 40, '#4A7A5A', alpha=0.2) for _ in range(30)]; bg.tag('card table felt')
s.layer('bg', bg, 'BG', 0.4, (-190, -100), blur=2)
cd = new_layer(W, H, 'cards')
for k in range(9):
    a = np.radians(-40 + k * 10); cx, cy = 1150 + 380 * np.sin(a), 760 - 380 * np.cos(a)
    pts = [(cx + dx * np.cos(a) - dy * np.sin(a), cy + dx * np.sin(a) + dy * np.cos(a)) for dx, dy in ((-80, -120), (80, -120), (80, 120), (-80, 120))]
    cd.poly(pts, '#F6F2E8', smooth=False, grad=0.1); cd.ellipse(cx - 40 * np.cos(a) + 70 * np.sin(a), cy - 40 * np.sin(a) - 70 * np.cos(a), 14, 16, ['#C8322B', '#1E1E22'][k % 2])
hand(cd, 1150, 720, 380, AGE['elder']['skin'], AGE['elder']['sh'], angle=-90, grip=True)
s.layer('cards', cd, 'HERO', 0.95, (-190, -60), ['bridge cards fanned in an elderly hand'])
md = new_layer(W, H, 'table'); md.rect(1700, 100, 2000, 300, '#F2EDE0'); md.tag('score pad'); md.stroke([(1750, 160), (1950, 150)], '#3A3A5A', 4); md.rect(200, 700, 500, 820, '#2E4A6E', grad=0.2); md.tag('card deck'); md.ellipse(400, 200, 90, 30, '#E9E2D2'); md.tag('tea cup')
s.layer('table', md, 'MID', 0.7, (-190, -100), blur=1.5)
s.atmo = [dict(kind='haze', y=0, height=600, color='#FFD890', opacity=0.12)]
s.vignette = 0.45
s.save()

# 8.6 Signing a pledge letter (generic)
s = Shot('s8_6', 12.0, 'medium', [[0, 980, 560, 1.06], [12, 940, 540, 1.0]], 'The Giving Pledge, 2010')
bg = new_layer(W, H, 'study'); bg.rect(0, 0, W, H, '#8A7A66', grad=0.25, light=(1, -1), rough=0); window(bg, 1500, 140, 2050, 640, '#C8D6DC'); bg.tag('window')
bg.rect(100, 140, 700, 780, '#4A3020'); [books(bg, 110, y, 690, 110, rng) for y in (280, 420, 560, 700)]; bg.tag('bookshelf'); bg.rect(850, 200, 1150, 420, '#C9A86A'); bg.tag('framed photo'); bg.tag('globe'); bg.ellipse(1300, 620, 70, 70, '#5A8A8A')
s.layer('bg', bg, 'BG', 0.3, (-190, -100), blur=1.5)
dk = new_layer(W, H, 'desk'); dk.poly([(-60, 700), (W + 60, 660), (W + 60, H), (-60, H)], '#5A3A22', smooth=False, grad=0.2, streak=0.08)
dk.poly([(700, 760), (1400, 740), (1440, 1180), (660, 1200)], '#F6F2E8', smooth=False, grad=0.1); [dk.stroke([(760, 820 + r * 40), (1360, 805 + r * 40)], '#8A8274', 3, smooth=False) for r in range(7)]
hand(dk, 1300, 1080, 260, AGE['elder']['skin'], AGE['elder']['sh'], angle=200, flip=True, grip=True); dk.stroke([(1240, 1120), (1400, 940)], '#1E1E22', 14, 6)
s.layer('desk', dk, 'HERO', 0.95, (-190, -100), ['pledge letter (generic) and an elderly hand signing'])
md = new_layer(W, 500, 'props'); stack(md, 200, 300, 360, 5, cols=('#E9E2D2', '#DCCFB0')); md.tag('papers'); md.rect(1700, 160, 2000, 300, '#2E2E30'); md.tag('telephone'); md.ellipse(1600, 260, 70, 26, '#F2EDE0'); md.tag('coffee cup'); md.tag('reading glasses'); md.ellipse(1900, 380, 60, 22, '#2E2A2A'); md.rect(900, 300, 1100, 340, '#7A2E2A'); md.stroke([(1150, 380), (1350, 360)], '#C8A040', 8, 4)
s.layer('props', md, 'MID', 0.9, (-190, 560), ['papers', 'telephone', 'coffee cup', 'reading glasses', 'leather folder', 'letter opener'])
s.layers.append(dict(src='../t2/lamp.png', layer='FG', depth=1.25, pos=[-170, -150], blur=3, objects=['desk lamp']))
s.atmo = [dict(kind='shafts', x=1600, angle=-25, count=3, color='#FFF0D0', opacity=0.55), dict(kind='dust', count=50, box=[600, 100, 1900, 900], color='#FFF0D0', opacity=0.4)]
s.save()
print('scene 8 ok')
