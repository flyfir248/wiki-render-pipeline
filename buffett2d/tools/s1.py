import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *
import numpy as np
rng = np.random.default_rng(101)

# 1.1 Omaha street 2020s, golden hour, crane down
s = Shot('s1_1', 7.0, 'wide', cam('crane_down', 7.0), 'Omaha today, golden hour')
W, H = 2300, 1300
bg = new_layer(W, H, 'bg'); sky(bg, '#F4C98A', '#F8DDB0'); clouds(bg, rng, 6, 80, 300)
for i in range(9):
    building(bg, 80 + i * 250 + rng.integers(-20, 20), 900, 200 + rng.integers(0, 40), 260 + rng.integers(0, 380), ['#A88070', '#B89480', '#8E7A70', '#C0A088'][i % 4], rng=rng, lit=0.15, tag=f'downtown building {i}')
bg.rect(0, 900, W, 1300, '#9C8C7A', rough=0); bg.tag('skyline')
layer_png = None
s.layer('bg', bg, 'BG', 0.3, (-190, -110), ['downtown Omaha skyline', 'office towers', 'sky with clouds', 'low sun', 'distant street'])
mid = new_layer(W, H, 'mid')
mid.rect(0, 1040, W, 1300, '#7E7468', grad=0.1, rough=0.3); mid.rect(0, 1000, W, 1050, '#C9BCA4', rough=0.3)
for i, x in enumerate(range(-40, W, 330)):
    house(mid, x, 1005, 230, 200, ['#D9C7A4', '#C9A88A', '#B8C0B0', '#E2D2B8'][i % 4], rng=rng, lit=0.3, tag=f'house {i}')
    tree(mid, x + 280, 1010, 330, ['#9A8A48', '#B07A3A', '#8A9050'][i % 3])
car(mid, 600, 1110, 300, '#6E2E2A', era=2020, tag='parked car'); car(mid, 1500, 1110, 300, '#3E4A5E', era=2020, tag='parked car 2')
mid.tag('maple trees'); mid.tag('sidewalk')
s.layer('mid', mid, 'MID', 0.75, (-190, -170))
cyc = new_layer(260, 300, 'cyclist'); person(cyc, 130, 280, 240, '#4E6E8A', hair='#3A2A20'); cyc.ellipse(70, 270, 40, 40, '#2E2A26', alpha=0.9); cyc.ellipse(190, 270, 40, 40, '#2E2A26', alpha=0.9)
s.layer('cyclist', cyc, 'HERO', 0.75, (0, 0), ['cyclist'], path=[[0, 200, 650], [7, 1500, 650]], bob=[-3, 2])
fg = new_layer(900, 500, 'leaves'); fg.stroke([(0, 80), (300, 140), (620, 110), (880, 180)], '#5A4632', 18, 6)
for k in range(24): fg.ellipse(40 + k * 34, 130 + 60 * np.sin(k), 46, 30, ['#C87A3A', '#B8562E', '#D9A040'][k % 3])
s.layer('leaves', fg, 'FG', 1.5, (-120, -90), ['maple branch'], blur=4, sway=[1.0, 4])
fg2 = new_layer(300, 1300, 'post'); fg2.rect(130, 0, 170, 1300, '#3A3A3E', grad=0.3, light=(1, 0)); fg2.rect(60, 300, 240, 380, '#2E5A3E')
s.layer('post', fg2, 'FG', 1.4, (1700, -100), ['street sign post'], blur=3)
s.atmo = [dict(kind='leaves', count=16, color='#C87A3A', drift=200, life=6), dict(kind='birds', count=5, y=200), dict(kind='shafts', x=1700, angle=30, count=4, color='#FFD9A0', opacity=0.7), dict(kind='haze', y=700, height=300, color='#F6D0A0', opacity=0.12)]
s.save()

# 1.2 office dolly-in (reuse T3 set)
import json
t3 = json.load(open('/home/user/b2d/shots/t3/shot.json'))
def reuse(sid, dur, camera, src_manifest, srcdir, size, title, schedule=None, blinks=None):
    s = Shot(sid, dur, size, camera, title)
    for l in src_manifest['layers']:
        l = json.loads(json.dumps(l))
        l['src'] = f'../{srcdir}/' + l['src']
        if 'frames' in l: l['frames'] = [f'../{srcdir}/' + f for f in l['frames']]
        if schedule is not None and 'frames' in l: l['schedule'] = schedule
        if blinks is not None and 'frames' in l: l['blinks'] = blinks
        s.layers.append(l)
    s.atmo = src_manifest['atmo']; s.grade = src_manifest.get('grade', s.grade); s.vignette = src_manifest.get('vignette', 0.25)
    return s
