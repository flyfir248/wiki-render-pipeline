import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *; from props import hand, LINE, books, newspaper
import numpy as np
rng = np.random.default_rng(707)
W, H = 2300, 1250
def crate(L, x, y, w=160, h=110, col='#B8322B'):
    L.rect(x, y, x + w, y + h, col, grad=0.25, light=(1, -1)); L.rect(x + 10, y + 10, x + w - 10, y + 30, '#8A2420')
    for k in range(4): L.ellipse(x + 30 + k * 34, y + 8, 12, 8, '#3A2A22')

# 7.1 Soda delivery (generic, no logo)
s = Shot('s7_1', 10.0, 'medium', cam('track', 10.0, 0.8), 'Buying great brands')
bg = new_layer(W, H, 'street'); sky(bg, '#BFD6E0', '#F4E8CC')
for i in range(5): building(bg, i * 470, 900, 440, 520 + (i % 2) * 120, ['#C9A888', '#B8684E', '#D9CDB4', '#A8584A', '#C9B8A0'][i], rng=rng, tag=f'shopfront building {i}')
bg.tag('awnings'); [bg.poly([(x, 620), (x + 380, 620), (x + 400, 700), (x - 20, 700)], ['#3E6A5A', '#C8322B', '#E9C86A'][k % 3], smooth=False) for k, x in enumerate(range(60, W, 470))]
s.layer('bg', bg, 'BG', 0.35, (-190, -100))
mid = new_layer(W, H, 'mid'); mid.rect(0, 900, W, 980, '#B8B0A0', rough=0); mid.tag('sidewalk'); mid.rect(0, 980, W, H, '#5E5A56', rough=0); mid.tag('street')
crowd(mid, rng, 5, 100, 900, 960, 300, tag='shoppers'); mid.tag('shop window displays'); pole(mid, 2000, 500, 980, tag='street lamp'); mid.tag('fire hydrant'); mid.rect(1900, 920, 1940, 980, '#B8322B')
mid.tag('bicycle'); mid.ellipse(1600, 950, 40, 40, '#2E2E30'); mid.ellipse(1720, 950, 40, 40, '#2E2E30'); mid.stroke([(1600, 950), (1660, 900), (1720, 950)], '#4E6A44', 8)
s.layer('mid', mid, 'MID', 0.7, (-190, -100))
tk = new_layer(1300, 800, 'truck'); tk.rect(100, 120, 900, 620, '#E9E2D2', grad=0.25, light=(1, -1)); tk.rect(900, 280, 1200, 620, '#B8322B', grad=0.25); tk.rect(960, 320, 1140, 440, '#8FA3B2')
[crate(tk, 160 + c * 170, 180 + r * 120) for r in range(4) for c in range(4)]
tk.ellipse(300, 650, 80, 80, '#1E1E20'); tk.ellipse(1000, 650, 80, 80, '#1E1E20'); tk.tag('delivery truck with red soda crates (no logo)')
s.layer('truck', tk, 'HERO', 0.9, (500, 260), ['delivery truck with red soda crates (no logo)'])
dm = new_layer(500, 900, 'driver'); person(dm, 250, 880, 640, '#E9E2D2', hat='#B8322B'); crate(dm, 170, 330, 170, 120)
s.layer('driver', dm, 'MID', 0.95, (1500, 160), ['driver carrying a crate'], path=[[0, 1500, 160], [10, 1350, 160]])
fc = new_layer(500, 400, 'crate'); [crate(fc, 40 + k * 10, 260 - k * 115, 300, 120) for k in range(3)]
s.layer('crate', fc, 'FG', 1.45, (1500, 720), ['stacked crates'], blur=4)
fc2 = new_layer(400, 1100, 'lamp'); fc2.rect(180, 0, 220, 1100, '#2E3436')
s.layer('lamp', fc2, 'FG', 1.6, (-80, -60), ['lamp post'], blur=5)
s.atmo = [dict(kind='dust', count=40, box=[1100, 700, 1700, 1000], color='#C8C0B4', opacity=0.4), dict(kind='haze', y=600, height=300, color='#F4E8CC', opacity=0.12)]
s.save()

