import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *; from props import hand, LINE
import numpy as np, json
rng = np.random.default_rng(202)
def smoke(L, x, y, n=5, col='#D8D0C4'):
    for k in range(n): L.ellipse(x + k * 14 + rng.uniform(-6, 6), y - k * 40, 22 + k * 8, 18 + k * 6, col, alpha=0.55 - k * 0.08)

# 2.1 Omaha 1930 establishing, high view
s = Shot('s2_1', 8.0, 'wide', [[0, 960, 540, 1.04], [8, 1010, 560, 1.0]], 'Omaha 1930')
W, H = 2200, 1250
bg = new_layer(W, H, 'bg'); sky(bg, '#F2D6A2', '#F6E4C0'); clouds(bg, rng, 5, 60, 260)
for i in range(7): building(bg, 200 + i * 260, 520, 180, 140 + (i * 53) % 200, ['#B07A60', '#A88A70', '#C09878'][i % 3], rng=rng, tag=f'downtown 1930 block {i}')
bg.poly([(1700, 520), (1730, 260), (1760, 520)], '#B9A58E', smooth=False, tag='church spire'); bg.rect(0, 520, W, 600, '#B8A888', rough=0); bg.tag('plains horizon')
s.layer('bg', bg, 'BG', 0.3, (-140, -90))
mid = new_layer(W, H, 'mid'); mid.rect(0, 600, W, H, '#C9B890', grad=0.1, rough=0)
for r, y in enumerate((700, 860, 1040)):
    for i, x in enumerate(range(-60 + r * 90, W, 300)):
        house(mid, x, y, 200 + r * 20, 130 + r * 30, ['#E2D2B8', '#C9A88A', '#D9C7A4', '#B8B0A0'][(i + r) % 4], roofcol=['#5A4038', '#6E4A3A', '#4A3A34'][i % 3], porch=r > 0)
        if i % 2: smoke(mid, x + 60, y - 130 - r * 30 - 60)
        tree(mid, x + 250, y + 10, 200 + r * 60, ['#8E9A58', '#7E8F55', '#9AA060'][i % 3])
    mid.rect(0, y + 10, W, y + 40, '#A89878', rough=0.3)
mid.tag('bungalows'); mid.tag('street rows'); mid.tag('elm trees'); mid.tag('chimney smoke'); mid.tag('unpaved side streets')
car(mid, 400, 1060, 220, '#1E1E22', era=1930, tag='Model A car'); car(mid, 1500, 880, 180, '#2E3A2E', era=1930, tag='Model A car 2')
person(mid, 900, 1050, 120, '#6E3A34', hat='#3A2E26', tag='man walking'); person(mid, 1300, 1050, 110, '#4F6E8A', dress=True, tag='woman with pram')
s.layer('mid', mid, 'MID', 0.7, (-140, -150))
cart = new_layer(400, 220, 'cart'); cart.rect(120, 60, 340, 160, '#8A6A44', streak=0.2); cart.ellipse(160, 175, 34, 34, '#3A2E26'); cart.ellipse(300, 175, 34, 34, '#3A2E26'); cart.ellipse(60, 110, 50, 34, '#7A5A3A'); cart.rect(40, 120, 70, 200, '#7A5A3A')
s.layer('cart', cart, 'HERO', 0.7, (0, 0), ['horse-drawn delivery wagon'], path=[[0, 1400, 760], [8, 900, 760]], bob=[-2, 2])
fg = new_layer(2400, 400, 'fence'); [fg.rect(x, 120, x + 26, 400, '#E9DCC2', grad=0.2) for x in range(0, 2400, 60)]; fg.rect(0, 180, 2400, 204, '#E9DCC2'); fg.rect(0, 300, 2400, 324, '#E9DCC2')
s.layer('fence', fg, 'FG', 1.5, (-200, 820), ['picket fence'], blur=3.5)
br = new_layer(900, 420, 'branch'); br.stroke([(0, 60), (300, 120), (620, 90), (880, 160)], '#5A4632', 18, 6)
for k in range(24): br.ellipse(40 + k * 34, 120 + 60 * np.sin(k), 46, 30, ['#6E8048', '#7E9055', '#5E703E'][k % 3])
s.layer('branch', br, 'FG', 1.6, (1300, -140), ['elm branch'], blur=4, sway=[1.0, 4])
s.atmo = [dict(kind='birds', count=5, y=180), dict(kind='haze', y=560, height=220, color='#F6E2C0', opacity=0.18), dict(kind='dust', count=60, box=[0, 300, 1920, 1000], color='#FFF0C8', opacity=0.4)]
s.save()

