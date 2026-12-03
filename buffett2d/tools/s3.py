import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *; from props import hand, LINE, newspaper
import numpy as np
rng = np.random.default_rng(303)
W, H = 2100, 1200
def kitchen_bg():
    bg = new_layer(W, H, 'kitchen'); bg.rect(0, 0, W, H, '#D9C79A', grad=0.2, light=(1, -1), rough=0)
    for y in range(0, 560, 60): bg.stroke([(0, y), (W, y)], '#C9B488', 2, alpha=0.5)
    bg.rect(0, 560, W, 600, '#8A6A44'); bg.rect(0, 600, W, H, '#E9DCC2', grad=0.1, rough=0)
    for x in range(0, W, 80): bg.stroke([(x, 600), (x, H)], '#D2C2A0', 2, alpha=0.6)
    bg.tag('tiled kitchen wall'); window(bg, 1250, 140, 1700, 520, '#BFD8E0'); bg.tag('kitchen window with curtains')
    bg.poly([(1230, 120), (1320, 120), (1300, 540), (1230, 560)], '#C8322B', alpha=0.8); bg.poly([(1720, 120), (1630, 120), (1650, 540), (1720, 560)], '#C8322B', alpha=0.8)
    bg.rect(200, 640, 640, 1200, '#E9E2D2', grad=0.2); bg.rect(220, 600, 620, 660, '#3A3A3E'); [bg.ellipse(300 + k * 100, 625, 34, 12, '#1E1E20') for k in range(4)]; bg.tag('stove')
    bg.rect(1800, 300, 1980, 420, '#7A4A2A', grad=0.3); bg.ellipse(1890, 360, 40, 40, '#C9A060'); bg.tag('wall radio'); bg.tag('shelf with jars')
    for k in range(6): bg.rect(820 + k * 60, 300, 860 + k * 60, 380, ['#C9A060', '#8A5A3A', '#BFD8D0'][k % 3], grad=0.3)
    bg.rect(800, 380, 1200, 395, '#6A4A30')
    return bg

# 3.1 kitchen table, Warren 11 and Doris reading the stock page
s = Shot('s3_1', 10.0, 'medium', cam('push', 10.0, 0.8), 'Kitchen table, 1942')
s.layer('bg', kitchen_bg(), 'BG', 0.3, (-90, -60))
mom = new_layer(500, 900, 'mother'); person(mom, 250, 890, 800, '#6E8A7A', dress=True, hair='#4A3020')
s.layer('mother', mom, 'MID', 0.35, (230, 120), ['mother at the stove (from behind)'], sway=[1, 3])
dor = new_layer(900, 1100, 'doris'); bust(dor, 450, 380, 380, 'doris', expr='smile', look=(1, 0.4))
s.layer('doris', dor, 'MID', 0.85, (180, 100), ['sister Doris'], blinks=[2.5, 7.0])
war = new_layer(900, 1100, 'warren'); bust(war, 450, 380, 380, 'child', expr='focus', look=(-1, 0.6), flip=True)
s.layer('warren', war, 'HERO', 0.85, (1000, 90), ['Warren, 11, reading the stock page'], blinks=[1.6, 5.5, 8.8])
tb = new_layer(W, 500, 'table'); tb.rect(-60, 120, W + 60, 500, '#C9A070', grad=0.2, light=(1, -1), streak=0.1); tb.rect(-60, 100, W + 60, 130, '#B08858')
newspaper(tb, [(700, 60), (1300, 40), (1340, 300), (680, 320)], np.random.default_rng(5))
hand(tb, 760, 200, 110, AGE['doris']['skin'], AGE['doris']['sh'], angle=-30, grip=False); hand(tb, 1260, 180, 110, AGE['child']['skin'], AGE['child']['sh'], angle=200, flip=True, grip=False)
tb.rect(400, 0, 470, 150, '#EFE6D2', grad=0.2); tb.ellipse(1600, 160, 80, 22, '#E9E2D2'); tb.tag('kitchen table'); tb.tag('newspaper stock page'); tb.tag('cups and plates')
s.layer('table', tb, 'MID', 1.0, (-60, 780), ['kitchen table', 'newspaper stock page', 'cups and plates', 'sugar bowl', 'bread basket'])
mb = new_layer(300, 600, 'milk'); mb.poly([(60, 600), (240, 600), (240, 200), (190, 120), (190, 40), (110, 40), (110, 120), (60, 200)], '#F4F0E6', smooth=False, grad=0.2, light=(1, 0)); mb.rect(100, 30, 200, 60, '#C8322B')
s.layer('milk', mb, 'FG', 1.4, (1650, 600), ['milk bottle'], blur=3.5)
s.atmo = [dict(kind='shafts', x=1450, angle=-15, count=3, color='#FFF0C8', opacity=0.8), dict(kind='dust', count=60, box=[600, 0, 1900, 900], color='#FFF6DC', opacity=0.45), dict(kind='haze', y=620, height=200, color='#FFFFFF', opacity=0.08)]
s.save()

