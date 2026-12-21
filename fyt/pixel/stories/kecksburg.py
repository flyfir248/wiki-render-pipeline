"""The Fireball That Fell on Kecksburg (9 Dec 1965). Pixel Chronicle Short, six shots.

Facts: Wikipedia, "Kecksburg UFO incident" (checked in claims for the 3D version, trending-2026-12-07). The acorn
object is a later, unverified witness account and is labelled as a claim on screen.
"""

from __future__ import annotations

import math

from PIL import ImageDraw

from fyt.pixel import fx, sprites as sp
from fyt.pixel.build import Scene
from fyt.pixel.core import A, C, BAYER, brick_texture, grit, apply_mask, beam_mask, dither_disc, dither_grad, lighten, text_lines
from fyt.pixel.shot import Shot

FORMAT = "short"
SEED = 1965
MOOD = "tense"
HOOK = [("WHAT FELL ON", "offwhite"), ("KECKSBURG?", "signal")]
KICKER = "DEC 9 1965"


def dusk_sky(W, H, horizon):
    return dither_grad(W, horizon + 10, [(0, C["gold_z"]), (0.42, C["peach"]), (0.78, C["gold_h"]), (1, C["amber"])])


def cloud_layer(w, h, spots):
    from fyt.pixel.core import rgba
    im = rgba(w, h)
    d = ImageDraw.Draw(im)
    for cx, cy, cw in spots:
        d.rectangle([cx + 6, cy - 3, cx + cw - 10, cy - 1], fill=A("offwhite"))
        d.rectangle([cx, cy, cx + cw, cy + 2], fill=A("cream"))
        d.rectangle([cx + 4, cy + 3, cx + cw + 6, cy + 4], fill=A("peach"))
        d.line([(cx + 10, cy + 5), (cx + cw - 2, cy + 5)], fill=A("gold_h"))
        d.line([(cx + 14, cy + 6), (cx + cw - 10, cy + 6)], fill=A("amber"))
    return im


def fireball(d, x, y, trail, rnd, big=False):
    """Head with dithered halo plus a fading spark trail; trail = list of (x, y) newest first."""
    for k, (tx, ty) in enumerate(reversed(trail)):
        age = 1 - k / max(1, len(trail))
        col = [C["white"], C["signal"], C["golden"], C["amber"], C["brick"], C["wgrey"]][min(5, int(age * 6))]
        w = 2 if age < 0.4 else 1
        d.rectangle([int(tx), int(ty), int(tx) + w - 1, int(ty) + w - 1], fill=col)
    for _ in range(8):
        if trail:
            tx, ty = trail[min(len(trail) - 1, rnd.randint(0, 6))]
            d.point((int(tx) + rnd.randint(-3, 3), int(ty) + rnd.randint(-2, 4)),
                    fill=rnd.choice([C["signal"], C["amber"], C["white"]]))
    R = 5 if big else 4
    for yy in range(int(y) - R - 3, int(y) + R + 4):
        for xx in range(int(x) - R - 3, int(x) + R + 4):
            r = math.hypot(xx - x, yy - y)
            if R < r < R + 3.5 and BAYER[yy % 4][xx % 4] > (r - R) / 3.5:
                d.point((xx, yy), fill=C["golden"])
    d.ellipse([x - R, y - R, x + R, y + R], fill=C["amber"])
    d.ellipse([x - R + 1, y - R + 1, x + R - 1, y + R - 1], fill=C["signal"])
    d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=C["white"])