# 2.2 Howard's office, boy in doorway (over-the-shoulder)
s = Shot('s2_2', 9.0, 'medium', cam('push', 9.0, 0.6), "Father's investment office")
W, H = 2100, 1200
bg = new_layer(W, H, 'bg'); bg.rect(0, 0, W, H, '#8A7458', grad=0.2, light=(1, -1), streak=0.05, rough=0)
bg.rect(1250, 120, 2000, 640, '#2E3A34', grad=0.1); bg.tag('quotation board')
for r in range(7):
    for c in range(5):
        bg.rect(1290 + c * 140, 160 + r * 66, 1390 + c * 140, 200 + r * 66, '#E9E2D2', alpha=0.75, rough=0.4)
window(bg, 200, 140, 700, 700, '#E8D2A0'); [bg.rect(200, 140 + k * 70, 700, 150 + k * 70, '#C9B890', alpha=0.6) for k in range(8)]; bg.tag('window with blinds')
bg.rect(780, 250, 1150, 1200, '#5A3A26', grad=0.2); bg.rect(810, 280, 1120, 1200, '#2A1E16'); bg.tag('office doorway')
bg.rect(60, 760, 150, 1100, '#3A3A3E'); bg.ellipse(105, 740, 60, 30, '#3A3A3E'); bg.tag('coat stand')
s.layer('bg', bg, 'BG', 0.3, (-90, -60))
boy = new_layer(600, 900, 'boy'); bust(boy, 300, 260, 260, 'child', expr='focus', look=(-1, 0), flip=True)
s.layer('boy', boy, 'MID', 0.32, (650, 330), ['young Warren watching from doorway'], blinks=[3.0])
clerk = new_layer(400, 700, 'clerk'); person(clerk, 200, 690, 600, '#E9DCC2', hair='#2E2018')
s.layer('clerk', clerk, 'MID', 0.32, (1350, 380), ['clerk chalking prices'], sway=[1.5, 3])
mid = new_layer(W, H, 'mid'); desk(mid, 900, '#5A3A22'); stack(mid, 1300, 905, 260, 4, tag='ledgers'); mid.rect(1650, 820, 1760, 905, '#1E1E22', grad=0.3); mid.ellipse(1705, 820, 50, 14, '#2A2A2E'); mid.tag('candlestick telephone')
mid.rect(560, 790, 640, 905, '#3A3A3E'); mid.ellipse(600, 780, 70, 18, '#3A3A3E'); mid.tag('ticker machine')
mid.stroke([(600, 790), (520, 860), (480, 990), (440, 1100)], '#F2EDE0', 14); mid.tag('ticker tape'); mid.tag('inkwell and blotter'); mid.rect(900, 860, 1100, 905, '#3A5A44')
s.layer('mid', mid, 'MID', 0.9, (-90, 60))
how = new_layer(1000, 1200, 'howard'); bust(how, 500, 420, 430, 'howard', expr='focus', look=(-1, 0.6), flip=True)
s.layer('howard', how, 'HERO', 0.85, (-80, 60), ['Howard Buffett at his desk'], blinks=[2.2, 6.8])
ff = new_layer(300, 1300, 'frame'); ff.rect(60, 0, 300, 1300, '#4A3020', grad=0.3, light=(1, 0)); ff.rect(40, 0, 80, 1300, '#3A2416')
s.layer('doorframe', ff, 'FG', 1.3, (1780, -100), ['door frame'], blur=3)
s.atmo = [dict(kind='shafts', x=500, angle=18, count=4, color='#FFE2A8', opacity=0.8), dict(kind='dust', count=80, box=[0, 0, 1200, 1000], color='#FFF0C8', opacity=0.5)]
s.save()

# 2.3 Door to door with bottles (tracking)
s = Shot('s2_3', 10.0, 'medium', cam('track', 10.0, 1.3), 'Door to door')
W, H = 2600, 1250
bg = new_layer(W, H, 'bg'); sky(bg, '#F2D29A', '#F6E2B8'); clouds(bg, rng, 4, 60, 220)
for i, x in enumerate(range(-80, W, 420)):
    house(bg, x, 1000, 340, 330, ['#E2D2B8', '#C9A88A', '#D9C7A4', '#B8B0A0'][i % 4], rng=rng, tag=f'porch house {i}')
    tree(bg, x + 380, 1000, 520, ['#8E9A58', '#7E8F55'][i % 2])
bg.rect(0, 1000, W, H, '#C9BCA4', rough=0.3); bg.tag('front lawns')
s.layer('bg', bg, 'BG', 0.45, (-150, -170))
mid = new_layer(W, H, 'mid')
for x in (500, 1350, 2150):
    person(mid, x, 960, 300, ['#7A5A8A', '#4F6E8A', '#8A4A3A'][x % 3], dress=True, hair='#6E4A2A')
