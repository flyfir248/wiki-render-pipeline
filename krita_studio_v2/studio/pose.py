"""OpenPose (BODY-18) skeleton images for ControlNet key poses (char-04 acting keys -> anim-05 drawings).

Poses are normalised: x 0..1 across, y 0..1 down, in a 512x768 portrait box unless w/h given. Missing joints = None.
  draw(POSES['kneel_reach'], 'out.png') ;  draw(mirror(POSES['walk_a']), ...)
Order: 0 nose 1 neck 2 r_sho 3 r_elb 4 r_wri 5 l_sho 6 l_elb 7 l_wri 8 r_hip 9 r_knee 10 r_ank 11 l_hip 12 l_knee 13 l_ank 14 r_eye 15 l_eye 16 r_ear 17 l_ear
(r_ = the character's right, which is on the image's left when the character faces camera.)
"""
import math
from PIL import Image, ImageDraw

LIMBS = [(1, 2), (1, 5), (2, 3), (3, 4), (5, 6), (6, 7), (1, 8), (8, 9), (9, 10), (1, 11), (11, 12), (12, 13), (1, 0), (0, 14), (14, 16), (0, 15), (15, 17)]
COLS = [(255, 0, 0), (255, 85, 0), (255, 170, 0), (255, 255, 0), (170, 255, 0), (85, 255, 0), (0, 255, 0), (0, 255, 85), (0, 255, 170),
        (0, 255, 255), (0, 170, 255), (0, 85, 255), (0, 0, 255), (85, 0, 255), (170, 0, 255), (255, 0, 255), (255, 0, 170), (255, 0, 85)]


def _face(nx, ny, turn=0.0):
    """eyes/ears around a nose; turn -1 (profile left) .. 0 (front) .. 1 (profile right)"""
    e = 0.022
    re_, le_ = (nx - e + turn * 0.01, ny - 0.012), (nx + e + turn * 0.01, ny - 0.012)
    rear = (nx - 0.045, ny - 0.005) if turn > -0.6 else None
    lear = (nx + 0.045, ny - 0.005) if turn < 0.6 else None
    return [re_, le_, rear, lear]


def P(nose, neck, rs, re, rw, ls, le, lw, rh, rk, ra, lh, lk, la, turn=0.0):
    f = _face(*nose, turn)
    return [nose, neck, rs, re, rw, ls, le, lw, rh, rk, ra, lh, lk, la, f[0], f[1], f[2], f[3]]


