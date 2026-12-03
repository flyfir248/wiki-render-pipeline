import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *; from props import hand, LINE, books, newspaper
import numpy as np, json
rng = np.random.default_rng(606)
W, H = 2300, 1250
SUIT = dict(top='#4E5A6A', top_hi='#6E7A8A', shirt='#F2EDE0', vest='#2E3A4A')
def smoke(L, x, y, n=6, col='#D8D0C4'):
    for k in range(n): L.ellipse(x + k * 22 + rng.uniform(-8, 8), y - k * 50, 30 + k * 12, 24 + k * 9, col, alpha=0.6 - k * 0.07)
def mill(L, x, base, w, h, col='#9A4E3A', stacks=2, tag=None):
    L.rect(x, base - h, x + w, base, col, grad=0.25, light=(1, -1), streak=0.08)
    for r in range(int(h // 90)):
        for c in range(int(w // 80)): L.rect(x + 20 + c * 80, base - h + 25 + r * 90, x + 60 + c * 80, base - h + 80 + r * 90, '#3E4A52', grad=0.3)
    L.rect(x - 10, base - h - 20, x + w + 10, base - h, '#6E3A2C')
    for k in range(stacks):
        sx = x + w * (0.2 + 0.5 * k); L.rect(sx, base - h - 300, sx + 50, base - h, '#7A3E2E', grad=0.3, light=(1, 0)); smoke(L, sx + 25, base - h - 330)
    if tag: L.tag(tag)

# 6.1 New England textile mill by a river, 1962
s = Shot('s6_1', 10.0, 'wide', cam('crane_down', 10.0, 1.0), 'Berkshire Hathaway, New Bedford, 1962')
bg = new_layer(W, H, 'valley'); sky(bg, '#AFC2CC', '#E9DEC6'); clouds(bg, rng, 6, 60, 300, col='#E9E2D6')
bg.poly([(0, 640), (500, 470), (900, 560), (1400, 430), (1900, 540), (W, 470), (W, 900), (0, 900)], '#7E8E70', grad=0.2); bg.tag('rolling hills')
bg.poly([(0, 720), (600, 610), (1200, 680), (1800, 600), (W, 660), (W, 900), (0, 900)], '#6A7A5E', grad=0.2); bg.tag('far woods')
for i in range(5): house(bg, 80 + i * 200, 760, 150, 120, ['#D9CDB4', '#C9B8A0'][i % 2], rng=rng, porch=False)
bg.tag('mill-town houses'); bg.tag('church steeple'); bg.poly([(1950, 760), (1980, 560), (2010, 760)], '#E9E2D6', smooth=False)
bg.rect(1200, 760, 1900, 790, '#5A5048'); [bg.rect(x, 790, x + 20, 880, '#5A5048') for x in range(1220, 1900, 120)]; bg.tag('railway bridge')
s.layer('bg', bg, 'BG', 0.35, (-190, -110))
mid = new_layer(W, H, 'mill'); mill(mid, 300, 900, 1200, 420, tag='brick textile mill'); mill(mid, 1550, 900, 600, 300, '#8A4636', stacks=1, tag='mill annex')
mid.tag('smokestacks'); mid.rect(0, 900, W, 960, '#8A8274', rough=0); mid.tag('mill yard')
mid.rect(0, 960, W, H, '#4E6A78', grad=0.3, light=(0, -1)); [mid.stroke([(rng.uniform(0, W), 1000 + k * 25), (rng.uniform(0, W), 1002 + k * 25)], '#9AB4C0', 4, alpha=0.6, smooth=False) for k in range(10)]; mid.tag('river')
crowd(mid, rng, 7, 400, 1400, 905, 110, palette=('#4A5A6A', '#6E5A44', '#3E4A3A'), tag='mill workers')
mid.rect(1600, 840, 1780, 900, '#5A6E4A', grad=0.2); mid.rect(1780, 860, 1840, 900, '#5A6E4A'); mid.ellipse(1640, 900, 18, 18, '#1E1E20'); mid.ellipse(1800, 900, 18, 18, '#1E1E20'); mid.tag('delivery truck')
mid.tag('water tower'); mid.rect(1300, 280, 1320, 480, '#6E4E36'); mid.ellipse(1310, 260, 60, 40, '#7A5A40')
s.layer('mill', mid, 'MID', 0.7, (-190, -130))
hw = new_layer(400, 500, 'warrenwalk'); person(hw, 200, 480, 200, '#4E5A6A', hat='#2E2A26', skin=AGE['young']['skin'], hair=AGE['young']['hair'])
s.layer('warrenwalk', hw, 'HERO', 0.8, (850, 400), ['young Warren arriving at the mill gate'], path=[[0, 850, 330], [10, 1000, 330]])
fn = new_layer(W, 500, 'fence'); [fn.rect(x, 120, x + 12, 500, '#5A5A5E') for x in range(0, W, 70)]
for y in range(120, 500, 40): fn.stroke([(0, y), (W, y + 30)], '#7A7A80', 3, alpha=0.7, smooth=False)
fn.rect(0, 100, W, 130, '#4A4A4E'); fn.tag('chain-link fence')
s.layer('fence', fn, 'FG', 1.5, (-190, 700), ['chain-link fence'], blur=4)
br = new_layer(900, 420, 'branch'); br.stroke([(0, 60), (300, 120), (620, 90), (880, 160)], '#4A3A2A', 18, 6); [br.ellipse(40 + k * 34, 120 + 60 * np.sin(k), 46, 30, ['#6E7E4E', '#8E8A48', '#A07A38'][k % 3]) for k in range(22)]
s.layer('branch', br, 'FG', 1.6, (1450, -130), ['branch'], blur=4, sway=[1, 4])
s.atmo = [dict(kind='haze', y=500, height=400, color='#D8D0C4', opacity=0.18), dict(kind='birds', count=6, y=200), dict(kind='dust', count=40, box=[200, 0, 1800, 400], color='#C8C0B4', opacity=0.35)]
s.grade = {'contrast': 1.02, 'saturation': 0.9}
s.save()

# 6.2 Mill floor, looms
s = Shot('s6_2', 10.0, 'medium', cam('track', 10.0, 0.8), 'A dying textile business')
bg = new_layer(W, H, 'floor'); bg.rect(0, 0, W, H, '#8A7A66', grad=0.2, light=(1, -1), rough=0)
for x in range(60, W, 380): window(bg, x, 80, x + 260, 520, '#D8E2E2', frame='#6E6458')
bg.tag('tall factory windows'); [bg.rect(x, 0, x + 30, 900, '#5A5048') for x in range(0, W, 380)]; bg.tag('iron columns'); bg.rect(0, 880, W, H, '#6E6458', rough=0); bg.tag('worn floorboards'); bg.tag('overhead line shafts'); bg.rect(0, 40, W, 60, '#4A4038')
s.layer('bg', bg, 'BG', 0.3, (-190, -100))
mid = new_layer(W, H, 'looms')
for k, x in enumerate(range(0, W, 460)):
    mid.rect(x + 40, 520, x + 400, 880, '#4A4E52', grad=0.25, light=(1, -1)); mid.rect(x + 60, 560, x + 380, 640, '#E9E2D2', grad=0.2); [mid.stroke([(x + 70, 650 + r * 30), (x + 370, 650 + r * 30)], '#C9C0B0', 3, alpha=0.6, smooth=False) for r in range(6)]
    mid.ellipse(x + 100, 520, 40, 40, '#2E3236'); mid.ellipse(x + 340, 520, 40, 40, '#2E3236')
mid.tag('looms'); mid.tag('cloth on the looms'); mid.tag('belt wheels')
for x in (330, 1250, 2080): person(mid, x, 900, 420, ['#6E5A44', '#4A5A6A', '#8A6A44'][x % 3], dress=(x == 1250))
mid.tag('loom workers'); mid.tag('bobbin racks'); [mid.rect(x, 760, x + 18, 860, '#E9DCC2') for x in range(1620, 1760, 24)]; mid.tag('cotton bales'); mid.ellipse(900, 900, 90, 40, '#E9E2D2')
s.layer('looms', mid, 'MID', 0.7, (-190, -80))
hero = new_layer(1100, 1300, 'foreman'); person(hero, 550, 1200, 900, '#5E5444', hat='#3A2E26', tag='mill foreman checking cloth'); hero.rect(620, 700, 820, 760, '#E9E2D2')
s.layer('foreman', hero, 'HERO', 0.95, (300, -80), ['mill foreman checking cloth'])
cart = new_layer(800, 600, 'cart'); cart.rect(60, 200, 740, 480, '#6A5040', grad=0.2); [cart.ellipse(160 + k * 120, 230, 60, 50, '#F2EDE0') for k in range(5)]; cart.ellipse(150, 520, 50, 50, '#1E1E20'); cart.ellipse(650, 520, 50, 50, '#1E1E20')
s.layer('cart', cart, 'FG', 1.45, (1350, 640), ['bobbin cart'], blur=4)
s.atmo = [dict(kind='shafts', x=500, angle=25, count=5, color='#FFF6E0', opacity=0.75), dict(kind='dust', count=120, box=[0, 0, 1920, 1000], color='#FFFFFF', opacity=0.5)]
s.grade = {'contrast': 1.04, 'saturation': 0.88}
s.save()

# 6.3 The sign on the brick (letters added in edit)
s = Shot('s6_3', 10.0, 'close', cam('drift', 10.0), 'BERKSHIRE HATHAWAY sign (lettered in edit)')
bg = new_layer(W, H, 'brick'); bg.rect(0, 0, W, H, '#8E4636', grad=0.25, light=(1, -1), rough=0)
for r in range(0, H, 46):
    bg.stroke([(0, r), (W, r)], '#C9B8A0', 3, alpha=0.5, smooth=False)
    for c in range((r // 46 % 2) * 60, W, 120): bg.stroke([(c, r), (c, r + 46)], '#C9B8A0', 3, alpha=0.4, smooth=False)
bg.tag('weathered brick wall')
s.layer('bg', bg, 'BG', 0.4, (-190, -100), blur=1.0)
sg = new_layer(1800, 500, 'sign'); sg.rect(60, 80, 1740, 420, '#E2D6BC', grad=0.25, light=(1, -1), streak=0.1); sg.rect(40, 60, 1760, 90, '#4A3A2E'); sg.rect(40, 410, 1760, 440, '#4A3A2E')
[sg.ellipse(rng.uniform(100, 1700), rng.uniform(120, 380), rng.uniform(20, 70), rng.uniform(8, 24), '#B8A88A', alpha=0.5) for _ in range(20)]
s.layer('sign', sg, 'HERO', 0.9, (60, 300), ['weathered company sign (letters in edit)'])
md = new_layer(W, H, 'mid'); md.rect(100, 900, 160, H, '#3E3A36'); md.ellipse(130, 880, 60, 30, '#3E3A36'); md.tag('gas lamp bracket'); md.stroke([(1900, 0), (1950, 800), (1930, H)], '#5A5A5E', 12, 8); md.tag('drainpipe'); md.poly([(1600, 900), (1800, 880), (1820, H), (1580, H)], '#5A6E4A'); md.tag('ivy')
s.layer('mid', md, 'MID', 0.8, (-190, -100))
s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1920, 1080], color='#FFF0D0', opacity=0.35)]
s.save()

# 6.4 Warren, 35, reading the mill accounts, 1965
s = Shot('s6_4', 12.0, 'medium', cam('push', 12.0, 0.9), 'Taking control, 1965')
bg = new_layer(W, H, 'office'); bg.rect(0, 0, W, H, '#A8987E', grad=0.25, light=(-1, -1), rough=0); bg.rect(0, 0, W, 120, '#8A7A66')
window(bg, 1350, 140, 2050, 700, '#B8C4C4'); mill(bg, 1360, 700, 680, 300, '#9A5E4A', stacks=1); bg.tag('window onto the mill'); bg.tag('wood panelling')
bg.rect(100, 200, 500, 700, '#5A3A22'); [books(bg, 110, y, 490, 100, rng) for y in (300, 420, 540, 660)]; bg.tag('shelves of ledgers'); bg.rect(700, 160, 900, 360, '#E9E2D2'); bg.tag('wall calendar')
s.layer('bg', bg, 'BG', 0.3, (-190, -100))
war = new_layer(1300, 1400, 'warren'); bust(war, 600, 430, 460, 'young', expr='focus', look=(0.5, 1.0), outfit=SUIT)
s.layer('warren', war, 'HERO', 0.95, (250, -40), ['Warren reading the mill accounts'], blinks=[2.5, 7.5, 10.5])
dk = new_layer(1920, 400, 'desk'); desk(dk, 80, '#5A3A22'); stack(dk, 1000, 90, 380, 6, cols=('#2E4A52', '#7A2E2A', '#4E6A44', '#E9E2D2')); dk.rect(400, 20, 800, 100, '#EFE8D4'); [dk.stroke([(430, 40 + r * 14), (770, 40 + r * 14)], '#8A8274', 2, smooth=False) for r in range(4)]
dk.rect(1500, 30, 1620, 90, '#1E1E22'); dk.ellipse(250, 70, 60, 24, '#E9E2D2'); dk.tag('ledger'); dk.tag('telephone'); dk.tag('coffee cup')
s.layer('desk', dk, 'MID', 1.0, (0, 880), ['desk', 'open accounts ledger', 'stack of ledgers', 'telephone', 'coffee cup', 'cloth sample'])
s.layers.append(dict(src='../t2/lamp.png', layer='FG', depth=1.25, pos=[-170, -150], blur=3, objects=['desk lamp']))
s.atmo = [dict(kind='shafts', x=1500, angle=-25, count=3, color='#FFF0D0', opacity=0.6), dict(kind='dust', count=60, box=[600, 100, 1900, 900], color='#FFF0D0', opacity=0.45)]
s.save()

# 6.5 Insurance: premiums flow in (painted metaphor of float)
s = Shot('s6_5', 13.0, 'wide', cam('pull', 13.0, 1.0), 'Insurance float')
bg = new_layer(W, H, 'ins'); bg.rect(0, 0, W, H, '#C9BCA4', grad=0.2, light=(1, -1), rough=0)
for x in (100, 800, 1500): window(bg, x, 100, x + 560, 560, '#BFD0D8')
bg.tag('office windows'); bg.rect(0, 760, W, H, '#8A7A66', rough=0); bg.tag('wall clock'); bg.rect(1900, 600, 2200, 760, '#B8A888'); bg.tag('notice board'); bg.rect(60, 560, 80, 760, '#4A3020'); bg.tag('coat rack'); bg.ellipse(1150, 640, 50, 50, '#F2EDE0'); bg.tag('ceiling lights'); [bg.ellipse(x, 40, 80, 20, '#FFF6D0') for x in (400, 1150, 1900)]
s.layer('bg', bg, 'BG', 0.3, (-190, -100))
mid = new_layer(W, H, 'clerks')
for k, x in enumerate(range(150, W, 420)):
    mid.rect(x, 830, x + 340, 870, '#6E4E36'); mid.rect(x + 20, 870, x + 40, 1000, '#4A3020'); mid.rect(x + 300, 870, x + 320, 1000, '#4A3020'); person(mid, x + 170, 960, 380, ['#E9DCC2', '#D9D2C8', '#C9D2DC'][k % 3], sit=True); mid.rect(x + 60, 790, x + 160, 830, '#F2EDE0')
mid.tag('clerks at desks'); mid.tag('premium cards'); mid.tag('typewriters'); mid.tag('filing trays'); mid.tag('adding machines'); mid.tag('in-trays'); mid.tag('telephones'); mid.tag('desk lamps')
s.layer('clerks', mid, 'MID', 0.65, (-190, -60))
pipe = new_layer(W, H, 'float')
pipe.stroke([(-50, 420), (500, 440), (1000, 380), (1500, 420), (2350, 360)], '#3E6A7A', 80, 80, alpha=0.95); pipe.stroke([(-50, 410), (500, 430), (1000, 370), (1500, 410), (2350, 350)], '#7AA8B8', 26, 26, alpha=0.8)
for k in range(14): x = 100 + k * 160; pipe.ellipse(x, 300 + 40 * np.sin(k), 40, 26, '#7AA05A'); pipe.stroke([(x, 330 + 40 * np.sin(k)), (x + 20, 400)], '#7AA05A', 6, 2, alpha=0.6)
pipe.tag('premium money flowing into a pipe (float metaphor)')
s.layer('float', pipe, 'HERO', 0.9, (-190, -80), ['premiums flowing into the float pipe'], path=[[0, -190, -80], [13, -260, -80]])
fg = new_layer(900, 800, 'cab'); fg.rect(100, 0, 800, 800, '#5E6E6A', grad=0.3); [fg.rect(140, 40 + k * 190, 760, 200 + k * 190, '#6E7E7A', grad=0.2) for k in range(4)]
s.layer('cab', fg, 'FG', 1.45, (-200, 500), ['filing cabinet'], blur=4)
fg2 = new_layer(600, 700, 'plant'); [fg2.ellipse(300 + 120 * np.cos(a), 300 + 100 * np.sin(a), 90, 40, '#4E6A3E') for a in np.linspace(0, 6.2, 9)]; fg2.rect(220, 420, 380, 700, '#8A5A3A')
s.layer('plant', fg2, 'FG', 1.5, (1650, 520), ['potted plant'], blur=5)
s.atmo = [dict(kind='dust', count=70, box=[0, 0, 1920, 900], color='#FFFFFF', opacity=0.4), dict(kind='haze', y=300, height=500, color='#F2EDE0', opacity=0.1)]
s.save()

# 6.6 Metaphor: the mill opens into a landscape of businesses
s = Shot('s6_6', 15.0, 'wide', cam('crane_up', 15.0, 1.2), 'From one mill to many businesses')
bg = new_layer(W, H, 'land'); sky(bg, '#F2C894', '#F8E8C8'); clouds(bg, rng, 6, 60, 300, col='#FBE0B8')
bg.poly([(0, 620), (500, 520), (1100, 600), (1700, 500), (W, 580), (W, 900), (0, 900)], '#9AA06A', grad=0.2); bg.tag('golden hills'); bg.tag('sunset sky'); bg.tag('distant town'); bg.stroke([(0, 860), (700, 820), (1400, 870), (W, 830)], '#7AA8B8', 30, 20, alpha=0.8); bg.tag('river'); bg.rect(1900, 520, 1980, 700, '#D9CDB4'); bg.tag('grain elevator')
for i in range(8): building(bg, 100 + i * 270, 700, 160, 120 + (i * 37) % 120, '#C9B8A0', rng=rng, cornice=False)
s.layer('bg', bg, 'BG', 0.3, (-190, -110))
mid = new_layer(W, H, 'businesses')
mill(mid, 120, 900, 520, 260, tag='the old mill'); building(mid, 760, 900, 360, 360, '#D9CDB4', rng=rng, cornice=True, tag='insurance office')
mid.rect(1180, 760, 1520, 900, '#B8322B', grad=0.2); mid.rect(1180, 720, 1520, 760, '#F2EDE0'); mid.tag('candy shop')
mid.rect(1580, 700, 1980, 900, '#5E6E8A', grad=0.2); mid.tag('furniture store'); mid.rect(2000, 800, 2300, 900, '#6E5A44'); mid.tag('newspaper office')
mid.rect(0, 900, W, 940, '#6E6A66'); [mid.rect(x, 940, x + 10, 960, '#4A3A2E') for x in range(0, W, 40)]; mid.tag('railroad')
for k in range(5): mid.rect(300 + k * 170, 860, 450 + k * 170, 930, ['#6E3A2C', '#4A5A6A', '#8A6A44'][k % 3], grad=0.2)
mid.tag('freight train'); mid.rect(0, 960, W, H, '#7E8E58', rough=0); mid.tag('fields')
s.layer('businesses', mid, 'MID', 0.7, (-190, -100))
tr = new_layer(700, 1100, 'tree'); tree(tr, 350, 1080, 1000, '#6E8048', tag='big oak')
s.layer('tree', tr, 'FG', 1.4, (-250, 100), ['oak tree'], blur=3, sway=[0.6, 5])
wr = new_layer(500, 700, 'warren'); person(wr, 250, 680, 300, '#4E5A6A', hat='#2E2A26', skin=AGE['middle']['skin'], hair=AGE['middle']['hair'])
s.layer('warren', wr, 'HERO', 0.9, (950, 360), ['Warren looking out over his businesses'])
gr = new_layer(W, 700, 'grass'); [gr.stroke([(x, 700), (x + rng.uniform(-30, 30), 700 - rng.uniform(250, 420))], ['#6E7E40', '#8E9A50', '#A8A058'][x % 3], 10, 2) for x in range(0, W, 18)]
s.layer('grass', gr, 'FG', 1.5, (-190, 360), ['tall grass'], blur=4, sway=[1.5, 3])
s.atmo = [dict(kind='birds', count=8, y=220), dict(kind='haze', y=500, height=400, color='#F8D8A8', opacity=0.18), dict(kind='dust', count=50, box=[0, 200, 1920, 900], color='#FFE8C0', opacity=0.4)]
s.save()
print('scene 6 ok')