# 3.2 CU certificate
s = Shot('s3_2', 8.0, 'close', cam('drift', 8.0), 'The certificate')
cb = new_layer(W, H, 'table'); cb.rect(0, 0, W, H, '#C9A070', grad=0.25, light=(1, -1), streak=0.1, rough=0); cb.tag('table top')
s.layer('table', cb, 'BG', 0.4, (-90, -60), ['kitchen table wood'], blur=2)
ct = new_layer(W, H, 'cert'); ct.rect(420, 200, 1560, 940, '#EFE4C4', grad=0.15, light=(1, -1)); ct.rect(470, 250, 1510, 890, '#5E7A6A', alpha=0.25)
ct.rect(500, 280, 1480, 860, '#EFE4C4'); [ct.stroke([(560, 560 + r * 40), (1420, 560 + r * 40)], '#9A8E70', 3, alpha=0.6, smooth=False) for r in range(6)]
ct.ellipse(1300, 380, 90, 90, '#B8865A', alpha=0.7); ct.rect(600, 330, 1200, 420, '#7A6A4E', alpha=0.25)
s.layer('cert', ct, 'HERO', 0.95, (-60, -40), ['Cities Service Preferred certificate (text added in edit)'])
pr = new_layer(W, H, 'props'); pr.stroke([(1500, 900), (1900, 700)], '#1E1E22', 22, 16); [pr.ellipse(300 + k * 50, 980 - (k % 2) * 20, 40, 34, '#C9C2B0', grad=0.4) for k in range(5)]
pr.ellipse(1800, 250, 160, 40, '#E9E2D2'); pr.rect(1720, 120, 1880, 250, '#EFE6D2')
s.layer('props', pr, 'MID', 1.0, (-60, -40), ['fountain pen', 'coins', 'cup', 'saucer'])
s.atmo = [dict(kind='dust', count=60, box=[0, 0, 1920, 1080], color='#FFF6DC', opacity=0.45)]
s.save()

def board(L, x0, y0, x1, y1):
    L.rect(x0, y0, x1, y1, '#2A3430', grad=0.15); L.tag('quotation board')
    for r in range(8):
        for c in range(6):
            L.rect(x0 + 30 + c * (x1 - x0 - 60) / 6, y0 + 30 + r * (y1 - y0 - 60) / 8, x0 + 20 + (c + 1) * (x1 - x0 - 60) / 6 - 10, y0 + 20 + (r + 1) * (y1 - y0 - 60) / 8 - 10, '#3E4A44', rough=0.4)
    for c in range(6): L.stroke([(x0 + 60 + c * (x1 - x0 - 60) / 6, y0 + 60), (x0 + 120 + c * (x1 - x0 - 60) / 6, y0 + 60)], '#E9E2D2', 4, alpha=0.6, smooth=False)
def broker_bg():
    bg = new_layer(W, H, 'broker'); bg.rect(0, 0, W, H, '#9C8466', grad=0.25, light=(1, -1), rough=0)
    board(bg, 160, 120, 1940, 760)
    for x in (80, 2020): bg.rect(x - 30, 0, x + 30, H, '#7A6448', grad=0.2); bg.tag('columns')
    bg.rect(0, 760, W, 800, '#5A4430'); bg.rect(0, 800, W, H, '#7A6A58', rough=0.2); bg.tag('rail and floor'); bg.tag('clock')
    bg.ellipse(1050, 70, 46, 46, '#E9E2D2'); bg.stroke([(1050, 70), (1050, 40)], '#2A2A2A', 4); bg.stroke([(1050, 70), (1072, 80)], '#2A2A2A', 4)
    return bg

# 3.3 board falls 38 -> 27, Warren worried
s = Shot('s3_3', 12.0, 'medium', cam('push', 12.0, 1.0), 'The price falls')
s.layer('bg', broker_bg(), 'BG', 0.3, (-90, -60))
cl = new_layer(W, H, 'clerks')
for x in (420, 980, 1500): person(cl, x, 820, 420, '#E9DCC2', hair='#2E2018')
cl.tag('clerks chalking prices'); cl.tag('ladder'); cl.rect(1180, 400, 1200, 820, '#6E5A48'); cl.rect(1260, 400, 1280, 820, '#6E5A48')
for k in range(6): cl.rect(1180, 440 + k * 64, 1280, 452 + k * 64, '#6E5A48')
s.layer('clerks', cl, 'MID', 0.45, (-90, -60), sway=[0.6, 3])
cr = new_layer(W, 600, 'crowd'); crowd(cr, rng, 14, 0, W, 560, 380, tag='men watching the board')
s.layer('crowd', cr, 'MID', 0.75, (-90, 560), ['men watching the board', 'hats', 'coats', 'newspapers', 'messenger boy'])
wb = new_layer(900, 1100, 'warren'); bust(wb, 450, 380, 380, 'child', expr='surprise', look=(0.3, -0.9))
s.layer('warren', wb, 'HERO', 1.0, (1150, 330), ['Warren worried'], blinks=[4.0, 9.5])
rl = new_layer(2400, 300, 'rail'); rl.rect(0, 100, 2400, 140, '#8A6A44', grad=0.3); [rl.rect(x, 140, x + 26, 300, '#7A5A3A') for x in range(0, 2400, 120)]
s.layer('rail', rl, 'FG', 1.4, (-200, 880), ['brass railing'], blur=3)
s.atmo = [dict(kind='leaves', count=18, color='#F2EDE0', drift=60, life=6), dict(kind='dust', count=70, box=[0, 0, 1920, 900], color='#FFF0C8', opacity=0.4)]
s.save()