mid.tag('woman on porch'); mid.tag('neighbour'); mid.tag('housewife paying a nickel')
mid.ellipse(1800, 950, 50, 22, '#C9A77A'); mid.ellipse(1850, 925, 20, 18, '#C9A77A'); mid.tag('dog')
mid.rect(900, 860, 960, 960, '#8A6A44'); mid.tag('mailbox'); mid.rect(1000, 900, 1100, 960, '#B8322B', alpha=0.9); mid.tag('red wagon')
s.layer('mid', mid, 'MID', 0.6, (-150, -40))
s.frames(['kid0', 'kid1'], [None, None], 'HERO', 1.0, (300, -10), ['child Warren with six soda bottles']) if False else None
s.layers.append(dict(src='../t1/kid0.png', frames=['../t1/kid0.png', '../t1/kid1.png'], blinks=[2.4, 7.0], layer='HERO', depth=1.0, path=[[0, 260, -10], [10, 650, -10]], scale=1.15, bob=[-10, 1.8], objects=['child Warren with six soda bottles']))
fg = new_layer(3200, 500, 'fence'); [fg.rect(x, 100, x + 30, 500, '#E9DCC2', grad=0.2) for x in range(0, 3200, 70)]; fg.rect(0, 170, 3200, 196, '#E9DCC2')
s.layer('fence', fg, 'FG', 1.6, (-300, 930), ['picket fence'], blur=4)
s.atmo = [dict(kind='leaves', count=10, color='#8A9A50', drift=200, life=5), dict(kind='dust', count=60, box=[0, 100, 1920, 1000], color='#FFF0C8', opacity=0.4)]
s.save()

# 2.4 Washington D.C. 1944 dawn, teen on bicycle with paper bag
s = Shot('s2_4', 10.0, 'wide', cam('track', 10.0, 1.6), 'Washington paper route, 1944')
W, H = 2800, 1250
bg = new_layer(W, H, 'bg'); sky(bg, '#C9A8B8', '#F2C8A0'); clouds(bg, rng, 4, 80, 260, col='#F6D8C8')
bg.ellipse(2100, 470, 130, 110, '#E9DDD0', tag='Capitol dome (distant)'); bg.rect(1970, 470, 2230, 560, '#E2D6C8'); bg.rect(2085, 330, 2115, 370, '#E2D6C8')
for i in range(8): building(bg, i * 330, 900, 300, 380 + (i * 61) % 160, ['#8E7A80', '#9C8278', '#7E7088'][i % 3], rng=rng, lit=0.35, tag=f'apartment block {i}')
bg.rect(0, 900, W, H, '#7E7470', rough=0); bg.tag('street')
s.layer('bg', bg, 'BG', 0.4, (-150, -100))
mid = new_layer(W, H, 'mid')
for x in range(150, W, 520): mid.rect(x - 8, 560, x + 8, 980, '#2E3436'); mid.ellipse(x, 550, 26, 30, '#FFE0A0', alpha=0.9); mid.tag(f'street lamp {x}')
mid.rect(1600, 820, 1900, 980, '#E9E2D2', grad=0.2); mid.rect(1900, 870, 2000, 980, '#E9E2D2'); [mid.ellipse(x, 985, 30, 30, '#1E1E20') for x in (1660, 1940)]; mid.tag('milk truck')
person(mid, 1550, 980, 230, '#E9E2D2', hat='#E9E2D2'); mid.tag('milkman'); mid.tag('doorsteps')
s.layer('mid', mid, 'MID', 0.75, (-150, -60))
def bike_teen(k):
    L = new_layer(700, 760, f'teen{k}'); A = AGE['teen']
    wl, wr, wy, R = 150, 520, 640, 100
    for x in (wl, wr):

        L.stroke([(x + R * np.cos(a), wy + R * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 40)], '#3A3430', 14, smooth=False)
        for a in np.linspace(0, np.pi, 8, endpoint=False): L.stroke([(x - (R - 8) * np.cos(a + k * 0.2), wy - (R - 8) * np.sin(a + k * 0.2)), (x + (R - 8) * np.cos(a + k * 0.2), wy + (R - 8) * np.sin(a + k * 0.2))], '#8A8278', 2, smooth=False)
        L.ellipse(x, wy, 14, 14, '#B9B2A4')
    crank = (330, 640); seat = (290, 440); head = (480, 420)
    for a_, b_ in ((crank, seat), (seat, head), (head, crank), (crank, (wl, wy)), (seat, (wl, wy))): L.stroke([a_, b_], '#2E4A6E', 16, 14, smooth=False)
    L.stroke([head, (wr, wy)], '#2E4A6E', 14, 12, smooth=False); L.stroke([head, (470, 360), (430, 350)], '#3A3430', 10, smooth=False)
    L.rect(250, 425, 330, 445, '#3A2A20')
    ang = 0.6 + k * np.pi / 2
    for side, col in ((0, '#3E4A5A'), (np.pi, '#4E5A6A')):
        px, py = crank[0] + 55 * np.cos(ang + side), crank[1] + 55 * np.sin(ang + side)
        knee = (px + 10, (seat[1] + py) / 2 - 40)
        L.stroke([seat, knee, (px, py)], col, 34, 26)
        L.ellipse(px + 18, py + 6, 28, 13, '#2A2018')
    bust(L, 300, 210, 170, 'teen', expr='smile', look=(1, 0.1), outfit=dict(top='#8A6A44', top_hi='#A88658', shirt='#EFE6D2', vest='#6E5A44'))
    L.stroke([(330, 330), (420, 345), (440, 352)], '#8A6A44', 26, 20); L.ellipse(445, 352, 16, 13, A['skin'])
    L.poly([(170, 330), (330, 320), (340, 470), (180, 480)], '#C9B48A', smooth=False, grad=0.25, light=(1, -1)); L.stroke([(180, 335), (290, 296), (345, 302)], '#8A7A5A', 9, 7)
    for r in range(3): L.rect(190 + r * 40, 300, 225 + r * 40, 335, '#ECE4D0')
    L.tag('teen Warren cycling with newspaper bag')
    return L
