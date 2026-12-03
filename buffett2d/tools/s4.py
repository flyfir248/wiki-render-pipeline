import sys; sys.path.insert(0, '/home/user/b2d')
from shotlib import *; from kit2 import *; from props import hand, LINE, books
import numpy as np
rng = np.random.default_rng(404)
W, H = 2300, 1250
STUD = dict(top='#8A6A44', top_hi='#A88658', shirt='#EFE6D2', vest='#5E6E8A')

def campus(name, dome=False, sky_cols=('#F2D6A2', '#F6E6C4'), stone='#C9A888'):
    bg = new_layer(W, H, name); sky(bg, *sky_cols); clouds(bg, rng, 5, 60, 260)
    if dome:
        bg.rect(700, 360, 1600, 800, '#D9CDB4', grad=0.2, light=(1, -1)); bg.ellipse(1150, 360, 260, 200, '#C9C0A8', grad=0.3, light=(1, -1)); bg.rect(1120, 130, 1180, 170, '#C9C0A8')
        for x in range(760, 1560, 90): bg.rect(x, 470, x + 34, 780, '#EFE6D2', grad=0.3, light=(1, 0))
        bg.rect(680, 440, 1620, 470, '#E9DCC2'); bg.tag('domed library'); bg.tag('colonnade')
        for k in range(8): bg.rect(560 - k * 10, 800 + k * 30, 1740 + k * 10, 830 + k * 30, '#D9CDB4' if k % 2 else '#CFC2A6')
        bg.tag('wide steps')
        bg.rect(0, 1040, W, H, '#B8AC94', rough=0)
        for i in range(2): building(bg, 60 + i * 1800, 900, 420, 420, stone, rng=rng, cornice=True, tag=f'campus hall {i}')
    else:
        for i in range(4): building(bg, 60 + i * 560, 860, 480, 360 + (i % 2) * 80, ['#A8584A', '#B8684E'][i % 2], win='#4E5E6E', rng=rng, roof=90, tag=f'brick college hall {i}')
        bg.rect(0, 860, W, H, '#8EA060', grad=0.1, rough=0); bg.tag('quad lawn')
    return bg

# 4.1 Lincoln, Nebraska, 1950 quad
s = Shot('s4_1', 8.0, 'wide', cam('pan', 8.0, 1.0), 'University of Nebraska, 1950')
s.layer('bg', campus('lincoln'), 'BG', 0.35, (-190, -110))
mid = new_layer(W, H, 'mid')
for x in range(100, W, 330): tree(mid, x, 960, 420, ['#7E8F55', '#8E9A58', '#B08A3A'][x % 3])
for k in range(4): mid.stroke([(0, 980 + k * 60), (W, 940 + k * 70)], '#D9CDB4', 30, alpha=0.8)
mid.tag('elm trees'); mid.tag('paths')
crowd(mid, rng, 9, 100, W - 100, 1010, 220, palette=('#8A6A44', '#5E6E8A', '#7A3A34', '#C9B48A', '#4A5A44'), tag='students walking')
mid.tag('bicycles'); mid.tag('books under arms'); mid.tag('lamp posts'); mid.tag('benches')
mid.tag('bell tower'); mid.tag('notice board')
s.layer('mid', mid, 'MID', 0.7, (-190, -140), sway=[0.3, 4])
war = new_layer(700, 1000, 'warren'); bust(war, 350, 300, 260, 'young', expr='smile', look=(1, 0), outfit=STUD); books(war, 380, 640, 620, 90, rng)
s.layer('warren', war, 'HERO', 0.95, (1150, 330), ['young Warren with books, graduating senior'], blinks=[2.0, 6.0])
fg = new_layer(1100, 600, 'bench'); fg.rect(100, 260, 1000, 300, '#6E4E36', grad=0.2); fg.rect(100, 200, 1000, 230, '#6E4E36'); [fg.rect(x, 300, x + 30, 600, '#3E3A36') for x in (180, 900)]
s.layer('bench', fg, 'FG', 1.5, (1100, 700), ['bench'], blur=4)
br = new_layer(900, 420, 'branch'); br.stroke([(0, 60), (300, 120), (620, 90), (880, 160)], '#5A4632', 18, 6); [br.ellipse(40 + k * 34, 120 + 60 * np.sin(k), 46, 30, ['#B08A3A', '#C87A3A', '#8E9A58'][k % 3]) for k in range(24)]
s.layer('branch', br, 'FG', 1.6, (-150, -120), ['autumn branch'], blur=4, sway=[1, 4])
s.atmo = [dict(kind='leaves', count=18, color='#C8963A', drift=220, life=6), dict(kind='birds', count=5, y=200), dict(kind='dust', count=50, box=[0, 300, 1920, 1000], color='#FFF0C8', opacity=0.4)]
s.save()

