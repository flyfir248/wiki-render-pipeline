"""The Great Emu War (Western Australia, November 1932). Pixel Chronicle Short, fine canvas, six shots.

Facts (checked 21 Dec 2026): History Hit, "The Great Emu War: How Flightless Birds Beat the Australian Army"
(about 20,000 emus through holes in the rabbit fences around Campion and Walgoolan; Major G. P. W. Meredith of the
Royal Australian Artillery with Sergeant S. McMurray and Gunner J. O'Halloran; two Lewis light machine guns and 10,000
rounds; 2 November herding attempt; 4 November ambush on about 1,000 birds failed when a gun jammed; a gun mounted on
a truck proved ineffective; Defence Minister Pearce withdrew the troops on 8 November; Meredith returned on
13 November; Meredith claimed 10 rounds per confirmed kill; in 1934 farmers claimed 57,034 bounties in six months).
National Geographic, "The bizarre story of when Australia went to war with emus" (campaign began 2 November 1932;
three soldiers; Meredith: emus "could face machine guns with the invulnerability of tanks"). The soldiers are drawn
as generic period troops; no real likeness.
"""

from __future__ import annotations

import math

from PIL import Image, ImageDraw

from fyt.pixel import fx, light, sprites as sp
from fyt.pixel.build import Scene
from fyt.pixel.core import A, C, dither_grad, font, grit, shake, text_lines
from fyt.pixel.shot import Shot

FORMAT = "short_fine"
SEED = 1932
MOOD = "playful"
HOOK = [("AUSTRALIA VS", "offwhite"), ("20,000 EMUS", "signal")]
KICKER = "NOV 1932"
RAISE = 90   # the sets were laid out with the horizon near y 320; it sits at y ~230 so heroes fill the lower half


def drop(layer, dy):
    """Move a whole layer by dy pixels (negative is up)."""
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(layer, (0, dy))
    return out


def outback_sky(WW, h):
    """Golden-hour sky in the sunset family: violet zenith to a pale gold horizon."""
    return dither_grad(WW, h, [(0, C["violet"]), (0.22, C["mauve"]), (0.45, C["rose"]), (0.66, C["coral"]),
                               (0.85, C["gold_h"]), (1, C["sunglow"])])


def wheat(d, box, rnd, n=5000, cols=("wheat", "wheat_d", "golden", "sand_d", "cream_d")):
    """Wheat stalk texture: short slanted strokes with a few seed heads."""
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rnd.randrange(x0, x1), rnd.randrange(y0, y1)
        h = 1 + (y - y0) * 4 // max(1, y1 - y0)
        d.line([(x, y), (x + rnd.choice((-1, 0, 1)), y - h)], fill=A(rnd.choice(cols)))


def wind_pump(d, x, y, h, col="violet_d", f=0):
    """Farm windmill pump silhouette with a turning wheel."""
    d.line([(x - 5, y), (x, y - h)], fill=A(col))
    d.line([(x + 5, y), (x, y - h)], fill=A(col))
    for k in range(1, 4):
        yy = y - h * k // 4
        w = 5 * (4 - k) // 4
        d.line([(x - w, yy), (x + w, yy)], fill=A(col))
    cx, cy = x, y - h - 4
    for k in range(8):
        a = k * math.pi / 4 + f * 0.15
        d.line([(cx, cy), (cx + round(math.cos(a) * 7), cy + round(math.sin(a) * 7))], fill=A(col))
    d.polygon([(cx, cy), (cx - 11, cy - 3), (cx - 11, cy + 3)], fill=A(col))


def lewis_gun(d, x, y, face=1, fire=False):
    """Lewis light machine gun on a bipod: drum magazine, finned barrel shroud, stock. About 26 px long."""
    def X(v): return x + face * v
    d.line([(X(-12), y), (X(14), y)], fill=C["charcoal"], width=3)                  # shroud
    for k in range(-10, 12, 3):
        d.point((X(k), y - 1), fill=C["steel_d"])
    d.line([(X(-12), y + 1), (X(-20), y + 4)], fill=C["wood"], width=2)              # stock
    d.ellipse([X(-7) - 4, y - 7, X(-7) + 4, y - 3], fill=C["steel_d"])                # drum
    d.point((X(-7), y - 5), fill=C["charcoal"])
    d.line([(X(6), y + 1), (X(3), y + 8)], fill=C["charcoal"])                       # bipod
    d.line([(X(6), y + 1), (X(10), y + 8)], fill=C["charcoal"])
    if fire:
        d.polygon([(X(15), y - 2), (X(21), y), (X(15), y + 2)], fill=C["signal"])


