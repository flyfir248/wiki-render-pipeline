"""Warren v2: painted bust character in design space (1000 = head height), 3/4 view facing right.
Ages: child, teen, young, middle, elder. Expressions: neutral, smile, focus, surprise, talk, worried.
v2.1 (Power of Waiting): elder matches the approved model sheet (brown pinstripe, navy tie, swept silver hair,
thick round frames) and every character gets the drawn ink line of the agreed style block."""
import numpy as np
from paint import Layer, hexc

AGE = {
 'child':  dict(skin='#F2B48A', sh='#D07E5E', sh2='#B4614A', blush='#EC8A72', hair='#7A4626', hair_hi='#A8693A', brow='#6A3A20', glasses=None, suit=None),
 'teen':   dict(skin='#EFB088', sh='#CC7A5C', sh2='#AE5E48', blush='#E88870', hair='#6A3E22', hair_hi='#94603A', brow='#4E2E1C', glasses='round', suit=None),
 'young':  dict(skin='#ECAA80', sh='#C87456', sh2='#A65844', blush='#E2826C', hair='#4A2E1E', hair_hi='#7A5236', brow='#2E1E16', glasses='horn', suit=('#6A6E70', '#8E9294', '#2E3440')),
 'middle': dict(skin='#E6A27C', sh='#C06E54', sh2='#9E5442', blush='#DC806C', hair='#8C8680', hair_hi='#B8B2AA', brow='#4A4440', glasses='big', suit=('#55585C', '#7A7E82', '#7A2E35')),
 'elder':  dict(skin='#EBA888', sh='#C77A62', sh2='#9C5A4E', blush='#DE8878', hair='#C9C6C0', hair_hi='#F4F2EE', brow='#D8D4CE', glasses='thick', suit=('#4E3E31', '#8A7558', '#1E2A48'), pin='#C9B48E'),
}
AGE['howard'] = {**AGE['young'], 'hair': '#2E2018', 'hair_hi': '#5A4030', 'brow': '#2A1C14', 'glasses': 'round', 'suit': ('#5A4A3A', '#7A6A58', '#6E2E2A'), 'base': 'middle', 'skin': '#E8A680', 'head_scale': (0.92, 1.04)}
AGE['doris'] = {**AGE['child'], 'hair': '#5A3420', 'hair_hi': '#8A5A3A', 'brow': '#4A2A18', 'base': 'child', 'bob': True, 'skin': '#F2B890', 'blush': '#F0907A', 'head_scale': (0.96, 0.95)}
AGE['graham'] = {**AGE['middle'], 'hair': '#A8A29A', 'hair_hi': '#D2CCC4', 'brow': '#6E6862', 'glasses': None, 'suit': ('#6A5A48', '#8A7A66', '#3A3A5E'), 'base': 'middle', 'skin': '#EAB090', 'head_scale': (1.2, 0.9)}
AGE['munger'] = {**AGE['young'], 'hair': '#2A2420', 'hair_hi': '#4A4038', 'brow': '#1E1814', 'glasses': 'big', 'suit': ('#3E4450', '#5E6470', '#5A2E2E'), 'base': 'young', 'skin': '#E6A882', 'long': True, 'head_scale': (0.82, 1.18)}
AGE['abel'] = {**AGE['middle'], 'hair': '#6E6660', 'hair_hi': '#9A928A', 'brow': '#4A4440', 'glasses': None, 'suit': ('#2E3440', '#4E5460', '#3A4A6E'), 'base': 'young', 'skin': '#E8AC88', 'head_scale': (1.04, 0.98)}
LINE = '#2A1A14'

class Rig:
    def __init__(self, L, cx, cy, size, flip=False):
        self.L, self.cx, self.cy, self.s, self.flip = L, cx, cy, size / 1000.0, flip
        self.hx, self.hy = 1.0, 1.0
    def p(self, x, y):
        x = 560 + (x - 560) * self.hx; y = 500 + (y - 500) * self.hy
        if self.flip: x = 1000 - x
        return (self.cx + (x - 500) * self.s, self.cy + (y - 500) * self.s)
    def pts(self, P): return [self.p(*q) for q in P]
    def poly(self, P, col, **kw): return self.L.poly(self.pts(P), col, **kw)
    def stroke(self, P, col, w0, w1=None, **kw): return self.L.stroke(self.pts(P), col, w0 * self.s, (w1 if w1 is not None else w0) * self.s, **kw)
    def ell(self, x, y, rx, ry, col, **kw):
        q = self.p(x, y); return self.L.ellipse(q[0], q[1], rx * self.s, ry * self.s, col, **kw)