def acorn_object(d, cx, cy, s, f=0, sunk=0):
    """The object as witnesses described it: acorn or bell shaped, a knob on top, a ring like a bumper at the base
    carrying marks 'like hieroglyphs'. (cx, cy) = centre of the base ring; s = half-width of the ring."""
    h = int(s * 1.7)
    prof = []
    for k in range(h + 1):
        t = k / h                                   # 0 at the top, 1 at the ring
        w = s * (0.25 + 0.75 * math.sin(t * math.pi / 2) ** 0.8)
        prof.append((t, w))
    left = [(cx - w, cy - h + int(t * h)) for t, w in prof]
    right = [(cx + w, cy - h + int(t * h)) for t, w in reversed(prof)]
    d.polygon(left + right, fill=C["amber"])
    for t, w in prof[2:-2]:                         # lit side
        y = cy - h + int(t * h)
        d.line([(cx - w + 1, y), (cx - w * 0.25, y)], fill=C["golden"])
    for t, w in prof[::3]:
        y = cy - h + int(t * h)
        d.point((int(cx + w - 1), y), fill=C["brick"])
    for q in range(3, h - 2, 4):                    # plating seams and rivets
        t = q / h
        w = s * (0.25 + 0.75 * math.sin(t * math.pi / 2) ** 0.8)
        y = cy - h + q
        d.line([(cx - w + 2, y), (cx + w - 2, y)], fill=C["brick"])
        for k in range(int(-w) + 3, int(w) - 2, 4):
            d.point((cx + k, y + 2), fill=C["signal"] if k < 0 else C["wood_d"])
    d.rectangle([cx - 2, cy - h - 3, cx + 2, cy - h], fill=C["wood_d"])  # knob
    ring_h = max(3, s // 4)
    d.rectangle([cx - s - 2, cy - ring_h, cx + s + 2, cy], fill=C["signal"])
    d.line([(cx - s - 2, cy - ring_h), (cx + s + 2, cy - ring_h)], fill=C["golden"])
    for k in range(-s, s + 1, 3):
        g = (k // 3 + f // 6) % 3
        y = cy - ring_h + 1
        if g == 0:
            d.line([(cx + k, y), (cx + k, y + ring_h - 2)], fill=C["outline"])
        elif g == 1:
            d.point([(cx + k, y), (cx + k + 1, y + ring_h - 2)], fill=C["outline"])
        else:
            d.line([(cx + k, y + 1), (cx + k + 1, y + 1)], fill=C["outline"])
    if sunk:
        d.rectangle([cx - s - 6, cy - sunk, cx + s + 6, cy + 4], fill=C["wood_d"])
        d.line([(cx - s - 6, cy - sunk), (cx + s + 6, cy - sunk)], fill=C["sand_d"])


# ---------------------------------------------------------------------------------------------- K1
class MainStreet(Shot):
    """K1 wide. Dressing plan (3A):
    Location/period: a western Pennsylvania main street, 9 Dec 1965, about 4:45 pm, dusk.
    Foreground: fire hydrant, newspaper box, bench, street-lamp post, the corner of a storefront awning.
    Hero: the fireball crossing the sky above the street.
    Midground: 6 brick storefronts with lit windows and signs (DINER, HARDWARE, BARBER pole, MOVIES marquee),
      3 parked sedans, a moving sedan that stops, 2 street lamps, 6 people who stop and look up, a mailbox.
    Background: the street running to a church steeple and a wooded ridge, water tower, telephone poles and wires.
    Atmosphere: fireball sparks, starlings, chimney smoke, cloud drift, flicker of the marquee bulbs.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        HZ = 150
        self.sky = dusk_sky(WW, H, HZ)
        self.clouds = cloud_layer(WW + 80, 160, [(4, 20, 50), (80, 12, 36), (140, 30, 58), (30, 60, 30), (110, 70, 40), (0, 96, 36), (150, 92, 44),
                                                  (70, 112, 30), (200, 50, 40), (40, 40, 26), (100, 50, 30), (20, 80, 24),
                                                  (130, 84, 22), (60, 128, 30), (170, 120, 36), (220, 100, 30)])
        bg, d = self.layer()
        pts = [(x, 132 + int(5 * math.sin(x / 19))) for x in range(0, WW + 1, 2)]
        d.polygon([(0, 170)] + pts + [(WW, 170)], fill=A("hill_mid"))
        for x in range(0, WW, 3):
            d.line([(x, 132 + int(5 * math.sin(x / 19))), (x, 130 + int(5 * math.sin(x / 19)) - r.randint(0, 3))], fill=A("hill_mid"))
        # church at the end of the street, water tower to the right
        cx = 96
        d.rectangle([cx - 6, 128, cx + 6, 146], fill=A("offwhite"))
        d.rectangle([cx - 2, 112, cx + 2, 128], fill=A("offwhite"))
        d.polygon([(cx - 2, 112), (cx + 2, 112), (cx, 102)], fill=A("bluegrey"))
        d.polygon([(cx - 7, 128), (cx + 7, 128), (cx, 123)], fill=A("bluegrey"))
        d.rectangle([cx - 1, 118, cx, 121], fill=A("navy"))
        d.rectangle([cx - 4, 133, cx - 3, 138], fill=A("window"))
        d.rectangle([cx + 3, 133, cx + 4, 138], fill=A("window"))
        tx = 150
        d.rectangle([tx, 110, tx + 10, 119], fill=A("bluegrey"))
        d.polygon([(tx - 1, 110), (tx + 11, 110), (tx + 5, 105)], fill=A("navy"))
        d.line([(tx + 1, 119), (tx - 1, 134)], fill=A("charcoal"))
        d.line([(tx + 9, 119), (tx + 11, 134)], fill=A("charcoal"))
        self.bg = bg
        # street, storefronts in perspective
        st, d = self.layer()
        d.rectangle([0, 146, WW, H], fill=A("road"))
        vx, vy = 96, 146
        d.polygon([(vx - 10, vy), (vx + 10, vy), (WW, 250), (WW, H), (0, H), (0, 250)], fill=A("road"))
        grit(d, (0, vy, WW, H), 3200, ["road_d", "road_d", "wgrey", "charcoal"], r)
        # kerbs and sidewalks
        d.polygon([(0, 210), (vx - 12, vy), (vx - 10, vy), (14, 252), (0, 262)], fill=A("sand"))
        d.polygon([(WW, 210), (vx + 12, vy), (vx + 10, vy), (WW - 14, 252), (WW, 262)], fill=A("sand"))
        for i in range(12):  # centre line dashes
            t0 = (i / 12) ** 1.7
            t1 = ((i + 0.4) / 12) ** 1.7
            d.line([(vx, vy + t0 * 174), (vx, vy + t1 * 174)], fill=A("signal") if i % 2 else A("cream"))
        # storefront blocks: (side, near-x edge, top y at near, depth steps)
        signs = ["DINER", "HARDWARE", "BARBER", "MOVIES"]
        todo = []
        for side in (-1, 1):
            for k in range(4):
                t0, t1 = k / 4, (k + 1) / 4
                x_far = vx + side * (14 + 70 * (1 - t1) ** 2 * 0)  # converge
                xa = vx + side * (12 + 88 * (1 - (1 - t0) ** 1.0) * 0)
                # explicit quads
                near = 1 - t0
                far = 1 - t1
                xn = vx + side * (12 + 94 * near ** 1.6)
                xf = vx + side * (12 + 94 * far ** 1.6)
                yt_n = vy - 8 - 96 * near ** 1.6
                yt_f = vy - 8 - 96 * far ** 1.6
                yb_n = vy + 2 + 100 * near ** 1.6
                yb_f = vy + 2 + 100 * far ** 1.6
                wall = [A("brick"), A("sand"), A("brick_d"), A("cream")][(k + (side > 0)) % 4]
                d.polygon([(xn, yt_n), (xf, yt_f), (xf, yb_f), (xn, yb_n)], fill=wall)
                d.line([(xn, yt_n), (xf, yt_f)], fill=A("outline"))
                d.line([(xf, yt_f), (xf, yb_f)], fill=A("outline"))
                # windows row upstairs, shop window lit below
                for j in range(3):
                    tt = (j + 0.5) / 3
                    wx = xn + (xf - xn) * tt
                    wy = yt_n + (yt_f - yt_n) * tt
                    sz = max(1, int(4 * (near * (1 - tt) + far * tt) ** 1.2))
                    d.rectangle([wx - sz // 2, wy + 4 + sz, wx + sz // 2, wy + 4 + sz * 2], fill=A("window") if (j + k) % 3 else A("navy"))
                ws = 0.55
                wxn, wxf = xn + (xf - xn) * 0.1, xn + (xf - xn) * 0.85
                ywn = yb_n - (yb_n - yt_n) * 0.38
                ywf = yb_f - (yb_f - yt_f) * 0.38
                d.polygon([(wxn, ywn), (wxf, ywf), (wxf, yb_f - (yb_f - yt_f) * 0.08), (wxn, yb_n - (yb_n - yt_n) * 0.08)], fill=A("window"))
                d.line([(wxn, ywn - 2), (wxf, ywf - 1)], fill=A("teal") if k % 2 else A("forest"))
                if k < 2:
                    todo.append((signs[(k * 2 + (side > 0)) % 4], xn, xf, ywn, ywf, side))
        from fyt.pixel.core import font
        d.fontmode = "1"
        for s, xn, xf, ywn, ywf, side in todo:
            tw = len(s) * 4 + 3
            sy = int(ywn - 14) if side < 0 else int(ywf - 12)
            sx = int(min(xn, xf) + abs(xf - xn) * 0.2)
            sx = max(2, min(sx, self.W - tw - 4))
            if s == "BARBER":
                d.rectangle([sx, sy, sx + 2, sy + 10], fill=A("offwhite"))
                for q in range(0, 10, 3):
                    d.point((sx + 1, sy + q), fill=A("brick"))
            else:
                d.rectangle([sx, sy, sx + tw, sy + 6], fill=A("navy") if s != "MOVIES" else A("brick_d"))
                d.text((sx + 2, sy - 1), s, font=font("cap"), fill=A("signal") if s == "MOVIES" else A("cream"))
        # telephone poles and wires along the right
        poles = [(150, 160, 30), (128, 152, 20), (114, 149, 13)]
        for x, y, h in poles:
            d.line([(x, y), (x, y - h)], fill=A("wood_d"))
            d.line([(x - 3, y - h + 2), (x + 3, y - h + 2)], fill=A("wood_d"))
        for a, b in zip(poles, poles[1:]):
            for s in (-3, 3):
                d.line([(a[0] + s, a[1] - a[2] + 2), (b[0] + s, b[1] - b[2] + 2)], fill=A("charcoal"))
        # parked cars along the kerbs
        sp.car60s(d, 28, 238, C["teal"], face=1)
        sp.car60s(d, 132, 226, C["brick"], face=-1)
        sp.car60s(d, 62, 196, C["cream"], face=1)
        self.street = brick_texture(st, ["brick", "sand", "brick_d", "cream"])
        d = ImageDraw.Draw(self.street)
        grit(d, (0, 200, 30, 262), 120, ["sand_d", "wgrey"], r)
        grit(d, (150, 200, WW, 262), 120, ["sand_d", "wgrey"], r)
        # foreground
        fg, d = self.layer(16)
        lx = 160
        d.rectangle([lx, 150, lx + 2, H], fill=A("charcoal"))
        d.line([(lx + 2, 150), (lx - 8, 150)], fill=A("charcoal"))
        d.rectangle([lx - 12, 150, lx - 7, 153], fill=A("window"))
        d.rectangle([16, 292, 22, 306], fill=A("brick"))  # hydrant
        d.rectangle([14, 294, 24, 296], fill=A("brick"))
        d.rectangle([17, 289, 21, 292], fill=A("brick_d"))
        d.rectangle([132, 286, 146, 306], fill=A("sky"))  # newspaper box
        d.rectangle([134, 289, 144, 296], fill=A("offwhite"))
        d.line([(135, 291), (143, 291)], fill=A("charcoal"))
        d.line([(135, 293), (141, 293)], fill=A("charcoal"))
        d.rectangle([40, 300, 80, 303], fill=A("wood"))   # bench
        d.rectangle([40, 294, 80, 296], fill=A("wood"))
        d.line([(42, 303), (42, 312)], fill=A("charcoal"))
        d.line([(78, 303), (78, 312)], fill=A("charcoal"))
        self.fg = self.outline_fg(fg)

    def outline_fg(self, fg):
        from fyt.pixel.core import outlined
        return outlined(fg)

    def frame(self, f, n, img):
        r = self.rnd
        cam = f / max(1, n - 1)
        img.alpha_composite(self.sky, (-int(3 * cam), 0))
        img.alpha_composite(self.clouds, (-int(6 * cam) - f // 6, 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 170, 96, speed=-1.2)
        self.lay(img, self.bg, 5, f, n)
        # fireball crosses high, left to right, over about 2.8 s
        T0, T1 = 3, 3 + 34
        if f >= T0:
            def pos(t):
                return -8 + 200 * t, 52 + 34 * t + 10 * t * t
            t = min(1.2, (f - T0) / (T1 - T0))
            trail = [pos(max(0, t - k * 0.018)) for k in range(30)]
            if t <= 1.1:
                fireball(d, *pos(t), trail, r)
            elif t < 1.2:
                fireball(d, *pos(1.1), trail, r)
        self.lay(img, self.street, 10, f, n)
        look = f > T0 + 6

        def people(d):
            sp.villager(d, 40, 262, C["navy"], C["charcoal"], C["skin1"], C["hair1"], point=look, face=1, hat=C["wgrey"])
            sp.villager(d, 52, 266, C["brick"], C["navy"], C["skin3"], C["hair2"], female=True, point=f > T0 + 9, face=1)
            sp.villager(d, 120, 270, C["golden"], C["navy"], C["skin2"], C["hair2"], kid=True, arms_up=f > T0 + 8, face=-1)
            sp.villager(d, 136, 258, C["forest"], C["wood_d"], C["skin5"], C["hair1"], point=f > T0 + 11, face=-1,
                        pose=(f // 2) % 4 if f < T0 + 11 else 0)
            for k, (x, y, col) in enumerate([(30, 214, "teal"), (150, 212, "brick"), (44, 196, "sand")]):
                sp.tiny_person(d, x, y, C[col], C["navy"], C["skin2"], pose=(f // 2 + k) % 4 if f < T0 + 14 else 0)
            # a sedan drives toward camera and stops when the fireball passes
            stop = T0 + 16
            yy = 170 + min(f, stop) * 1.4
            sp.car60s(d, 88 - min(f, stop) * 0.4, yy, C["golden"], face=-1)
        self.sprites(img, people)
        d = ImageDraw.Draw(img)
        if (f // 2) % 2:
            d.point([(48, 176), (52, 176), (56, 176)], fill=C["signal"])
        self.lay(img, self.fg, 18, f, n, x0=8)
        return img

    def cues(self, n):
        return [(3, "whoosh", 0), (8, "sparkle", -4)]


# ---------------------------------------------------------------------------------------------- K2
class VillageLanding(Shot):
    """K2 wide. Dressing plan (3A):
    Location/period: Kecksburg village, Westmoreland County, PA, 9 Dec 1965, dusk.
    Foreground: picket fence, mailbox, oak trunk and branch, tall telephone pole with wires across the sky.
    Hero: the fireball coming down into the near woods.
    Midground: 8 houses with lit windows, sedan, 3 poles, lamp, woodpile, washing line, 5 villagers, dog.
    Background: two ridges, church, water tower, barn and silo, the near woods.
    Atmosphere: chimney smoke, cloud drift, starlings, sparks, blue smoke column after the landing.
    """

    LAND = 0.55  # share of the shot when it lands

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        HZ = 160
        self.HZ = HZ
        self.sky = dusk_sky(WW, H, HZ)
        self.clouds = cloud_layer(WW + 90, 160, [
            (4, 24, 58), (86, 14, 40), (150, 34, 62), (30, 92, 44), (196, 84, 50), (110, 106, 36), (236, 22, 40),
            (0, 122, 30), (70, 130, 52), (160, 124, 40), (60, 60, 26), (128, 66, 30), (-10, 50, 30), (180, 56, 34),
            (20, 76, 22), (92, 84, 28), (150, 98, 36), (40, 108, 30), (224, 112, 30), (110, 46, 24), (250, 64, 30),
            (0, 100, 20), (50, 118, 24), (70, 96, 18), (30, 140, 26), (100, 140, 20), (12, 66, 18)])
        far, d = self.layer()
        pts = [(x, 132 + int(6 * math.sin(x / 23) + 3 * math.sin(x / 9))) for x in range(0, WW + 1, 3)]
        d.polygon([(0, 170)] + pts + [(WW, 170)], fill=A("hill_far"))
        pts = [(x, 146 + int(5 * math.sin(x / 17 + 1) + 2 * math.sin(x / 6))) for x in range(0, WW + 1, 2)]
        d.polygon([(0, 172)] + pts + [(WW, 172)], fill=A("hill_mid"))
        for x in range(0, WW, 2):
            yy = 146 + int(5 * math.sin(x / 17 + 1) + 2 * math.sin(x / 6))
            d.line([(x, yy), (x, yy - r.randint(0, 3))], fill=A("hill_mid"))
        cxp, cyp = 22, 158
        d.rectangle([cxp, cyp - 12, cxp + 14, cyp], fill=A("offwhite"))
        d.polygon([(cxp - 1, cyp - 12), (cxp + 15, cyp - 12), (cxp + 7, cyp - 18)], fill=A("bluegrey"))
        d.rectangle([cxp + 10, cyp - 24, cxp + 14, cyp - 12], fill=A("offwhite"))
        d.polygon([(cxp + 10, cyp - 24), (cxp + 14, cyp - 24), (cxp + 12, cyp - 34)], fill=A("bluegrey"))
        for wx in (cxp + 2, cxp + 6):
            d.rectangle([wx, cyp - 9, wx + 1, cyp - 5], fill=A("window"))
        tx, ty = 148, 152
        d.line([(tx, ty), (tx + 3, ty - 13)], fill=A("charcoal"))
        d.line([(tx + 10, ty), (tx + 7, ty - 13)], fill=A("charcoal"))
        d.rectangle([tx, ty - 22, tx + 10, ty - 13], fill=A("bluegrey"))
        d.polygon([(tx - 1, ty - 22), (tx + 11, ty - 22), (tx + 5, ty - 27)], fill=A("navy"))
        bx, by = 98, 156
        d.rectangle([bx, by - 9, bx + 13, by], fill=A("brick"))
        d.polygon([(bx - 1, by - 9), (bx + 14, by - 9), (bx + 11, by - 13), (bx + 2, by - 13)], fill=A("charcoal"))
        d.rectangle([bx + 4, by - 6, bx + 8, by], fill=A("offwhite"))
        d.rectangle([bx + 15, by - 16, bx + 18, by], fill=A("sand"))
        self.far = far
        near, d = self.layer()
        base = [(x, HZ - 6 + int(3 * math.sin(x / 11))) for x in range(0, WW + 1, 2)]
        d.polygon([(0, HZ + 12)] + base + [(WW, HZ + 12)], fill=A("forest_dd"))
        for x in range(100, WW, 3):
            sp.bare_tree(d, x, HZ - 2, r.randint(8, 20), A("forest_d"), r, 0.7)
        for x in range(0, 70, 4):
            sp.bare_tree(d, x, HZ, r.randint(5, 11), A("forest_d"), r, 0.5)
        for x in range(0, WW, 5):
            if r.random() < 0.35:
                sp.pine(d, x, HZ - 2, r.randint(9, 14), A("forest"))
        self.near = near
        vil, d = self.layer()
        vil.alpha_composite(dither_grad(WW, H - HZ, [(0, C["grass_d"]), (0.45, C["grass"]), (1, C["grass_d"])]), (0, HZ))
        for _ in range(420):
            d.point((r.randrange(WW), r.randrange(HZ + 2, H)), fill=r.choice([A("leaf"), A("forest"), A("leafb"), A("sand"), A("leafo")]))
        vx = 96
        d.polygon([(vx - 3, HZ), (vx + 3, HZ), (vx + 74, H), (vx - 86, H)], fill=A("road"))
        for i in range(11):
            t0 = (i / 11) ** 1.8
            t1 = ((i + 0.45) / 11) ** 1.8
            d.line([(vx - 6 * t0, HZ + t0 * (H - HZ)), (vx - 6 * t1, HZ + t1 * (H - HZ))], fill=A("cream"))
        for _ in range(2400):
            t = r.random() ** 1.3
            y = int(HZ + t * (H - HZ))
            x = int(vx - 3 - 83 * t + r.random() * (6 + 157 * t))
            d.point((x, y), fill=r.choice([A("road_d"), A("road_d"), A("wgrey"), A("charcoal")]))
        for k in range(2):
            for y in range(HZ + 20, H, 2):
                t = (y - HZ) / (H - HZ)
                d.point((int(vx - 28 * t + k * 22 * t), y), fill=A("road_d"))
        grit(d, (0, HZ + 4, WW, H), 1400, ["leaf", "forest", "grass_d", "leafb", "sand"], r)
        d.ellipse([60, 300, 82, 306], fill=A("gold_h"))
        d.line([(64, 302), (76, 302)], fill=A("peach"))
        lit = [[1, 0, 1, 1], [0, 1, 1, 0], [1, 1, 0, 1], [1, 0, 0, 1], [0, 1, 1, 1], [1, 1, 1, 0], [1, 1, 0, 0], [0, 1, 0, 1]]
        self.houses = [(70, 168, 10, 8, C["cream"], C["brick_d"]), (112, 168, 10, 8, C["offwhite"], C["charcoal"]),
                       (50, 178, 14, 11, C["sand"], C["charcoal"]), (126, 178, 14, 11, C["brick"], C["charcoal"]),
                       (24, 196, 20, 15, C["cream"], C["navy"]), (142, 198, 22, 16, C["cream"], C["brick_d"]),
                       (-6, 228, 30, 22, C["offwhite"], C["brick_d"]), (158, 232, 32, 24, C["sand"], C["navy"])]
        for i, (x, y, w, h, wall, roof) in enumerate(self.houses):
            sp.house(d, x + 8, y, w, h, wall, roof, lit[i])
            if w >= 20:
                for sx in range(x + 8, x + 8 + w, 4):
                    d.ellipse([sx - 1, y - 3, sx + 3, y + 1], fill=A("forest"))
        for k in range(4):
            d.line([(34, 236 - k * 2), (44, 236 - k * 2)], fill=A("wood"))
        d.line([(46, 206), (46, 222)], fill=A("wood_d"))
        d.line([(62, 204), (62, 218)], fill=A("wood_d"))
        d.line([(46, 207), (62, 205)], fill=A("charcoal"))
        for j, col in enumerate(["offwhite", "sky", "brick"]):
            d.rectangle([49 + j * 4, 207, 51 + j * 4, 211], fill=A(col))
        poles = [(84, 170, 14), (70, 184, 22), (46, 212, 38)]
        for x, y, h in poles:
            d.line([(x, y), (x, y - h)], fill=A("wood_d"))
            d.line([(x - 3, y - h + 2), (x + 3, y - h + 2)], fill=A("wood_d"))
        for a, b in zip(poles, poles[1:]):
            for s in (-3, 3):
                d.line([(a[0] + s, a[1] - a[2] + 2), (b[0] + s, b[1] - b[2] + 2)], fill=A("charcoal"))
        d.line([(132, 214), (132, 186)], fill=A("charcoal"))
        d.line([(132, 186), (127, 186)], fill=A("charcoal"))
        d.rectangle([125, 186, 128, 188], fill=A("window"))
        sp.car60s(d, 104, 226, C["teal"], face=-1)
        self.vil = vil
        fg, d = self.layer(16)
        for x in range(-2, 64, 5):
            top = 288 + (x // 5) % 2
            d.rectangle([x, top, x + 2, 320], fill=A("offwhite"))
            d.line([(x + 2, top), (x + 2, 320)], fill=A("cream_d"))
        d.rectangle([-2, 296, 66, 297], fill=A("cream_d"))
        d.rectangle([-2, 309, 66, 310], fill=A("cream_d"))
        ox = W + 6
        d.rectangle([ox, 0, ox + 14, H], fill=A("wood_d"))
        for y in range(0, H, 6):
            d.line([(ox + 3 + (y // 6) % 4, y), (ox + 4 + (y // 6) % 4, y + 4)], fill=A("outline"))
        for i in range(22):
            x = ox - i * 3
            y = 2 + int(i * 1.3 + math.sin(i * 0.8) * 2)
            d.rectangle([x - 3, y, x, y + 2], fill=A("wood_d"))
            if i % 3 == 1:
                d.line([(x, y + 2), (x - 3, y + 8)], fill=A("wood_d"))
                d.point((x - 4, y + 9), fill=A("leafo"))
        px = 150
        d.rectangle([px, 90, px + 3, H], fill=A("wood_d"))
        d.rectangle([px - 9, 98, px + 12, 100], fill=A("wood_d"))
        for k, ins in enumerate((px - 8, px - 2, px + 5)):
            x1, y1 = 97 + k * 3, 158
            pts = [(ins + (x1 - ins) * s / 40, 97 + (y1 - 97) * s / 40 + 9 * math.sin(math.pi * s / 40)) for s in range(41)]
            d.line(pts, fill=A("charcoal"))
        mx, my = 78, 300
        d.rectangle([mx, my - 14, mx + 2, H], fill=A("wood_d"))
        d.rectangle([mx - 6, my - 22, mx + 8, my - 14], fill=A("bluegrey"))
        d.rectangle([mx + 9, my - 24, mx + 10, my - 19], fill=A("brick"))
        from fyt.pixel.core import outlined
        self.fg = outlined(fg)
        self.smoke = fx.Particles(["glow", "smoke1", "smoke2", "smoke3"], grow=7, seed=4)

    def frame(self, f, n, img):
        r = self.rnd
        cam = f / max(1, n - 1)
        land = int(n * self.LAND)
        img.alpha_composite(self.sky, (-int(4 * cam), 0))
        img.alpha_composite(self.clouds, (-int(8 * cam) - f // 6, 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 172, 112)
        self.lay(img, self.far, 6, f, n)
        sx = -6 * cam

        def path(t):
            t = max(0.0, t)
            return 18 + 90 * t + sx, 84 + 70 * t ** 1.5
        if f <= land:
            t = (f + 6) / (land + 6)
            fireball(d, *path(t), [path(t - k * 0.012) for k in range(36)], r)
        lx, ly = path(1.0)
        if f >= land:
            if f - land < 5:
                rr = 5 + (f - land) * 5
                d.ellipse([lx - rr, ly - rr, lx + rr, ly + rr], fill=C["glow"] if f - land < 2 else C["smoke1"])
            if f - land < 60:
                self.smoke.emit(4, lx, ly, (-0.1, 0.45), (-1.6, -0.9), life=60, spread=5)
        self.smoke.step()
        self.smoke.draw(d)
        self.lay(img, self.near, 9, f, n)
        o = self.lay(img, self.vil, 12, f, n)
        d = ImageDraw.Draw(img)
        for k, (x, y, w, h, *_) in enumerate(self.houses):
            if k in (2, 4, 5, 6):
                cx, cy = sp.chimney_top(x + 8, y, w, h)
                fx.chimney_smoke(d, f, cx + o, cy, seed=k)

        def people(d):
            wx = 40 + min(f, 36) * 0.8
            sp.villager(d, wx + o, 262, C["navy"], C["charcoal"], C["skin1"], C["hair1"], pose=(f // 2) if f < 36 else 0,
                        point=f > 38, face=1, hat=C["wgrey"])
            sp.villager(d, 92 + o, 250, C["brick"], C["navy"], C["skin2"], C["hair2"], point=f > 14, face=1, female=True)
            sp.villager(d, 104 + o, 252, C["golden"], C["navy"], C["skin2"], C["hair2"], pose=(f // 2) % 4 if 20 < f < 44 else 0,
                        point=f > 44, face=1, kid=True)
            sp.villager(d, 124 + o, 278, C["forest"], C["wood_d"], C["skin5"], C["hair1"], point=f > 22, face=-1 if f < 22 else 1)
            sp.villager(d, 62 + o, 214, C["bluegrey"], C["charcoal"], C["skin1"], C["hair1"], point=f > 28, face=1)
            sp.dog(d, 84 + o + min(max(f - 16, 0), 30) * 0.6, 274, f // 2)
        self.sprites(img, people)
        if 0 <= f - land < 2:
            img = lighten(img, 22)
        self.lay(img, self.fg, 12, f, n, x0=8)
        return img

    def cues(self, n):
        land = int(n * self.LAND)
        return [(land, "boom", -6), (land + 2, "thud", -2)]


# ---------------------------------------------------------------------------------------------- K3
class WoodsCordon(Shot):
    """K3 medium. Dressing plan (3A):
    Location/period: the woods outside Kecksburg, the same evening, blue hour.
    Foreground: thick oak trunk on the left, ferns and leaf litter, the nearest cordon post.
    Hero: a Pennsylvania state trooper with a flashlight.
    Midground: Army 6x6 truck with headlights, a soldier, rope cordon on posts, KEEP OUT sign, two searchers, log, rocks.
    Background: rows of bare trunks, the hill line, the glow from where it came down.
    Atmosphere: blue smoke through the trees, falling leaves, sweeping torch beams, breath puffs.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        bg = dither_grad(WW, H, [(0, C["night_h"]), (0.1, C["hill_mid"]), (0.45, C["hill_far"]), (1, C["sky"])])
        bg = dither_disc(bg, 128, 176, [(84, C["smoke2"]), (58, C["smoke1"]), (36, C["glow"]), (18, C["white"])], 1.3)
        d = ImageDraw.Draw(bg)
        for _ in range(26):
            d.point((r.randrange(WW), r.randrange(0, 70)), fill=A("cream"))
        d.ellipse([28, 18, 36, 26], fill=A("cream"))
        d.ellipse([31, 17, 38, 25], fill=A("night_h"))
        d.polygon([(0, 196)] + [(x, 186 + int(6 * math.sin(x / 19))) for x in range(0, WW + 1, 2)] + [(WW, 210), (0, 210)], fill=A("hill_mid"))
        self.bg = bg
        trees, d = self.layer()
        for x in range(-4, WW, 9):
            xx = x + r.randint(-2, 2)
            d.rectangle([xx, 60, xx + 1, 214], fill=A("bluegrey"))
            sp.bare_tree(d, xx, 120, 60, A("bluegrey"), r, 1.4)
        for x in range(2, WW, 15):
            xx = x + r.randint(-3, 3)
            d.rectangle([xx, 30, xx + 3, 222], fill=A("hill_mid"))
            d.line([(xx + 3, 30), (xx + 3, 222)], fill=A("navy"))
            sp.bare_tree(d, xx + 1, 90, 70, A("hill_mid"), r, 1.8)
        self.trees = trees
        gnd, d = self.layer(8)
        gnd.alpha_composite(dither_grad(WW + 8, H - 214, [(0, C["wgrey"]), (0.4, C["wood"]), (1, C["emu_d"])]), (0, 214))
        for _ in range(140):
            x, y = r.randrange(WW + 8), r.randrange(216, H)
            d.line([(x, y), (x + r.randint(2, 5), y + r.choice([-1, 0, 1]))], fill=A("wood_d"))
        for _ in range(1660):
            x, y = r.randrange(WW + 8), r.randrange(215, H)
            d.point((x, y), fill=r.choice([A("leafb"), A("leafo"), A("wood_d"), A("wgrey"), A("brick_d"), A("amber"), A("sand")]))
        d.rectangle([20, 246, 62, 251], fill=A("wood_d"))
        d.line([(20, 246), (62, 246)], fill=A("wood"))
        d.ellipse([58, 245, 66, 252], fill=A("wood"))
        for rx, ry in [(150, 252), (90, 236), (170, 270), (12, 270)]:
            d.ellipse([rx, ry, rx + 8, ry + 5], fill=A("wgrey"))
            d.line([(rx + 2, ry + 1), (rx + 5, ry + 1)], fill=A("offwhite"))
        self.gnd = gnd
        truck, d = self.layer()
        sp.army_truck(d, 6, 238)
        from fyt.pixel.core import font, outlined
        self.truck = outlined(truck)
        cord, d = self.layer(8)
        posts = [(70, 262), (104, 254), (140, 250), (176, 248)]
        for px, py in posts:
            d.rectangle([px, py - 14, px + 1, py], fill=A("sand"))
        for a, b in zip(posts, posts[1:]):
            for k in range(21):
                t = k / 20
                d.point((a[0] + (b[0] - a[0]) * t, (a[1] - 12) + (b[1] - a[1]) * t + 3 * math.sin(math.pi * t)), fill=A("cream"))
        sx, sy = 92, 240
        d.rectangle([sx, sy - 10, sx + 46, sy], fill=A("cream"))
        d.rectangle([sx, sy - 10, sx + 46, sy], outline=A("wood_d"))
        d.fontmode = "1"
        d.text((sx + 3, sy - 9), "KEEP OUT", font=font("cap"), fill=A("brick"))
        d.rectangle([sx + 6, sy, sx + 7, sy + 14], fill=A("wood_d"))
        d.rectangle([sx + 39, sy, sx + 40, sy + 14], fill=A("wood_d"))
        self.cord = cord
        fg, d = self.layer(30)
        d.rectangle([0, 0, 18, H], fill=A("charcoal"))
        d.rectangle([12, 0, 18, H], fill=A("wood_d"))
        for y in range(0, H, 5):
            d.line([(3 + (y // 5) % 3, y), (4 + (y // 5) % 3, y + 3)], fill=A("outline"))
        d.line([(18, 0), (18, H)], fill=A("sky"))
        for i in range(9):
            bx = 14 + i * 22 + (i % 2) * 6
            for k in range(8):
                d.line([(bx + k, 320 - k * 3), (bx + k + (4 if i % 2 else -4), 320 - k * 3 - 2)], fill=A("forest"))
                d.point((bx + k + (4 if i % 2 else -4), 320 - k * 3 - 2), fill=A("leaf"))
        d.rectangle([196, 280, 199, 320], fill=A("sand"))
        d.rectangle([W - 2, 0, W + 30, H], fill=A("charcoal"))
        d.line([(W - 2, 0), (W - 2, H)], fill=A("sky"))
        for y in range(0, H, 5):
            d.point((W + 4 + (y // 5) % 3, y), fill=A("outline"))
        self.fg = fg
        self.smoke = fx.Particles(["smoke1", "smoke2", "smoke3"], grow=14, drag=1.0, seed=5)
        for _ in range(60):
            self.smoke.emit(2, r.uniform(110, 150), r.uniform(160, 200), (-0.9, -0.4), (-0.25, 0.05), life=66, spread=0)
            self.smoke.step()
        self.leaves: list = []

    def frame(self, f, n, img):
        r = self.rnd
        self.lay(img, self.bg, 3, f, n)
        d = ImageDraw.Draw(img)
        if f % 2 == 0:
            self.smoke.emit(2, r.uniform(110, 150), r.uniform(160, 200), (-0.9, -0.4), (-0.25, 0.05), life=66, spread=0)
        self.smoke.step()
        self.smoke.draw(d)
        self.lay(img, self.trees, 6, f, n)
        self.lay(img, self.gnd, 10, f, n)
        o = self.lay(img, self.truck, 12, f, n)
        W, H = self.W, self.H
        searchers = [(84 + o + math.sin(f / 12) * 4, 230, -0.6 + 0.5 * math.sin(f / 9)),
                     (150 + o - f * 0.15, 226, -2.6 + 0.4 * math.sin(f / 7 + 1))]
        mask = beam_mask(W, H, searchers[0][0], 223, searchers[0][2], 60, 0.16)
        mask |= beam_mask(W, H, searchers[1][0], 219, searchers[1][2], 60, 0.16)
        tang = -0.35 + 0.55 * math.sin(f / 10 + 0.5)
        mask |= beam_mask(W, H, 128 + o, 252, tang - 0.15, 90, 0.2)
        img = apply_mask(img, mask, C["offwhite"], 0.7)

        def people(d):
            sp.villager(d, 50 + o, 236, C["olive"], C["olive_d"], C["skin3"], C["hair1"], face=1, hat=C["olive_d"])
            for i, (x0, y0, ang) in enumerate(searchers):
                face = 1 if math.cos(ang) > 0 else -1
                sp.villager(d, x0, y0, [C["brick"], C["bluegrey"]][i], C["charcoal"], [C["skin1"], C["skin5"]][i], C["hair2"],
                            pose=(f // 3) % 4, face=face, hat=C["wgrey"])
        self.sprites(img, people)
        self.lay(img, self.cord, 14, f, n)
        sway = int(math.sin(f / 6) > 0.6)
        self.sprites(img, lambda d: sp.hero_figure(d, 128 + o, 300, C["trooper"], C["trooper_d"], C["skin1"], C["hat"],
                                                   tang=tang, sway=sway, stripe=C["signal"]))
        d = ImageDraw.Draw(img)
        ph = f % 24
        if ph < 10:
            bx, by = 128 + o + sway + 5 + ph * 0.7, 300 - 39 - ph * 0.4
            d.point([(int(bx), int(by)), (int(bx) + 1, int(by))], fill=C["offwhite"] if ph < 5 else C["bluegrey"])
        fx.falling_leaves(self.leaves, d, f, W, H, r)
        self.lay(img, self.fg, 10, f, n)
        return img

    def cues(self, n):
        return [(0, "riser", -8)]


# ---------------------------------------------------------------------------------------------- K4
class AcornClaim(Shot):
    """K4 medium. Dressing plan (3A):
    Location/period: a gully in the woods, as later described by some residents (a claim, labelled on screen).
    Foreground: snapped sapling stumps, a broken branch across the bottom, ferns.
    Hero: the acorn-shaped object (signal-yellow band of marks), half sunk in a furrow.
    Midground: a fresh furrow of turned earth, two flattened trees, scattered branches, rocks, two witnesses
      peering from behind a trunk, a dropped lantern.
    Background: trunk rows, the hill line, blue-hour sky.
    Atmosphere: steam off the object, drifting blue smoke, falling leaves, a flickering lantern.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        bg = dither_grad(WW, H, [(0, C["night_h"]), (0.2, C["hill_mid"]), (0.55, C["hill_far"]), (1, C["sky"])])
        d = ImageDraw.Draw(bg)
        for _ in range(20):
            d.point((r.randrange(WW), r.randrange(0, 60)), fill=A("cream"))
        d.polygon([(0, 186)] + [(x, 178 + int(5 * math.sin(x / 15))) for x in range(0, WW + 1, 2)] + [(WW, 200), (0, 200)], fill=A("hill_mid"))
        for x in range(-2, WW, 8):
            xx = x + r.randint(-2, 2)
            d.rectangle([xx, 40, xx + 1, 200], fill=A("bluegrey"))
            sp.bare_tree(d, xx, 100, 50, A("bluegrey"), r, 1.3)
        self.bg = bg
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 196, [(0, C["wgrey"]), (0.45, C["wood"]), (1, C["emu_d"])]), (0, 196))
        for _ in range(1500):
            d.point((r.randrange(WW), r.randrange(197, H)), fill=r.choice([A("leafb"), A("leafo"), A("wood_d"), A("sand"), A("amber")]))
        # furrow ploughed by the object, from upper left to the object
        for k in range(40):
            t = k / 40
            x, y = 20 + 80 * t, 204 + 44 * t
            d.ellipse([x - 4 - 3 * t, y - 2, x + 4 + 3 * t, y + 2], fill=A("wood_d"))
            d.point((int(x - 6 - 3 * t), int(y - 2)), fill=A("sand_d"))
            d.point((int(x + 6 + 3 * t), int(y - 1)), fill=A("sand_d"))
        # flattened trees
        for x0, y0, x1, y1 in [(130, 214, 176, 230), (4, 236, 52, 226)]:
            d.line([(x0, y0), (x1, y1)], fill=A("charcoal"), width=3)
            d.line([(x0, y0 - 1), (x1, y1 - 1)], fill=A("bluegrey"))
            for k in range(4):
                t = (k + 1) / 5
                bx, by = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                d.line([(bx, by), (bx + 5, by - 6)], fill=A("charcoal"))
        for rx, ry in [(150, 262), (30, 270), (160, 300)]:
            d.ellipse([rx, ry, rx + 9, ry + 5], fill=A("wgrey"))
        # witnesses' trunk at right
        d.rectangle([150, 0, 160, 250], fill=A("charcoal"))
        d.line([(150, 0), (150, 250)], fill=A("sky"))
        self.mid = mid
        fg, d = self.layer(20)
        for x in (6, 40, 170):
            d.rectangle([x, 296, x + 5, 320], fill=A("wood_d"))
            d.polygon([(x, 296), (x + 2, 290), (x + 3, 296), (x + 5, 292), (x + 5, 296)], fill=A("sand"))
        d.line([(0, 314), (200, 306)], fill=A("wood_d"), width=3)
        d.rectangle([0, 0, 13, H], fill=A("charcoal"))
        d.line([(13, 0), (13, H)], fill=A("sky"))
        for y in range(0, H, 5):
            d.point((4 + (y // 5) % 3, y), fill=A("outline"))
        for i in range(8):
            bx = 20 + i * 25
            for k in range(6):
                d.line([(bx + k, 320 - k * 3), (bx + k + (3 if i % 2 else -3), 318 - k * 3)], fill=A("forest"))
        self.fg = fg
        self.steam = fx.Particles(["offwhite", "smoke1", "smoke2"], grow=10, seed=9)
        self.leaves: list = []

    def frame(self, f, n, img):
        r = self.rnd
        self.lay(img, self.bg, 3, f, n)
        o = self.lay(img, self.mid, 8, f, n)
        img = dither_disc(img, 96 + o, 240, [(58, C["smoke1"]), (34, C["glow"])], 1.4)
        d = ImageDraw.Draw(img)
        # the acorn object: cap (dark) and body (bronze), band of marks, half sunk
        cx, cy = 96 + o, 252

        def acorn(d):
            acorn_object(d, cx, cy + 2, 24, f)
            d.rectangle([cx - 30, cy + 3, cx + 30, cy + 9], fill=C['wood_d'])
            d.line([(cx - 30, cy + 3), (cx + 30, cy + 3)], fill=C['sand_d'])
        self.sprites(img, acorn)
        d = ImageDraw.Draw(img)
        if f % 2 == 0:
            self.steam.emit(2, cx + r.uniform(-16, 16), cy - 34, (-0.3, 0.3), (-0.9, -0.5), life=34, spread=0)
        self.steam.step()
        self.steam.draw(d)

        peek = min(1.0, f / max(1, n * 0.35))

        def witnesses(d):
            sp.villager(d, 150 + o - int(8 * peek), 252, C["navy"], C["charcoal"], C["skin1"], C["hair1"], face=-1,
                        point=f > n * 0.5, hat=C["wgrey"])
            sp.villager(d, 162 + o - int(6 * peek), 256, C["brick"], C["navy"], C["skin3"], C["hair2"], face=-1, kid=True)
            lanterns = (f // 3) % 3
            d.rectangle([136 + o, 258, 139 + o, 262], fill=C["charcoal"])
            d.point((137 + o, 260), fill=C["signal"] if lanterns else C["golden"])
        self.sprites(img, witnesses)
        d = ImageDraw.Draw(img)
        fx.falling_leaves(self.leaves, d, f, self.W, self.H, r, every=5)
        self.lay(img, self.fg, 14, f, n, x0=4)
        text_lines(img, [("CLAIMED, NOT PROVEN", C["cream"])], 64, kind="cap")
        return img

    def cues(self, n):
        return [(2, "chime", -6)]


# ---------------------------------------------------------------------------------------------- K5
class RecordsRoom(Shot):
    """K5 medium. Dressing plan (3A):
    Location/period: a federal records room, 2005 (NASA's records search), daylight.
    Foreground: the edge of a desk with a CRT monitor and in-tray, a rolling chair back.
    Hero: the two empty shelf gaps where the boxes should be, marked MISSING.
    Midground: a clerk with a clipboard, a cart of archive boxes, 3 filing cabinets, a desk lamp, a wall clock.
    Background: floor-to-ceiling shelving of labelled boxes, a window with city blocks, fluorescent ceiling lights.
    Atmosphere: dust motes in the window light, a flickering tube, paper slipping off the cart, the clock hand.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        bg, d = self.layer()
        d.rectangle([0, 0, WW, H], fill=A("office"))
        for y in range(0, 230, 4):
            d.line([(0, y), (WW, y)], fill=A("office_d") if (y // 4) % 2 else A("office"))
        # ceiling and lights
        d.rectangle([0, 0, WW, 22], fill=A("cream_d"))
        for x in range(10, WW, 50):
            d.rectangle([x, 14, x + 28, 18], fill=A("offwhite"))
        # window with city
        d.rectangle([130, 34, 186, 110], fill=A("day_m"))
        for bx, bh, col in [(132, 40, "bluegrey"), (142, 58, "steel"), (156, 30, "sand"), (166, 66, "bluegrey"), (178, 44, "steel")]:
            d.rectangle([bx, 110 - bh, bx + 9, 110], fill=A(col))
            for wy in range(112 - bh, 108, 4):
                d.point([(bx + 2, wy), (bx + 6, wy)], fill=A("offwhite"))
        d.rectangle([130, 34, 186, 110], outline=A("steel_d"))
        d.line([(158, 34), (158, 110)], fill=A("steel_d"))
        # shelving with archive boxes; two gaps
        self.gaps = [(34, 128), (70, 152)]
        for sy in (72, 104, 128, 152, 176):
            d.rectangle([4, sy, 122, sy + 2], fill=A("steel_d"))
        for x in (4, 63, 122):
            d.rectangle([x, 60, x + 2, 200], fill=A("steel_d"))
        for sy in (72, 104, 128, 152, 176):
            for bx in range(7, 118, 12):
                if (bx, sy) in [(g[0] - 3 + 6, g[1]) for g in self.gaps] or any(abs(bx - g[0]) < 8 and sy == g[1] for g in self.gaps):
                    continue
                d.rectangle([bx, sy - 18 if sy > 72 else sy - 10, bx + 10, sy - 1], fill=A("sand"))
                d.rectangle([bx + 3, sy - 12 if sy > 72 else sy - 7, bx + 7, sy - 8 if sy > 72 else sy - 4], fill=A("offwhite"))
                d.line([(bx + 10, sy - 18 if sy > 72 else sy - 10), (bx + 10, sy - 1)], fill=A("sand_d"))
        for gx, gy in self.gaps:
            d.rectangle([gx - 5, gy - 18, gx + 7, gy - 1], fill=A("charcoal"))
        # filing cabinets right
        for k, x in enumerate((128, 146, 164)):
            d.rectangle([x, 150, x + 16, 230], fill=A("steel"))
            for y in range(154, 228, 19):
                d.rectangle([x + 2, y, x + 14, y + 16], outline=A("steel_d"))
                d.line([(x + 6, y + 4), (x + 10, y + 4)], fill=A("charcoal"))
        # clock
        d.ellipse([86, 30, 104, 48], fill=A("offwhite"))
        d.ellipse([86, 30, 104, 48], outline=A("charcoal"))
        self.bg = bg
        floor, d = self.layer()
        floor.alpha_composite(dither_grad(WW, H - 230, [(0, C["bluegrey"]), (1, C["hill_mid"])]), (0, 230))
        for x in range(0, WW, 12):
            d.line([(x, 230), (x - 30, H)], fill=A("steel_d"))
        for y in (246, 268, 296):
            d.line([(0, y), (WW, y)], fill=A("steel_d"))
        # archive cart
        d.rectangle([14, 214, 58, 216], fill=A("steel_d"))
        d.rectangle([14, 240, 58, 242], fill=A("steel_d"))
        d.line([(14, 214), (14, 248)], fill=A("steel_d"))
        d.line([(58, 214), (58, 248)], fill=A("steel_d"))
        for bx in (16, 30, 44):
            d.rectangle([bx, 200, bx + 11, 213], fill=A("sand"))
            d.rectangle([bx + 3, 204, bx + 8, 207], fill=A("offwhite"))
            d.rectangle([bx, 226, bx + 11, 239], fill=A("sand"))
        for wx in (16, 56):
            d.ellipse([wx - 2, 247, wx + 2, 251], fill=A("charcoal"))
        self.floor = floor
        fg, d = self.layer(20)
        d.rectangle([90, 262, WW + 20, 276], fill=A("wood"))
        d.rectangle([90, 276, WW + 20, H], fill=A("wood_d"))
        d.line([(90, 262), (WW + 20, 262)], fill=A("sand"))
        d.rectangle([150, 230, 190, 262], fill=A("cream_d"))   # CRT
        d.rectangle([154, 234, 182, 256], fill=A("teal"))
        for y in range(236, 256, 3):
            d.line([(156, y), (156 + r.randint(6, 22), y)], fill=A("sky"))
        d.rectangle([110, 252, 136, 262], fill=A("charcoal"))   # in-tray
        d.rectangle([112, 248, 134, 254], fill=A("offwhite"))
        d.rectangle([96, 236, 100, 262], fill=A("charcoal"))     # lamp
        d.polygon([(90, 236), (106, 236), (102, 228), (94, 228)], fill=A("forest"))
        d.rectangle([0, 270, 40, H], fill=A("charcoal"))         # chair back
        d.line([(0, 270), (40, 270)], fill=A("steel"))
        from fyt.pixel.core import outlined
        self.fg = outlined(fg)
        self.papers = fx.Particles(["offwhite", "cream"], grow=0, gravity=0.06, drag=0.99, seed=2)

    def frame(self, f, n, img):
        o = self.lay(img, self.bg, 3, f, n)
        d = ImageDraw.Draw(img)
        if (f // 5) % 7 == 3:
            d.rectangle([60 + o, 14, 88 + o, 18], fill=C["cream_d"])  # flickering tube
        a = f * 0.05
        d.line([(95 + o, 39), (95 + o + int(6 * math.cos(a - 1.5)), 39 + int(6 * math.sin(a - 1.5)))], fill=C["charcoal"])
        d.line([(95 + o, 39), (95 + o + 3, 37)], fill=C["charcoal"])
        reveal = f > n * 0.3
        for gx, gy in self.gaps:
            if reveal and (f // 3) % 4:
                d.rectangle([gx - 6 + o, gy - 20, gx + 8 + o, gy], outline=C["signal"])
        if reveal:
            from fyt.pixel.core import font
            d.fontmode = "1"
            for gx, gy in self.gaps:
                d.rectangle([gx - 12 + o, gy + 3, gx + 14 + o, gy + 10], fill=C["brick"])
                d.text((gx - 10 + o, gy + 2), "MISSING", font=font("cap"), fill=C["offwhite"])
        fx.dust_motes(d, f, (130 + o, 40, 186 + o, 200), 14, seed=3)
        self.lay(img, self.floor, 8, f, n)

        def clerk(d):
            walk = f < n * 0.25
            x = 60 + min(f, n * 0.25) * 0.5
            sp.villager(d, x, 232, C["teal"], C["charcoal"], C["skin4"], C["hair1"], pose=(f // 2) % 4 if walk else 0,
                        face=-1 if not walk else 1, point=reveal and f < n * 0.6, carry=C["cream"])
        self.sprites(img, clerk)
        d = ImageDraw.Draw(img)
        if f % 9 == 0:
            self.papers.emit(1, 50, 200, (0.2, 0.6), (-0.4, 0.0), life=50, spread=6)
        self.papers.step()
        for x, y, *_ in self.papers.p:
            d.rectangle([int(x), int(y), int(x) + 2, int(y) + 1], fill=C["offwhite"])
        self.lay(img, self.fg, 12, f, n, x0=6)
        text_lines(img, [("2005", C["cream"])], 64, kind="hook")
        return img

    def cues(self, n):
        return [(int(n * 0.3), "thud", -4)]


# ---------------------------------------------------------------------------------------------- K6
class AcornToday(Shot):
    """K6 wide. Dressing plan (3A):
    Location/period: Kecksburg today, the volunteer fire hall, summer afternoon.
    Foreground: a flower planter, a bike on a stand, the corner of a picnic table.
    Hero: the giant model acorn on its stand.
    Midground: fire hall with bay doors and a fire truck nose, a flagpole with a flag, 6 visitors (two taking photos,
      a child pointing), 2 parked cars, a bench, a sign, a lamp post.
    Background: houses along the road, the wooded ridge, water tower, clouds.
    Atmosphere: flag waving, camera flashes, clouds drifting, birds, a passing car.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        self.sky = dither_grad(WW, 170, [(0, C["day_z"]), (0.6, C["day_m"]), (1, C["day_h"])])
        clouds, d = self.layer(80)
        for cx, cy, cw in [(10, 24, 40), (90, 40, 50), (160, 16, 36), (40, 80, 30), (130, 96, 44), (210, 60, 40), (0, 120, 34), (100, 130, 30)]:
            d.ellipse([cx, cy - 6, cx + cw // 2, cy + 4], fill=A("offwhite"))
            d.ellipse([cx + cw // 3, cy - 9, cx + cw, cy + 4], fill=A("offwhite"))
            d.rectangle([cx + 2, cy, cx + cw - 2, cy + 4], fill=A("day_m"))
        self.clouds = clouds
        bg, d = self.layer()
        pts = [(x, 150 + int(6 * math.sin(x / 21))) for x in range(0, WW + 1, 2)]
        d.polygon([(0, 180)] + pts + [(WW, 180)], fill=A("forest"))
        for x in range(0, WW, 3):
            yy = 150 + int(6 * math.sin(x / 21))
            d.ellipse([x - 2, yy - r.randint(2, 5), x + 3, yy + 2], fill=A("forest"))
            if r.random() < 0.3:
                d.point((x, yy - 2), fill=A("leaf"))
        for x, w, h, wall, roof in [(4, 14, 10, "cream", "brick_d"), (24, 12, 9, "offwhite", "charcoal"), (140, 14, 10, "sand", "navy"), (160, 12, 9, "cream", "brick_d")]:
            sp.house(d, x, 172, w, h, C[wall], C[roof], [1, 0, 1, 0], chimney=False)
        tx = 120
        d.rectangle([tx, 128, tx + 10, 137], fill=A("bluegrey"))
        d.polygon([(tx - 1, 128), (tx + 11, 128), (tx + 5, 123)], fill=A("navy"))
        d.line([(tx + 1, 137), (tx - 1, 152)], fill=A("charcoal"))
        d.line([(tx + 9, 137), (tx + 11, 152)], fill=A("charcoal"))
        self.bg = bg
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 172, [(0, C["grass"]), (1, C["grass_d"])]), (0, 172))
        for _ in range(500):
            d.point((r.randrange(WW), r.randrange(174, H)), fill=r.choice([A("leaf"), A("forest"), A("golden"), A("offwhite")]))
        d.rectangle([0, 176, WW, 184], fill=A("road"))
        d.line([(0, 180), (WW, 180)], fill=A("cream"))
        # fire hall
        d.rectangle([90, 120, 176, 176], fill=A("brick"))
        for y in range(122, 176, 4):
            d.line([(90, y), (176, y)], fill=A("brick_d"))
        d.polygon([(86, 120), (180, 120), (133, 104)], fill=A("charcoal"))
        for bx in (96, 136):
            d.rectangle([bx, 140, bx + 34, 176], fill=A("offwhite"))
            for y in range(142, 176, 5):
                d.line([(bx, y), (bx + 34, y)], fill=A("office"))
        d.rectangle([140, 160, 166, 176], fill=A("brick"))  # fire truck nose in the open bay
        d.rectangle([142, 156, 164, 160], fill=A("brick_d"))
        d.point([(142, 170), (164, 170)], fill=A("signal"))
        d.rectangle([100, 126, 166, 134], fill=A("offwhite"))
        from fyt.pixel.core import font, outlined
        d.fontmode = "1"
        d.text((104, 125), "FIRE HALL", font=font("cap"), fill=A("brick_d"))
        # paved apron, planters, bench, lamp, sign
        d.rectangle([20, 184, 90, 200], fill=A("sand"))
        d.rectangle([60, 196, 84, 199], fill=A("wood"))
        d.line([(62, 199), (62, 204)], fill=A("charcoal"))
        d.line([(82, 199), (82, 204)], fill=A("charcoal"))
        d.line([(18, 140), (18, 200)], fill=A("steel_d"))  # flagpole
        sp.car60s(d, 140, 204, C["sky"], face=-1)
        sp.car60s(d, 112, 210, C["forest"], face=1)
        self.mid = outlined(mid) if False else mid
        fg, d = self.layer(20)
        d.rectangle([0, 290, 34, 320], fill=A("wood"))   # planter
        for x in range(2, 32, 4):
            d.ellipse([x, 282, x + 4, 290], fill=A("forest"))
            d.point((x + 2, 284), fill=A(["brick", "signal", "offwhite"][x % 3]))
        d.rectangle([140, 296, 200, 300], fill=A("wood"))   # picnic table corner
        d.line([(146, 300), (142, 320)], fill=A("wood_d"))
        d.ellipse([100, 300, 112, 312], outline=A("charcoal"))  # bike
        d.ellipse([120, 300, 132, 312], outline=A("charcoal"))
        d.line([(106, 306), (114, 298), (126, 306)], fill=A("teal"))
        d.line([(114, 298), (122, 298)], fill=A("teal"))
        self.fg = outlined(fg)

    def frame(self, f, n, img):
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        img.alpha_composite(self.clouds, (-f // 5, 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 150, 70, speed=-1.0, col="charcoal")
        self.lay(img, self.bg, 5, f, n)
        o = self.lay(img, self.mid, 10, f, n)
        d = ImageDraw.Draw(img)
        # flag waving on twos
        for k in range(12):
            for j in range(7):
                y = 142 + j + int(math.sin(k * 0.6 + f * 0.5) * 1.2)
                col = C["navy"] if (k < 5 and j < 4) else (C["brick"] if j % 2 == 0 else C["offwhite"])
                d.point((19 + k + o, y), fill=col)
        # passing car on the road
        cx = -30 + (f * 2.2) % (self.W + 60)
        sp.car60s(d, cx, 183, C["golden"], face=1)

        def scene(d):
            ax, ay = 56 + o, 262
            d.rectangle([ax - 10, ay - 4, ax + 10, ay + 6], fill=C["steel_d"])  # stand
            d.rectangle([ax - 2, ay - 14, ax + 2, ay - 4], fill=C["steel"])
            acorn_object(d, ax, ay - 8, 18, f)
            pts = [(30, 286, "brick", "skin1", True), (86, 284, "teal", "skin5", True), (96, 270, "golden", "skin3", False),
                   (20, 260, "navy", "skin2", False), (116, 262, "forest", "skin4", False), (76, 300, "bluegrey", "skin1", False)]
            for i, (x, y, shirt, skin, cam) in enumerate(pts):
                kid = i == 4
                sp.villager(d, x + o, y, C[shirt], C["navy"], C[skin], C["hair2"], face=1 if x < ax - o else -1,
                            kid=kid, point=(kid and f > n * 0.3), carry=C["charcoal"] if cam else None,
                            pose=(f // 2) % 4 if i == 3 and f < n * 0.5 else 0)
        self.sprites(img, scene)
        d = ImageDraw.Draw(img)
        for x, y, ph in ((34, 271, 7), (82, 269, 11)):
            if f % 23 == ph:
                d.rectangle([x + o - 1, y - 1, x + o + 1, y + 1], fill=C["white"])
                d.point([(x + o - 3, y), (x + o + 3, y), (x + o, y - 3), (x + o, y + 3)], fill=C["signal"])
        self.lay(img, self.fg, 14, f, n, x0=6)
        text_lines(img, [("TODAY", C["cream"])], 64, kind="hook")
        return img

    def cues(self, n):
        return [(7, "pop", -6), (11, "pop", -6)]


SCENES = [
    Scene("On the ninth of December 1965, a fireball streaked across the sky, seen over six US states and in Canada.", MainStreet),
    Scene("In the village of Kecksburg, Pennsylvania, people said something came down in the woods, with a thump and a cloud of blue smoke.", VillageLanding),
    Scene("The Army and the state police roped off the woods. Officials said it was a meteor, and the searchers said they found nothing.", WoodsCordon),
    Scene("But some locals later said they saw an acorn-shaped object, the size of a Beetle car, with markings like hieroglyphs.", AcornClaim),
    Scene("Decades later, NASA said it was probably parts of a Soviet satellite. But it said the records had been lost.", RecordsRoom),
    Scene("Today a giant model acorn stands in Kecksburg. Nobody has ever shown what really fell.", AcornToday, hold=0.6),
]

METADATA = dict(
    title="The Fireball That Fell on Kecksburg #shorts",
    description=("On 9 December 1965 a fireball seen over six US states and Canada came down near Kecksburg, "
                 "Pennsylvania. Officials said meteor; some locals later described an acorn-shaped object (unverified). "
                 "In 2005 NASA said it was probably fragments of a Soviet satellite, but that the records had been lost.\n\n"
                 "Sources: Wikipedia, Kecksburg UFO incident.\n\n"
                 "Pixel-art illustration drawn in code; places, vehicles and people are stylised reconstructions."),
    tags=["kecksburg", "kecksburg ufo", "ufo", "fireball", "pennsylvania", "1965", "pixel art", "mystery shorts",
          "weird but true", "pixel files"],
    series="Pixel Files",
    sources=["https://en.wikipedia.org/wiki/Kecksburg_UFO_incident"],
)
