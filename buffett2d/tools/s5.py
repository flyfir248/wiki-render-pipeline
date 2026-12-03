import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *; from props import hand, LINE, books, newspaper
import numpy as np, json
rng = np.random.default_rng(505)
W, H = 2300, 1250
SUIT = dict(top='#4E5A6A', top_hi='#6E7A8A', shirt='#F2EDE0', vest='#2E3A4A')

def talkframes(s, name, age, x, y, size, pos, depth, kind, objects, look=(1, 0), flip=False, expr='talk', blinks=None, sched=None, extra=None, Wl=1100, Hl=1300, outfit=None):
    names = []
    for k, (e, m) in enumerate([(expr, None), ('neutral', 'M')]):
        L = new_layer(Wl, Hl, f'{name}{k}'); bust(L, x, y, size, age, expr=e, look=look, flip=flip, mouth=m, outfit=outfit)
        if extra: extra(L)
        n = f'{name}{k}'; names.append(n)
        if MODE == 'ops': L.save(f'{s.dir}/{n}.ops.json')
        else: paint.layer_png(L, f'{s.dir}/{n}.png')
    d = dict(src=names[0] + '.png', frames=[n + '.png' for n in names], layer=kind, depth=depth, pos=list(pos), objects=objects)
    if sched: d['schedule'] = sched
    if blinks: d['blinks'] = blinks
    s.layers.append(d)

TALK = [[0, 1], [1.0, 0], [1.4, 1], [1.8, 0], [2.3, 1], [2.9, 0], [3.3, 1], [4.0, 0], [4.5, 1], [5.2, 0], [5.6, 1], [6.5, 0], [7.0, 1], [7.6, 0], [8.1, 1], [9.0, 0], [9.5, 1], [10.2, 0], [10.6, 1]]

# 5.1 Omaha 1956 street, the Buffett house
s = Shot('s5_1', 10.0, 'wide', cam('pan', 10.0, 0.9), 'Back home to Omaha, 1956')
bg = new_layer(W, H, 'street'); sky(bg, '#BFD6E0', '#F4E8CC'); clouds(bg, rng, 6, 60, 300)
for i in range(5): house(bg, 40 + i * 460, 820, 400, 300 + (i % 2) * 50, ['#E9DCC2', '#C9D2C4', '#E2C8A8', '#D2C4B4', '#C8B8A0'][i], rng=rng, tag=f'neighbour house {i}')
bg.rect(0, 820, W, H, '#8EA060', rough=0); bg.tag('front lawns'); bg.tag('distant water tower'); bg.rect(2100, 300, 2140, 600, '#9AA4A8'); bg.ellipse(2120, 290, 80, 50, '#B4BCC0')
s.layer('bg', bg, 'BG', 0.35, (-190, -110))
mid = new_layer(W, H, 'mid')
house(mid, 820, 960, 620, 420, '#E6D8BC', roofcol='#4E3A30', rng=rng, tag='the Buffett house (stucco, gabled)')
for x in (250, 1700, 2150): tree(mid, x, 980, 480, ['#7E8F55', '#8E9A58', '#6E8048'][x % 3])
mid.tag('elm trees'); mid.rect(0, 980, W, 1060, '#B8B0A0', rough=0); mid.tag('sidewalk'); mid.rect(0, 1060, W, H, '#6E6A66', rough=0); mid.tag('street')
car(mid, 1450, 1040, 420, '#7A2E2A', era=1950, tag='car in the driveway')
person(mid, 520, 1010, 230, '#5E6E8A', hat='#3A2E26', tag='neighbour with a hat'); person(mid, 600, 1010, 160, '#C87A3A', dress=True, tag='child on the sidewalk')
pole(mid, 2000, 360, 1060, tag='telephone pole'); mid.tag('picket fence'); [mid.rect(x, 920, x + 14, 985, '#F2EDE0') for x in range(60, 700, 40)]; mid.rect(60, 940, 700, 952, '#F2EDE0')
s.layer('mid', mid, 'MID', 0.7, (-190, -140), sway=[0.3, 5])
hw = new_layer(400, 700, 'warrenwalk'); person(hw, 200, 680, 330, '#4E5A6A', hat='#2E2A26', skin=AGE['young']['skin'], hair=AGE['young']['hair']); hw.rect(240, 540, 290, 585, '#5A3A22', grad=0.2)
s.layer('warrenwalk', hw, 'HERO', 0.75, (1050, 300), ['young Warren walking home with a briefcase'], path=[[0, 700, 200], [10, 980, 200]])
mb = new_layer(400, 900, 'mailbox'); mb.rect(180, 300, 220, 900, '#4A3828'); mb.rect(90, 200, 310, 320, '#2E3A44', grad=0.3); mb.ellipse(200, 205, 110, 30, '#3E4A54'); mb.rect(300, 220, 320, 290, '#B8322B')
s.layer('mailbox', mb, 'FG', 1.5, (1650, 380), ['mailbox'], blur=4)
br = new_layer(900, 420, 'branch'); br.stroke([(0, 60), (300, 120), (620, 90), (880, 160)], '#5A4632', 18, 6); [br.ellipse(40 + k * 34, 120 + 60 * np.sin(k), 46, 30, ['#7E8F55', '#8E9A58', '#B08A3A'][k % 3]) for k in range(24)]
s.layer('branch', br, 'FG', 1.6, (-150, -120), ['overhanging branch'], blur=4, sway=[1, 4])
s.atmo = [dict(kind='leaves', count=10, color='#B08A3A', drift=200, life=6), dict(kind='birds', count=4, y=220), dict(kind='haze', y=700, height=300, color='#F4E8CC', opacity=0.12)]
s.save()