def bust(L, cx, cy, size, age='young', expr='neutral', look=(1, 0), blink=0.0, mouth=None, flip=False, outfit=None, body=True, hatch=True):
    """cx, cy = centre of the head; size = head height in px. Draws shoulders + head."""
    A = AGE[age]; R = Rig(L, cx, cy, size, flip)
    light = (-1 if flip else 1, -1)
    kind = A.get('base', age)
    child = kind == 'child'; old = kind in ('middle', 'elder'); elder = kind == 'elder'
    # ---------- body / clothes ----------
    if body:
        o = outfit or {}
        if A['suit'] and not o:
            jac, jac_hi, tie = A['suit']; shirt = '#F2ECDF'
        else:
            jac = o.get('top', '#E9DCC2' if child else '#8A6A44'); jac_hi = o.get('top_hi', '#F6EEDC' if child else '#A88658'); tie = None; shirt = o.get('shirt', '#EFE6D2')
        R.poly([(410, 760), (690, 860), (690, 1080), (400, 1080)], A['sh'], smooth=False, grad=0.1)       # neck
        R.poly([(500, 960), (650, 960), (600, 1010)], A['sh2'], alpha=0.5)
        torso = [(60, 1700), (120, 1240), (260, 1080), (420, 1020), (560, 1050), (720, 1010), (900, 1090), (1000, 1250), (1040, 1700)]
        if child: torso = [(220, 1700), (240, 1120), (330, 950), (440, 905), (560, 925), (680, 900), (800, 960), (870, 1120), (890, 1700)]
        elif kind == 'teen': torso = [(130, 1700), (170, 1230), (290, 1070), (430, 1010), (560, 1040), (700, 1000), (860, 1080), (950, 1240), (980, 1700)]
        tm = R.poly(torso, jac, grad=0.22, light=light, streak=0.06)
        # far-side shadow on torso
        R.poly([(60, 1700), (120, 1240), (260, 1080), (380, 1050), (330, 1300), (300, 1700)], '#1E2230', alpha=0.25, clip=tm)
        if hatch and A.get('pin'):   # pinstripe suit (model sheet)
            L.hatch(tm, A['pin'], angle=89, spacing=size * 0.036, width=size * 0.0032, alpha=0.55)
        elif hatch and A['suit']:
            L.hatch(tm, jac_hi, angle=88, spacing=size * 0.045, width=size * 0.0025, alpha=0.35)
            L.hatch(tm, jac_hi, angle=-2, spacing=size * 0.06, width=size * 0.002, alpha=0.25)
        L.hatch(tm, LINE, angle=60, spacing=size * 0.02, width=size * 0.0015, alpha=0.10)
        # shirt collar + tie or open collar
        cdy = -85 if child else 0
        R.poly([(430, 1000 + cdy), (560, 1050 + cdy), (690, 990 + cdy), (650, 1250 + cdy), (560, 1330 + cdy), (470, 1240 + cdy)], shirt, grad=0.1, light=light)
        if tie:
            R.poly([(540, 1060), (590, 1055), (605, 1100), (585, 1120), (545, 1118), (528, 1098)], tie, smooth=False)
            R.poly([(548, 1115), (585, 1115), (625, 1450), (570, 1520), (515, 1450)], tie, smooth=False, grad=0.2, light=light)
            # lapels
            R.poly([(420, 1020), (470, 1240), (560, 1340), (500, 1520), (430, 1350), (380, 1150)], jac, grad=0.15, light=light)
            R.poly([(700, 1000), (650, 1250), (565, 1345), (640, 1520), (720, 1330), (760, 1120)], jac, grad=0.15, light=light)
            R.stroke([(470, 1240), (560, 1340), (500, 1520)], LINE, 5, 3, alpha=0.7)
            R.stroke([(650, 1250), (565, 1345), (640, 1520)], LINE, 5, 3, alpha=0.7)
            R.poly([(820, 1270), (900, 1255), (905, 1300), (825, 1310)], '#F2ECDF', smooth=False)   # pocket square
        else:
            R.stroke([(430, 1000 + cdy), (560, 1050 + cdy), (690, 990 + cdy)], LINE, 5, alpha=0.6)
            if o.get('braces'):
                for xx in (380, 760): R.stroke([(xx, 1060), (xx + (30 if xx < 500 else -30), 1700)], o['braces'], 34)
            if o.get('vest'):
                R.poly([(300, 1150), (450, 1060), (560, 1300), (670, 1060), (840, 1150), (880, 1700), (240, 1700)], o['vest'], grad=0.2, light=light, streak=0.1)
        if A['suit']: R.stroke([(260, 1080), (120, 1240), (60, 1700)], LINE, 4, alpha=0.5)
        if A.get('ink', True): R.stroke(torso[1:-1], LINE, 5, 4, alpha=0.6)
    # ---------- head ----------
    R.hx, R.hy = A.get('head_scale', (1.0, 1.0))
    jaw = 30 if old else 0; jowl = 25 if elder else 0
    cs = 0.86 if child else 1.0   # child: shorter lower face
    def cy_(y): return 500 + (y - 500) * cs if y > 500 else y
    ear = [(290, 445), (372, 430), (405, 530), (388, 640), (340, 695), (282, 668), (258, 560)]
    face = [(470, 190), (640, 175), (760, 240), (800, 330), (808, 398), (790, 440), (805, 500), (845, 565), (885 + (10 if old else 0), 615), (868, 645),
            (820, 655), (815, 690), (828, 722), (812, 752), (802, 792), (808, 842 + jaw), (782, 885 + jaw), (720, 910 + jaw + jowl), (620, 905 + jaw + jowl),
            (500, 855 + jaw), (400, 765), (330, 650), (312, 520), (330, 380), (380, 260)]
    face = [(x, cy_(y)) for x, y in face]
    if child:  # softer, rounder child face: pull the nose/brow profile in, fuller cheeks and jaw
        face = [((x - 28) if (x > 790 and 380 < y < 700) else x, y) for x, y in face]
        face = [((x - 30, y - 10) if (440 < x < 560 and y > 800) else (x, y)) for x, y in face]
    ear = [(x, cy_(y)) for x, y in ear]
    # back hair behind ear (mass)
    hair_back = [(290, 600), (262, 450), (285, 300), (350, 185), (470, 112), (610, 92), (730, 125), (800, 200), (815, 270)]
    fm = R.poly(face, A['skin'], grad=0.16, light=light, mottle=0.05)
    # far cheek / side plane shade
    R.poly([(400, 290), (470, 420), (480, 560), (540, 700), (640, 880), (500, 855), (400, 765), (330, 650), (318, 500), (345, 360)], A['sh'], alpha=0.75, clip=fm)
    # under-jaw / chin shade
    R.poly([(560, 840), (700, 890), (790, 860), (782, 900), (700, 930), (560, 900)], A['sh2'], alpha=0.5, clip=fm)
    # ear
    em = R.poly(ear, A['skin'], grad=0.2, light=light)
    R.poly([(318, 500), (360, 490), (370, 560), (355, 625), (325, 620)], A['sh'], alpha=0.8, clip=em)
    R.stroke([(345, 505), (372, 540), (360, 610), (335, 635)], A['sh2'], 9, 5)
    # cheek blush
    R.ell(660, cy_(640), 85, 50, A['blush'], alpha=0.55, rough=3, grad=0)
    # nose side shade + tip
    ns = -27 if child else 0
    R.poly([(792 + ns, 445), (765 + ns, 520), (752 + ns, 600), (790 + ns, cy_(652)), (835 + ns, cy_(648)), (808 + ns, 560)], A['sh'], alpha=0.75, clip=fm)
    R.ell(850 + (8 if old else 0) - (26 if child else 0), cy_(612), 42 + (12 if old else 0) - (10 if child else 0), 38 + (8 if old else 0) - (8 if child else 0), A['skin'], grad=0.25, light=light, rough=0.6)
    R.stroke([(800 + ns, cy_(650)), (835 + ns, cy_(658)), (868 + ns, cy_(645))], A['sh2'], 9, 5)
    R.ell(818 + ns, cy_(640), 13, 8, A['sh2'], alpha=0.8, rough=0.3)   # nostril
    # hair
    hc, hh = A['hair'], A['hair_hi']
    if elder:
        hair = [(300, 560), (270, 420), (280, 280), (330, 150), (430, 70), (560, 40), (690, 50), (790, 100), (845, 170), (840, 235), (800, 258), (740, 238), (650, 232), (560, 246), (460, 270), (398, 335), (365, 430), (352, 520)]
    elif kind == 'middle':
        hair = [(300, 560), (276, 420), (292, 285), (352, 160), (470, 92), (610, 78), (730, 108), (800, 180), (808, 250), (760, 245), (680, 232), (580, 240), (470, 266), (400, 335), (364, 430), (350, 520)]
    else:
        hair = [(300, 565), (272, 420), (288, 280), (350, 150), (470, 70), (620, 52), (750, 90), (822, 170), (830, 255), (790, 262), (720, 240), (600, 238), (480, 262), (405, 330), (368, 430), (352, 525)]
    if A.get('bob'):
        R.poly([(300, 560), (262, 420), (290, 260), (380, 140), (520, 90), (680, 100), (790, 170), (830, 260), (800, 300), (700, 250), (560, 250), (450, 300), (420, 420), (440, 620), (470, 760), (380, 790), (300, 720)], hc, grad=0.25, light=light, streak=0.03)
        R.ell(760, 200, 40, 26, '#C8322B')   # hair ribbon
    hm = R.poly(hair, hc, grad=0.25, light=light, streak=0.03)
    # sideburn shade + combed strands
    for k in range(8):
        x0 = 800 - k * 52
        y0 = 250 + k * 6
        R.stroke([(x0, y0), (x0 - 110, 105 + k * 10), (x0 - 260, 140 + k * 22)], hh, 8, 2, alpha=0.55, clip=hm)
    for k in range(6):
        x0 = 770 - k * 70
        R.stroke([(x0, 245 + k * 8), (x0 - 100, 128 + k * 12), (x0 - 230, 170 + k * 26)], LINE if kind not in ('elder', 'middle') else '#6E6862', 3, 1, alpha=0.4, clip=hm)
    if A.get('ink', True): R.stroke(hair[:10], LINE, 4, 2, alpha=0.5)
    if child and not A.get('bob'):   # cowlick
        R.stroke([(470, 115), (440, 50), (480, 20), (530, 40)], hc, 26, 6)
        R.stroke([(500, 112), (500, 45), (560, 30)], hc, 18, 4)
    if elder:   # swept-back waves in two greys (model sheet), then flyaways
        for k in range(9):
            x0 = 800 - k * 48; w_ = 18 if k % 2 else -14
            R.stroke([(x0, 245 - k * 2), (x0 - 70, 150 + w_), (x0 - 170, 95 + k * 14), (x0 - 290, 150 + k * 26)], '#8A8680' if k % 3 else '#FFFFFF', 14 if k % 3 else 8, 3, alpha=0.6, clip=hm)
        for k in range(7):
            x0 = 330 + k * 60
            R.stroke([(x0, 160 + abs(k - 3) * 10), (x0 - 20, 100 + abs(k - 3) * 15), (x0 - 50, 90 + abs(k - 3) * 18)], hh, 4, 1, alpha=0.9)
    # ---------- eyes ----------
    raise_ = {'surprise': -30, 'focus': 12, 'smile': -6, 'worried': -14}.get(expr, 0)
    eo = 1 - blink
    if expr == 'smile': eo *= 0.75
    if expr == 'surprise': eo = min(1.25, eo * 1.25)
    eyes = [(700, 470, 52, 1.0), (838, 466, 26, 0.55)]   # near, far
    if child: eyes = [(695, 478, 66, 1.12), (826, 472, 32, 0.65)]
    for ex, ey, rx, fs in eyes:
        ry = 30 * eo * (1.15 if child else 1)
        if eo < 0.25:
            R.stroke([(ex - rx, ey + 4), (ex, ey + 12), (ex + rx, ey + 2)], LINE, 7 * fs + 2)
        else:
            R.poly([(ex - rx, ey + 4), (ex - rx * 0.4, ey - ry), (ex + rx * 0.5, ey - ry * 0.9), (ex + rx, ey), (ex + rx * 0.3, ey + ry * 0.7), (ex - rx * 0.5, ey + ry * 0.6)], '#F6EFE2', rough=0.4, grad=0)
            ix = ex + look[0] * rx * 0.35; iy = ey + look[1] * 8
            R.ell(ix, iy, 20 * fs + 4, min(24, ry * 0.95) * (0.9 + 0.1 * fs), '#2A1C16', rough=0.2, grad=0)
            R.ell(ix + 6, iy - 7, 6 * fs + 2, 6 * fs + 2, '#FFFFFF', rough=0, grad=0)
            R.stroke([(ex - rx * 1.1, ey + 2), (ex - rx * 0.4, ey - ry - 2), (ex + rx * 0.6, ey - ry * 0.95), (ex + rx * 1.05, ey - 2)], LINE, 9 * fs + 2, 4 * fs + 1)
        if old or expr == 'smile':  # crow's feet / smile crinkle
            for k in range(2 if old else 1):
                R.stroke([(ex - rx * 1.15, ey + 6 + k * 14), (ex - rx * 1.45, ey + 18 + k * 20)], A['sh2'], 5, 2, alpha=0.75)
        if old: R.stroke([(ex - rx * 0.8, ey + ry + 14), (ex, ey + ry + 22), (ex + rx * 0.7, ey + ry + 12)], A['sh'], 5, 2, alpha=0.8)
    # brows
    bw = {'child': 24, 'teen': 26, 'young': 32, 'middle': 38, 'elder': 46}[kind if kind in ('child', 'teen', 'young', 'middle', 'elder') else 'young']
    if A.get('bob'): bw = 16
    by = 395 + raise_
    brow_tilt = {'focus': 18, 'surprise': -10, 'worried': -30}.get(expr, 0)
    R.stroke([(615, by + 18), (665, by - 6), (730, by - 2 + brow_tilt * 0.5), (770, by + 10 + brow_tilt)], A['brow'], bw, bw * 0.5)
    R.stroke([(805, by + 8 + brow_tilt), (835, by - 2), (862, by + 10)], A['brow'], bw * 0.7, bw * 0.35)
    if elder:
        for k in range(8):
            x0 = 620 + k * 20
            R.stroke([(x0, by + 8), (x0 + 18, by - 22 - (k % 3) * 8), (x0 + 30, by - 28 - (k % 3) * 10)], A['brow'], 5, 1)
    # ---------- glasses ----------
    g = A['glasses']
    if g:
        gw = {'round': 7, 'horn': 15, 'big': 11, 'thick': 17}[g]; rx, ry = {'round': (72, 68), 'horn': (80, 62), 'big': (92, 82), 'thick': (88, 80)}[g]
        gcol = '#1E1612'
        nx, ny = 700, 478
        t = np.linspace(0, 2 * np.pi, 28)
        sq = 0.04 if g not in ('round', 'thick') else 0.0
        if g == 'thick': gcol = '#2A1A14'
        near = [(nx + rx * np.cos(a) * (1 + sq * np.cos(4 * a)), ny + ry * np.sin(a) * (1 + sq * np.cos(4 * a))) for a in t]
        far = [(848 + rx * 0.42 * np.cos(a), ny - 4 + ry * np.sin(a)) for a in t]
        R.ell(nx, ny, rx, ry, '#FFF4E0', alpha=0.20, rough=0, grad=0)
        R.poly([(nx + rx * 0.2, ny - ry * 0.8), (nx + rx * 0.7, ny - ry * 0.5), (nx + rx * 0.3, ny - ry * 0.2)], '#FFFFFF', alpha=0.35, smooth=False, rough=0)
        R.stroke(near, gcol, gw, gw, smooth=False, rough=0.3)
        R.stroke(far, gcol, gw * 0.8, gw * 0.8, smooth=False, rough=0.3)
        R.stroke([(nx + rx, ny - 10), (790, ny - 22), (812, ny - 14)], gcol, gw * 0.8)
        R.stroke([(nx - rx, ny - 6), (480, 495), (372, 520)], gcol, gw * 0.8)
    # ---------- mouth ----------
    mshape = mouth or {'smile': 'smile', 'surprise': 'O', 'talk': 'A'}.get(expr, 'closed')
    my = cy_(722)
    if mshape == 'smile':
        R.poly([(718, my - 22), (770, my + 22), (826, my + 2), (828, my - 10), (772, my + 4)], '#7E3028', rough=0.3, grad=0)
        R.poly([(728, my - 14), (775, my + 6), (822, my - 6), (776, my - 1)], '#F4ECE0', rough=0.2, grad=0, alpha=0.9)
        R.stroke([(712, my - 26), (770, my + 24), (830, my + 2)], LINE, 7, 4)
        R.stroke([(690, my - 70), (705, my - 30), (716, my - 20)], A['sh2'], 7, 3, alpha=0.8)
    elif mshape in ('O', 'A', 'E'):
        oh = {'O': 40, 'A': 34, 'E': 18}[mshape]; ow = {'O': 28, 'A': 44, 'E': 50}[mshape]
        R.ell(785, my + 6, ow, oh, '#6E2622', rough=0.3, grad=0)
        R.ell(785, my - oh * 0.55 + 6, ow * 0.75, 8, '#F4ECE0', rough=0.2, grad=0)
        R.stroke([(785 - ow - 6, my - 2), (785, my - oh * 0.9), (785 + ow + 4, my - 2)], LINE, 5, 3, alpha=0.8)
    elif mshape == 'M':
        R.stroke([(738, my - 4), (780, my + 4), (824, my - 2)], LINE, 9, 6)
    elif expr == 'worried':
        R.stroke([(740, my + 10), (782, my - 2), (822, my + 8)], LINE, 7, 4)
    else:
        R.stroke([(738, my - 6 if expr != 'focus' else my + 2), (780, my + 4), (824, my - 4)], LINE, 7, 4)
        R.stroke([(758, my + 28), (800, my + 30)], A['sh'], 8, 3, alpha=0.8)
    # wrinkles / age
    if old:
        R.stroke([(700, cy_(600)), (718, cy_(660)), (728, my - 20)], A['sh2'], 7, 3, alpha=0.75)   # nasolabial
        for k in range(3 if elder else 2):
            R.stroke([(560, 290 + k * 30), (660, 280 + k * 30), (740, 292 + k * 30)], A['sh'], 5, 2, alpha=0.7)
    if elder:
        R.stroke([(560, 870), (620, 925), (700, 945)], A['sh2'], 6, 2, alpha=0.6)
        R.ell(560, 420, 22, 14, '#C9876E', alpha=0.4, rough=2)   # age spot
    # line accents along profile (ref 2 look)
    R.stroke([(760, 240), (800, 330), (808 + ns, 398)], LINE, 5, 2, alpha=0.6)
    R.stroke([(845 + ns, cy_(565)), (885 + ns, cy_(615)), (868 + ns, cy_(645)), (820 + ns, cy_(655))], LINE, 5, 3, alpha=0.65)
    R.stroke([(808, cy_(842 + jaw)), (782, cy_(885 + jaw)), (720, cy_(910 + jaw + jowl))], LINE, 5, 2, alpha=0.6)
    if A.get('ink', True):
        R.stroke(face[3:-3], LINE, 4.5, 3, alpha=0.55)
        R.stroke(ear, LINE, 4, 3, alpha=0.6)
    if elder:   # deeper lines: forehead, cheek fold, neck
        R.stroke([(540, 380), (600, 372), (660, 380)], A['sh2'], 4, 2, alpha=0.6)
        R.stroke([(640, cy_(700)), (680, cy_(780)), (700, cy_(840))], A['sh2'], 5, 2, alpha=0.55)
        R.stroke([(520, 960), (560, 1010)], A['sh2'], 5, 2, alpha=0.5)
    # warm rim light on lit profile
    R.stroke([(642, 182), (758, 244), (796, 330)], '#FFE2B8', 6, 1, alpha=0.6)
    R.hx, R.hy = 1.0, 1.0
    return fm