# 7.2 A charge card handed over at a counter (generic)
s = Shot('s7_2', 8.0, 'close', cam('drift', 8.0), 'Everyday brands')
bg = new_layer(W, H, 'shop'); bg.rect(0, 0, W, H, '#8A9E96', grad=0.25, rough=0); [bg.rect(x, 100, x + 300, 700, '#6E5A44') for x in (200, 700, 1200, 1700)]
[books(bg, x + 10, y, x + 290, 80, rng, palette=('#C8322B', '#E9C86A', '#3E6A5A', '#F2EDE0')) for x in (200, 700, 1200, 1700) for y in (300, 480, 660)]; bg.tag('shelves of goods')
s.layer('bg', bg, 'BG', 0.35, (-190, -100), blur=4)
hd = new_layer(W, H, 'card'); hand(hd, 900, 600, 320, AGE['middle']['skin'], AGE['middle']['sh'], angle=10, grip=True)
hd.poly([(1060, 520), (1380, 540), (1370, 720), (1050, 700)], '#3E5A7A', smooth=False, grad=0.3, light=(1, -1)); hd.rect(1100, 580, 1180, 630, '#D9C27A')
hand(hd, 1500, 640, 300, '#C88A6A', '#A0664E', angle=190, flip=True, grip=True)
s.layer('card', hd, 'HERO', 0.95, (-190, -60), ['charge card passed between hands (generic)'])
ct = new_layer(W, 500, 'counter'); ct.rect(0, 160, W, 500, '#6A3E26', grad=0.2, streak=0.1); ct.rect(0, 140, W, 170, '#8A5634'); ct.rect(1700, -60, 2100, 160, '#4A4E52', grad=0.25); ct.tag('till'); ct.rect(200, 60, 400, 160, '#E9C86A'); ct.tag('candy jar'); ct.rect(600, 100, 760, 160, '#F2EDE0'); ct.tag('receipt pad')
s.layer('counter', ct, 'MID', 1.0, (-190, 820), ['shop counter', 'till', 'candy jar', 'receipt pad'])
s.atmo = [dict(kind='dust', count=40, box=[0, 0, 1920, 1080], color='#FFFFFF', opacity=0.35)]
s.save()

# 7.3 Freight train across the plains
s = Shot('s7_3', 12.0, 'wide', cam('track', 12.0, 1.0), 'A railroad across America')
bg = new_layer(W + 400, H, 'plains'); sky(bg, '#9EC0D8', '#F4E6C4'); clouds(bg, rng, 7, 60, 380, col='#FFF6E6')
bg.poly([(0, 760), (800, 700), (1600, 740), (W + 400, 690), (W + 400, 900), (0, 900)], '#A8A06A'); bg.tag('distant prairie'); bg.tag('big sky'); bg.tag('farmhouse'); house(bg, 400, 760, 120, 80, '#E9E2D2', rng=rng, porch=False)
for x in (1400, 1520, 1640): bg.rect(x, 520, x + 100, 780, '#D9CDB4', grad=0.2, light=(1, 0)); bg.ellipse(x + 50, 520, 50, 20, '#C9BCA4')
bg.tag('grain elevators'); bg.tag('windmill'); bg.rect(2300, 600, 2310, 780, '#5A5048'); [bg.stroke([(2305, 600), (2305 + 60 * np.cos(a), 600 + 60 * np.sin(a))], '#5A5048', 4) for a in np.linspace(0, 6, 6)]
s.layer('bg', bg, 'BG', 0.3, (-190, -100))
mid = new_layer(W + 600, H, 'train'); mid.rect(0, 860, W + 600, 1000, '#C8B080', rough=0); mid.tag('wheat fields'); mid.rect(0, 840, W + 600, 860, '#5A5048'); mid.tag('rail line')
mid.rect(100, 640, 520, 840, '#2E3236', grad=0.25); mid.rect(380, 560, 520, 700, '#2E3236'); mid.rect(160, 600, 200, 640, '#2E3236'); mid.tag('locomotive')
for k in range(8):
    x = 540 + k * 300; mid.rect(x, 680, x + 280, 840, ['#6E3A2C', '#8A5A3A', '#4A5A6A', '#B8322B'][k % 4], grad=0.2, light=(1, -1)); mid.ellipse(x + 50, 845, 26, 26, '#1E1E20'); mid.ellipse(x + 230, 845, 26, 26, '#1E1E20')
