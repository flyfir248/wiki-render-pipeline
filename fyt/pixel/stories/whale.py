"""Oregon Blew Up a Whale (Florence, 12 Nov 1970). Pixel Chronicle Short, six shots.

Facts: Wikipedia, "Exploding whale" (sperm whale, 45 ft, about 8 short tons; Oregon Highway Division; half a short ton
of dynamite; a veteran said 20 sticks would do; detonated 12 Nov 1970 at 3:45 pm; flesh thrown up to 800 ft; a new
car damaged; Exploding Whale Memorial Park named in 2020).
"""

from __future__ import annotations

import math

from PIL import ImageDraw

from fyt.pixel import fx, sprites as sp
from fyt.pixel.build import Scene
from fyt.pixel.core import (A, C, brick_texture, dither_disc, dither_grad, font, grit, lighten, outlined, shake,
                            text_lines)
from fyt.pixel.shot import Shot

FORMAT = "short"
SEED = 1970
MOOD = "playful"
HOOK = [("OREGON BLEW", "offwhite"), ("UP A WHALE", "signal")]
KICKER = "NOV 1970"


def coast_sky(WW, h):
    return dither_grad(WW, h, [(0, C["day_z"]), (0.6, C["sky"]), (1, C["day_m"])])


def clouds(shot, spots):
    im, d = shot.layer(90)
    for cx, cy, cw in spots:
        d.ellipse([cx, cy - 6, cx + cw // 2, cy + 4], fill=A("offwhite"))
        d.ellipse([cx + cw // 3, cy - 9, cx + cw, cy + 4], fill=A("offwhite"))
        d.rectangle([cx + 2, cy, cx + cw - 2, cy + 4], fill=A("day_m"))
        d.line([(cx + 4, cy + 5), (cx + cw - 4, cy + 5)], fill=A("bluegrey"))
    return im


CLOUDS = [(6, 22, 40), (70, 36, 50), (140, 16, 40), (30, 70, 34), (110, 84, 46), (190, 54, 40), (0, 110, 30),
          (80, 120, 36), (160, 104, 34), (230, 90, 30), (50, 46, 24), (120, 60, 24)]


def sea_band(shot, top, bottom):
    """Sea from the horizon `top` to the surf line `bottom`, with whitecap rows."""
    WW, r = shot.WW, shot.rnd
    im, d = shot.layer()
    im.alpha_composite(dither_grad(WW, bottom - top, [(0, C["sea_d"]), (1, C["sea"])]), (0, top))
    for _ in range(int((bottom - top) * 6)):
        x, y = r.randrange(WW), r.randrange(top + 1, bottom)
        d.line([(x, y), (x + r.randint(1, 4), y)], fill=A(r.choice(["foam", "sky", "sea_d"])))
    return im


def beach(shot, top, colours=("sand", "sand_l", "sand_d")):
    WW, H, r = shot.WW, shot.H, shot.rnd
    im, d = shot.layer()
    im.alpha_composite(dither_grad(WW, H - top, [(0, C[colours[0]]), (0.45, C[colours[2]]), (1, C["wood"])]), (0, top))
    grit(d, (0, top, WW, H), int((H - top) * WW * 0.09), ["sand_d", "sand_l", "wgrey", "wood"], r)
    for _ in range(14):  # driftwood twigs and kelp
        x, y = r.randrange(WW), r.randrange(top + 4, H)
        d.line([(x, y), (x + r.randint(3, 8), y + r.choice([-1, 0, 1]))], fill=A(r.choice(["wood_d", "olive_d", "forest_d"])))
    return im


def surf(d, f, y, WW, r, amp=2):
    for x in range(0, WW, 2):
        yy = y + int(amp * math.sin(x / 9 + f * 0.35))
        d.point((x, yy), fill=C["foam"])
        if (x // 2 + f) % 5 == 0:
            d.point((x, yy + 1), fill=C["offwhite"])


def stink(d, f, x, y, n=3):
    for k in range(n):
        for j in range(5):
            yy = y - j * 3 - (f % 6) // 2
            xx = x + k * 10 + int(1.5 * math.sin(j + f * 0.5 + k))
            d.point((xx, yy), fill=C["leaf"] if j < 3 else C["moss"])


# ---------------------------------------------------------------------------------------------- W1
class BeachWhale(Shot):
    """W1 wide. Dressing plan (3A):
    Location/period: the beach at Florence, Oregon, November 1970, afternoon.
    Foreground: a driftwood log, clumps of dune grass, a snow fence on the dune.
    Hero: the beached sperm whale.
    Midground: 9 onlookers in jackets, a dog, a kid with a bucket, a highway department pickup, tyre tracks,
      kelp, shells, a lifeguard-style marker post.
    Background: the sea with surf, a forested headland, sea stacks, clouds.
    Atmosphere: rolling surf, circling gulls, grass blowing, stink lines, drifting clouds.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        self.sky = coast_sky(WW, 150)
        self.cl = clouds(self, CLOUDS)
        bg, d = self.layer()
        d.polygon([(WW, 100), (120, 118), (96, 136), (WW, 136)], fill=A("forest_d"))  # headland
        for x in range(100, WW, 3):
            sp.pine(d, x, 120 + max(0, (130 - x) // 3), r.randint(6, 12), A("forest"), A("leaf"))
        for sx, sw, sh in [(20, 8, 14), (36, 5, 8), (60, 4, 6)]:
            d.polygon([(sx, 136), (sx + 1, 136 - sh), (sx + sw - 1, 136 - sh - 2), (sx + sw, 136)], fill=A("charcoal"))
            d.point((sx + 2, 136 - sh), fill=A("offwhite"))
        self.bg = bg
        self.sea = sea_band(self, 134, 176)
        self.sand = beach(self, 176)
        d = ImageDraw.Draw(self.sand)
        for k in range(2):  # tyre tracks to the whale
            for y in range(180, H, 2):
                d.point((150 - (y - 180) // 3 + k * 6, y), fill=A("sand_d"))
        d.line([(30, 196), (30, 180)], fill=A("brick"))
        d.rectangle([28, 178, 33, 182], fill=A("offwhite"))
        sp.car60s(d, 140, 212, C["amber"], face=-1)
        fg, d = self.layer(20)
        d.polygon([(0, H), (0, 270), (40, 262), (90, 276), (110, H)], fill=A("sand_l"))
        grit(d, (0, 270, 110, H), 500, ["sand_d", "sand", "wgrey"], r)
        for x in range(0, 70, 7):  # snow fence
            d.rectangle([x, 252, x + 1, 274], fill=A("wood"))
        d.line([(0, 258), (70, 258)], fill=A("wood_d"))
        d.line([(0, 266), (70, 266)], fill=A("wood_d"))
        d.rectangle([110, 292, 200, 298], fill=A("wood"))  # driftwood log
        d.line([(110, 292), (200, 292)], fill=A("sand_l"))
        d.line([(110, 298), (200, 298)], fill=A("wood_d"))
        d.ellipse([104, 290, 114, 300], fill=A("sand"))
        self.grass = [(x, 270 + (x * 7) % 9) for x in range(4, 106, 6)]
        self.fg = outlined(fg)

    def frame(self, f, n, img):
        r = self.rnd
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        img.alpha_composite(self.cl, (-f // 6, 0))
        d = ImageDraw.Draw(img)
        self.lay(img, self.bg, 4, f, n)
        self.lay(img, self.sea, 6, f, n)
        d = ImageDraw.Draw(img)
        surf(d, f, 172, self.W + 10, r)
        surf(d, f + 7, 160, self.W + 10, r, amp=1)
        o = self.lay(img, self.sand, 10, f, n)
        d = ImageDraw.Draw(img)
        fx.gulls(d, f, 80, 120, n=5, r=16)

        def scene(d):
            sp.whale(d, 34 + o, 232, length=96)
            crowd = [(20, 244, "brick", "skin1"), (28, 250, "navy", "skin3"), (136, 236, "teal", "skin2"),
                     (148, 242, "golden", "skin1"), (158, 238, "forest", "skin5"), (120, 254, "bluegrey", "skin4"),
                     (90, 258, "brick_d", "skin2"), (104, 262, "sand_d", "skin1"), (60, 262, "navy", "skin3")]
            for i, (x, y, shirt, skin) in enumerate(crowd):
                sp.villager(d, x + o, y, C[shirt], C["charcoal"], C[skin], C["hair2"], face=-1 if x > 80 else 1,
                            point=(i % 3 == 0 and f > n * 0.3), kid=i == 7, hat=C["wgrey"] if i % 4 == 1 else None,
                            pose=(f // 2) % 4 if i == 5 and f < n * 0.6 else 0)
            sp.dog(d, 74 + o + (f % 40) * 0.4, 266, f // 2)
        self.sprites(img, scene)
        d = ImageDraw.Draw(img)
        stink(d, f, 60 + o, 210)
        self.lay(img, self.fg, 14, f, n, x0=6)
        d = ImageDraw.Draw(img)
        for k, (x, y) in enumerate(self.grass):
            sway = int(math.sin(f * 0.4 + k) * 1.5)
            d.line([(x - int(14 * f / max(1, n - 1)) - 6, y), (x - int(14 * f / max(1, n - 1)) - 6 + sway, y - 7)], fill=C["olive"])
            d.line([(x - int(14 * f / max(1, n - 1)) - 4, y), (x - int(14 * f / max(1, n - 1)) - 3 + sway, y - 5)], fill=C["leaf"])
        return img

    def cues(self, n):
        return [(0, "whoosh", -8)]


# ---------------------------------------------------------------------------------------------- W2
class DynamitePlan(Shot):
    """W2 medium. Dressing plan (3A):
    Location/period: beside the whale, the Highway Division crew's staging spot, Nov 1970.
    Foreground: the corner of a dynamite case, a shovel stuck in the sand.
    Hero: the engineer in a hard hat pointing at the whale.
    Midground: the whale's head and flank, an orange highway truck, 6 stacked cases marked with red bands,
      two crew members, a coil of wire, a plunger box, traffic cones.
    Background: dunes with grass, sea strip, clouds.
    Atmosphere: stink lines, gulls, surf, sand blowing.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        self.sky = coast_sky(WW, 140)
        self.cl = clouds(self, CLOUDS)
        self.sea = sea_band(self, 120, 150)
        self.sand = beach(self, 150)
        d = ImageDraw.Draw(self.sand)
        d.polygon([(0, 150), (40, 136), (90, 150)], fill=A("sand_l"))
        for x in range(4, 86, 5):
            d.line([(x, 146), (x + 1, 140)], fill=A("olive"))
        # orange highway truck at the back right
        tx, ty = 110, 186
        d.rectangle([tx, ty - 14, tx + 40, ty - 4], fill=A("amber"))
        d.rectangle([tx + 40, ty - 20, tx + 54, ty - 4], fill=A("amber"))
        d.rectangle([tx + 43, ty - 18, tx + 51, ty - 13], fill=A("sky"))
        d.rectangle([tx, ty - 4, tx + 58, ty - 2], fill=A("charcoal"))
        for wx in (tx + 8, tx + 46):
            d.ellipse([wx - 4, ty - 6, wx + 4, ty + 2], fill=A("outline"))
        d.text((tx + 3, ty - 15), "STATE HWY", font=font("cap"), fill=A("charcoal"))
        for cxp in (100, 164):
            d.polygon([(cxp, 200), (cxp + 3, 190), (cxp + 6, 200)], fill=A("amber"))
            d.line([(cxp + 1, 195), (cxp + 5, 195)], fill=A("offwhite"))
        self.whale_layer, d = self.layer()
        sp.whale(d, -40, 240, length=120)
        self.whale_layer = outlined(self.whale_layer)
        props, d = self.layer()
        for k, (x, y) in enumerate([(96, 250), (110, 250), (124, 250), (102, 241), (116, 241), (109, 232)]):
            sp.crate(d, x, y, 13, 9, A("wood"), label="x")
        d.ellipse([140, 244, 156, 252], outline=A("brick"))
        d.ellipse([143, 246, 153, 250], outline=A("brick"))
        d.rectangle([160, 242, 170, 252], fill=A("charcoal"))
        d.line([(165, 242), (165, 236)], fill=A("steel"))
        d.line([(162, 236), (168, 236)], fill=A("steel"))
        self.props = outlined(props)
        fg, d = self.layer(20)
        sp.crate(d, -6, H, 40, 22, A("wood"), label="x")
        d.text((2, H - 18), "DANGER", font=font("cap"), fill=A("brick_d"))
        d.line([(170, H), (178, 262)], fill=A("wood_d"), width=2)
        d.rectangle([174, 252, 184, 264], fill=A("steel"))
        self.fg = outlined(fg)

    def frame(self, f, n, img):
        r = self.rnd
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        img.alpha_composite(self.cl, (-f // 6, 0))
        self.lay(img, self.sea, 4, f, n)
        d = ImageDraw.Draw(img)
        surf(d, f, 147, self.W + 10, r)
        o = self.lay(img, self.sand, 8, f, n)
        d = ImageDraw.Draw(img)
        fx.gulls(d, f, 120, 70, n=3, r=12)
        self.lay(img, self.whale_layer, 10, f, n)
        d = ImageDraw.Draw(img)
        stink(d, f, 0 + o, 210, n=5)
        self.lay(img, self.props, 10, f, n)
        drop = int(n * 0.45)

        def crew(d):
            y_case = min(232, 200 + max(0, f - drop + 8) * 4) if f > drop - 8 else None
            sp.villager(d, 140 + o, 262, C["amber"], C["navy"], C["skin3"], C["hair1"], face=-1, hat=C["golden"],
                        carry=C["wood"] if f < drop else None)
            sp.villager(d, 82 + o, 258, C["amber"], C["charcoal"], C["skin1"], C["hair3"], face=1, hat=C["golden"])
        self.sprites(img, crew)
        point = f > n * 0.25
        self.sprites(img, lambda d: sp.hero_figure(d, 110 + o, 306, C["amber"], C["brick"], C["skin2"], C["golden"],
                                                   tang=-2.6 if point else 1.2, torch=False, campaign_hat=False,
                                                   sway=int(math.sin(f / 5) > 0.7)))
        self.lay(img, self.fg, 14, f, n, x0=6)
        if f > n * 0.4:
            text_lines(img, [("8 TONS", C["signal"])], 64, kind="hook")
        return img

    def cues(self, n):
        return [(int(n * 0.45), "thud", -4), (int(n * 0.4), "pop", -6)]


# ---------------------------------------------------------------------------------------------- W3
class HalfATon(Shot):
    """W3 medium-wide. Dressing plan (3A):
    Location/period: the whale on the beach, crews loading the charge, Nov 1970.
    Foreground: a reel of firing wire, a stack of cases, beach grass.
    Hero: two piles compared: half a ton of cases against 20 sticks held by the veteran.
    Midground: the whale, 3 workers carrying cases in a line, the veteran in a cap shaking his head, a wheelbarrow,
      a shovel, a pickup.
    Background: sea, surf, dunes, clouds.
    Atmosphere: surf, gulls, sand kicked up by walkers, stink lines.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        self.sky = coast_sky(WW, 140)
        self.cl = clouds(self, CLOUDS[::-1])
        self.sea = sea_band(self, 122, 160)
        self.sand = beach(self, 160)
        d = ImageDraw.Draw(self.sand)
        sp.whale(d, 20, 222, length=110)
        for k, x in enumerate(range(26, 120, 12)):   # cases packed against the whale
            sp.crate(d, x, 226, 10, 7, A("wood"), label="x")
        sp.car60s(d, 150, 196, C["sky"], face=-1)
        self.sand = outlined(self.sand) if False else self.sand
        fg, d = self.layer(20)
        d.ellipse([140, 286, 172, 318], fill=A("brick"))
        d.ellipse([150, 296, 162, 308], fill=A("wood_d"))
        for k in range(4):
            sp.crate(d, 0 + k * 12, 316, 12, 8, A("wood"), label="x")
        for k in range(3):
            sp.crate(d, 6 + k * 12, 308, 12, 8, A("wood"), label="x")
        self.fg = outlined(fg)

    def frame(self, f, n, img):
        r = self.rnd
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        img.alpha_composite(self.cl, (-f // 6, 0))
        self.lay(img, self.sea, 4, f, n)
        d = ImageDraw.Draw(img)
        surf(d, f, 157, self.W + 10, r)
        o = self.lay(img, self.sand, 8, f, n)
        d = ImageDraw.Draw(img)
        fx.gulls(d, f, 60, 80, n=4, r=14)
        stink(d, f, 40 + o, 194, n=4)

        def crew(d):
            for k in range(3):
                x = 170 - ((f * 1.0 + k * 22) % 70)
                sp.villager(d, x + o, 252 + k * 3, C["amber"], C["navy"], C[["skin1", "skin3", "skin5"][k]], C["hair2"],
                            pose=(f // 2 + k) % 4, face=-1, hat=C["golden"], carry=C["wood"])
            shake_head = 1 if (f // 3) % 2 else -1
            sp.villager(d, 40 + o, 280, C["olive"], C["charcoal"], C["skin2"], C["hair6"], face=shake_head, hat=C["olive_d"])
            for k in range(4):   # the 20 sticks the veteran holds up
                d.rectangle([47 + o + k * 2, 262, 48 + o + k * 2, 268], fill=C["brick"])
            d.rectangle([90 + o, 280, 102 + o, 286], fill=C["steel"])  # wheelbarrow
            d.line([(102 + o, 280), (110 + o, 276)], fill=C["steel_d"])
            d.ellipse([88 + o, 284, 93 + o, 289], fill=C["outline"])
        self.sprites(img, crew)
        self.lay(img, self.fg, 14, f, n, x0=6)
        if f > n * 0.15:
            text_lines(img, [("HALF A TON", C["signal"])], 64, kind="hook")
        if f > n * 0.45:
            text_lines(img, [("VS 20 STICKS", C["offwhite"])], 80, kind="hook")
        return img

    def cues(self, n):
        return [(int(n * 0.15), "pop", -6), (int(n * 0.45), "pop", -6)]


# ---------------------------------------------------------------------------------------------- W4
class Blast(Shot):
    """W4 wide. Dressing plan (3A):
    Location/period: the dunes above the beach, 12 Nov 1970, 3:45 pm.
    Foreground: dune crest with grass, the plunger box and wire, a crew member's hard hat.
    Hero: the whale, then the blast column.
    Midground: a line of 10 spectators on the dune, a news cameraman with a film camera on a tripod, 3 cars.
    Background: the beach, the sea, the headland, clouds.
    Atmosphere: the blast column (sand, smoke, blubber chunks), flash, shake, gulls scattering.
    """

    BOOM = 0.35

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        self.sky = coast_sky(WW, 130)
        self.cl = clouds(self, CLOUDS)
        bg, d = self.layer()
        d.polygon([(WW, 100), (130, 112), (110, 124), (WW, 124)], fill=A("forest_d"))
        for x in range(116, WW, 3):
            sp.pine(d, x, 112 + max(0, (140 - x) // 3), r.randint(5, 10), A("forest"), A("leaf"))
        self.bg = bg
        self.sea = sea_band(self, 122, 168)
        self.sand = beach(self, 168)
        d = ImageDraw.Draw(self.sand)
        sp.whale(d, 60, 188, length=56)
        dune, d = self.layer(20)
        pts = [(x, 236 + int(8 * math.sin(x / 31)) + int(3 * math.sin(x / 7))) for x in range(0, WW + 21, 2)]
        d.polygon([(0, H)] + pts + [(WW + 20, H)], fill=A("sand"))
        grit(d, (0, 240, WW + 20, H), 3200, ["sand_d", "wood", "olive", "wgrey"], r)
        for x in range(0, WW + 20, 4):
            y = 236 + int(8 * math.sin(x / 31)) + int(3 * math.sin(x / 7))
            d.line([(x, y), (x + 1, y - 5)], fill=A("olive"))
        for k, x in enumerate((10, 40, 150)):
            sp.car60s(d, x, 250 + k * 3, C[["brick", "teal", "cream"][k]], face=1)
        d.rectangle([120, 296, 134, 306], fill=A("charcoal"))   # plunger box
        d.line([(127, 296), (127, 288)], fill=A("steel"))
        d.line([(123, 288), (131, 288)], fill=A("steel"))
        d.line([(120, 304), (60, 280), (20, 300)], fill=A("brick"))
        self.dune = dune
        self.chunks = fx.Particles(["blubber", "brick", "whale_d"], grow=0, gravity=0.18, drag=0.995, seed=8)
        self.cloud = fx.Particles(["white", "sand_l", "sand", "wgrey", "smoke", "ash"], grow=6, gravity=-0.01, drag=0.96, seed=9, rmax=3)

    def frame(self, f, n, img):
        r = self.rnd
        boom = int(n * self.BOOM)
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        img.alpha_composite(self.cl, (-f // 6, 0))
        self.lay(img, self.bg, 4, f, n)
        self.lay(img, self.sea, 6, f, n)
        d = ImageDraw.Draw(img)
        surf(d, f, 165, self.W + 10, r)
        o = self.lay(img, self.sand, 8, f, n)
        d = ImageDraw.Draw(img)
        wx, wy = 88 + o, 180
        if f < boom:
            fx.gulls(d, f, wx, wy - 30, n=4, r=12)
        if f == boom:
            self.cloud.emit(140, wx, wy - 4, (-1.8, 1.8), (-6.0, -1.5), life=70, spread=12)
            self.chunks.emit(90, wx, wy - 6, (-3.2, 3.2), (-8.0, -3.0), life=60, spread=12)
        if boom < f < boom + 16:
            self.cloud.emit(14, wx, wy - 2, (-1.4, 1.4), (-4.0, -1.2), life=64, spread=14)
        self.cloud.step()
        self.cloud.draw(d)
        self.chunks.step()
        for x, y, *_ in self.chunks.p:
            d.rectangle([int(x), int(y), int(x) + 1, int(y) + 1], fill=C["blubber"])
            d.point((int(x) + 1, int(y)), fill=C["brick"])
        if f >= boom and f - boom < 3:
            img = dither_disc(img, wx, wy - 10, [(60, C["signal"]), (34, C["white"])], 1.0)
        o2 = self.lay(img, self.dune, 14, f, n, x0=6)

        def crowd(d):
            for i in range(10):
                x = 8 + i * 17 + o2 + (3 if i % 2 else 0)
                y = 240 + int(8 * math.sin((x - o2) / 31))
                duck = f > boom + 4
                sp.villager(d, x, y + 2, C[["navy", "brick", "teal", "golden", "forest"][i % 5]], C["charcoal"],
                            C[["skin1", "skin3", "skin2", "skin5", "skin4"][i % 5]], C["hair2"], face=1 if x < 90 else -1,
                            arms_up=duck and i % 2 == 0, point=(not duck) and i % 3 == 0 and f > 4, kid=i == 6)
            cxp = 152 + o2
            d.line([(cxp, 300), (cxp - 4, 312)], fill=C["charcoal"])
            d.line([(cxp, 300), (cxp + 4, 312)], fill=C["charcoal"])
            d.rectangle([cxp - 5, 292, cxp + 5, 300], fill=C["charcoal"])
            d.ellipse([cxp - 5, 286, cxp + 1, 292], fill=C["charcoal"])
            d.ellipse([cxp + 1, 286, cxp + 7, 292], fill=C["charcoal"])
            d.point((cxp + 6, 296), fill=C["brick"] if (f // 3) % 2 else C["charcoal"])
            sp.villager(d, cxp - 10, 314, C["navy"], C["charcoal"], C["skin1"], C["hair1"], face=1)
        self.sprites(img, crowd)
        img = shake(img, f, boom, length=4, amp=2)
        if f < boom:
            text_lines(img, [("3:45 PM", C["signal"])], 64, kind="hook")
        return img

    def cues(self, n):
        b = int(n * self.BOOM)
        return [(max(0, b - 10), "riser", -4), (b, "boom", 0)]


# ---------------------------------------------------------------------------------------------- W5
class BlubberRain(Shot):
    """W5 wide. Dressing plan (3A):
    Location/period: the parking area on the dunes, moments after the blast.
    Foreground: a parking sign, a trash can, the edge of a car bumper.
    Hero: the brand-new car hit by a falling chunk.
    Midground: 5 parked cars, 7 people running for cover, a news van, a fence, puddles.
    Background: dunes, the plume still hanging over the beach, the headland, clouds.
    Atmosphere: chunks falling in arcs, splats, a drifting dust plume, gulls returning.
    """

    HIT = 0.45

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        self.sky = coast_sky(WW, 170)
        self.cl = clouds(self, CLOUDS[3:] + CLOUDS[:3])
        bg, d = self.layer()
        pts = [(x, 160 + int(6 * math.sin(x / 17))) for x in range(0, WW + 1, 2)]
        d.polygon([(0, 190)] + pts + [(WW, 190)], fill=A("sand"))
        for x in range(0, WW, 3):
            d.line([(x, 160 + int(6 * math.sin(x / 17))), (x + 1, 154 + int(6 * math.sin(x / 17)))], fill=A("olive"))
        for _ in range(240):   # the plume over the beach
            x, y = r.gauss(60, 18), r.gauss(110, 22)
            rr = r.randint(1, 3)
            d.rectangle([x - rr, y - rr, x + rr, y + rr], fill=A(r.choice(["sand", "wgrey", "sand_d"])))
        self.bg = bg
        lot, d = self.layer()
        lot.alpha_composite(dither_grad(WW, H - 186, [(0, C["road"]), (1, C["road_d"])]), (0, 186))
        grit(d, (0, 186, WW, H), 4000, ["road_d", "road", "sand", "charcoal", "sand_d"], r)
        for x in range(10, WW, 34):
            d.line([(x, 200), (x - 12, 250)], fill=A("offwhite"))
        for x in range(0, WW, 6):
            d.line([(x, 186), (x, 180)], fill=A("wood"))
        d.line([(0, 182), (WW, 182)], fill=A("wood_d"))
        for k, (x, y, col) in enumerate([(4, 214, "brick"), (40, 218, "teal"), (120, 214, "cream"), (154, 220, "olive")]):
            sp.car60s(d, x, y, C[col], face=1 if k % 2 else -1)
        d.rectangle([150, 190, 186, 206], fill=A("offwhite"))   # news van
        d.rectangle([152, 192, 160, 198], fill=A("sky"))
        d.text((161, 191), "TV", font=font("hook"), fill=A("brick"))
        d.ellipse([154, 204, 160, 210], fill=A("outline"))
        d.ellipse([176, 204, 182, 210], fill=A("outline"))
        for px, py in [(30, 270), (110, 300), (150, 262)]:
            d.ellipse([px, py, px + 16, py + 4], fill=A("bluegrey"))
            d.line([(px + 3, py + 1), (px + 10, py + 1)], fill=A("day_m"))
        self.lot = lot
        fg, d = self.layer(20)
        d.rectangle([4, 230, 6, H], fill=A("steel_d"))
        d.rectangle([0, 220, 18, 232], fill=A("navy"))
        d.text((3, 220), "P", font=font("hook"), fill=A("offwhite"))
        d.rectangle([170, 282, 186, 312], fill=A("forest"))
        d.line([(170, 288), (186, 288)], fill=A("forest_d"))
        d.line([(170, 300), (186, 300)], fill=A("forest_d"))
        self.fg = outlined(fg)
        self.rain = fx.Particles(["blubber", "brick"], grow=0, gravity=0.16, drag=1.0, seed=3)
        self.splats: list = []

    def frame(self, f, n, img):
        r = self.rnd
        hit = int(n * self.HIT)
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        img.alpha_composite(self.cl, (-f // 6, 0))
        self.lay(img, self.bg, 4, f, n)
        o = self.lay(img, self.lot, 10, f, n)
        d = ImageDraw.Draw(img)
        if f % 2 == 0 and f < n - 8:
            self.rain.emit(2, r.uniform(-20, 140), -4, (0.5, 1.5), (0.5, 1.5), life=80, spread=0)
        self.rain.step()
        keep = []
        for q in self.rain.p:
            x, y = q[0], q[1]
            if y > 200 + (x * 7) % 90:
                self.splats.append((int(x), int(y), f))
                continue
            keep.append(q)
            d.rectangle([int(x), int(y), int(x) + 1, int(y) + 1], fill=C["blubber"])
            d.point((int(x), int(y) + 2), fill=C["brick"])
        self.rain.p = keep
        for x, y, t0 in self.splats:
            d.line([(x - 1, y), (x + 2, y)], fill=C["blubber"])
            d.point((x, y - 1), fill=C["brick"])
        # the big chunk heading for the new car
        car_x, car_y = 74 + o, 252
        crushed = f >= hit

        def scene(d):
            sp.car60s(d, car_x, car_y, C["golden"], face=1, crushed=crushed)
            if not crushed:
                t = f / max(1, hit)
                bx, by = car_x + 11 - 40 * (1 - t), car_y - 9 - 180 * (1 - t) ** 2
                d.ellipse([bx - 5, by - 4, bx + 5, by + 4], fill=C["blubber"])
                d.ellipse([bx - 3, by - 2, bx + 2, by + 3], fill=C["brick"])
            else:
                d.ellipse([car_x + 5, car_y - 12, car_x + 17, car_y - 5], fill=C["blubber"])
                d.point([(car_x + 9, car_y - 10), (car_x + 13, car_y - 8)], fill=C["brick"])
            people = [(20, 270, "brick"), (36, 278, "teal"), (60, 290, "navy"), (110, 280, "golden"), (130, 268, "forest"),
                      (150, 286, "bluegrey"), (96, 300, "brick_d")]
            for i, (x, y, shirt) in enumerate(people):
                run = (f * 1.6 + i * 9) % 30
                sp.villager(d, x + o + (run if i % 2 else -run) * 0.5, y, C[shirt], C["charcoal"],
                            C[["skin1", "skin3", "skin2", "skin5"][i % 4]], C["hair2"], pose=(f // 2 + i) % 4,
                            face=1 if i % 2 else -1, arms_up=i % 3 == 0)
        self.sprites(img, scene)
        img = shake(img, f, hit, length=3, amp=1)
        self.lay(img, self.fg, 14, f, n, x0=6)
        text_lines(img, [("800 FT", C["signal"])], 64, kind="hook")
        return img

    def cues(self, n):
        return [(int(n * self.HIT), "hit", -2)]


# ---------------------------------------------------------------------------------------------- W6
class MemorialPark(Shot):
    """W6 wide. Dressing plan (3A):
    Location/period: Exploding Whale Memorial Park, Florence, today.
    Foreground: a picnic table corner, a bin, wildflowers.
    Hero: the park sign.
    Midground: 6 visitors (one photographing the sign, kids pointing), a dog on a lead, 2 benches, a path,
      the memorial plaque post, a bike rack.
    Background: pines, the river and a bridge, hills, clouds.
    Atmosphere: gulls, drifting clouds, a flag, leaves blowing.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        self.sky = coast_sky(WW, 170)
        self.cl = clouds(self, CLOUDS)
        bg, d = self.layer()
        d.polygon([(0, 150), (60, 130), (120, 142), (WW, 126), (WW, 170), (0, 170)], fill=A("hill_far"))
        d.rectangle([0, 160, WW, 176], fill=A("sea"))
        for _ in range(160):
            x, y = r.randrange(WW), r.randrange(161, 176)
            d.line([(x, y), (x + 3, y)], fill=A(r.choice(["foam", "sea_d", "sky"])))
        for x in range(0, WW, 12):   # bridge piers and deck
            d.rectangle([x + 4, 152, x + 5, 162], fill=A("steel_d"))
        d.rectangle([0, 150, WW, 152], fill=A("steel"))
        for k in range(0, WW, 24):
            d.arc([k, 138, k + 24, 166], 180, 360, fill=A("steel_d"))
        d.rectangle([0, 174, WW, 186], fill=A("forest_d"))
        for x in range(0, WW, 5):
            sp.pine(d, x, 184, r.randint(10, 18), A("forest_d"), A("forest"))
        self.bg = bg
        park, d = self.layer()
        park.alpha_composite(dither_grad(WW, H - 182, [(0, C["leaf"]), (1, C["grass"])]), (0, 182))
        grit(d, (0, 182, WW, H), 3200, ["forest", "grass_d", "golden", "brick", "forest_d"], r)
        d.polygon([(70, 182), (110, 182), (170, H), (20, H)], fill=A("sand"))
        grit(d, (30, 190, 160, H), 600, ["sand_d", "sand_l", "wgrey"], r)
        for bx, by in [(20, 214), (134, 220)]:
            d.rectangle([bx, by, bx + 24, by + 2], fill=A("wood"))
            d.rectangle([bx, by - 5, bx + 24, by - 4], fill=A("wood"))
            d.line([(bx + 2, by + 2), (bx + 2, by + 7)], fill=A("charcoal"))
            d.line([(bx + 22, by + 2), (bx + 22, by + 7)], fill=A("charcoal"))
        d.rectangle([150, 270, 152, 286], fill=A("steel_d"))   # plaque post
        d.rectangle([146, 264, 156, 272], fill=A("wood"))
        d.rectangle([148, 266, 154, 270], fill=A("golden"))
        for k in range(4):   # bike rack
            d.arc([10 + k * 6, 240, 16 + k * 6, 252], 180, 360, fill=A("steel_d"))
        d.line([(170, 200), (170, 150)], fill=A("steel_d"))
        self.park = park
        sign, d = self.layer()
        sx, sy = 46, 244
        d.rectangle([sx + 6, sy + 20, sx + 9, sy + 46], fill=A("wood_d"))
        d.rectangle([sx + 78, sy + 20, sx + 81, sy + 46], fill=A("wood_d"))
        d.rectangle([sx, sy - 14, sx + 88, sy + 22], fill=A("wood"))
        d.rectangle([sx + 2, sy - 12, sx + 86, sy + 20], fill=A("forest"))
        d.fontmode = "1"
        for i, line in enumerate(["EXPLODING", "WHALE", "MEMORIAL PARK"]):
            tw = d.textlength(line, font=font("cap"))
            d.text((sx + 44 - tw // 2, sy - 12 + i * 10), line, font=font("cap"), fill=A("cream" if i != 1 else "signal"))
        self.sign = outlined(sign)
        fg, d = self.layer(20)
        d.rectangle([130, 296, WW + 20, 300], fill=A("wood"))
        d.line([(138, 300), (134, 320)], fill=A("wood_d"))
        d.rectangle([0, 284, 12, 320], fill=A("charcoal"))
        for x in range(16, 120, 5):
            d.line([(x, 320), (x + 1, 310)], fill=A("forest"))
            d.point((x + 1, 309), fill=A(["signal", "offwhite", "brick", "sky"][x % 4]))
        self.fg = outlined(fg)

    def frame(self, f, n, img):
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        img.alpha_composite(self.cl, (-f // 6, 0))
        d = ImageDraw.Draw(img)
        fx.gulls(d, f, 120, 80, n=3, r=18)
        self.lay(img, self.bg, 4, f, n)
        o = self.lay(img, self.park, 10, f, n)
        d = ImageDraw.Draw(img)
        for k in range(10):
            for j in range(6):
                y = 152 + j + int(math.sin(k * 0.6 + f * 0.5) * 1.2)
                d.point((171 + k + o, y), fill=C["navy"] if (k < 4 and j < 3) else (C["brick"] if j % 2 == 0 else C["offwhite"]))
        self.lay(img, self.sign, 10, f, n)

        def visitors(d):
            vs = [(30, 300, "teal", "skin3", True), (160, 300, "brick", "skin1", False), (120, 312, "golden", "skin5", False),
                  (40, 236, "navy", "skin2", False), (100, 232, "forest", "skin4", False)]
            for i, (x, y, shirt, skin, cam) in enumerate(vs):
                sp.villager(d, x + o, y, C[shirt], C["charcoal"], C[skin], C["hair2"], face=1 if x < 90 else -1,
                            kid=i in (2, 4), point=i in (2, 4) and f > 6, carry=C["charcoal"] if cam else None,
                            pose=(f // 2) % 4 if i == 3 else 0)
            sp.dog(d, 52 + o + (f % 30) * 0.3, 238, f // 2)
            if f % 21 == 9:
                d.rectangle([33 + o, 288, 35 + o, 290], fill=C["white"])
        self.sprites(img, visitors)
        self.lay(img, self.fg, 14, f, n, x0=6)
        text_lines(img, [("SINCE 2020", C["cream"])], 64, kind="hook")
        return img

    def cues(self, n):
        return [(9, "chime", -6)]


SCENES = [
    Scene("In November 1970, a dead sperm whale, forty-five feet long, washed up on the beach at Florence, Oregon.", BeachWhale),
    Scene("The Oregon Highway Division had to move eight tons of rotting whale. Their plan was dynamite.", DynamitePlan),
    Scene("They chose half a ton of it. A veteran with explosives training said twenty sticks would do. Nobody listened.", HalfATon),
    Scene("At a quarter to four in the afternoon, they set it off.", Blast, hold=1.2),
    Scene("Chunks of whale flew up to eight hundred feet, rained down on the crowd, and smashed a brand-new car.", BlubberRain),
    Scene("Fifty years later, the town named a park after it: Exploding Whale Memorial Park.", MemorialPark, hold=0.6),
]

METADATA = dict(
    title="Oregon Blew Up a Whale #shorts",
    description=("On 12 November 1970 the Oregon Highway Division used half a ton of dynamite to remove a 45-foot "
                 "sperm whale from the beach at Florence. Pieces landed up to 800 feet away and damaged a new car. "
                 "In 2020 the town named Exploding Whale Memorial Park.\n\n"
                 "Sources: Wikipedia, Exploding whale.\n\n"
                 "Pixel-art illustration drawn in code; places, vehicles and people are stylised reconstructions."),
    tags=["exploding whale", "florence oregon", "1970", "oregon", "whale", "pixel art", "weird history",
          "weird but true", "bad ideas that happened"],
    series="Bad Ideas That Happened",
    sources=["https://en.wikipedia.org/wiki/Exploding_whale"],
)