s.frames(['teen0', 'teen1'], [bike_teen(0), bike_teen(1)], 'HERO', 0.85, (0, 0), ['teen Warren cycling with newspaper bag'], path=[[0, 150, 330], [10, 1400, 330]], bob=[-3, 3], fps=5)
fg = new_layer(2400, 600, 'hedge'); [fg.ellipse(x, 400, 140, 160, ['#3E5A3A', '#4A6A44'][(x // 200) % 2]) for x in range(0, 2400, 200)]
s.layer('hedge', fg, 'FG', 1.5, (-200, 760), ['hedge'], blur=4)
lp = new_layer(220, 1300, 'lamp'); lp.rect(95, 160, 125, 1300, '#2E3436', grad=0.3, light=(1, 0)); lp.poly([(60, 160), (160, 160), (140, 60), (80, 60)], '#2E3436', smooth=False); lp.ellipse(110, 120, 30, 34, '#FFE0A0', alpha=0.9)
s.layer('lamp', lp, 'FG', 1.4, (1300, -80), ['street lamp'], blur=3)
s.atmo = [dict(kind='haze', y=700, height=300, color='#F6D8C8', opacity=0.25), dict(kind='birds', count=4, y=200), dict(kind='dust', count=40, box=[0, 400, 1920, 1000], color='#FFE8D0', opacity=0.3)]
s.save()

# 2.5 Nebraska farm, 40 acres
s = Shot('s2_5', 11.0, 'wide', cam('pan', 11.0, 1.2), 'Forty acres in Nebraska')
W, H = 2500, 1250
bg = new_layer(W, H, 'bg'); sky(bg, '#B8D0D8', '#F2E2B8'); clouds(bg, rng, 7, 60, 340, col='#FFFFFF', alpha=0.7)
bg.rect(0, 620, W, 700, '#A8A070', rough=0); bg.tag('plains horizon'); bg.tag('big sky clouds')
for x in range(0, W, 70): bg.rect(x, 660, x + 50, 700, '#9AA060', alpha=0.6)
bg.rect(1700, 470, 1720, 660, '#6E5A48'); [bg.stroke([(1710, 470), (1710 + 70 * np.cos(a), 470 + 70 * np.sin(a))], '#6E5A48', 5) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False)]; bg.tag('windmill')
bg.rect(1900, 520, 2150, 680, '#8E3A2E', grad=0.2); bg.poly([(1880, 520), (2025, 420), (2170, 520)], '#5A3A34', smooth=False); bg.tag('red barn'); bg.tag('silo')
bg.rect(2180, 440, 2240, 680, '#B8B0A0')
s.layer('bg', bg, 'BG', 0.3, (-150, -80))
mid = new_layer(W, H, 'mid'); mid.rect(0, 690, W, H, '#C9B060', grad=0.2, light=(0, -1), streak=0.12)
for y in range(720, H, 40): mid.stroke([(0, y), (W, y + 20)], '#A88E48', 3, alpha=0.6)
mid.tag('wheat field rows'); mid.rect(600, 760, 900, 860, '#7A2E2A', grad=0.2); [mid.ellipse(x, 870, 40, 40, '#2A2A2A') for x in (650, 860)]; mid.tag('tractor')
for x in range(100, W, 200): mid.rect(x, 820, x + 10, 930, '#6E5A48')
mid.stroke([(100, 840), (W, 860)], '#6E5A48', 3); mid.tag('fence posts'); mid.tag('dirt track')
person(mid, 1250, 930, 260, '#4E6A8A', hat='#C9B48A'); mid.tag('farmer')
s.layer('mid', mid, 'MID', 0.7, (-150, -60))
for x in (300, 420): mid.ellipse(x, 900, 60, 34, '#E9E2D2'); mid.ellipse(x + 50, 885, 20, 16, '#E9E2D2')
mid.tag('sheep'); mid.rect(1500, 860, 1540, 930, '#8A6A44'); mid.tag('feed trough'); mid.rect(1000, 880, 1100, 930, '#C9A048'); mid.tag('hay bales')
teen = new_layer(1100, 1300, 'teen'); bust(teen, 550, 420, 440, 'teen', expr='smile', look=(-1, 0), flip=True)
s.layer('teen', teen, 'HERO', 1.0, (1150, 120), ['teen Warren in the foreground'], blinks=[3.5, 8.0])
fg = new_layer(2600, 500, 'wheat'); [fg.stroke([(x, 500), (x + 20, 120 + (x * 37) % 120)], ['#D9B860', '#C9A048'][x % 2], 10, 3) for x in range(0, 2600, 26)]
s.layer('wheat', fg, 'FG', 1.6, (-250, 760), ['wheat stalks'], blur=3.5, sway=[1.5, 3])
fp = new_layer(300, 900, 'post'); fp.rect(100, 100, 170, 900, '#6E5A48', grad=0.3, streak=0.2); fp.stroke([(0, 300), (300, 320)], '#4A3C30', 4)
s.layer('post', fp, 'FG', 1.4, (60, 300), ['fence post with wire'], blur=3)
s.atmo = [dict(kind='birds', count=6, y=220), dict(kind='dust', count=60, box=[0, 500, 1920, 1080], color='#FFF0C8', opacity=0.4), dict(kind='haze', y=640, height=160, color='#F2E2B8', opacity=0.2)]
s.save()

# 2.6 CU teen counting money at desk
s = Shot('s2_6', 12.0, 'close', cam('push', 12.0, 1.2), 'Counting the savings')
s.layers.append(dict(src='../t2/bg.png', layer='BG', depth=0.3, pos=[-110, -60], blur=3, objects=['bedroom wallpaper', 'window at night', 'bookshelf']))
W, H = 1400, 1300
h = new_layer(W, H, 'teen')
bust(h, 640, 420, 480, 'teen', expr='focus', look=(0.5, 1.0))
h.poly([(260, 980), (620, 950), (660, 1120), (240, 1160)], '#EFE8D4', smooth=False); [h.stroke([(290, 1000 + r * 24), (620, 975 + r * 24)], '#7A9A8A', 2, smooth=False) for r in range(6)]
for k in range(5): h.ellipse(760 + k * 40, 1060 - (k % 2) * 10, 30, 26, '#C9C2B0', grad=0.4)
h.rect(1000, 900, 1140, 1100, '#BFD8D0', alpha=0.5); [h.ellipse(1030 + (k % 4) * 30, 1080 - (k // 4) * 26, 16, 14, '#B8A070') for k in range(14)]
hand(h, 760, 1000, 120, AGE['teen']['skin'], AGE['teen']['sh'], angle=150, flip=True)
s.layer('teen', h, 'HERO', 0.95, (300, -40), ['teen Warren counting coins'], blinks=[3.0, 8.5])
mid = new_layer(1920, 400, 'mid'); desk(mid, 120, '#5A3A22'); mid.tag('notebook'); mid.tag('coin jar'); mid.tag('desk lamp')
s.layer('mid', mid, 'MID', 1.0, (0, 880), ['desk', 'notebook', 'coin jar', 'coins'])
s.layers.append(dict(src='../t2/lamp.png', layer='FG', depth=1.25, pos=[-220, -150], blur=3, objects=['desk lamp']))
s.atmo = [dict(kind='dust', count=60, box=[0, 100, 1100, 900], color='#FFD890', opacity=0.5), dict(kind='haze', y=380, height=380, color='#E9A85A', opacity=0.1)]
s.grade = {'contrast': 1.05}; s.vignette = 0.35
s.save()
print('scene 2 ok')