def big_emu(d, x, y, f, face=1):
    """Hero emu for medium shots, about 110 px tall: shaggy layered plumage, thick scaly legs, blue neck, red eye."""
    def X(v): return x + face * v
    by = y - 44
    for lx, k in ((-6, 0), (6, 1)):                                         # legs with knees and toes
        kx = X(lx + 3)
        d.line([(X(lx), by), (kx, by + 22), (X(lx), y)], fill=C["emu_d"], width=3)
        for j in range(by + 26, y, 4):
            d.point((X(lx) + 1, j), fill=C["wgrey"])
        for t in (-5, 0, 5):
            d.line([(X(lx), y), (X(lx + t), y + 2)], fill=C["emu_d"], width=2)
    d.ellipse([x - 30, by - 36, x + 30, by + 6], fill=C["emu_d"])               # body
    d.ellipse([x - 27, by - 34, x + 27, by + 2], fill=C["emu"])
    for k in range(120):                                                      # shaggy feather strokes
        a = (k * 2.39996) % (2 * math.pi)
        rr = (k % 11) / 11
        px, py = x + math.cos(a) * 26 * rr, by - 16 + math.sin(a) * 16 * rr
        col = C["emu_l"] if (k + f // 2) % 4 == 0 else (C["emu_d"] if k % 3 == 0 else C["wood_d"])
        d.line([(px, py), (px - face * 1, py + 4)], fill=col)
    for k in range(-26, 27, 3):                                              # drooping tips
        d.line([(x + k, by), (x + k - face, by + 6 + (k % 3))], fill=C["emu_d"])
    nx, ny = X(22), by - 28
    hx_, hy_ = X(30), by - 66
    d.line([(nx, ny), (X(26), by - 48), (hx_, hy_)], fill=C["bluegrey"], width=5)
    for j in range(ny - 30, ny, 5):
        d.point((X(26), j), fill=C["dusk"])
    d.ellipse([hx_ - 6, hy_ - 6, hx_ + 6, hy_ + 5], fill=C["emu_d"])
    d.rectangle([X(32) - 1, hy_ - 3, X(32) + 1, hy_ - 1], fill=C["brick"])
    d.point((X(33), hy_ - 2), fill=C["outline"])
    d.polygon([(X(36), hy_ - 1), (X(44), hy_ + 1), (X(36), hy_ + 3)], fill=C["charcoal"])


def soldier(d, x, y, pose=0, face=1, kneel=False):
    """Period soldier: khaki tunic, slouch hat. Uses the shared villager sprite."""
    sp.villager(d, x, y + (4 if kneel else 0), C["olive"], C["olive_d"], C["skin2"], C["hair3"], pose=pose,
                face=face, hat=C["hat"])


def stalks(d, WW, H, rnd, h0=16, h1=40, cols=("wheat_d", "golden", "wheat", "sand_d")):
    """Foreground wheat stalks with seed heads along the bottom edge."""
    for x in range(0, WW, 2):
        h = rnd.randint(h0, h1)
        lean = rnd.choice((-2, -1, 0, 1, 2))
        col = A(rnd.choice(cols))
        d.line([(x, H), (x + lean, H - h)], fill=col)
        if x % 4 == 0:
            d.line([(x + lean, H - h), (x + lean, H - h - 4)], fill=A("wheat"))
            d.point((x + lean - 1, H - h - 2), fill=A("cream_d"))


# ---------------------------------------------------------------------------------------------- E1
class WheatInvasion(Shot):
    """E1 wide. Dressing plan (3A):
    Location/period: a wheat farm near Campion, Western Australia, late 1932, golden hour.
    Foreground: tall wheat stalks with seed heads, a bent fence post with a broken wire, a farmer's hat on a post.
    Hero: the flock of emus pouring through the hole in the rabbit fence into the wheat.
    Midground: 14 emus at two sizes, a wire fence with a torn gap, a flattened wheat trail, a farmer waving his arms,
      a sheaf stack, a horse-drawn harvester.
    Background: the low sun, a silhouette ridge, gum trees, a homestead with a lit window, a wind pump.
    Atmosphere: dust kicked up by the emus, birds, wheat swaying, the wind pump turning.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = outback_sky(WW, 240)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(10, 50, 80), (130, 40, 90), (40, 150, 100), (170, 170, 80), (0, 200, 70),
                                (110, 225, 110), (60, 255, 80)], ("coral", "rose"), r)
        self.sky = light.sun(sky, 190, 210, 20)
        bg, d = self.layer()
        light.silhouette_ridge(d, WW, 318, 14, 0.03, "mauve", rnd=r)
        for x in (14, 60, 232, 262):
            sp.gum_tree(d, x, 322, r.randint(22, 30), r)
        sp.house(d, 84, 324, 34, 16, C["cream"], C["brick"], [1], chimney=True)
        d.rectangle([0, 322, WW, 330], fill=A("rose"))
        self.bg = drop(bg, -RAISE)
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 238, [(0, C["wheat"]), (0.5, C["gold_h"]), (1, C["wheat_d"])]), (0, 238))
        wheat(d, (0, 240, WW, H), r, 6500)
        for k in range(6):                                                    # flattened trail
            d.line([(150 + k * 3, 344), (60 + k * 10, 470)], fill=A("sand_d"))
        sp.fence_posts(d, 0, WW, 346, 12, A("wood_d"), wire=A("steel_d"))
        d.rectangle([150, 336, 176, 346], fill=A("wheat"))                     # torn gap in the fence
        d.line([(150, 341), (146, 350)], fill=A("steel_d"))
        d.line([(176, 341), (182, 349)], fill=A("steel_d"))
        for k in range(3):                                                    # sheaf stacks
            x = 20 + k * 16
            d.polygon([(x, 372), (x + 5, 356), (x + 10, 372)], fill=A("golden"))
            d.line([(x + 2, 366), (x + 8, 366)], fill=A("wood"))
        d.rectangle([214, 352, 244, 362], fill=A("brick_d"))                   # harvester
        d.ellipse([216, 358, 226, 368], fill=A("outline"))
        d.ellipse([234, 358, 244, 368], fill=A("outline"))
        d.line([(244, 356), (256, 360)], fill=A("wood_d"))
        self.mid = mid
        fg, d = self.layer(24)
        stalks(d, WW + 24, H, r)
        d.line([(250, H), (244, 420)], fill=A("wood_d"), width=3)
        d.line([(244, 428), (290, 436)], fill=A("steel_d"))
        d.rectangle([239, 414, 251, 418], fill=A("hat"))
        d.rectangle([242, 410, 248, 414], fill=A("hat"))
        self.fg = fg
        self.flock = [(40 + (k * 61) % 230, 256 + (k * 47) % 200, 3 if (k * 47) % 200 > 120 else 2, k) for k in range(18)]

    def frame(self, f, n, img):
        img.alpha_composite(self.sky, (-int(4 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 260, 230, n=6, speed=-1.5, col="violet_d")
        o = self.lay(img, self.bg, 5, f, n)
        d = ImageDraw.Draw(img)
        wind_pump(d, 140 + o, 232, 24, f=f)
        o = self.lay(img, self.mid, 10, f, n)
        t = f / max(1, n - 1)

        def life(d):
            for x, y, s, k in self.flock:
                ex = x + o - t * (40 + k * 3) + k * 2
                ey = y + t * 8
                sp.emu(d, ex, ey, f // 2 + k, face=-1, run=True, size=s, peck=(k == 5 and (f // 6) % 2 == 0))
            sp.villager(d, 232 + o, 392, C["offwhite"], C["olive_d"], C["skin2"], C["hair3"], face=-1, arms_up=(f // 4) % 2 == 0,
                        hat=C["hat"])
        self.sprites(img, life)
        d = ImageDraw.Draw(img)
        for x, y, s, k in self.flock:                                          # dust behind each runner
            ex = int(x + o - t * (40 + k * 3) + k * 2)
            ey = int(y + t * 8)
            for j in range(3):
                d.point((ex + 8 + j * 3 + (f + k) % 3, ey - j), fill=C["sand_l"] if j else C["cream_d"])
        self.lay(img, self.fg, 18, f, n, x0=8)
        return img

    def cues(self, n):
        return [(int(n * 0.3), "zip", -10)]


# ---------------------------------------------------------------------------------------------- E2
class ArmyArrives(Shot):
    """E2 wide. Dressing plan (3A):
    Location/period: a dirt road on the wheat belt, November 1932, late afternoon.
    Foreground: ammunition boxes stencilled with the round count, a Lewis gun on its bipod, a water bag on a post.
    Hero: the army truck with three soldiers unloading two Lewis guns.
    Midground: the dirt road with ruts, wheat on both sides, a farmer with a dog, a fence, a mailbox, a sign.
    Background: the sun, streak clouds, a ridge, gum trees, a homestead and wind pump, a grain silo.
    Atmosphere: dust drifting from the truck, birds, wheat swaying, the soldiers walking boxes.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = outback_sky(WW, 240)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(20, 170, 90), (150, 190, 80), (0, 220, 100), (120, 250, 90), (40, 280, 70)],
                            ("coral", "sunglow"), r)
        self.sky = light.sun(sky, 60, 206, 18)
        bg, d = self.layer()
        light.silhouette_ridge(d, WW, 318, 10, 0.04, "mauve", phase=1, rnd=r)
        for x in (24, 120, 214, 286):
            sp.gum_tree(d, x, 322, r.randint(20, 30), r)
        d.rectangle([170, 284, 186, 322], fill=A("steel_d"))                   # silo
        d.ellipse([170, 278, 186, 290], fill=A("steel"))
        for yy in range(290, 322, 4):
            d.line([(171, yy), (185, yy)], fill=A("bluegrey"))
        sp.house(d, 194, 324, 30, 14, C["cream"], C["brick"], [0], chimney=False)
        d.rectangle([0, 322, WW, 330], fill=A("rose"))
        self.bg = drop(bg, -RAISE)
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 238, [(0, C["wheat"]), (0.5, C["gold_h"]), (1, C["wheat_d"])]), (0, 238))
        wheat(d, (0, 240, WW, H), r, 5000)
        d.polygon([(124, 240), (140, 240), (300, H), (-10, H)], fill=A("sand"))  # road
        grit(d, (0, 246, WW, H), 3000, ["sand_d", "brick", "cream_d", "wood", "sand_l"], r)
        for k in (-1, 1):
            d.line([(132 + k * 3, 242), (134 + k * 70, H)], fill=A("wood"))
        sp.fence_posts(d, 0, 110, 350, 10, A("wood_d"), wire=A("steel_d"))
        d.rectangle([230, 352, 240, 358], fill=A("steel_d"))                   # mailbox
        d.line([(235, 358), (235, 372)], fill=A("wood_d"))
        d.rectangle([20, 360, 58, 370], fill=A("cream"))                       # sign
        d.line([(39, 370), (39, 382)], fill=A("wood_d"))
        d.text((23, 361), "CAMPION", font=font("cap", 8), fill=C["brick_d"])
        self.mid = mid
        fg, d = self.layer(24)
        for k in range(3):
            sp.crate(d, 8 + k * 30, 470 - (k % 2) * 4, 26, 18, A("olive"), label="1")
            d.text((10 + k * 30, 456 - (k % 2) * 4), ".303", font=font("cap", 8),
                   fill=C["cream"])
        stalks(d, WW + 24, H, r, 6, 22)
        d.line([(262, H), (262, 424)], fill=A("wood_d"), width=2)
        d.ellipse([256, 426, 270, 446], fill=A("sand_d"))
        self.fg = fg

    def frame(self, f, n, img):
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 250, 210, n=5, speed=-1.2, col="violet_d")
        o = self.lay(img, self.bg, 4, f, n)
        d = ImageDraw.Draw(img)
        wind_pump(d, 250 + o, 232, 22, f=f)
        o = self.lay(img, self.mid, 8, f, n)
        t = f / max(1, n - 1)

        def life(d):
            sp.army_truck(d, 150 + o, 404, face=-1)
            for k in range(3):
                x = 140 + o - k * 22 - int(t * 14)
                soldier(d, x, 420 + k * 6, pose=(f // 2 + k) % 4, face=-1)
            lewis_gun(d, 130 + o, 444, face=-1)
            lewis_gun(d, 200 + o, 440, face=1)
            sp.villager(d, 236 + o, 392, C["offwhite"], C["olive_d"], C["skin1"], C["hair4"], face=-1, hat=C["hat"])
            sp.dog(d, 220 + o, 392, f // 3)
        self.sprites(img, life)
        d = ImageDraw.Draw(img)
        for k in range(10):                                                    # dust drifting off the truck
            x = 210 + o + k * 6 + int(f * 0.4) % 6
            y = 396 - (k * 3) % 10 - int(f * 0.1) % 4
            d.point((x, y), fill=C["sand_l"] if k % 2 else C["cream_d"])
        self.lay(img, self.fg, 14, f, n, x0=8)
        text_lines(img, [("2 LEWIS GUNS", C["signal"]), ("10,000 ROUNDS", C["offwhite"])], 76, kind="hook")
        return img

    def cues(self, n):
        return [(4, "thud", -8), (int(n * 0.5), "pop", -10)]


# ---------------------------------------------------------------------------------------------- E3
class GunJammed(Shot):
    """E3 wide. Dressing plan (3A):
    Location/period: a farm dam near Campion, 4 November 1932, the ambush.
    Foreground: the Lewis gun behind a low bank of earth, a kneeling gunner, spent brass casings, saltbush.
    Hero: about a thousand emus gathered at the dam, which scatter when the gun jams.
    Midground: the dam with a reflection, 30 emus at three sizes, a dead tree, a water trough, a wind pump.
    Background: the sun, clouds, the ridge, gum trees, distant emus as dots on the plain.
    Atmosphere: a smoke puff from the jammed gun, dust as the flock scatters, ripples, birds lifting off.
    """

    JAM = 0.45

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = outback_sky(WW, 230)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(0, 60, 90), (140, 80, 100), (30, 160, 80), (180, 190, 90), (60, 240, 80)],
                            ("coral", "rose"), r)
        self.sky = light.sun(sky, 214, 200, 18)
        bg, d = self.layer()
        light.silhouette_ridge(d, WW, 310, 12, 0.05, "mauve", phase=3, rnd=r)
        for x in (10, 44, 190, 270):
            sp.gum_tree(d, x, 316, r.randint(18, 26), r)
        d.rectangle([0, 314, WW, 320], fill=A("rose"))
        self.bg = drop(bg, -RAISE)
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 228, [(0, C["sand"]), (0.5, C["sand_d"]), (1, C["wood"])]), (0, 228))
        grit(d, (0, 230, WW, H), 6000, ["sand_d", "brick", "cream_d", "wood", "moss", "sand_l"], r)
        d.ellipse([60, 338, 220, 372], fill=A("coral"))                          # dam with the sky in it
        d.ellipse([70, 342, 210, 368], fill=A("rose"))
        for k in range(7):
            d.line([(84 + k * 18, 348 + k % 3 * 6), (96 + k * 18, 348 + k % 3 * 6)], fill=A("sunglow"))
        sp.bare_tree(d, 236, 352, 34, A("wood_d"), r)
        d.rectangle([30, 352, 54, 358], fill=A("steel_d"))                      # trough
        for _ in range(60):                                                     # distant emus as dots
            x, y = r.randrange(WW), r.randrange(232, 262)
            d.line([(x, y), (x, y - 2)], fill=A("emu_d"))
        self.mid = mid
        fg, d = self.layer(24)
        d.polygon([(-4, H), (-4, 448), (60, 442), (150, 446), (230, 450), (WW + 24, 456), (WW + 24, H)], fill=A("emu_d"))
        grit(d, (0, 450, WW + 24, H), 2500, ["wood", "brick_d", "sand_d", "emu_d"], r)
        for k in range(5):                                                    # saltbush
            x = 200 + k * 18
            d.ellipse([x, 440, x + 16, 456], fill=A("moss"))
            d.point([(x + 4, 444), (x + 9, 447)], fill=A("bluegrey"))
        self.fg = fg
        self.flock = [(70 + (k * 41) % 150, 352 + (k * 17) % 26, 1 + (k % 4 == 0), k) for k in range(30)]

    def frame(self, f, n, img):
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        jam = int(n * self.JAM)
        fx.birds(d, f, 240, 250 - max(0, f - jam), n=5, speed=-1.8, col="violet_d")
        o = self.lay(img, self.bg, 4, f, n)
        d = ImageDraw.Draw(img)
        wind_pump(d, 28 + o, 352, 22, f=f)
        o = self.lay(img, self.mid, 8, f, n)
        d = ImageDraw.Draw(img)
        light.reflection(d, 214 + o, 344, 368, 10, f)
        s = max(0, f - jam) / max(1, n - jam)

        def life(d):
            for x, y, size, k in self.flock:
                dx = (1 if k % 2 else -1) * s * (30 + k * 3)
                sp.emu(d, x + o + dx, y + s * (k % 5) * 4, f // 2 + k, face=1 if k % 2 else -1, run=s > 0,
                       size=size, peck=(s == 0 and k % 3 == 0 and (f // 5 + k) % 2 == 0))
            soldier(d, 84, 432, face=1, kneel=True)
            soldier(d, 50, 434, face=1)
            lewis_gun(d, 120, 430, face=1, fire=(f < jam and f % 2 == 0))
        self.sprites(img, life)
        d = ImageDraw.Draw(img)
        for k in range(14):                                                    # brass casings
            d.point((96 + (k * 7) % 30, 440 + (k * 3) % 8), fill=C["golden"])
        if f >= jam:                                                          # jam: smoke puff
            for k in range(6):
                rr = 2 + (f - jam) // 3 + k % 3
                cx, cy = 136 + k * 3, 426 - k * 3 - (f - jam) // 2
                d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=C["smoke"] if k % 2 else C["bone"])
        self.lay(img, self.fg, 12, f, n, x0=8)
        text_lines(img, [("NOV 4", C["offwhite"])], 76, kind="hook")
        if f >= jam:
            text_lines(shake(img, f, jam, 4, 2), [("GUN JAMMED", C["signal"])], 108, kind="hook")
        return img

    def cues(self, n):
        jam = int(n * self.JAM)
        return [(2, "tick", -6), (jam, "thud", -4), (jam + 6, "whoosh", -8)]


# ---------------------------------------------------------------------------------------------- E4
class TruckChase(Shot):
    """E4 wide. Dressing plan (3A):
    Location/period: rough farmland on the wheat belt, November 1932.
    Foreground: stumps and rocks whipping past, tufts of dry grass, a broken fence rail.
    Hero: the army truck with a Lewis gun on the back, bouncing after emus that scatter in every direction.
    Midground: 12 running emus, a dust plume behind the truck, wheel ruts, a stubble field, rocks, saltbush.
    Background: the sun, clouds, the ridge, gum trees, a wind pump, a homestead.
    Atmosphere: dust, the truck bouncing on twos, flying clods, birds, heat shimmer at the horizon.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = outback_sky(WW, 230)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(10, 160, 80), (140, 180, 90), (40, 220, 100), (190, 250, 70)], ("coral", "sunglow"), r)
        self.sky = light.sun(sky, 120, 202, 18)
        bg, d = self.layer()
        light.silhouette_ridge(d, WW, 312, 10, 0.05, "mauve", phase=4, rnd=r)
        for x in (20, 90, 170, 250):
            sp.gum_tree(d, x, 316, r.randint(18, 26), r)
        sp.house(d, 200, 318, 26, 12, C["cream"], C["brick"], [0], chimney=False)
        d.rectangle([0, 316, WW, 322], fill=A("rose"))
        self.bg = drop(bg, -RAISE)
        mid, d = self.layer(80)
        mid.alpha_composite(dither_grad(WW + 80, H - 230, [(0, C["wheat_d"]), (0.5, C["sand_d"]), (1, C["wood"])]), (0, 230))
        grit(d, (0, 232, WW + 80, H), 8000, ["sand_d", "brick", "wheat", "wood_d", "moss", "cream_d", "emu_d"], r)
        for k in range(30):
            x, y = r.randrange(WW + 80), r.randrange(340, 470)
            d.ellipse([x, y, x + 4 + k % 3, y + 3], fill=A("wgrey"))
            d.point((x + 1, y), fill=A("bone"))
        self.mid = mid
        fg, d = self.layer(120)
        for k in range(9):
            x = k * 44 + r.randint(0, 10)
            d.rectangle([x, 440, x + 10, 480], fill=A("emu_d"))
            d.line([(x + 2, 444), (x + 2, 478)], fill=A("wood_d"))
            d.ellipse([x - 2, 436, x + 12, 446], fill=A("wood"))
            d.ellipse([x + 2, 438, x + 8, 444], fill=A("sand_d"))
            for j in range(6):
                d.line([(x + 14 + j * 2, H), (x + 13 + j * 3, H - 10 - j % 3 * 4)], fill=A("wheat_d"))
        self.fg = fg
        self.flock = [(150 + k * 20, 360 + (k * 29) % 70, k) for k in range(12)]

    def frame(self, f, n, img):
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 230, 240, n=4, speed=-1.4, col="violet_d")
        o = self.lay(img, self.bg, 6, f, n)
        d = ImageDraw.Draw(img)
        wind_pump(d, 150 + o, 226, 20, f=f)
        o = self.lay(img, self.mid, 60, f, n)
        t = f / max(1, n - 1)
        bounce = [0, -3, -1, -4][(f // 2) % 4]

        def life(d):
            for x, y, k in self.flock:
                spread = (k % 3 - 1) * t * 40
                sp.emu(d, x + t * 30 + k, y + spread, f // 2 + k, face=1, run=True, size=2)
            sp.army_truck(d, 40 + t * 20, 440 + bounce, face=1)
            lewis_gun(d, 60 + t * 20, 414 + bounce, face=1, fire=(f % 6 < 2))
            soldier(d, 52 + t * 20, 420 + bounce, face=1)
        self.sprites(img, life)
        d = ImageDraw.Draw(img)
        for k in range(26):                                                    # dust plume
            rr = 2 + k // 5
            cx = int(36 + t * 20 - k * 4 - (f % 3))
            cy = 432 - (k * 5) % 14 + bounce
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=C["sand_l"] if k % 3 else C["cream_d"])
        for k in range(6):                                                    # flying clods
            d.point((int(90 + t * 20 + k * 3), 430 - (f + k * 3) % 12), fill=C["wood_d"])
        self.lay(img, self.fg, 110, f, n)
        text_lines(img, [("TRUCK-MOUNTED", C["offwhite"]), ("GUN", C["signal"])], 76, kind="hook")
        return img

    def cues(self, n):
        return [(0, "riser", -10), (int(n * 0.5), "zip", -10)]


# ---------------------------------------------------------------------------------------------- E5
class InvulnerableEmu(Shot):
    """E5 medium. Dressing plan (3A):
    Location/period: the edge of a paddock at dusk, November 1932.
    Foreground: brass casings scattered in the dirt, an empty Lewis drum, an ammunition box lid, dry grass.
    Hero: one large emu standing untouched, chest out, beside a tally board reading 10 ROUNDS PER KILL.
    Midground: a fence with a rabbit-proof mesh, two more emus pecking, a wind pump, sheaves, a gum tree.
    Background: the sun on the horizon, rose and violet sky, the ridge, distant dust.
    Atmosphere: the emu's feathers stirring, a casing rolling, birds, a dust devil far away.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = outback_sky(WW, 240)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(0, 150, 100), (150, 170, 90), (30, 210, 80), (170, 240, 90), (70, 270, 70)],
                            ("coral", "rose"), r)
        self.sky = light.sun(sky, 70, 214, 22)
        bg, d = self.layer()
        light.silhouette_ridge(d, WW, 322, 12, 0.04, "mauve", phase=5, rnd=r)
        for x in (150, 230):
            sp.gum_tree(d, x, 326, r.randint(22, 30), r)
        d.rectangle([0, 324, WW, 332], fill=A("rose"))
        self.bg = drop(bg, -RAISE)
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 240, [(0, C["wheat_d"]), (0.4, C["sand_d"]), (1, C["wood"])]), (0, 240))
        grit(d, (0, 242, WW, H), 7000, ["sand_d", "wheat", "brick", "wood_d", "cream_d"], r)
        sp.fence_posts(d, 0, WW, 352, 14, A("wood_d"), wire=A("steel_d"))
        for x in range(0, WW, 3):
            d.point((x, 348 - (x // 3) % 2 * 2), fill=A("steel_d"))
        for k in range(4):
            x = 20 + k * 14
            d.polygon([(x, 366), (x + 5, 352), (x + 10, 366)], fill=A("golden"))
        # tally board
        d.rectangle([186, 360, 252, 404], fill=A("wood"))
        d.rectangle([188, 362, 250, 402], fill=A("cream"))
        for k in range(10):
            x = 194 + k * 5
            d.line([(x, 368), (x, 380)], fill=A("charcoal"))
        d.line([(192, 378), (244, 370)], fill=A("brick"))
        d.ellipse([214, 384, 226, 396], outline=A("brick"))
        d.line([(198, 404), (198, 420)], fill=A("wood_d"), width=2)
        d.line([(240, 404), (240, 420)], fill=A("wood_d"), width=2)
        self.mid = mid
        fg, d = self.layer(24)
        stalks(d, WW + 24, H, r, 4, 18, cols=("wheat_d", "sand_d", "wood"))
        d.ellipse([20, 446, 44, 456], fill=A("steel_d"))                       # empty drum
        d.ellipse([28, 448, 36, 454], fill=A("charcoal"))
        d.rectangle([210, 452, 250, 462], fill=A("olive"))                      # box lid
        self.fg = fg

    def frame(self, f, n, img):
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 250, 220, n=5, speed=-1.3, col="violet_d")
        o = self.lay(img, self.bg, 4, f, n)
        d = ImageDraw.Draw(img)
        wind_pump(d, 110 + o, 236, 24, f=f)
        dd = (f * 3) % 120                                                     # dust devil
        for k in range(8):
            d.point((250 - dd // 4 + int(math.sin(f * 0.6 + k) * (k // 2 + 1)), 232 - k * 2), fill=C["sand_l"])
        o = self.lay(img, self.mid, 8, f, n)

        def life(d):
            big_emu(d, 110 + o, 456, f, face=1)
            sp.emu(d, 40 + o, 390, f // 3, face=1, size=2, peck=(f // 6) % 2 == 0)
            sp.emu(d, 160 + o, 384, f // 3, face=-1, size=2, peck=(f // 7) % 2 == 1)
        self.sprites(img, life)
        d = ImageDraw.Draw(img)
        for k in range(26):                                                    # casings around its feet
            x, y = 40 + (k * 37) % 200, 452 + (k * 13) % 22
            d.line([(x, y), (x + 2, y)], fill=C["golden"])
            d.point((x, y), fill=C["amber"])
        self.lay(img, self.fg, 12, f, n, x0=8)
        text_lines(img, [("10 ROUNDS", C["signal"]), ("PER KILL", C["offwhite"])], 76, kind="hook")
        if f > n * 0.15:
            text_lines(img, [('"LIKE TANKS"', C["cream"])], 120, kind="cap")
        return img

    def cues(self, n):
        return [(int(n * 0.15), "pop", -8)]


# ---------------------------------------------------------------------------------------------- E6
class Bounties(Shot):
    """E6 wide. Dressing plan (3A):
    Location/period: a farmhouse veranda on the wheat belt, 1934, sunset.
    Foreground: the veranda rail, a table with the bounty ledger and a lamp, a stack of claim slips, a kerosene tin.
    Hero: the bounty ledger with the 57,034 figure, while emus still stroll through the wheat behind.
    Midground: 9 emus wandering through the wheat, the patched fence, a farmer on the steps, a dog, a water tank.
    Background: the sun, rose sky, the ridge, gum trees, a departing army truck on the road with its dust.
    Atmosphere: lamp glow, the truck's dust trail, birds, wheat swaying, the wind pump turning.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = outback_sky(WW, 230)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(0, 150, 90), (140, 170, 100), (40, 210, 80), (170, 240, 90), (20, 270, 70)],
                            ("coral", "rose"), r)
        self.sky = light.sun(sky, 200, 206, 20)
        bg, d = self.layer()
        light.silhouette_ridge(d, WW, 314, 12, 0.04, "mauve", phase=2, rnd=r)
        for x in (16, 80, 140, 268):
            sp.gum_tree(d, x, 318, r.randint(20, 28), r)
        d.rectangle([0, 316, WW, 324], fill=A("rose"))
        self.bg = drop(bg, -RAISE)
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 232, [(0, C["wheat"]), (0.5, C["gold_h"]), (1, C["wheat_d"])]), (0, 232))
        wheat(d, (0, 234, WW, H), r, 6000)
        d.line([(0, 252), (WW, 246)], fill=A("sand"), width=3)                 # road
        sp.fence_posts(d, 0, WW, 344, 12, A("wood_d"), wire=A("steel_d"))
        d.rectangle([228, 336, 246, 356], fill=A("steel_d"))                   # water tank
        for yy in range(338, 356, 3):
            d.line([(229, yy), (245, yy)], fill=A("steel"))
        self.mid = mid
        fg, d = self.layer(24)
        d.rectangle([0, 404, WW + 24, H], fill=A("wood_d"))                    # veranda boards
        for yy in range(408, H, 6):
            d.line([(0, yy), (WW + 24, yy)], fill=A("wood"))
        grit(d, (0, 406, WW + 24, H), 1500, ["wood", "brick_d", "sand_d"], r)
        for x in range(0, WW + 24, 8):                                        # rail
            d.line([(x, 404), (x, 384)], fill=A("cream_d"))
        d.line([(0, 384), (WW + 24, 384)], fill=A("cream"), width=2)
        d.rectangle([80, 420, 200, 428], fill=A("wood"))                        # table
        d.line([(86, 428), (86, 470)], fill=A("wood_d"), width=2)
        d.line([(194, 428), (194, 470)], fill=A("wood_d"), width=2)
        d.rectangle([96, 404, 166, 420], fill=A("cream"))                      # ledger
        d.line([(131, 404), (131, 420)], fill=A("cream_d"))
        for yy in range(407, 419, 3):
            d.line([(99, yy), (128, yy)], fill=A("wgrey"))
            d.line([(134, yy), (163, yy)], fill=A("wgrey"))
        for k in range(4):
            d.rectangle([170 + k, 414 - k * 2, 190 + k, 420 - k * 2], fill=A("offwhite"))
        d.rectangle([228, 440, 246, 466], fill=A("steel"))                     # kerosene tin
        self.fg = fg
        self.flock = [(20 + k * 28, 360 + (k * 19) % 22, k) for k in range(9)]

    def frame(self, f, n, img):
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 250, 230, n=6, speed=-1.3, col="violet_d")
        o = self.lay(img, self.bg, 4, f, n)
        d = ImageDraw.Draw(img)
        wind_pump(d, 200 + o, 228, 22, f=f)
        o = self.lay(img, self.mid, 8, f, n)
        t = f / max(1, n - 1)

        def life(d):
            sp.army_truck(d, 150 - t * 90 + o, 254, face=-1)
            for x, y, k in self.flock:
                sp.emu(d, x + o + t * (6 + k), y, f // 3 + k, face=1 if k % 2 else -1, size=2,
                       peck=(f // 6 + k) % 3 == 0)
            sp.villager(d, 230 + o, 396, C["offwhite"], C["olive_d"], C["skin1"], C["hair4"], face=-1, hat=C["hat"])
            sp.dog(d, 214 + o, 396, f // 3)
        self.sprites(img, life)
        d = ImageDraw.Draw(img)
        for k in range(12):                                                   # truck dust trail
            x = int(206 - t * 90 + o + k * 5)
            d.point((x, 246 - k % 3), fill=C["sand_l"])
        self.lay(img, self.fg, 10, f, n, x0=8)
        d = ImageDraw.Draw(img)
        lx = 60 - int(10 * f / max(1, n - 1)) - 8
        d.rectangle([lx, 404, lx + 8, 420], fill=C["brick_d"])                  # lamp and glow
        d.ellipse([lx - 1, 396, lx + 9, 408], fill=C["window"])
        d.point([(lx - 3, 400), (lx + 11, 402), (lx + 4, 393)], fill=C["sunglow"])
        text_lines(img, [("1934", C["offwhite"]), ("57,034 BOUNTIES", C["signal"])], 76, kind="hook")
        if f > n * 0.6:
            text_lines(img, [("THE EMUS STAYED", C["cream"])], 120, kind="cap")
        return img

    def cues(self, n):
        return [(int(n * 0.6), "chime", -6)]


SCENES = [
    Scene("In late 1932, about 20,000 emus poured into the wheat fields of Western Australia.", WheatInvasion),
    Scene("Farmers asked for help. The army sent three soldiers, two Lewis machine guns and 10,000 rounds.", ArmyArrives),
    Scene("On November 4th, they ambushed about a thousand emus. Then the gun jammed.", GunJammed),
    Scene("So they mounted a gun on a truck. The emus simply scattered across the rough farmland.", TruckChase),
    Scene("The commander said emus could face machine guns with the invulnerability of tanks. He counted ten rounds per kill.",
          InvulnerableEmu),
    Scene("Within weeks, the army gave up. Farmers went back to bounties, and in 1934 claimed 57,034 in six months.",
          Bounties, hold=0.6),
]

METADATA = dict(
    title="Australia Went to War With Emus #shorts",
    description=("In November 1932, about 20,000 emus broke through the fences around Campion and Walgoolan in Western "
                 "Australia. The army sent Major G. P. W. Meredith and two soldiers with two Lewis machine guns and "
                 "10,000 rounds. An ambush on about 1,000 birds on 4 November failed when a gun jammed, a truck-mounted "
                 "gun proved ineffective, and Meredith claimed ten rounds per kill. The troops were withdrawn; in 1934 "
                 "farmers claimed 57,034 bounties in six months.\n\n"
                 "Sources: History Hit, \"The Great Emu War\"; National Geographic, \"The bizarre story of when "
                 "Australia went to war with emus\".\n\n"
                 "Pixel-art illustration drawn in code; soldiers are generic, no real likeness is depicted."),
    tags=["emu war", "great emu war", "australia", "1932", "weird history", "pixel art", "history shorts", "emus"],
    series="Pixel Chronicle",
    sources=[
        "https://www.historyhit.com/the-great-emu-war/",
        "https://www.nationalgeographic.com/history/article/australian-emu-war-history",
    ],
)