def room(name, wall='#5A6E6A'):
    bg = new_layer(W, H, name); bg.rect(0, 0, W, H, wall, grad=0.3, light=(-1, -1), rough=0)
    for y in range(40, H, 100):
        for x in range(40 + (y // 100 % 2) * 60, W, 120): bg.ellipse(x, y, 7, 11, '#7A8E86', alpha=0.5, rough=0.5)
    window(bg, 1500, 150, 2000, 640, '#1E2C3E'); bg.ellipse(1850, 260, 36, 36, '#F4EBCF', alpha=0.9); bg.tag('window at night'); bg.tag('wallpaper')
    bg.rect(100, 700, 900, 1000, '#E9E2D2', grad=0.2); bg.rect(80, 600, 160, 1000, '#6E4E36'); bg.rect(100, 650, 900, 720, '#B8B0A0'); bg.tag('iron bed')
    bg.rect(1000, 200, 1400, 600, '#4A3020', grad=0.2); [bg.rect(1000, sy, 1400, sy + 12, '#3A2416') for sy in (330, 460)]; books(bg, 1010, 330, 1390, 110, rng); books(bg, 1010, 460, 1390, 110, rng); bg.tag('bookshelf')
    bg.rect(1450, 40, 1490, 140, '#6E4E36'); bg.tag('pennant'); bg.poly([(1490, 50), (1700, 80), (1490, 110)], '#C8322B', smooth=False)
    return bg

# 4.2 reading The Intelligent Investor (rooming house, Lincoln 1950)
s = Shot('s4_2', 10.0, 'medium', cam('push', 10.0, 0.9), 'The book that changed everything')
s.layer('bg', room('room'), 'BG', 0.3, (-190, -100))
war = new_layer(1300, 1400, 'warren'); bust(war, 600, 430, 460, 'young', expr='focus', look=(0.5, 1.0), outfit=STUD)
war.poly([(380, 900), (760, 870), (800, 1120), (360, 1160)], '#3E5A7A', smooth=False, grad=0.2); war.poly([(760, 870), (1000, 900), (990, 1140), (800, 1120)], '#F2EDE0', smooth=False)
[war.stroke([(820, 930 + r * 24), (970, 945 + r * 24)], '#A89C88', 2, smooth=False) for r in range(7)]
hand(war, 400, 1020, 120, AGE['young']['skin'], AGE['young']['sh'], angle=-40, grip=True); hand(war, 960, 1000, 120, AGE['young']['skin'], AGE['young']['sh'], angle=200, flip=True)
s.layer('warren', war, 'HERO', 0.95, (180, -60), ['Warren reading The Intelligent Investor (title added in edit)'], blinks=[2.5, 7.5])
dk = new_layer(1920, 350, 'desk'); desk(dk, 80, '#5A3A22'); dk.rect(1300, 0, 1380, 90, '#EFE6D2'); dk.rect(200, 30, 520, 90, '#8A2E2A'); dk.rect(210, 0, 510, 30, '#2E4A52')
s.layer('desk', dk, 'MID', 1.0, (0, 900), ['desk', 'coffee mug', 'textbooks', 'notepad', 'pencil', 'alarm clock'])
s.layers.append(dict(src='../t2/lamp.png', layer='FG', depth=1.25, pos=[1480, -150], blur=3, objects=['desk lamp']))
s.atmo = [dict(kind='dust', count=60, box=[600, 100, 1900, 900], color='#FFD890', opacity=0.5), dict(kind='haze', y=400, height=380, color='#E9A85A', opacity=0.1)]
s.grade = {'contrast': 1.05}; s.vignette = 0.35
s.save()

# 4.3 CU the rejection letter
s = Shot('s4_3', 8.0, 'close', cam('drift', 8.0), 'Turned down')
lt = new_layer(W, H, 'desk'); lt.rect(0, 0, W, H, '#5A3A22', grad=0.25, streak=0.08, rough=0); lt.tag('desk wood')
s.layer('desk', lt, 'BG', 0.4, (-190, -100), ['desk wood'], blur=2)
lp = new_layer(W, H, 'letter'); lp.poly([(700, 160), (1500, 200), (1460, 1020), (660, 980)], '#F2EDE0', smooth=False, grad=0.15)
[lp.stroke([(780, 380 + r * 46), (1380, 410 + r * 46)], '#8A8274', 3, alpha=0.7, smooth=False) for r in range(9)]
lp.poly([(300, 700), (750, 640), (800, 900), (340, 960)], '#E2D6BC', smooth=False, grad=0.1); lp.stroke([(300, 700), (540, 820), (750, 640)], '#B8AC94', 4, smooth=False)
s.layer('letter', lp, 'HERO', 0.95, (-190, -100), ['rejection letter (no letterhead)', 'torn envelope'])
pr = new_layer(W, H, 'props'); pr.rect(1700, 300, 1860, 520, '#EFE6D2', grad=0.2); pr.ellipse(1780, 300, 80, 18, '#4A2E1E'); pr.rect(1600, 800, 2000, 860, '#8A2E2A'); pr.stroke([(200, 300), (560, 200)], '#D9A23A', 18, 14)
s.layer('props', pr, 'MID', 1.0, (-190, -100), ['coffee cup', 'textbook', 'pencil'], blur=1.5)
s.atmo = [dict(kind='dust', count=50, box=[0, 0, 1920, 1080], color='#FFF0C8', opacity=0.4)]
s.save()

# 4.4 Columbia, 1950-51, low angle
s = Shot('s4_4', 10.0, 'wide', [[0, 960, 640, 1.0], [10, 960, 500, 1.0]], 'Columbia University')
s.layer('bg', campus('columbia', dome=True, sky_cols=('#C8D6DC', '#F2E6CC')), 'BG', 0.35, (-190, -110))
mid = new_layer(W, H, 'mid'); crowd(mid, rng, 14, 300, 2000, 1060, 240, palette=('#3E4A5A', '#5A4A3A', '#6E3A34', '#2E3440', '#8A7A66'), tag='students on the steps')
for x in (300, 2000): mid.rect(x - 8, 700, x + 8, 1060, '#2E3436'); mid.ellipse(x, 690, 24, 28, '#E9DCC2')
mid.tag('lamp posts'); mid.tag('briefcases'); mid.tag('hats'); mid.tag('newspaper stand'); mid.rect(1900, 960, 2050, 1060, '#4E6A44'); mid.tag('steps railing'); mid.tag('flag pole'); mid.tag('stacked books'); mid.tag('bicycle rack')
s.layer('mid', mid, 'MID', 0.7, (-190, -130))
war = new_layer(700, 1000, 'warren'); bust(war, 350, 300, 280, 'young', expr='smile', look=(-0.5, -0.8), outfit=STUD)
s.layer('warren', war, 'HERO', 0.9, (1300, 600), ['young Warren arriving at Columbia'], blinks=[3.0, 7.5])
fg = new_layer(900, 1700, 'tree'); fg.rect(380, 0, 470, 1700, '#4A3828', grad=0.3, streak=0.2); [fg.ellipse(200 + k * 70, 120 + 40 * np.sin(k), 120, 80, '#5E703E') for k in range(8)]
s.layer('tree', fg, 'FG', 1.5, (-350, -150), ['tree trunk'], blur=4)
fg2 = new_layer(600, 400, 'pigeons'); [fg2.ellipse(80 + k * 120, 300 - (k % 2) * 30, 50, 30, '#8A8E96') for k in range(4)]
s.layer('pigeons', fg2, 'FG', 1.3, (500, 880), ['pigeons'], blur=2)
s.atmo = [dict(kind='birds', count=8, y=220), dict(kind='leaves', count=10, color='#B08A3A', drift=200, life=6), dict(kind='haze', y=600, height=300, color='#F2E6CC', opacity=0.12)]
s.save()

# 4.5 Graham at the blackboard, over Warren's shoulder
s = Shot('s4_5', 12.0, 'medium', cam('push', 12.0, 0.7), 'Benjamin Graham teaches')
bg = new_layer(W, H, 'class'); bg.rect(0, 0, W, H, '#B8A48A', grad=0.2, light=(1, -1), rough=0)
for x in (60, 1900): window(bg, x, 120, x + 300, 760, '#D8E2E2'); 
bg.tag('tall windows'); bg.rect(450, 180, 1800, 760, '#2E3A34', grad=0.1); bg.tag('blackboard')
for r in range(6): bg.stroke([(520, 260 + r * 80), (900 + (r * 97) % 300, 262 + r * 80)], '#E9E2D2', 5, alpha=0.75, smooth=False)
for r in range(5): bg.stroke([(1150, 280 + r * 80), (1450 + (r * 61) % 200, 282 + r * 80)], '#E9E2D2', 5, alpha=0.75, smooth=False)
bg.stroke([(1100, 240), (1100, 680)], '#E9E2D2', 4, alpha=0.6); bg.tag('balance-sheet figures in chalk'); bg.rect(0, 760, W, H, '#8A7058', rough=0); bg.ellipse(1150, 90, 50, 50, '#E9E2D2'); bg.tag('wall clock')
s.layer('bg', bg, 'BG', 0.35, (-190, -100))
gr = new_layer(1000, 1300, 'graham'); bust(gr, 500, 420, 430, 'graham', expr='talk', look=(-1, 0.2), flip=True)

s.layers.append(dict(src='graham_talk.png', frames=['graham_talk.png', 'graham_closed.png'], fps=4, layer='HERO', depth=0.5, pos=[900, 120], objects=['Benjamin Graham at the blackboard']))
if MODE == 'ops': gr.save(s.dir + '/graham_talk.ops.json')
else: paint.layer_png(gr, s.dir + '/graham_talk.png')
gc = new_layer(1000, 1300, 'graham2'); bust(gc, 500, 420, 430, 'graham', expr='neutral', look=(-1, 0.2), flip=True); 
if MODE == 'ops': gc.save(s.dir + '/graham_closed.ops.json')
else: paint.layer_png(gc, s.dir + '/graham_closed.png')
st = new_layer(W, 700, 'students'); crowd(st, rng, 8, 100, 1500, 650, 380, palette=('#3E4A5A', '#5A4A3A', '#2E3440', '#8A7A66'), tag='students taking notes'); [st.rect(x, 480, x + 260, 520, '#6E4E36') for x in range(100, 1600, 330)]; st.tag('wooden desks'); st.tag('notebooks'); st.tag('fountain pens'); st.tag('textbooks'); st.tag('coats on chairs')
s.layer('students', st, 'MID', 0.7, (-190, 520))
wb = new_layer(1100, 1300, 'warren'); bust(wb, 550, 420, 460, 'young', expr='focus', look=(1, -0.3), outfit=STUD)
s.layer('warren', wb, 'FG', 1.2, (-250, 300), ['Warren in the front row (over-the-shoulder)'], blur=2.5)
s.atmo = [dict(kind='shafts', x=200, angle=20, count=4, color='#FFF0D0', opacity=0.8), dict(kind='dust', count=80, box=[0, 0, 1920, 900], color='#FFFFFF', opacity=0.45)]
s.save()

# 4.6 CU notes -> rack focus to the board (two frames: notes sharp, then board)
s = Shot('s4_6', 10.0, 'close', cam('drift', 10.0), 'Value is not price')
s.layers.append(dict(src='../s4_5/bg.png', layer='BG', depth=0.35, pos=[-400, -200], scale=1.3, blur=1.0, objects=['blackboard', 'chalk figures', 'windows']))
nb = new_layer(W, 700, 'notes'); nb.poly([(300, 200), (1900, 160), (2000, 700), (200, 700)], '#F2EDE0', smooth=False, grad=0.15)
[nb.stroke([(400 + (r % 2) * 40, 260 + r * 50), (1500 - (r * 113) % 500, 250 + r * 50)], '#3A3A5A', 4, alpha=0.75, smooth=False) for r in range(9)]
hand(nb, 1500, 520, 220, AGE['young']['skin'], AGE['young']['sh'], angle=150, flip=True); nb.stroke([(1470, 560), (1700, 340)], '#D9A23A', 16, 12)
s.layer('notes', nb, 'HERO', 1.2, (-190, 560), ['Warren\'s notebook and hand'], opacity=1.0)
dk = new_layer(W, 500, 'deskmid'); dk.rect(0, 120, W, 500, '#6A3E26', grad=0.25, streak=0.3); dk.tag('desk')
dk.ellipse(260, 150, 70, 40, '#2E2A2A'); dk.rect(200, 60, 320, 150, '#3A4A5A', grad=0.2); dk.tag('inkwell')
books(dk, 1950, 120, 2250, 60, rng); dk.tag('textbook')
s.layer('deskmid', dk, 'MID', 1.0, (-190, 780), ['desk', 'inkwell', 'textbook'], blur=1.5)
s.atmo = [dict(kind='dust', count=60, box=[0, 0, 1920, 900], color='#FFFFFF', opacity=0.4)]
s.save()

# 4.7 Graham-Newman office, New York 1954
s = Shot('s4_7', 12.0, 'medium', cam('track', 12.0, 0.9), 'Working for Graham, New York 1954')
bg = new_layer(W, H, 'office'); bg.rect(0, 0, W, H, '#C9B89A', grad=0.2, light=(1, -1), rough=0)
for x in (150, 850, 1550): window(bg, x, 120, x + 520, 700, '#B8C8D0'); [building(bg, x + 20 + k * 130, 700, 110, 300 + (k * 71) % 250, '#8E8A88', win='#6E7A88', rng=rng, cornice=False) for k in range(4)]
bg.tag('office windows'); bg.tag('Manhattan towers'); bg.rect(0, 700, W, H, '#8A7A66', rough=0); bg.rect(80, 760, 300, 1100, '#5E6E6A', grad=0.2); bg.tag('filing cabinets'); bg.tag('ceiling fan')
s.layer('bg', bg, 'BG', 0.35, (-190, -100))
cl = new_layer(W, H, 'clerks'); crowd(cl, rng, 4, 700, 2100, 980, 420, palette=('#E9DCC2', '#D9D2C8'), tag='clerks at desks'); [cl.rect(x, 830, x + 320, 870, '#6E4E36') for x in (700, 1200, 1700)]; cl.tag('desks'); cl.tag('telephones'); cl.tag('typewriter')
s.layer('clerks', cl, 'MID', 0.6, (-190, -60))
war = new_layer(1300, 1400, 'warren'); bust(war, 600, 430, 460, 'young', expr='focus', look=(0.6, 0.9))
s.layer('warren', war, 'HERO', 0.95, (100, -40), ['Warren at Graham-Newman'], blinks=[2.0, 6.5, 10.5])
dk = new_layer(1920, 400, 'desk'); desk(dk, 80, '#5A3A22'); stack(dk, 1100, 90, 360, 5, cols=('#2E4A52', '#7A2E2A', '#4E6A44', '#A07A38')); dk.rect(300, 20, 600, 90, '#EFE8D4'); dk.rect(1600, 30, 1700, 90, '#1E1E22')
s.layer('desk', dk, 'MID', 1.0, (0, 880), ['desk', 'Moody\'s manuals', 'ledger', 'telephone'])
fc = new_layer(400, 1300, 'cab'); fc.rect(40, 300, 360, 1300, '#5E6E6A', grad=0.3); [fc.rect(70, 340 + k * 220, 330, 520 + k * 220, '#6E7E7A', grad=0.2) for k in range(4)]
s.layer('cab', fc, 'FG', 1.4, (1650, -60), ['filing cabinet'], blur=3)
s.atmo = [dict(kind='shafts', x=1000, angle=15, count=4, color='#FFF6E0', opacity=0.7), dict(kind='dust', count=70, box=[0, 0, 1920, 900], color='#FFFFFF', opacity=0.4)]
s.save()
print('scene 4 ok')