# 5.2 the spare-room office at night (T2 set)
t2 = json.load(open('/home/user/b2d/shots/t2/shot.json'))
s = Shot('s5_2', 15.0, 'medium', [[0, 960, 560, 1.0], [15, 940, 520, 1.1]], 'Buffett Partnership, run from a spare room')
for l in t2['layers']:
    l = json.loads(json.dumps(l)); l['src'] = '../t2/' + l['src']
    if 'frames' in l:
        l['frames'] = ['../t2/' + f for f in l['frames']]
        l['schedule'] = [[0, 0], [3.0, 2], [3.4, 0], [3.8, 2], [4.2, 0], [8.0, 2], [8.4, 0], [8.8, 2], [9.4, 0], [12.5, 2], [13.0, 0]]; l['blinks'] = [1.5, 6.0, 11.0]
    s.layers.append(l)
s.atmo = t2['atmo']; s.grade = t2['grade']; s.vignette = t2['vignette']
s.save()

# 5.3 Living room: family and friends sign the partnership papers (dramatized)
s = Shot('s5_3', 10.0, 'medium', cam('locked', 10.0), 'Seven partners, $105,000  [Dramatized]')
bg = new_layer(W, H, 'living'); bg.rect(0, 0, W, H, '#B89A78', grad=0.25, light=(1, -1), rough=0)
for x in range(0, W, 70): bg.stroke([(x, 0), (x, 820)], '#A88A68', 4, alpha=0.4, smooth=False)
bg.tag('striped wallpaper'); window(bg, 1650, 150, 2100, 640, '#2E3E52'); bg.tag('window at dusk')
for k, (x, y) in enumerate([(300, 230), (480, 260), (650, 220)]): bg.rect(x, y, x + 120, y + 150, '#6E4E36'); bg.rect(x + 12, y + 12, x + 108, y + 138, ['#C9B48A', '#9AA4A8', '#D9C7A4'][k])
bg.tag('family photos'); bg.rect(0, 820, W, H, '#7A5A40', rough=0); bg.tag('floorboards'); bg.rect(1250, 420, 1290, 820, '#4A3828'); bg.ellipse(1270, 400, 110, 70, '#E9C88A'); bg.tag('floor lamp')
s.layer('bg', bg, 'BG', 0.35, (-190, -100))
mid = new_layer(W, H, 'mid')
mid.rect(150, 700, 1150, 900, '#5E6E4A', grad=0.2); mid.rect(130, 600, 1170, 720, '#6E7E58', grad=0.2); mid.tag('sofa')
pal = ['#7A3A34', '#5E6E8A', '#C9B48A', '#4A5A44', '#8A6A44']
for k, x in enumerate((300, 560, 820, 1050)): person(mid, x, 900, 420, pal[k], sit=True, dress=(k % 2 == 1), hair=['#8A8278', '#3A2A20', '#6E4A2A', '#E9E6E0'][k])
mid.tag('relatives seated'); mid.tag('friends seated');
mid.rect(1180, 760, 1300, 900, '#4A3020'); mid.rect(1200, 640, 1290, 760, '#6E4E36', grad=0.2); mid.ellipse(1245, 640, 40, 12, '#C9B48A'); mid.tag('radio on side table')
mid.ellipse(700, 1060, 700, 90, '#8A3A30', alpha=0.85); mid.tag('rug'); mid.rect(1900, 700, 2200, 1000, '#5A3A22', grad=0.2); mid.tag('sideboard'); person(mid, 1500, 1000, 520, '#3E4A5A', paper=True, tag='a friend reading the agreement')
s.layer('mid', mid, 'MID', 0.65, (-190, -110))
war = new_layer(1100, 1400, 'warren'); bust(war, 520, 420, 420, 'young', expr='smile', look=(-1, 0.3), flip=True, outfit=SUIT)
s.layer('warren', war, 'HERO', 0.9, (1300, 60), ['young Warren explaining the partnership'], blinks=[2.0, 6.5])
tb = new_layer(1920, 420, 'table'); tb.poly([(200, 120), (1700, 100), (1800, 420), (100, 420)], '#5A3A22', smooth=False, grad=0.2, streak=0.1)
tb.poly([(600, 150), (900, 140), (920, 260), (590, 270)], '#F2EDE0', smooth=False); tb.poly([(950, 160), (1230, 150), (1250, 270), (940, 280)], '#ECE4D0', smooth=False); tb.stroke([(1000, 240), (1180, 180)], '#1E1E22', 8, 4)
tb.ellipse(400, 160, 70, 26, '#E9E2D2'); tb.rect(1500, 60, 1560, 150, '#D9C7A4')
s.layer('table', tb, 'FG', 1.3, (0, 760), ['coffee table', 'partnership papers', 'fountain pen', 'coffee cup'], blur=2.5)
s.atmo = [dict(kind='haze', y=300, height=500, color='#F0B868', opacity=0.12), dict(kind='dust', count=60, box=[900, 100, 1700, 800], color='#FFD890', opacity=0.45)]
s.grade = {'contrast': 1.04}; s.vignette = 0.32
s.save()