mid.tag('boxcars'); mid.tag('hopper cars'); mid.tag('telegraph poles'); [mid.rect(x, 600, x + 10, 860, '#5A4632') for x in range(80, W + 600, 500)]; mid.tag('fence posts')
s.layer('train', mid, 'MID', 0.7, (-190, -100), path=[[0, -190, -100], [12, -600, -100]])
s.layers[-1]['layer'] = 'HERO'; s.layers[-1]['objects'] = ['freight train crossing the plains']
md2 = new_layer(W, H, 'mid2'); [md2.ellipse(x, 1020, 160, 40, '#B8A070') for x in range(0, W, 300)]; md2.tag('haystacks'); md2.tag('dirt road'); md2.stroke([(0, 1100), (W, 1060)], '#C9B48A', 40); md2.tag('pickup truck'); car(md2, 1400, 1080, 260, '#5A6E4A', era=1950)
for k in range(6): md2.tag(['fence', 'cattle', 'barn', 'silo', 'mailbox', 'crows'][k])
md2.rect(300, 920, 500, 1040, '#8A2E2A'); md2.poly([(290, 920), (400, 860), (510, 920)], '#5A2420', smooth=False); [md2.ellipse(800 + k * 80, 1040, 40, 24, '#3A2A22') for k in range(3)]
s.layer('mid2', md2, 'MID', 0.85, (-190, -60))
gr = new_layer(W, 600, 'grass'); [gr.stroke([(x, 600), (x + rng.uniform(-30, 30), 600 - rng.uniform(180, 360))], ['#A8A058', '#C8B070', '#8E8A48'][x % 3], 10, 2) for x in range(0, W, 16)]
s.layer('grass', gr, 'FG', 1.5, (-190, 700), ['prairie grass'], blur=4, sway=[1.5, 3])
fp = new_layer(300, 1100, 'post'); fp.rect(120, 200, 180, 1100, '#5A4632')
s.layer('post', fp, 'FG', 1.6, (1600, 200), ['fence post'], blur=5)
s.atmo = [dict(kind='birds', count=6, y=200), dict(kind='haze', y=600, height=300, color='#F4E6C4', opacity=0.15)]
s.save()

# 7.4 Furniture store and candy shop (generic)
s = Shot('s7_4', 10.0, 'medium', cam('pan', 10.0, 0.8), 'Furniture, candy, and more')
bg = new_layer(W, H, 'row'); sky(bg, '#BFD6E0', '#F4E8CC'); building(bg, 0, 950, 1100, 800, '#C9B8A0', rng=rng, cornice=True, tag='furniture store')
building(bg, 1150, 950, 1150, 760, '#E9DCC8', rng=rng, cornice=True, tag='candy shop'); bg.tag('striped awning'); bg.tag('sky'); bg.tag('neighbouring roofs')
s.layer('bg', bg, 'BG', 0.35, (-190, -100))
mid = new_layer(W, H, 'windows'); mid.rect(80, 600, 1020, 940, '#2E3A44', grad=0.3); mid.rect(130, 760, 600, 900, '#8A5A3A'); mid.rect(140, 700, 300, 760, '#8A5A3A'); mid.rect(700, 700, 950, 900, '#5E6E4A'); mid.tag('sofa in the window'); mid.tag('armchair'); mid.tag('lamps')
mid.rect(1220, 600, 2200, 940, '#2E3A44', grad=0.3); [mid.ellipse(1300 + k * 120, 820, 50, 70, ['#E9C86A', '#C8322B', '#F2EDE0', '#7A4E2E'][k % 4]) for k in range(7)]; mid.tag('candy boxes'); mid.tag('candy jars')
mid.poly([(1200, 520), (2240, 520), (2280, 600), (1160, 600)], '#C8322B', smooth=False); mid.tag('awning'); mid.rect(0, 950, W, H, '#B8B0A0', rough=0); mid.tag('sidewalk')
s.layer('windows', mid, 'MID', 0.7, (-190, -100))
cr = new_layer(W, H, 'shoppers'); crowd(cr, rng, 6, 200, 2000, 1060, 330, palette=('#C87A3A', '#5E6E8A', '#7A3A34', '#E9C86A'), tag='customers')
s.layer('shoppers', cr, 'HERO', 0.9, (-190, -100), ['customers going in and out'])
fg = new_layer(600, 800, 'bench'); fg.rect(50, 300, 550, 360, '#3E6A5A'); fg.rect(80, 360, 110, 800, '#2E3436'); fg.rect(490, 360, 520, 800, '#2E3436')
s.layer('bench', fg, 'FG', 1.5, (1500, 650), ['street bench'], blur=4)
s.atmo = [dict(kind='dust', count=40, box=[0, 300, 1920, 1000], color='#FFF0D0', opacity=0.35), dict(kind='birds', count=3, y=150)]
s.save()

