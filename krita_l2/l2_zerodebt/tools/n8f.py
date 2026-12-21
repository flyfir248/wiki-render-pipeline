"""Zero national debt Short (8 Jan), Level-2 rebuild. Hybrid: cloud plates + Krita programs for characters.
Run: B2D_MODE=hybrid B2D_OUT=<proj>/shots JPROJ=<proj> python n8f.py [sids]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shotlib
from shotlib import Shot, new_layer
from illus import *
from crowd2 import crowd2, person_back
from bust2 import CAST
from bust2 import portrait
from figure2 import hand
P = os.environ.get('JPROJ', '/home/user/j08')
S = json.load(open(f'{P}/spec.json')); TM = {x['line']: x for x in json.load(open(f'{P}/audio/timing.json'))}
def durations():
    out, by = {}, {}
    for s in S['shots']: by.setdefault(s['line'], []).append(s)
    for li, ss in by.items():
        x = TM[li]; nx = TM.get(li + 1); span = (nx['start'] if nx else x['end'] + S.get('tail', 0.6)) - x['start']
        tot = sum(s.get('share', 1) for s in ss)
        for s in ss: out[s['id']] = round(span * s.get('share', 1) / tot, 3)
    return out
D = durations()
def _save(self):
    m = dict(name=f'{self.sid} {self.title}', size=[1080, 1920], fps=24, duration=self.dur, shot_size=self.size,
             camera=dict(keys=self.camera), layers=self.layers, atmo=self.atmo, grade=self.grade, vignette=self.vignette)
    json.dump(m, open(os.path.join(self.dir, 'shot.json'), 'w'), indent=1); return m
Shot.save = _save
CX, CY = 540, 960
def cam(kind, d, amt=1.0): return shotlib.cam(kind, d, amt, CX, CY)
BGW, BGH, BGP = 1320, 2300, (-120, -190)
OX, OY = 120, 190   # frame origin on the BG canvas
ONLY = sys.argv[1:]
def want(sid): return not ONLY or sid in ONLY
rng = np.random.default_rng(1835)

def portrait_frames(s, who, exprs, look, pos, seed=31, mouths=None, extra=None, tag='Annie', props=None, blinks=(1,)):
    fr = []
    for k, e in enumerate(exprs):
        L = new_layer(1000, 1300, f'{who[:3]}{k}', krita=True)
        portrait(L, 500, 470, 440, who, e, look=look, blink=1.0 if k in blinks else 0.0, mouth=(mouths or [None] * 9)[k], rng=np.random.default_rng(seed), extra=extra)
        if props: props(L, k)
        L.tag(tag); fr.append(L)
    d = s.dur; s.frames([f'{who[:3]}{k}' for k in range(len(fr))], fr, 'HERO', 0.75, pos, [tag], schedule=[[0, 0], [d * 0.4, 1], [d * 0.46, 0], [d * 0.66, 2]] if len(fr) == 3 else [[0, 0]])

def walker_frames(s, who, poses, pos, h=520, view='back', facing=1, sched=None, path=None, depth=0.85, objects=None, hold=None, tint=None, W=520, H=760, fps=None, key=None):
    Ls = []; key = key or who[:3]
    for k, p in enumerate(poses):
        L = new_layer(W, H, f'{key}{k}', krita=True); figure(L, W / 2, H - 30, h, who, p, facing=facing, view=view, hold=hold, tint=tint, rng=np.random.default_rng(40 + k))
        L.tag(objects[0] if objects else who); Ls.append(L)
    extra = {}
    if sched: extra['schedule'] = sched
    if path: extra['path'] = path
    if fps: extra['fps'] = fps
    s.frames([f'{key}{k}' for k in range(len(Ls))], Ls, 'HERO', depth, pos, objects or [who], **extra)


def walk_sched(d, step=0.42, n=2):
    return [[round(t, 2), k % n] for k, t in enumerate(np.arange(0, d, step))]


def walk_sched(d, step=0.42, n=2):
    return [[round(t, 2), k % n] for k, t in enumerate(np.arange(0, d, step))]


from env_debt import *
from env_debt import sky as dsky
from rig2 import figure
from crowd2 import crowd2
WIN_AT = [dict(kind='leaves', count=70, box=[0, 0, 1080, 1920], color='#FFFFFF', opacity=0.6), dict(kind='haze', y=1100, height=500, color='#D8D4CC', opacity=0.25)]
ROOM_AT = [dict(kind='dust', count=60, box=[0, 0, 1080, 1920], color='#FFF0D0', opacity=0.35), dict(kind='shafts', count=3, color='#FFF4D8', opacity=0.12)]
SUN_AT = [dict(kind='dust', count=50, box=[0, 0, 1080, 1920], color='#FFE0B0', opacity=0.35), dict(kind='haze', y=1000, height=400, color='#F8C8A0', opacity=0.25)]
GRADE = dict(contrast=1.05, lift=0.02)


def wash_bg(seed=7, sy=1250, mode='winter'):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); dsky(b, BGW, sy, r, mode)
    b.poly([(-20, sy), (300, sy - 80), (700, sy - 40), (1100, sy - 100), (BGW + 20, sy - 60), (BGW + 20, sy + 10), (-20, sy + 10)], '#8A9078', grad=0.3, light=LT); b.tag('Potomac hills')
    for x in (60, 330, 1000, 1260): elm(b, x, sy, 520, r)
    return b


def room_bg(seed=8):
    r = np.random.default_rng(seed); b = new_layer(BGW, BGH, 'bg'); ledger_room(b, BGW, BGH, r); return b


# ---- s01 wide: 8 Jan 1835, the President's House in the snow
if want('s01'):
    s = Shot('s01', D['s01'], 'wide', cam('push', D['s01'], 1.1), 'Washington, 1835')
    s.layer('bg', wash_bg(), 'BG', 0.3, BGP)
    r = np.random.default_rng(2); m = new_layer(1300, 1100, 'house'); presidents_house(m, 650, 620, 1200, r); avenue(m, 1300, 700, 1100, r)
    carriage(m, 1050, 900, 110, r, -1); oil_lamp(m, 120, 760, 260); m.stroke([(-20, 690), (1320, 680)], '#2A2A2E', 6); [m.stroke([(x, 640), (x, 690)], '#2A2A2E', 3, smooth=False) for x in range(0, 1300, 24)]; m.tag('iron fence')
    s.layer('house', m, 'MID', 0.55, (-110, 640))
    h = new_layer(600, 800, 'jackson', krita=True); figure(h, 300, 780, 560, 'jackson', 'stand', facing=1, rng=np.random.default_rng(3)); h.tag('Andrew Jackson on the steps')
    s.layer('jackson', h, 'HERO', 0.75, (240, 760))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 400, 1320, 700, '#E8EEF2', rough=0, grad=0.2); [g.ellipse(r.uniform(0, 1300), r.uniform(400, 700), r.uniform(40, 100), r.uniform(10, 24), '#FFFFFF') for _ in range(14)]; g.tag('snowbank, close'); elm(g, 1200, 700, 900, r)
    s.layer('fg', g, 'FG', 1.3, (-110, 1400), blur=3)
    s.atmo = WIN_AT; s.grade = GRADE; s.save()

# ---- s02 medium: Jackson, the debt paid
if want('s02'):
    s = Shot('s02', D['s02'], 'medium', cam('push', D['s02'], 1.2), 'Paid off')
    r = np.random.default_rng(9); b = new_layer(BGW, BGH, 'bg'); ledger_room(b, BGW, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'jackson', ['focus', 'neutral', 'smile'], (1, 0.0), (20, 520), tag='President Andrew Jackson, 67')
    m = new_layer(1300, 800, 'desk'); m.rect(-20, 300, 1320, 800, BAIZE, grad=0.3, light=LT, rough=0); m.tag('green baize desk'); ledger(m, 950, 470, 460, 300, r, 2); coins(m, 250, 420, 10, r); strongbox(m, 1200, 380, 70); m.stroke([(600, 380), (700, 300)], '#F4ECD8', 4); m.tag('quill'); m.rect(620, 560, 760, 600, '#C8A048', rough=0); m.tag('brass paperweight'); m.ellipse(560, 650, 26, 10, INKC); m.tag('inkpot')
    s.layer('desk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s03 wide: the Treasury register room, the last debt ruled off
if want('s03'):
    s = Shot('s03', D['s03'], 'wide', cam('push', D['s03'], 1.15), 'The register')
    s.layer('bg', room_bg(), 'BG', 0.3, BGP)
    r = np.random.default_rng(10); m = new_layer(1300, 1000, 'clerks')
    for k, x in enumerate((180, 520, 1120)): standing_desk(m, x, 820, 300, r); figure(m, x + 60, 820, 380, 'clerk1835', 'stand', facing=-1 if k % 2 else 1, rng=np.random.default_rng(k))
    m.tag('clerks at their desks'); m.tag('stools'); [m.rect(x - 30, 700, x + 30, 820, '#5A3A22', rough=0) for x in (300, 640)]; strongbox(m, 860, 880, 90); scales(m, 860, 790, 90); m.tag('ledgers stacked'); [m.rect(40, 860 - k * 22, 200, 880 - k * 22, ['#3A5A3A', '#5A2A22'][k % 2], rough=0) for k in range(5)]
    s.layer('clerks', m, 'MID', 0.6, (-110, 760))
    fr = []
    for k in range(3):
        L = new_layer(900, 700, f'lg{k}', krita=True); ledger(L, 450, 350, 820, 600, np.random.default_rng(11), stage=k, entries=8); L.tag('the national debt ruled off to zero'); fr.append(L)
    d = s.dur; s.frames(['lg0', 'lg1', 'lg2'], fr, 'HERO', 0.75, (90, 1060), ['the national debt ruled off to zero'], schedule=[[0, 0], [d * 0.33, 1], [d * 0.66, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, BAIZE, rough=0, grad=0.3); coins(g, 1100, 400, 8, r, SILVER, 1.6); g.tag('baize, close')
    s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=4)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s04 medium: the only time the government owed nothing: coins on the scales
if want('s04'):
    s = Shot('s04', D['s04'], 'medium', cam('push', D['s04'], 1.2), 'Owing nothing')
    s.layer('bg', room_bg(12), 'BG', 0.3, BGP, blur=5)
    r = np.random.default_rng(13); m = new_layer(1300, 1300, 'desk'); m.rect(-20, 300, 1320, 1300, BAIZE, grad=0.3, light=LT, rough=0); coins(m, 200, 420, 14, r); coins(m, 1100, 460, 10, r, SILVER); strongbox(m, 1150, 380, 80); m.stroke([(500, 340), (640, 260)], '#F4ECD8', 4)
    m.tag('baize'); m.tag('quill'); m.tag('sand shaker'); m.rect(700, 340, 740, 380, '#C8A048', rough=0); m.tag('paid receipts'); [m.rect(300 + k * 30, 900 - k * 4, 560 + k * 30, 1060 - k * 4, '#F4ECD8', rough=0) for k in range(3)]
    s.layer('desk', m, 'MID', 0.5, (-110, 900))
    fr = []
    for k in range(3):
        L = new_layer(1000, 900, f'sc{k}', krita=True); scales(L, 500, 820, 520, tilt=0.18 - k * 0.09); coins(L, 500 - 312, 500 + 40 * (0.18 - k * 0.09) * 3, 6 - k * 2, np.random.default_rng(14)); L.tag('brass scales coming level'); fr.append(L)
    d = s.dur; s.frames(['sc0', 'sc1', 'sc2'], fr, 'HERO', 0.75, (40, 500), ['brass scales coming level'], schedule=[[0, 0], [d * 0.35, 1], [d * 0.7, 2]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s05 wide: it didn't last long, the hourglass runs out
if want('s05'):
    s = Shot('s05', D['s05'], 'wide', cam('push', D['s05'], 1.15), 'Not for long')
    s.layer('bg', room_bg(15), 'BG', 0.3, BGP)
    r = np.random.default_rng(16); m = new_layer(1300, 900, 'desk'); m.rect(-20, 300, 1320, 900, BAIZE, grad=0.3, light=LT, rough=0); ledger(m, 300, 500, 420, 280, r, 2); coins(m, 1000, 420, 8, r)
    for t in ('baize', 'calendar for 1835', 'candle stub', 'wax seal', 'pen knife'): m.tag(t)
    m.rect(1080, 520, 1240, 700, '#F4ECD8', rough=0); m.tag('folded letters'); m.rect(560, 640, 660, 700, '#E8DCC0', rough=0); m.tag('spectacles'); m.ellipse(500, 360, 20, 8, '#8A8A90'); m.rect(1080, 520, 1240, 560, '#B8302C', rough=0); m.rect(700, 360, 730, 440, '#F4ECD8', rough=0); m.ellipse(800, 450, 18, 18, '#A8302C'); m.stroke([(840, 500), (900, 470)], '#8A8A90', 4)
    s.layer('desk', m, 'MID', 0.6, (-110, 1150))
    fr = []
    for k in range(4):
        L = new_layer(700, 1000, f'hg{k}', krita=True); hourglass(L, 350, 500, 420, t=k / 3); fr.append(L)
    d = s.dur; s.frames([f'hg{k}' for k in range(4)], fr, 'HERO', 0.75, (190, 520), ['hourglass running'], schedule=[[0, 0], [d * 0.25, 1], [d * 0.5, 2], [d * 0.75, 3]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('desk edge, close'); coins(g, 200, 400, 5, r, GOLD, 1.6); s.layer('fg', g, 'FG', 1.3, (-110, 1420), blur=4)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s06 medium: January 1836, a clerk finds debt on the books again
if want('s06'):
    s = Shot('s06', D['s06'], 'medium', cam('push', D['s06'], 1.2), 'Back again')
    s.layer('bg', room_bg(17), 'BG', 0.3, BGP, blur=5)
    portrait_frames(s, 'clerk1835', ['neutral', 'worried', 'worried'], (1, 0.3), (20, 520), tag='a Treasury clerk, 1836')
    r = np.random.default_rng(18); m = new_layer(1300, 800, 'desk'); m.rect(-20, 300, 1320, 800, BAIZE, grad=0.3, light=LT, rough=0); ledger(m, 900, 480, 480, 300, r, 1); coins(m, 200, 420, 4, r, SILVER); m.tag('baize'); m.tag('blotter'); m.rect(250, 500, 500, 640, '#E8DCC0', rough=0); m.tag('inkwell'); m.ellipse(600, 400, 24, 10, INKC); m.tag('candlestick'); m.rect(1180, 260, 1200, 360, '#F4ECD8', rough=0); m.tag('ruler'); m.rect(100, 650, 420, 670, '#C8A048', rough=0)
    s.layer('desk', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, '#3A2A1E', rough=0, grad=0.3); g.tag('desk edge, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1400), blur=6)
    s.atmo = ROOM_AT; s.grade = GRADE; s.save()

# ---- s07 wide: the spare money carted to the state 'pet' banks
if want('s07'):
    s = Shot('s07', D['s07'], 'wide', cam('track', D['s07'], 0.4), 'Pet banks')
    r = np.random.default_rng(19); b = new_layer(BGW, BGH, 'bg'); dsky(b, BGW, 1250, r, 'grey')
    for k in range(5): x = k * 280 - 40; b.rect(x, 1250 - r.uniform(400, 600), x + 270, 1250, mix(BRICK, '#B8B0A8', 0.3), rough=0, grad=0.2); [b.rect(x + 30 + i * 60, 1250 - 360 + j * 90, x + 60 + i * 60, 1250 - 300 + j * 90, '#3A4250', rough=0) for i in range(4) for j in range(3)]
    b.tag('brick row houses'); b.tag('sash windows'); b.tag('chimney smoke'); s.layer('bg', b, 'BG', 0.3, BGP)
    m = new_layer(1300, 1100, 'bank'); bank_front(m, 200, 1100, 640, 460, r); brick_street(m, 1300, 700, 1100, r); oil_lamp(m, 100, 760, 240); oil_lamp(m, 1200, 760, 240)
    crowd2(m, r, 300, 1000, 760, 1, 120, 150, key='#FFF4E0', haze='#B8B0A8', hats=['bowler', 'none'], props=False); m.tag('depositors at the door'); m.tag('guard')
    s.layer('bank', m, 'MID', 0.55, (-110, 640))
    h = new_layer(1000, 700, 'wagon', krita=True); carriage(h, 520, 640, 200, np.random.default_rng(20), 1, '#3A4A3A'); strongbox(h, 560, 420, 80); strongbox(h, 400, 440, 60); h.tag('a wagon of Treasury coin')
    s.layer('wagon', h, 'HERO', 0.75, (-10, 1080), path=[[0, -160, 1080], [D['s07'], 80, 1080]])
    g = new_layer(1300, 700, 'fg'); g.rect(-20, 420, 1320, 700, BRICK_D, rough=0, grad=0.3); g.tag('kerb, close'); oil_lamp(g, 1200, 700, 600); s.layer('fg', g, 'FG', 1.3, (-110, 1400), blur=3)
    s.atmo = WIN_AT; s.grade = GRADE; s.save()

# ---- s08 medium: the Panic of 1837, worthless notes
if want('s08'):
    s = Shot('s08', D['s08'], 'medium', cam('push', D['s08'], 1.2), 'Panic of 1837')
    r = np.random.default_rng(21); b = new_layer(BGW, BGH, 'bg'); dsky(b, BGW, 1100, r, 'grey'); bank_front(b, 100, BGW - 100, 1500, 700, r, shut=True); brick_street(b, BGW, 1500, BGH, r); s.layer('bg', b, 'BG', 0.3, BGP, blur=4)
    portrait_frames(s, 'merchant1837', ['worried', 'worried', 'surprise'], (1, 0.2), (20, 520), tag='a merchant in the Panic of 1837',
                    props=lambda L, k: [banknote(L, 800 + j * 40, 1050 - j * 30 - k * 10, 220, -0.3 + j * 0.2, np.random.default_rng(j)) for j in range(3)])
    m = new_layer(1300, 800, 'street'); notice_board(m, 300, 300, 400, 300, r); [banknote(m, r.uniform(600, 1250), r.uniform(450, 750), 140, r.uniform(-1, 1), r) for _ in range(6)]; m.tag('notes blowing in the street'); m.rect(-20, 600, 1320, 800, BRICK_D, rough=0); m.tag('brick pavement'); m.tag('a shuttered shop'); m.rect(800, 100, 1250, 500, '#5A4A3A', rough=0); [m.stroke([(800, 120 + k * 30), (1250, 120 + k * 30)], '#3A2E24', 4) for k in range(13)]; m.tag('a dropped hat'); m.ellipse(650, 620, 60, 20, '#1A1A1E'); m.tag('broken crate'); m.rect(520, 520, 620, 600, '#6A4A30', rough=0); m.tag('handbill'); m.rect(160, 520, 260, 580, '#F0E0B0', rough=0)
    s.layer('street', m, 'MID', 0.5, (-110, 1240))
    g = new_layer(1300, 700, 'fg'); banknote(g, 1100, 450, 400, 0.4, r); g.tag('a banknote, close'); s.layer('fg', g, 'FG', 1.3, (-120, 1350), blur=6)
    s.atmo = WIN_AT; s.grade = GRADE; s.save()

# ---- s09 wide: the Capitol at sunset, owing money ever since
if want('s09'):
    s = Shot('s09', D['s09'], 'wide', cam('pull', D['s09'], 1.2), 'Ever since')
    s.layer('bg', wash_bg(22, 1250, 'sunset'), 'BG', 0.3, BGP)
    r = np.random.default_rng(23); m = new_layer(1300, 900, 'mall'); m.rect(-20, 300, 1320, 900, '#8A8A6A', rough=0, grad=0.3)
    for t in ('the Mall, winter grass', 'gravel walks', 'iron railings', 'lamp posts', 'strolling figures', 'carriage', 'bare trees', 'puddles of sunset'): m.tag(t)
    m.stroke([(650, 300), (300, 900)], '#C8B8A0', 30); m.stroke([(650, 300), (1000, 900)], '#C8B8A0', 30); [m.stroke([(x, 280), (x, 320)], '#2A2A2E', 2, smooth=False) for x in range(0, 1300, 30)]; oil_lamp(m, 200, 500, 200); oil_lamp(m, 1100, 500, 200); carriage(m, 950, 700, 80, r)
    [figure(m, x, 600, 140, 'boulevardier' if k % 2 else 'parisienne', 'stand', facing=1, rng=np.random.default_rng(k)) for k, x in enumerate((420, 480))]
    s.layer('mall', m, 'MID', 0.6, (-110, 1150))
    h = new_layer(1300, 700, 'capitol', krita=True); capitol(h, 650, 600, 1200, np.random.default_rng(24)); s.layer('capitol', h, 'HERO', 0.75, (-110, 600))
    g = new_layer(1300, 700, 'fg'); elm(g, 80, 700, 1000, r); elm(g, 1240, 700, 900, r); g.tag('tree trunks, close'); s.layer('fg', g, 'FG', 1.3, (-110, 1350), blur=3)
    s.atmo = SUN_AT; s.grade = GRADE; s.save()

if want('s10'):
    s = Shot('s10', D['s10'], 'wide', [[0, 540, 1030, 1.1], [D['s10'], 540, 1000, 1.0]], 'Loop')
    m1 = json.load(open(os.path.join(shotlib.OUT, 's01', 'shot.json')))
    for l in m1['layers']:
        l = dict(l); l['src'] = '../s01/' + l['src']
        if 'frames' in l: l['frames'] = ['../s01/' + f for f in l['frames']]
        s.layers.append(l)
    s.atmo = m1['atmo']; s.grade = m1['grade']; s.save()
print(json.dumps(D))