POSES = {
    # neutral orthographic-ish stands for turnarounds (front; side/back are prompt-driven)
    'stand_front': P((.5, .14), (.5, .22), (.41, .23), (.38, .37), (.37, .5), (.59, .23), (.62, .37), (.63, .5),
                     (.45, .5), (.45, .7), (.45, .9), (.55, .5), (.55, .7), (.55, .9)),
    'stand_34': P((.53, .14), (.5, .22), (.43, .23), (.41, .37), (.41, .5), (.57, .23), (.6, .36), (.61, .49),
                  (.46, .5), (.46, .7), (.45, .9), (.54, .5), (.55, .7), (.56, .9), turn=0.4),
    'walk_a': P((.55, .14), (.52, .22), (.46, .23), (.42, .35), (.44, .47), (.58, .23), (.64, .33), (.66, .44),
                (.5, .5), (.42, .68), (.36, .88), (.55, .5), (.6, .69), (.66, .88), turn=0.7),
    'walk_b': P((.55, .14), (.52, .22), (.46, .23), (.5, .35), (.56, .45), (.58, .23), (.56, .35), (.52, .47),
                (.5, .5), (.56, .69), (.62, .88), (.55, .5), (.48, .7), (.42, .88), turn=0.7),
    'kneel_reach': P((.62, .36), (.55, .42), (.5, .42), (.6, .55), (.72, .68), (.6, .43), (.68, .55), (.76, .7),
                     (.42, .62), (.55, .78), (.35, .9), (.46, .63), (.6, .8), (.4, .92), turn=0.6),
    'kneel_lift_look': P((.56, .3), (.53, .38), (.47, .38), (.5, .5), (.55, .44), (.59, .39), (.62, .5), (.57, .43),
                         (.42, .62), (.55, .78), (.35, .9), (.46, .63), (.6, .8), (.4, .92), turn=0.2),
    'crouch_dig': P((.6, .32), (.54, .38), (.48, .38), (.52, .5), (.6, .6), (.6, .39), (.66, .5), (.7, .6),
                    (.44, .58), (.6, .7), (.5, .9), (.5, .58), (.66, .72), (.58, .9), turn=0.6),
    'sit_read': P((.5, .26), (.5, .34), (.42, .35), (.4, .47), (.46, .52), (.58, .35), (.6, .47), (.54, .52),
                  (.45, .58), (.6, .6), (.6, .82), (.55, .58), (.7, .6), (.7, .82)),
    'point_up': P((.5, .14), (.5, .22), (.41, .23), (.38, .37), (.37, .5), (.59, .23), (.66, .14), (.7, .04),
                  (.45, .5), (.45, .7), (.45, .9), (.55, .5), (.55, .7), (.55, .9), turn=0.2),
    'golf_address': P((.45, .2), (.47, .27), (.41, .28), (.44, .4), (.5, .5), (.53, .28), (.53, .4), (.52, .5),
                      (.45, .52), (.43, .7), (.43, .9), (.53, .52), (.56, .7), (.57, .9), turn=-0.5),
    'golf_top': P((.45, .2), (.48, .27), (.42, .28), (.5, .22), (.6, .14), (.54, .28), (.6, .2), (.62, .13),
                  (.45, .52), (.43, .7), (.43, .9), (.53, .52), (.55, .7), (.57, .9), turn=-0.5),
    'golf_follow': P((.5, .19), (.5, .27), (.44, .28), (.38, .2), (.34, .1), (.56, .28), (.44, .22), (.36, .12),
                     (.46, .52), (.48, .7), (.5, .89), (.54, .52), (.58, .7), (.62, .88), turn=0.3),
    'hand_shade_look': P((.5, .14), (.5, .22), (.41, .23), (.38, .37), (.37, .5), (.59, .23), (.6, .17), (.53, .12),
                         (.45, .5), (.45, .7), (.45, .9), (.55, .5), (.55, .7), (.55, .9), turn=0.3),
    'step_down': P((.47, .16), (.48, .24), (.42, .25), (.4, .38), (.42, .5), (.55, .25), (.58, .38), (.58, .5),
                   (.46, .52), (.45, .7), (.47, .9), (.53, .52), (.56, .66), (.55, .78), turn=-0.8),
}


def mirror(p):
    swap = {2: 5, 3: 6, 4: 7, 8: 11, 9: 12, 10: 13, 14: 15, 16: 17}
    swap.update({v: k for k, v in list(swap.items())})
    out = [None] * 18
    for i, pt in enumerate(p):
        out[swap.get(i, i)] = None if pt is None else (1 - pt[0], pt[1])
    return out


def lerp(a, b, t):
    return [None if (x is None or y is None) else (x[0] + (y[0] - x[0]) * t, x[1] + (y[1] - x[1]) * t) for x, y in zip(a, b)]


def draw(p, out, w=512, h=768, scale=1.0, dx=0.0, dy=0.0):
    im = Image.new('RGB', (w, h), (0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [None if q is None else ((q[0] - 0.5) * scale + 0.5 + dx, (q[1] - 0.5) * scale + 0.5 + dy) for q in p]
    pts = [None if q is None else (q[0] * w, q[1] * h) for q in pts]
    sw = max(3, int(4 * w / 512))
    for i, (a, b) in enumerate(LIMBS):
        if pts[a] is None or pts[b] is None: continue
        c = tuple(int(v * 0.6) for v in COLS[i])
        d.line([pts[a], pts[b]], fill=c, width=sw * 2)
    for i, q in enumerate(pts):
        if q is None: continue
        d.ellipse([q[0] - sw, q[1] - sw, q[0] + sw, q[1] + sw], fill=COLS[i])
    im.save(out); return out