# 7.5 Modern store with phones on tables (generic, no logo)
s = Shot('s7_5', 10.0, 'medium', cam('push', 10.0, 0.8), 'Apple: a modern bet')
bg = new_layer(W, H, 'mall'); bg.rect(0, 0, W, H, '#DCE2E4', grad=0.2, rough=0); [bg.rect(x, 0, x + 12, 900, '#B8C0C4') for x in range(0, W, 280)]; bg.tag('glass facade'); bg.tag('ceiling lights'); [bg.ellipse(x, 40, 60, 14, '#FFFFFF') for x in range(140, W, 280)]
bg.rect(0, 880, W, H, '#C9CED0', rough=0); bg.tag('polished floor'); bg.tag('street outside'); bg.tag('trees outside'); [bg.ellipse(x, 400, 80, 100, '#9AB48A', alpha=0.5) for x in (300, 1100, 1900)]
s.layer('bg', bg, 'BG', 0.3, (-190, -100))
mid = new_layer(W, H, 'tables')
for x in (200, 1000, 1700): mid.rect(x, 780, x + 520, 820, '#C8A47A', grad=0.2); mid.rect(x + 40, 820, x + 70, 1000, '#9A8060'); mid.rect(x + 450, 820, x + 480, 1000, '#9A8060'); [mid.rect(x + 40 + k * 110, 760, x + 100 + k * 110, 782, '#2E3236') for k in range(4)]
mid.tag('wooden tables'); mid.tag('phones on display'); mid.tag('tablets'); crowd(mid, rng, 8, 100, 2200, 1000, 440, palette=('#5E6E8A', '#C87A3A', '#3E4A5A', '#8E9A58', '#B8322B'), tag='crowd of shoppers'); mid.tag('staff in blue shirts'); mid.tag('laptops')
s.layer('tables', mid, 'MID', 0.7, (-190, -80))
hd = new_layer(1100, 800, 'phone'); hand(hd, 500, 460, 300, AGE['elder']['skin'], AGE['elder']['sh'], angle=-20, grip=True); hd.rect(560, 260, 700, 520, '#1E1E22', grad=0.2); hd.rect(575, 280, 685, 500, '#6E8EA8', grad=0.4)
s.layer('phone', hd, 'HERO', 1.0, (700, 380), ['a hand holding a smartphone (generic)'])
fg = new_layer(900, 500, 'display'); fg.rect(0, 200, 900, 500, '#F2EDE0', grad=0.2); fg.rect(0, 180, 900, 210, '#C8A47A')
s.layer('display', fg, 'FG', 1.45, (-250, 830), ['display table edge'], blur=5)
s.atmo = [dict(kind='haze', y=200, height=600, color='#FFFFFF', opacity=0.12), dict(kind='dust', count=40, box=[0, 0, 1920, 900], color='#FFFFFF', opacity=0.3)]
s.save()