reuse('s1_2', 9.0, [[0, 960, 540, 1.0], [9, 1000, 520, 1.09]], t3, 't3', 'medium', 'The Oracle reading', schedule=[[0, 0]], blinks=[2.0, 6.5]).save()

# 1.3 CU hands turning an annual report page
s = Shot('s1_3', 8.0, 'close', [[0, 960, 540, 1.0], [8, 980, 540, 1.03]], 'Hands and the annual report')
W, H = 2000, 1150; A = AGE['elder']
bgc = new_layer(W, H, 'bg'); bgc.rect(0, 0, W, H, '#6A3E26', grad=0.25, light=(1, -1), streak=0.07, rough=0)
for x in range(0, W, 90): bgc.stroke([(x, 0), (x + 60, H)], '#5A3420', 3, alpha=0.4)
s.layer('bg', bgc, 'BG', 0.4, (-40, -35), ['desk wood grain'], blur=2.5)
mc = new_layer(W, H, 'mid'); stack(mc, 1500, 500, 360, 6); mc.ellipse(300, 260, 120, 30, '#D9D2C8'); mc.rect(250, 180, 350, 260, '#EFE6D2', grad=0.2)
mc.rect(1560, 700, 1620, 820, '#B8322B', grad=0.3, light=(1, 0)); mc.poly([(120, 700), (420, 690), (430, 900), (110, 910)], '#ECE4D0', smooth=False)
s.layer('mid', mc, 'MID', 0.7, (-40, -35), ['report stack', 'coffee cup and saucer', 'soda can', 'newspaper'], blur=1.5)
def page(turn):
    L = new_layer(W, H, 'pages')
    L.poly([(520, 230), (1000, 260), (1000, 980), (500, 960)], '#F2EDE0', smooth=False, grad=0.15, light=(1, -1))
    L.poly([(1000, 260), (1480, 230), (1500, 960), (1000, 980)], '#F6F1E6', smooth=False, grad=0.1, light=(-1, -1))
    for r in range(18):
        L.stroke([(560, 330 + r * 34), (930 - (r % 4) * 40, 336 + r * 34)], '#A89C88', 3, alpha=0.7, smooth=False)
        if r % 3 == 0: L.rect(1060, 330 + r * 34, 1060 + 60 + (r * 47) % 200, 352 + r * 34, '#C8B8A0', alpha=0.8)
    L.rect(1060, 300, 1420, 320, '#7A9A8A', alpha=0.8)
    if turn:
        L.poly([(1000, 260), (1300 - turn * 250, 180), (1330 - turn * 280, 920), (1000, 980)], '#FBF8F0', smooth=False, grad=0.3, light=(1, 0))
    hand(L, 1330 - turn * 260, 600, 230, A['skin'], A['sh'], angle=200, flip=True, grip=True)
    hand(L, 560, 760, 230, A['skin'], A['sh'], angle=-20, grip=False)
    return L
s.frames(['pg0', 'pg1', 'pg2'], [page(0), page(0.5), page(1.0)], 'HERO', 1.0, (0, -35), ['elderly hands turning report page'], schedule=[[0, 0], [3.0, 1], [3.4, 2]])
pen = new_layer(700, 300, 'pencil'); pen.stroke([(20, 220), (660, 60)], '#D9A23A', 26, 22); pen.stroke([(10, 228), (40, 214)], '#2A2A2A', 14)
s.layer('pencil', pen, 'FG', 1.4, (1350, 860), ['pencil'], blur=3)
s.atmo = [dict(kind='dust', count=70, box=[300, 0, 1900, 900], color='#FFF0C8', opacity=0.5), dict(kind='shafts', x=1500, angle=-20, count=3, color='#FFD9A0', opacity=0.8)]
s.save()

# 1.4 lateral track: he lowers the paper and looks out of the window
reuse('s1_4', 9.0, [[0, 900, 540, 1.03], [9, 1060, 540, 1.03]], t3, 't3', 'medium', 'Looking out of the window', schedule=[[0, 0], [3.0, 2]], blinks=[1.5, 6.0]).save()

# 1.5 wide side-track, 1940 street with the boy (reuse T1 wide set)
t1w = json.load(open('/home/user/b2d/shots/t1/shot.json'))
reuse('s1_5', 13.0, [[0, 960, 540, 1.0], [13, 1560, 540, 1.03]], t1w, 't1', 'wide', 'Omaha 1940, the boy').save()

# 1.6 CU: the boy's face, coins (reuse T1 medium with stronger push)
t1m = json.load(open('/home/user/b2d/shots/t1/shot_v2.json'))
reuse('s1_6', 14.0, [[0, 1100, 450, 1.25], [14, 1100, 430, 1.40]], t1m, 't1', 'close', 'The boy and his coins').save()
print('scene 1 ok')