# 5.4 Dinner in Omaha, 1959: Warren meets Charlie Munger (dramatized)
s = Shot('s5_4', 12.0, 'medium', [[0, 940, 560, 1.0], [12, 990, 540, 1.06]], 'Meeting Charlie Munger, 1959  [Dramatized]')
bg = new_layer(W, H, 'rest'); bg.rect(0, 0, W, H, '#6E3A2E', grad=0.3, light=(1, -1), rough=0)
for x in range(80, W, 420): bg.rect(x, 140, x + 260, 520, '#3A2A22'); bg.rect(x + 14, 154, x + 246, 506, '#C9A86A', grad=0.3)
bg.tag('framed pictures'); bg.tag('wood panelling'); bg.rect(0, 620, W, 660, '#4A2A20')
for x in (500, 1300, 2000): bg.ellipse(x, 300, 40, 50, '#F6D890', alpha=0.9); bg.tag('wall sconce')
s.layer('bg', bg, 'BG', 0.3, (-190, -100), blur=1.5)
mid = new_layer(W, H, 'diners'); crowd(mid, rng, 6, 100, 2200, 940, 360, palette=('#3E4A5A', '#5A4A3A', '#7A3A34', '#2E3440'), tag='diners')
for x in (200, 900, 1700): mid.rect(x, 820, x + 360, 860, '#E9E2D2'); mid.ellipse(x + 180, 800, 20, 30, '#F6D890')
mid.tag('tables with white cloths'); mid.tag('candles'); person(mid, 1150, 960, 440, '#F2EDE0', tag='waiter with a tray'); mid.ellipse(1260, 640, 90, 16, '#C9C0B0')
s.layer('diners', mid, 'MID', 0.6, (-190, -60), blur=2.0)
talkframes(s, 'warren', 'young', 520, 420, 400, (60, 60), 0.9, 'HERO', ['young Warren'], look=(1, 0), expr='smile', blinks=[3.0, 8.0], sched=TALK, outfit=SUIT)
talkframes(s, 'munger', 'munger', 520, 420, 400, (1180, 60), 0.9, 'HERO', ['Charlie Munger'], look=(-1, 0), flip=True, blinks=[2.0, 7.0], sched=[[0, 1], [3.0, 0], [3.5, 1], [4.0, 0], [4.6, 1], [5.6, 0], [6.0, 1], [11.0, 0]])
tb = new_layer(1920, 420, 'table'); tb.rect(-60, 60, 1980, 420, '#EFE8DA', grad=0.15); tb.rect(-60, 50, 1980, 70, '#D9D2C2')
tb.ellipse(500, 120, 130, 40, '#F2EDE0'); tb.ellipse(1400, 120, 130, 40, '#F2EDE0'); tb.rect(940, -60, 980, 120, '#F2EDE0'); tb.ellipse(960, -70, 14, 24, '#FFD070')
tb.rect(700, 20, 740, 120, '#C8E0E8', alpha=0.6); tb.rect(1180, 20, 1220, 120, '#C8E0E8', alpha=0.6)
s.layer('table', tb, 'MID', 1.0, (0, 760), ['dinner table', 'plates', 'candle', 'water glasses'])
fg = new_layer(500, 700, 'glasses'); fg.rect(120, 200, 230, 700, '#C8E0E8', alpha=0.5); fg.rect(270, 300, 380, 700, '#8A2E35', alpha=0.6)
s.layer('glassesfg', fg, 'FG', 1.4, (-80, 600), ['wine glasses (foreground)'], blur=5)
s.atmo = [dict(kind='haze', y=200, height=700, color='#F0A860', opacity=0.14), dict(kind='dust', count=40, box=[700, 300, 1300, 900], color='#FFD890', opacity=0.4)]
s.grade = {'contrast': 1.06}; s.vignette = 0.38
s.save()