# 7.6 Compounding: a sapling becomes a vast tree over the seasons; Warren reading beneath
s = Shot('s7_6', 25.0, 'wide', [[0, 960, 600, 1.12], [25, 960, 540, 1.0]], 'Compounding')
bg = new_layer(W, H, 'meadow'); sky(bg, '#F2C894', '#F8E8C8'); clouds(bg, rng, 6, 60, 300, col='#FBE0B8')
bg.poly([(0, 700), (700, 620), (1400, 680), (W, 600), (W, 900), (0, 900)], '#9AA06A', grad=0.2); bg.tag('rolling hills'); bg.tag('sunset sky'); bg.tag('distant farm'); house(bg, 1800, 700, 160, 100, '#E9E2D2', rng=rng, porch=False)
bg.tag('far trees'); [tree(bg, x, 700, 120, '#7E8F55') for x in (300, 500, 2100)]; bg.tag('river'); bg.stroke([(0, 820), (900, 780), (W, 830)], '#9AC0C8', 24, 16, alpha=0.7)
s.layer('bg', bg, 'BG', 0.3, (-190, -110))
ground = new_layer(W, H, 'ground'); ground.rect(0, 880, W, H, '#8E9A58', rough=0); ground.tag('meadow'); [ground.ellipse(rng.uniform(0, W), rng.uniform(900, 1200), 8, 8, ['#F2EDE0', '#E9C86A', '#C87A8A'][k % 3]) for k in range(80)]; ground.tag('wildflowers')
ground.rect(1500, 860, 1900, 900, '#8A6A4A'); ground.tag('stone wall'); ground.tag('path'); ground.stroke([(0, 1150), (900, 1000), (1300, 940)], '#C9B48A', 40, 14); ground.tag('fence'); [ground.rect(x, 820, x + 12, 900, '#6E5A44') for x in range(1950, W, 60)]; ground.tag('rabbits'); ground.ellipse(400, 1000, 20, 14, '#8A7A66'); ground.tag('picnic basket'); ground.ellipse(1250, 1010, 50, 30, '#B88A50'); ground.tag('stack of annual reports'); ground.rect(1300, 990, 1400, 1030, '#E9E2D2'); ground.tag('butterflies')
s.layer('ground', ground, 'MID', 0.7, (-190, -100))
cols = [('#9AB060', 0.25), ('#7E9A50', 0.5), ('#C8963A', 0.75), ('#6E8048', 1.0)]
Ls = []
for k, (c, g) in enumerate(cols):
    L = new_layer(1600, 1300, f'tree{k}'); h = 200 + 1000 * g; base = 1200; tw = 20 + 60 * g
    L.poly([(800 - tw, base), (800 - tw * 0.6, base - h * 0.55), (800 + tw * 0.6, base - h * 0.55), (800 + tw, base)], '#6A5038', grad=0.3, light=(1, 0))
    for b in range(int(3 + 6 * g)): a = -0.4 - 2.4 * b / max(1, int(3 + 6 * g)); L.stroke([(800, base - h * 0.5), (800 + h * 0.45 * np.cos(a), base - h * 0.5 + h * 0.35 * np.sin(a))], '#6A5038', tw * 0.4, 4)
    for b in range(int(6 + 30 * g)): L.ellipse(800 + rng.uniform(-1, 1) * h * 0.5, base - h * 0.6 + rng.uniform(-1, 0.6) * h * 0.4, 60 + 140 * g, 40 + 100 * g, c, alpha=0.9)
    Ls.append(L)
s.frames([f'tree{k}' for k in range(4)], Ls, 'HERO', 0.85, (100, -320), ['the tree of compounding (sapling to giant)'], schedule=[[0, 0], [6, 1], [12, 2], [18, 3]])
wr = new_layer(700, 700, 'warren'); person(wr, 300, 680, 420, '#4E5A6A', skin=AGE['middle']['skin'], hair=AGE['middle']['hair'], sit=True, paper=True)
s.layer('warren', wr, 'HERO', 0.9, (950, 250), ['middle-aged Warren reading under the tree'])
gr = new_layer(W, 600, 'grass'); [gr.stroke([(x, 600), (x + rng.uniform(-30, 30), 600 - rng.uniform(150, 320))], ['#6E7E40', '#8E9A50', '#A8A058'][x % 3], 10, 2) for x in range(0, W, 18)]
s.layer('grass', gr, 'FG', 1.5, (-190, 420), ['tall grass'], blur=4, sway=[1.5, 3])
br = new_layer(900, 420, 'branch'); br.stroke([(0, 60), (300, 120), (620, 90), (880, 160)], '#5A4632', 18, 6); [br.ellipse(40 + k * 34, 120 + 60 * np.sin(k), 46, 30, ['#7E8F55', '#C8963A', '#8E9A58'][k % 3]) for k in range(24)]
s.layer('branch', br, 'FG', 1.6, (-200, -20), ['overhanging branch'], blur=4, sway=[1, 4])
s.atmo = [dict(kind='leaves', count=20, color='#C8963A', drift=220, life=6), dict(kind='birds', count=6, y=200), dict(kind='haze', y=600, height=300, color='#F8D8A8', opacity=0.15)]
s.save()
print('scene 7 ok')