# 3.4 sells at 40, relieved
s = Shot('s3_4', 10.0, 'medium', cam('locked', 10.0), 'Selling at forty')
s.layers.append(dict(src='../s3_3/bg.png', layer='BG', depth=0.3, pos=[-90, -60], blur=2, objects=['quotation board', 'columns', 'clock', 'rail and floor', 'windows']))
s.layers.append(dict(src='../s3_3/crowd.png', layer='MID', depth=0.75, pos=[-90, 560], blur=1, objects=['men watching the board', 'hats', 'coats', 'newspapers', 'ticker', 'clerk']))
wb = new_layer(900, 1100, 'warren'); bust(wb, 450, 380, 380, 'child', expr='smile', look=(1, 0))
s.layer('warren', wb, 'HERO', 1.0, (300, 330), ['Warren relieved'], blinks=[2.0, 7.0])
bk = new_layer(1000, 1200, 'broker'); bust(bk, 500, 420, 420, 'howard', expr='smile', look=(-1, 0), flip=True)
s.layer('broker', bk, 'MID', 1.0, (1050, 280), ['broker'], blinks=[5.0])
s.layers.append(dict(src='../s3_3/rail.png', layer='FG', depth=1.4, pos=[-200, 880], blur=3, objects=['brass railing']))
s.atmo = [dict(kind='dust', count=70, box=[0, 0, 1920, 900], color='#FFF0C8', opacity=0.4), dict(kind='shafts', x=900, angle=10, count=3, color='#FFE2A8', opacity=0.6)]
s.save()

# 3.5 the price keeps climbing (crane up)
s = Shot('s3_5', 10.0, 'wide', cam('crane_up', 10.0, 1.4), 'Then it climbs')
s.layers.append(dict(src='../s3_3/bg.png', layer='BG', depth=0.3, pos=[-90, -60], objects=['quotation board', 'columns', 'clock', 'rail and floor', 'brass lamps']))
s.layers.append(dict(src='../s3_3/clerks.png', layer='MID', depth=0.45, pos=[-90, -60], sway=[0.6, 3], objects=['clerks', 'ladder']))
s.layers.append(dict(src='../s3_3/crowd.png', layer='MID', depth=0.75, pos=[-90, 560], objects=['crowd', 'hats', 'coats', 'newspapers', 'ticker', 'messenger boy']))
wb = new_layer(500, 700, 'small'); bust(wb, 250, 220, 200, 'child', expr='surprise', look=(0.2, -1))
s.layer('warren', wb, 'HERO', 0.85, (900, 640), ['small Warren looking up'])
s.layers.append(dict(src='../s3_3/rail.png', layer='FG', depth=1.4, pos=[-200, 880], blur=3, objects=['brass railing']))
tp = new_layer(400, 1200, 'tape'); tp.stroke([(200, 0), (160, 300), (240, 600), (180, 900), (220, 1200)], '#F2EDE0', 18)
s.layer('tape', tp, 'FG', 1.5, (1500, -260), ['ticker tape streamer'], blur=2, sway=[2, 2.5])
s.atmo = [dict(kind='leaves', count=40, color='#F2EDE0', drift=80, life=5), dict(kind='dust', count=70, box=[0, 0, 1920, 900], color='#FFF0C8', opacity=0.4)]
s.save()

# 3.6 CU the lesson lands
s = Shot('s3_6', 10.0, 'close', [[0, 960, 500, 1.0], [10, 960, 470, 1.08]], 'Patience')
s.layers.append(dict(src='../t2/bg.png', layer='BG', depth=0.3, pos=[-110, -60], blur=4, objects=['wallpaper', 'window at night', 'bookshelf']))
wb = new_layer(1300, 1400, 'warren'); bust(wb, 650, 470, 560, 'child', expr='focus', look=(0.6, 0.2))
s.layer('warren', wb, 'HERO', 1.0, (330, -20), ['Warren thinking'], blinks=[3.5, 8.0])
dm = new_layer(1920, 300, 'desk'); desk(dm, 80, '#5A3A22'); dm.rect(200, 20, 300, 90, '#EFE6D2'); dm.poly([(1300, 60), (1600, 50), (1610, 90), (1290, 100)], '#ECE4D0', smooth=False)
s.layer('desk', dm, 'MID', 1.0, (0, 900), ['desk', 'cup', 'newspaper'])
s.layers.append(dict(src='../t2/lamp.png', layer='FG', depth=1.25, pos=[-220, -150], blur=3, objects=['lamp']))
s.atmo = [dict(kind='dust', count=50, box=[0, 100, 1100, 900], color='#FFD890', opacity=0.5)]
s.grade = {'contrast': 1.05}; s.vignette = 0.4
s.save()
print('scene 3 ok')