# 5.5 CU Munger talking; the note on the table (lettered in edit)
s = Shot('s5_5', 13.0, 'close', cam('push', 13.0, 0.6), 'A wonderful company at a fair price')
s.layers.append(dict(src='../s5_4/bg.png', layer='BG', depth=0.3, pos=[-500, -300], scale=1.4, blur=4.0, objects=['wood panelling', 'framed pictures', 'wall sconce']))
talkframes(s, 'munger', 'munger', 550, 480, 620, (700, -40), 0.9, 'HERO', ['Charlie Munger (close)'], look=(-1, 0.1), flip=True, blinks=[2.5, 8.5], sched=TALK)
nt = new_layer(1920, 460, 'note'); nt.rect(-60, 120, 1980, 460, '#EFE8DA', grad=0.15); nt.poly([(300, 160), (760, 140), (790, 400), (280, 420)], '#F6F0DE', smooth=False)
[nt.stroke([(340, 220 + r * 50), (700 - r * 60, 210 + r * 50)], '#3A3A5A', 5, alpha=0.8) for r in range(3)]; nt.stroke([(820, 360), (1000, 180)], '#1E1E22', 10, 5)
hand(nt, 1020, 220, 150, AGE['young']['skin'], AGE['young']['sh'], angle=210, flip=True)
nt.ellipse(1500, 200, 140, 40, '#F2EDE0'); nt.rect(1300, 60, 1340, 200, '#C8E0E8', alpha=0.6)
s.layer('note', nt, 'MID', 1.05, (0, 700), ['tablecloth', 'napkin note (lettered in edit)', 'pen', 'Warren\'s hand', 'plate'])
fg = new_layer(500, 900, 'candle'); fg.rect(200, 300, 270, 900, '#F2EDE0'); fg.ellipse(235, 280, 26, 46, '#FFD070')
s.layer('candle', fg, 'FG', 1.4, (60, 300), ['candle'], blur=5)
s.atmo = [dict(kind='haze', y=200, height=700, color='#F0A860', opacity=0.14)]
s.grade = {'contrast': 1.06}; s.vignette = 0.4
s.save()
print('scene 5 ok')
