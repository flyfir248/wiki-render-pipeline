"""India and the US strike an interim trade deal (14 Dec 2026). Pixel Chronicle Short, fine canvas, six shots.

Facts (checked 15 Dec 2026): Business Standard, "India secures 17% US tariff, protects sensitive farm and dairy
sectors" (joint statement signed by Piyush Goyal and Jamieson Greer in Doral, Florida, at the G20 Leaders' Meeting;
17% on eligible Indian goods, 25% without a deal per an earlier USTR report; Vietnam and China 20%; about $16 billion
of exports across more than 1,850 categories exempt from additional tariffs; dairy, poultry, cereals, GM foods and
other farm goods protected; goal of $500 billion bilateral trade by 2030; both sides to begin internal processes
for signing and entry into force). The Week, 15 Dec 2026 (same figures). APN Live, 15 Dec 2026, quoting USTR Greer:
India intends to buy $500 billion of US energy, aircraft and parts, technology products and coal over five years
(not legally binding). No real person is drawn: leaders appear only as podiums and flags.
"""

from __future__ import annotations

import math

from PIL import Image, ImageDraw

from fyt.pixel import fx, light, sprites as sp
from fyt.pixel.build import Scene
from fyt.pixel.core import A, C, dither_grad, font, grit, outlined, shake, text_lines
from fyt.pixel.shot import Shot

FORMAT = "short_fine"
SEED = 2026
MOOD = "curious"
HOOK = [("INDIA + US", "offwhite"), ("TRADE DEAL", "signal")]
KICKER = "DEC 14 2026"


def sunset_sky(WW, h):
    return dither_grad(WW, h, [(0, C["violet_d"]), (0.18, C["violet"]), (0.36, C["mauve"]), (0.55, C["rose"]),
                               (0.72, C["coral"]), (0.88, C["gold_h"]), (1, C["sunglow"])])


def dusk_sky(WW, h):
    return dither_grad(WW, h, [(0, C["night_z"]), (0.3, C["violet_d"]), (0.55, C["violet"]), (0.8, C["mauve"]),
                               (1, C["rose"])])


def palm(d, x, y, h, rnd, col="violet_d", lean=1):
    """Silhouette palm: curved trunk, 6-7 drooping fronds."""
    c = C[col]
    pts = [(x + lean * int(4 * math.sin(t / h * 1.6)), y - t) for t in range(0, h, 2)]
    for px, py in pts:
        d.rectangle([px, py, px + 1, py + 1], fill=c)
    tx, ty = pts[-1]
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * 0.5
        L = rnd.randint(9, 14)
        for s in range(L):
            fx_ = tx + math.cos(a) * s
            fy_ = ty + math.sin(a) * s + (s * s) / (L * 1.6)
            d.point((int(fx_), int(fy_)), fill=c)
            if s % 3 == 0:
                d.point((int(fx_), int(fy_) + 1), fill=c)


def flag(d, x, y, f, kind, w=16, h=10):
    """Waving flag on a pole: 'in' (saffron, white, green, navy wheel) or 'us' (stripes, navy canton)."""
    d.line([(x, y), (x, y + 36)], fill=C["steel"])
    for i in range(w):
        dy = int(math.sin(i * 0.5 + f * 0.5) * 1.3)
        for j in range(h):
            if kind == "in":
                col = C["saffron"] if j < h / 3 else (C["offwhite"] if j < 2 * h / 3 else C["india_green"])
                if abs(i - w // 2) <= 1 and abs(j - h // 2) <= 1 and (i - w // 2 or j - h // 2):
                    col = C["flag_navy"]
            else:
                col = C["flag_red"] if (j // 1) % 2 == 0 else C["offwhite"]
                if i < w * 0.45 and j < h * 0.55:
                    col = C["flag_navy"] if (i + j) % 3 else C["offwhite"]
            d.point((x + 1 + i, y + j + dy), fill=col)


# ---------------------------------------------------------------------------------------------- T1
def drop(layer, dy):
    """Move a whole layer down by dy pixels (keeps the caption band clear of hero subjects)."""
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(layer, (0, dy))
    return out


class SummitSunset(Shot):
    """T1 wide. Dressing plan (3A):
    Location/period: the G20 venue at Doral, Florida, 14 Dec 2026, sunset.
    Foreground: palm silhouettes left and right, a hedge with lit lanterns, the back of a press camera on a tripod.
    Hero: the stage with two podiums under the Indian and US flags (no real person drawn).
    Midground: resort building with lit windows and tiled roof, a flag row, a press pen with 8 reporters and
      camera flashes, 3 black SUVs, security staff, a golf flag on the lawn.
    Background: the low sun, a hue-shifted sky with streak clouds, distant palms and hotel towers.
    Atmosphere: camera flashes, flags waving, birds crossing the sun, sprinklers on the lawn.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = sunset_sky(WW, 360)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(10, 60, 70), (120, 48, 90), (40, 96, 110), (170, 120, 80), (0, 150, 60),
                                (90, 170, 120), (200, 190, 70), (20, 210, 80), (150, 230, 100), (60, 280, 90)], ("coral", "rose"), r)
        self.sky = light.sun(sky, 150, 310, 22)
        bg, d = self.layer()
        for k, (x, w_, h_) in enumerate([(10, 22, 60), (40, 16, 44), (200, 26, 72), (232, 18, 50), (262, 20, 40)]):
            d.rectangle([x, 270 - h_, x + w_, 270], fill=A("mauve"))
            for yy in range(272 - h_, 268, 5):
                for xx in range(x + 2, x + w_ - 2, 4):
                    if (xx + yy + k) % 3:
                        d.point((xx, yy), fill=A("sunglow"))
        for x in range(0, WW, 14):
            palm(d, x + r.randint(-3, 3), 276, r.randint(26, 40), r, col="violet", lean=r.choice([-1, 1]))
        d.rectangle([0, 270, WW, 282], fill=A("violet"))
        self.bg = drop(bg, 60)
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 280, [(0, C["india_green"]), (0.5, C["forest"]), (1, C["forest_d"])]), (0, 280))
        grit(d, (0, 282, WW, H), 5000, ["leaf", "forest_d", "grass", "gold_h", "forest"], r)
        # resort building
        d.rectangle([30, 220, 240, 290], fill=A("cream"))
        d.polygon([(24, 222), (246, 222), (226, 204), (44, 204)], fill=A("brick"))
        for x in range(44, 228, 6):
            d.line([(x, 206), (x - 2, 221)], fill=A("brick_d"))
        for yy in (232, 252, 270):
            for x in range(40, 232, 12):
                lit = (x // 12 + yy) % 4 != 0
                d.rectangle([x, yy, x + 6, yy + 10], fill=A("window") if lit else A("violet"))
                d.line([(x, yy + 5), (x + 6, yy + 5)], fill=A("cream_d"))
        # stage, podiums and flag row
        d.rectangle([70, 292, 200, 304], fill=A("navy"))
        d.rectangle([70, 290, 200, 292], fill=A("steel"))
        for px in (110, 150):
            d.polygon([(px - 7, 290), (px + 7, 290), (px + 5, 272), (px - 5, 272)], fill=A("wood"))
            d.rectangle([px - 6, 270, px + 6, 272], fill=A("wood_d"))
            d.point((px, 280), fill=A("signal"))
        self.flags = [(52, 246, "in"), (82, 246, "us"), (176, 246, "in"), (206, 246, "us")]
        for x, y, kind in [(118, 228, "in"), (142, 228, "us")]:
            self.flags.append((x, y, kind))
        for k, x in enumerate((8, 34, 222)):
            d.rectangle([x, 318, x + 30, 330], fill=A("charcoal"))
            d.rectangle([x + 4, 310, x + 24, 318], fill=A("charcoal"))
            d.rectangle([x + 6, 312, x + 22, 316], fill=A("violet"))
            d.point([(x + 30, 324), (x + 30, 325)], fill=A("sunglow"))
            d.ellipse([x + 3, 327, x + 9, 333], fill=A("outline"))
            d.ellipse([x + 21, 327, x + 27, 333], fill=A("outline"))
        d.line([(250, 380), (250, 360)], fill=A("offwhite"))
        d.polygon([(251, 360), (260, 363), (251, 366)], fill=A("flag_red"))
        self.mid = drop(mid, 60)
        self.flags = [(x, y + 60, k) for x, y, k in self.flags]
        fg, d = self.layer(24)
        d.rectangle([0, 440, WW + 24, H], fill=A("forest_d"))
        for x in range(0, WW + 24, 4):
            d.ellipse([x - 3, 432 + (x * 7) % 6, x + 5, 446], fill=A("forest_d"))
            if x % 12 == 0:
                d.point((x + 1, 436), fill=A("leaf"))
        grit(d, (0, 446, WW + 24, H), 2600, ["forest", "leaf", "india_green", "violet_d"], r)
        for x in (30, 110, 190, 270):
            d.rectangle([x, 424, x + 3, 440], fill=A("charcoal"))
            d.rectangle([x - 1, 418, x + 4, 424], fill=A("window"))
        palm(d, 6, 480, 170, r, col="violet_d", lean=1)
        palm(d, WW + 10, 480, 190, r, col="violet_d", lean=-1)
        d.line([(140, 480), (130, 452)], fill=A("charcoal"), width=2)
        d.line([(140, 480), (150, 452)], fill=A("charcoal"), width=2)
        d.rectangle([128, 440, 154, 452], fill=A("charcoal"))
        d.rectangle([150, 443, 160, 449], fill=A("charcoal"))
        self.fg = fg

    def frame(self, f, n, img):
        r = self.rnd
        img.alpha_composite(self.sky, (-int(4 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 250, 250, n=7, speed=-1.6, col="violet_d")
        self.lay(img, self.bg, 6, f, n)
        o = self.lay(img, self.mid, 12, f, n)
        d = ImageDraw.Draw(img)
        for x, y, kind in self.flags:
            flag(d, x + o, y, f, kind)

        def people(d):
            cols = ["navy", "charcoal", "brick", "teal", "bluegrey", "golden", "forest", "sand_d"]
            for i in range(8):
                x = 64 + i * 18 + (i % 2) * 4
                sp.villager(d, x + o, 398 + (i % 3) * 4, C[cols[i]], C["charcoal"],
                            C[["skin1", "skin3", "skin4", "skin2", "skin5", "skin6"][i % 6]], C["hair1"],
                            face=1 if i < 4 else -1, carry=C["charcoal"], point=(i == 2 and f > 10))
            for x in (66, 204):
                sp.villager(d, x + o, 372, C["charcoal"], C["charcoal"], C["skin3"], C["hair1"], face=1)
        self.sprites(img, people)
        d = ImageDraw.Draw(img)
        for i in range(8):
            if (f + i * 5) % 17 == 0:
                x = 64 + i * 18 + (i % 2) * 4 + 4 + o
                y = 398 + (i % 3) * 4 - 9
                d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=C["white"])
                d.point([(x - 3, y), (x + 3, y), (x, y - 3), (x, y + 3)], fill=C["sunglow"])
        self.lay(img, self.fg, 18, f, n, x0=8)
        return img

    def cues(self, n):
        return [(5, "pop", -8), (22, "pop", -8)]


# ---------------------------------------------------------------------------------------------- T2
class TariffBoard(Shot):
    """T2 wide. Dressing plan (3A):
    Location/period: a container port at dusk (Indian exports bound for the US), Dec 2026.
    Foreground: bollards and a mooring rope, a stack of containers at the left edge, a forklift.
    Hero: the tariff board: INDIA flips 25% -> 17%; VIETNAM 20%, CHINA 20%, BANGLADESH 18%.
    Midground: 3 gantry cranes, a container ship with coloured boxes, straddle carriers, 4 dock workers,
      a truck with a container, quay lights.
    Background: the sea, a breakwater with a lighthouse light, the sun low over the water, streak clouds.
    Atmosphere: crane spreader moving, reflections shimmering, gulls, quay lights blinking.
    """

    FLIP = 0.4

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = sunset_sky(WW, 250)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(0, 50, 80), (130, 40, 100), (60, 90, 90), (180, 110, 70), (10, 140, 70), (120, 170, 110),
                                (30, 200, 60), (200, 210, 60)], ("coral", "rose"), r)
        self.sky = light.sun(sky, 70, 232, 18)
        sea, d = self.layer()
        sea.alpha_composite(dither_grad(WW, 120, [(0, C["rose"]), (0.5, C["mauve"]), (1, C["violet"])]), (0, 236))
        for _ in range(900):
            x, y = r.randrange(WW), r.randrange(238, 356)
            d.line([(x, y), (x + r.randint(1, 4), y)], fill=A(r.choice(["rose", "violet_d", "mauve", "coral"])))
        d.rectangle([180, 228, WW, 236], fill=A("violet_d"))
        d.rectangle([236, 214, 242, 228], fill=A("offwhite"))
        self.sea = sea
        mid, d = self.layer()
        # ship
        d.polygon([(10, 300), (200, 300), (190, 322), (22, 322)], fill=A("charcoal"))
        d.line([(10, 300), (200, 300)], fill=A("brick"))
        d.rectangle([160, 268, 190, 300], fill=A("offwhite"))
        for yy in (274, 284):
            d.line([(164, yy), (186, yy)], fill=A("window"))
        cols = ["brick", "teal", "saffron", "sky", "india_green", "golden", "flag_navy", "rose"]
        for row in range(3):
            for k in range(10):
                x = 18 + k * 14
                y = 290 - row * 9
                if row == 2 and k % 3 == 0:
                    continue
                c = cols[(k * 3 + row * 5) % len(cols)]
                d.rectangle([x, y, x + 12, y + 8], fill=A(c))
                for xx in range(x + 2, x + 12, 2):
                    d.line([(xx, y + 1), (xx, y + 7)], fill=A("charcoal") if c != "flag_navy" else A("navy"))
        # cranes
        for cx in (40, 110, 180):
            d.line([(cx, 340), (cx, 200)], fill=A("saffron"), width=2)
            d.line([(cx + 20, 340), (cx + 20, 200)], fill=A("saffron"), width=2)
            d.line([(cx - 30, 204), (cx + 60, 204)], fill=A("saffron"), width=3)
            for k in range(cx - 28, cx + 58, 6):
                d.line([(k, 204), (k + 3, 200)], fill=A("gold_h"))
            d.line([(cx, 260), (cx + 20, 240)], fill=A("brick_d"))
        # quay
        d.rectangle([0, 334, WW, 352], fill=A("road"))
        grit(d, (0, 334, WW, 352), 900, ["road_d", "wgrey", "charcoal"], r)
        d.line([(0, 334), (WW, 334)], fill=A("signal"))
        mid2, d2 = self.layer()
        mid2.alpha_composite(dither_grad(WW, H - 352, [(0, C["steel_d"]), (0.5, C["road"]), (1, C["road_d"])]), (0, 352))
        grit(d2, (0, 352, WW, H), 5000, ["road_d", "wgrey", "charcoal", "sand_d"], r)
        for x in range(0, WW, 30):
            d2.line([(x, 360), (x + 10, 360)], fill=A("signal"))
        self.mid = mid
        self.quay = mid2
        fg, d = self.layer(24)
        for k in range(3):
            for j in range(2):
                c = ["brick", "teal", "golden"][(k + j) % 3]
                d.rectangle([-4, 400 + k * 26 - j * 0, 40, 424 + k * 26], fill=A(c))
                for xx in range(0, 40, 3):
                    d.line([(xx, 402 + k * 26), (xx, 422 + k * 26)], fill=A("charcoal"))
        for k in range(3):   # dark reefer stack on the right edge
            d.rectangle([W - 14, 410 + k * 24, WW + 30, 432 + k * 24], fill=A(["navy", "charcoal", "flag_navy"][k]))
            for xx in range(W - 12, WW + 30, 3):
                d.line([(xx, 412 + k * 24), (xx, 430 + k * 24)], fill=A("outline"))
        for x in (120, 220):
            d.rectangle([x, 452, x + 12, 470], fill=A("charcoal"))
            d.ellipse([x - 2, 446, x + 14, 456], fill=A("charcoal"))
        d.line([(126, 450), (180, 470), (240, 452)], fill=A("sand"), width=2)
        self.fg = outlined(fg)

    def frame(self, f, n, img):
        r = self.rnd
        flip = int(n * self.FLIP)
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        o = self.lay(img, self.sea, 5, f, n)
        d = ImageDraw.Draw(img)
        light.reflection(d, 70 + o, 240, 300, 16, f)
        fx.gulls(d, f, 200, 160, n=4, r=18)
        o = self.lay(img, self.mid, 10, f, n)
        d = ImageDraw.Draw(img)
        sy = 220 + int(30 * (0.5 + 0.5 * math.sin(f * 0.12)))
        d.line([(120 + o, 204), (120 + o, sy)], fill=C["charcoal"])
        d.rectangle([110 + o, sy, 130 + o, sy + 8], fill=C["teal"])
        self.lay(img, self.quay, 14, f, n)

        def workers(d):
            for i, x in enumerate((60, 100, 170, 236)):
                sp.villager(d, x + o + (f % 30) * (0.3 if i % 2 else -0.3), 372 + i % 2 * 6, C["saffron"], C["navy"],
                            C[["skin4", "skin3", "skin5", "skin2"][i]], C["hair1"], hat=C["golden"],
                            pose=(f // 2 + i) % 4, face=1 if i % 2 else -1)
        self.sprites(img, workers)
        # the tariff board (hero)
        d = ImageDraw.Draw(img)
        bx, by = 52, 120
        d.rectangle([bx, by, bx + 166, by + 84], fill=C["outline"])
        d.rectangle([bx + 2, by + 2, bx + 164, by + 82], fill=C["navy"])
        d.text((bx + 8, by + 6), "US TARIFF ON GOODS", font=font("cap", 8), fill=C["cream"])
        rows = [("INDIA", "25%" if f < flip else "17%", True), ("BANGLADESH", "18%", False), ("VIETNAM", "20%", False),
                ("CHINA", "20%", False)]
        for i, (name, val, hero) in enumerate(rows):
            y = by + 20 + i * 15
            col = C["signal"] if hero else C["offwhite"]
            if hero and flip <= f < flip + 3:
                d.rectangle([bx + 4, y - 2, bx + 162, y + 11], fill=C["sunglow"])
                col = C["outline"]
            d.text((bx + 8, y), name, font=font("hook", 8), fill=col)
            d.text((bx + 124, y), val, font=font("hook", 8), fill=col)
        d.line([(bx + 40, by + 84), (bx + 40, 230)], fill=C["steel_d"], width=2)
        d.line([(bx + 126, by + 84), (bx + 126, 230)], fill=C["steel_d"], width=2)
        self.lay(img, self.fg, 18, f, n, x0=8)
        return img

    def cues(self, n):
        return [(int(n * self.FLIP), "tick", -2), (int(n * self.FLIP) + 1, "chime", -6)]


# ---------------------------------------------------------------------------------------------- T3
class ExemptGoods(Shot):
    """T3 medium. Dressing plan (3A):
    Location/period: an export warehouse in Surat-style trade district, evening, 2026.
    Foreground: a pallet of carpets, a crate of toys, a hand truck.
    Hero: crates stamped EXEMPT, with the count 1,850+ PRODUCTS and $16 BILLION.
    Midground: shelving with diamond trays (sparkling), toy boxes, rolled carpets, a rack of cotton dresses,
      3 workers packing, a forklift, a clipboard on a crate.
    Background: tall warehouse windows with the violet sky, roof trusses, hanging lamps.
    Atmosphere: dust motes in the lamp light, diamond sparkles, stamps landing, a ceiling fan.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        bg, d = self.layer()
        bg.alpha_composite(dither_grad(WW, H, [(0, C["violet"]), (0.4, C["wood_d"]), (1, C["wood"])]), (0, 0))
        for x in range(10, WW, 56):
            d.rectangle([x, 40, x + 40, 150], fill=A("mauve"))
            d.rectangle([x + 2, 42, x + 38, 148], fill=A("rose"))
            light.cumulus(d, x + 20, 120, 24, r, ("sunglow", "coral", "mauve"))
            d.line([(x + 20, 40), (x + 20, 150)], fill=A("wood_d"))
            d.line([(x, 95), (x + 40, 95)], fill=A("wood_d"))
        for x in range(0, WW, 30):
            d.line([(x, 0), (x + 15, 26), (x + 30, 0)], fill=A("wood_d"))
        d.line([(0, 26), (WW, 26)], fill=A("wood_d"), width=2)
        for x in (60, 160, 250):
            d.line([(x, 26), (x, 60)], fill=A("charcoal"))
            d.polygon([(x - 8, 66), (x + 8, 66), (x + 4, 60), (x - 4, 60)], fill=A("charcoal"))
            d.point([(x - 2, 67), (x, 67), (x + 2, 67)], fill=A("sunglow"))
        self.bg = light.shafts(bg, 0, 0.9, [(40, 18), (110, 14), (190, 20)], col="sunglow", density=0.35, y0=40, y1=420)
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 330, [(0, C["sand_d"]), (1, C["wood"])]), (0, 330))
        grit(d, (0, 330, WW, H), 5000, ["wood", "sand", "wood_d", "charcoal"], r)
        # shelves
        for sx in (8, 150):
            for sy in (180, 220, 260, 300):
                d.rectangle([sx, sy, sx + 110, sy + 3], fill=A("steel_d"))
            d.rectangle([sx, 170, sx + 2, 330], fill=A("steel_d"))
            d.rectangle([sx + 108, 170, sx + 110, 330], fill=A("steel_d"))
        self.trays = []
        for k in range(6):
            x, y = 14 + k * 17, 172
            d.rectangle([x, y, x + 14, y + 7], fill=A("navy"))
            self.trays.append((x, y))
        for k in range(5):   # toy boxes
            x, y = 156 + k * 20, 200
            d.rectangle([x, y, x + 17, y + 19], fill=A(["golden", "brick", "sky", "india_green", "saffron"][k]))
            d.ellipse([x + 4, y + 4, x + 12, y + 12], fill=A("offwhite"))
        for k in range(7):   # rolled carpets
            x, y = 14 + k * 14, 246
            d.ellipse([x, y, x + 12, y + 12], fill=A(["brick", "flag_red", "saffron", "teal", "rose", "india_green", "brick_d"][k]))
            d.ellipse([x + 4, y + 4, x + 8, y + 8], fill=A("sand"))
        for k in range(8):   # dresses on a rail
            x = 156 + k * 12
            d.polygon([(x, 262), (x + 8, 262), (x + 10, 296), (x - 2, 296)], fill=A(["rose", "saffron", "sky", "golden"][k % 4]))
            d.line([(x + 4, 258), (x + 4, 262)], fill=A("steel"))
        d.line([(152, 258), (262, 258)], fill=A("steel"))
        self.mid = mid
        fg, d = self.layer(24)
        for k in range(3):
            sp.crate(d, 20 + k * 52, 470, 46, 34, A("wood"))
        for k in range(4):
            d.ellipse([190 + k * 2, 410 + k * 12, 270, 424 + k * 12], fill=A(["brick", "teal", "saffron", "flag_red"][k]))
        d.line([(170, 470), (180, 420)], fill=A("charcoal"), width=2)
        self.fg = outlined(fg)

    def frame(self, f, n, img):
        r = self.rnd
        self.lay(img, self.bg, 4, f, n)
        o = self.lay(img, self.mid, 10, f, n)
        d = ImageDraw.Draw(img)
        for i, (x, y) in enumerate(self.trays):
            for j in range(4):
                xx, yy = x + 2 + j * 3 + o, y + 2 + (j % 2) * 2
                tw = (f + i * 3 + j * 5) % 11 == 0
                d.point((xx, yy), fill=C["white"] if tw else C["sky"])
                if tw:
                    d.point([(xx - 1, yy), (xx + 1, yy), (xx, yy - 1), (xx, yy + 1)], fill=C["sunglow"])
        fx.dust_motes(d, f, (0, 60, self.W, 320), 26, seed=4, col="sunglow")

        def workers(d):
            for i, (x, y) in enumerate([(70, 360), (130, 368), (200, 356)]):
                sp.villager(d, x + o, y, C[["teal", "saffron", "brick"][i]], C["navy"], C[["skin4", "skin3", "skin5"][i]],
                            C["hair1"], face=1 if i != 2 else -1, carry=C["wood"] if i == 1 else None,
                            pose=(f // 2) % 4 if i == 1 else 0, female=i == 2)
        self.sprites(img, workers)
        self.lay(img, self.fg, 16, f, n, x0=8)
        d = ImageDraw.Draw(img)
        fo = -int(16 * f / max(1, n - 1)) - 8
        for k in range(3):
            t0 = int(n * (0.15 + 0.18 * k))
            if f >= t0:
                x, y = 20 + k * 52 + fo + 4, 446
                sc = 1 if f - t0 > 1 else 0
                d.rectangle([x - sc, y - sc, x + 38 + sc, y + 12 + sc], outline=C["flag_red"], width=2)
                d.text((x + 3, y + 2), "EXEMPT", font=font("cap", 8), fill=C["flag_red"])
        text_lines(img, [("1,850+ PRODUCTS", C["signal"]), ("$16 BILLION", C["offwhite"])], 76, kind="hook")
        return img

    def cues(self, n):
        return [(int(n * (0.15 + 0.18 * k)), "thud", -6) for k in range(3)]


# ---------------------------------------------------------------------------------------------- T4
class ProtectedFarms(Shot):
    """T4 wide. Dressing plan (3A):
    Location/period: an Indian farming village at dawn, December 2026.
    Foreground: tall grass and a banana plant, the edge of a paddy bund, a milk can.
    Hero: the dairy farmer with her cows, behind a gate marked with OFF THE TABLE tags.
    Midground: golden paddy and wheat plots, a pond reflecting the sky, 3 cows, a chicken coop with hens,
      a hut with a tiled roof, a tractor, 2 farm workers, a hand pump.
    Background: the rising sun, a banyan tree, a temple spire silhouette, misty hills, birds.
    Atmosphere: mist bands, reflections shimmering, birds, smoke from a cooking fire, grass moving.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = dither_grad(WW, 310, [(0, C["mauve"]), (0.3, C["rose"]), (0.6, C["coral"]), (0.85, C["gold_h"]), (1, C["sunglow"])])
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(10, 50, 70), (140, 70, 90), (30, 120, 80), (180, 150, 70), (60, 190, 90)], ("sunglow", "coral"), r)
        self.sky = light.sun(sky, 190, 280, 16, halo=("gold_h", "coral"))
        bg, d = self.layer()
        light.silhouette_ridge(d, WW, 246, 18, 0.03, "mauve", rnd=r)
        light.silhouette_ridge(d, WW, 258, 10, 0.05, "rose", phase=2, rnd=r)
        d.polygon([(60, 262), (66, 222), (72, 262)], fill=A("violet"))         # temple spire
        d.rectangle([58, 246, 74, 262], fill=A("violet"))
        d.point((66, 220), fill=A("saffron"))
        d.ellipse([110, 196, 176, 250], fill=A("violet"))                       # banyan crown
        for k in range(8):
            d.line([(118 + k * 7, 240), (118 + k * 7, 262)], fill=A("violet"))
        d.rectangle([0, 258, WW, 266], fill=A("rose"))
        self.bg = drop(bg, 44)
        mid, d = self.layer()
        mid.alpha_composite(dither_grad(WW, H - 264, [(0, C["wheat"]), (0.4, C["gold_h"]), (1, C["wheat_d"])]), (0, 264))
        for y in range(266, 360, 3):   # crop rows
            for x in range(r.randint(0, 4), WW, 5):
                d.line([(x, y), (x + 1, y - 3)], fill=A(r.choice(["wheat_d", "golden", "sand_d", "leafb"])))
        d.ellipse([20, 300, 140, 336], fill=A("coral"))                          # pond with sky
        d.ellipse([30, 304, 130, 332], fill=A("rose"))
        for k in range(6):
            d.line([(40 + k * 14, 312 + k % 3 * 5), (52 + k * 14, 312 + k % 3 * 5)], fill=A("sunglow"))
        d.rectangle([190, 286, 232, 314], fill=A("sand"))                        # hut
        d.polygon([(184, 288), (238, 288), (226, 272), (196, 272)], fill=A("brick"))
        for x in range(198, 228, 4):
            d.line([(x, 274), (x - 2, 287)], fill=A("brick_d"))
        d.rectangle([206, 298, 214, 314], fill=A("wood_d"))
        d.rectangle([240, 300, 262, 316], fill=A("wood"))                         # coop
        for x in range(242, 262, 3):
            d.line([(x, 302), (x, 314)], fill=A("wood_d"))
        d.rectangle([150, 304, 176, 316], fill=A("flag_red"))                    # tractor
        d.ellipse([150, 310, 160, 320], fill=A("outline"))
        d.ellipse([166, 306, 180, 320], fill=A("outline"))
        d.line([(244, 296), (244, 284)], fill=A("steel"))                         # hand pump
        mid2, d2 = self.layer()
        mid2.alpha_composite(dither_grad(WW, H - 360, [(0, C["india_green"]), (1, C["forest_d"])]), (0, 360))
        grit(d2, (0, 360, WW, H), 7000, ["leaf", "grass", "forest", "forest_d", "forest_d", "charcoal"], r)
        for x in range(10, WW, 26):     # fence with tags
            d2.rectangle([x, 372, x + 2, 398], fill=A("wood"))
        d2.line([(10, 380), (WW, 380)], fill=A("wood_d"))
        d2.line([(10, 392), (WW, 392)], fill=A("wood_d"))
        self.mid, self.near = drop(mid, 44), drop(mid2, 44)
        fg, d = self.layer(24)
        for x in range(0, WW + 24, 3):
            h = 20 + (x * 13) % 22
            d.line([(x, H), (x + (x % 5) - 2, H - h)], fill=A("forest_d" if x % 2 else "india_green"))
        for k in range(5):   # banana plant leaves on the right
            a = -1.2 + k * 0.45
            for s in range(40):
                xx, yy = 260 + math.cos(a) * s, 440 + math.sin(a) * s + s * s / 90
                d.line([(xx, yy), (xx + 2, yy + 3)], fill=A("leaf" if s % 4 else "forest"))
        d.rectangle([24, 446, 40, 470], fill=A("steel"))
        d.ellipse([24, 440, 40, 450], fill=A("steel_d"))
        self.fg = fg

    def frame(self, f, n, img):
        r = self.rnd
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        fx.birds(d, f, 270, 150, n=6, speed=-1.4, col="violet")
        self.lay(img, self.bg, 5, f, n)
        o = self.lay(img, self.mid, 9, f, n)
        d = ImageDraw.Draw(img)
        light.reflection(d, 80 + o, 350, 374, 26, f, cols=("sunglow", "gold_h"))
        fx.chimney_smoke(d, f, 222 + o, 314, seed=2)
        for k in range(3):  # mist bands
            y = 308 + k * 14
            for x in range(-20, self.W + 20, 3):
                if (x + f + k * 7) % 9 < 5:
                    d.point((x + int(f * 0.3) % 9, y), fill=C["sunglow"] if k == 0 else C["cream"])
        self.lay(img, self.near, 12, f, n)

        def life(d):
            for k, (x, y, col) in enumerate([(70, 414, "offwhite"), (110, 420, "sand"), (150, 412, "wood")]):
                cx = x + o + int(math.sin(f * 0.1 + k) * 2)
                d.rectangle([cx - 9, y - 9, cx + 9, y - 2], fill=C[col])
                d.rectangle([cx + 8, y - 12, cx + 13, y - 5], fill=C[col])
                d.point((cx + 12, y - 10), fill=C["outline"])
                for lx in (cx - 7, cx - 3, cx + 3, cx + 7):
                    d.line([(lx, y - 2), (lx, y + 2)], fill=C["charcoal"])
                if k == 0:
                    d.ellipse([cx - 5, y - 8, cx, y - 4], fill=C["charcoal"])
            sp.villager(d, 206 + o, 446, C["saffron"], C["flag_red"], C["skin4"], C["hair1"], female=True, face=-1,
                        carry=C["steel"])
            sp.villager(d, 230 + o, 374, C["offwhite"], C["sand_d"], C["skin5"], C["hair1"], face=-1, hat=C["offwhite"],
                        pose=(f // 2) % 4)
            sp.villager(d, 30 + o, 334, C["teal"], C["offwhite"], C["skin3"], C["hair1"], face=1)
            for k in range(4):
                hx_ = 248 + o + k * 5 + int(math.sin(f * 0.3 + k) * 2)
                d.ellipse([hx_, 364, hx_ + 4, 368], fill=C["offwhite"])
                d.point((hx_ + 4, 365), fill=C["flag_red"])
        self.sprites(img, life)
        d = ImageDraw.Draw(img)
        tags = ["DAIRY", "POULTRY", "GRAINS", "GM FOODS"]
        for k, t in enumerate(tags):
            if f > n * (0.12 + 0.12 * k):
                x, y = 14 + k * 64 + o, 426
                w = int(d.textlength(t, font=font("cap", 8))) + 6
                d.rectangle([x, y, x + w, y + 9], fill=C["offwhite"])
                d.rectangle([x, y, x + w, y + 9], outline=C["flag_red"])
                d.text((x + 3, y), t, font=font("cap", 8), fill=C["flag_red"])
        self.lay(img, self.fg, 18, f, n, x0=8)
        text_lines(img, [("OFF THE TABLE", C["signal"])], 76, kind="hook")
        return img

    def cues(self, n):
        return [(int(n * (0.12 + 0.12 * k)), "pop", -8) for k in range(4)]


# ---------------------------------------------------------------------------------------------- T5
class BuyAmerican(Shot):
    """T5 wide. Dressing plan (3A):
    Location/period: the Arabian Sea approach to an Indian port at dusk (a pledge, not yet a delivery).
    Foreground: a harbour buoy, the bow rail of a pilot boat, a coil of rope.
    Hero: the convoy of purchases: an LNG tanker, a freighter of aircraft parts, a cargo jet overhead.
    Midground: a coal bulk carrier, tugboats, a container ship with chip boxes, the harbour wall, cranes.
    Background: the Indian coastline with a city skyline and lights, the sun on the horizon, clouds.
    Atmosphere: the jet crossing with a contrail, wakes behind ships, reflections, gulls, blinking buoy light.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        sky = sunset_sky(WW, 230)
        d = ImageDraw.Draw(sky)
        light.streak_clouds(d, [(0, 40, 90), (150, 60, 80), (40, 110, 100), (180, 140, 70), (10, 170, 70), (120, 190, 90)],
                            ("coral", "rose"), r)
        self.sky = light.sun(sky, 220, 214, 16)
        bg, d = self.layer()
        for k, (x, w_, h_) in enumerate([(0, 14, 30), (16, 10, 46), (28, 16, 24), (46, 8, 54), (56, 18, 34), (76, 12, 40),
                                          (90, 20, 22), (112, 10, 30)]):
            d.rectangle([x, 222 - h_, x + w_, 224], fill=A("violet"))
            for yy in range(226 - h_, 222, 4):
                for xx in range(x + 2, x + w_ - 1, 3):
                    if (xx * 7 + yy + k) % 5 < 3:
                        d.point((xx, yy), fill=A("window"))
        d.rectangle([0, 222, 140, 228], fill=A("violet_d"))
        self.bg = bg
        sea, d = self.layer()
        sea.alpha_composite(dither_grad(WW, H - 226, [(0, C["mauve"]), (0.3, C["violet"]), (1, C["violet_d"])]), (0, 226))
        for _ in range(3000):
            x, y = r.randrange(WW), r.randrange(228, H)
            d.line([(x, y), (x + r.randint(1, 5), y)], fill=A(r.choice(["rose", "violet_d", "mauve", "navy"])))
        self.sea = sea
        fg, d = self.layer(24)
        d.polygon([(-4, 480), (-4, 430), (140, 446), (200, 480)], fill=A("offwhite"))
        d.line([(-4, 430), (140, 446)], fill=A("steel"), width=2)
        for x in range(0, 140, 12):
            d.line([(x, 431 + x // 10), (x, 420 + x // 10)], fill=A("steel"))
        d.line([(0, 420), (140, 434)], fill=A("steel"))
        d.ellipse([20, 446, 50, 462], outline=A("sand"), width=2)
        d.rectangle([230, 410, 244, 440], fill=A("flag_red"))
        d.polygon([(226, 440), (248, 440), (244, 452), (230, 452)], fill=A("flag_red"))
        self.fg = outlined(fg)

    def frame(self, f, n, img):
        r = self.rnd
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        self.lay(img, self.bg, 4, f, n)
        o = self.lay(img, self.sea, 8, f, n)
        d = ImageDraw.Draw(img)
        light.reflection(d, 220 + o, 230, 290, 18, f)
        t = f / max(1, n - 1)
        jx, jy = 290 - t * 340, 156 + t * 14                       # cargo jet with contrail
        d.line([(jx + 16, jy + 1), (jx + 120, jy - 6)], fill=C["cream"])
        d.polygon([(jx, jy), (jx + 16, jy - 2), (jx + 18, jy + 2), (jx + 2, jy + 3)], fill=C["offwhite"])
        d.polygon([(jx + 7, jy), (jx + 12, jy - 6), (jx + 13, jy)], fill=C["bluegrey"])
        d.polygon([(jx + 14, jy - 1), (jx + 17, jy - 5), (jx + 18, jy)], fill=C["bluegrey"])
        ships = [("lng", 30, 300), ("bulk", 150, 270), ("box", 90, 340), ("tug", 210, 360)]

        def fleet(d):
            for kind, x, y in ships:
                x = x + o - t * 24
                if kind == "lng":
                    d.polygon([(x, y), (x + 110, y), (x + 100, y + 14), (x + 8, y + 14)], fill=C["brick_d"])
                    for k in range(4):
                        d.ellipse([x + 10 + k * 22, y - 14, x + 30 + k * 22, y + 2], fill=C["offwhite"])
                        d.line([(x + 12 + k * 22, y - 8), (x + 26 + k * 22, y - 8)], fill=C["steel"])
                    d.rectangle([x + 94, y - 14, x + 106, y], fill=C["offwhite"])
                elif kind == "bulk":
                    d.polygon([(x, y), (x + 80, y), (x + 74, y + 10), (x + 6, y + 10)], fill=C["charcoal"])
                    for k in range(4):
                        d.polygon([(x + 6 + k * 16, y), (x + 12 + k * 16, y - 6), (x + 18 + k * 16, y)], fill=C["outline"])
                    d.rectangle([x + 68, y - 10, x + 78, y], fill=C["offwhite"])
                elif kind == "box":
                    d.polygon([(x, y), (x + 120, y), (x + 112, y + 16), (x + 8, y + 16)], fill=C["flag_navy"])
                    for k in range(8):
                        for j in range(2):
                            c = ["sky", "teal", "golden", "steel"][(k + j) % 4]
                            d.rectangle([x + 6 + k * 12, y - 8 - j * 8, x + 16 + k * 12, y - 1 - j * 8], fill=C[c])
                    d.rectangle([x + 104, y - 18, x + 116, y], fill=C["offwhite"])
                else:
                    d.polygon([(x, y), (x + 26, y), (x + 22, y + 8), (x + 4, y + 8)], fill=C["flag_red"])
                    d.rectangle([x + 8, y - 8, x + 18, y], fill=C["offwhite"])
                for k in range(6):   # wake
                    wx = x + (120 if kind == "box" else 100) + k * 6
                    d.line([(wx, y + 10 + (k % 2)), (wx + 4, y + 10 + (k % 2))], fill=C["cream"])
        self.sprites(img, fleet)
        d = ImageDraw.Draw(img)
        if (f // 4) % 2:
            d.point((237, 404), fill=C["signal"])
        self.lay(img, self.fg, 14, f, n, x0=8)
        text_lines(img, [("$500 BILLION", C["signal"]), ("IN 5 YEARS", C["offwhite"])], 76, kind="hook")
        if f > n * 0.4:
            text_lines(img, [("PLEDGE, NOT BINDING", C["cream"])], 120, kind="cap")
        return img

    def cues(self, n):
        return [(0, "whoosh", -8), (int(n * 0.4), "pop", -8)]


# ---------------------------------------------------------------------------------------------- T6
class BridgeAtNight(Shot):
    """T6 wide. Dressing plan (3A):
    Location/period: a symbolic sea bridge between two harbours at late blue hour (the 2030 goal; drawn as a metaphor).
    Foreground: harbour lamp posts, a bench, the railing of a promenade, two people watching.
    Hero: the half-built bridge, its two halves reaching toward each other, with the goal $500B BY 2030.
    Midground: cable-stayed towers with lights, trucks on both halves, a crane at the gap, a work barge.
    Background: the moon, stars, violet clouds, two city skylines with lit windows.
    Atmosphere: twinkling stars, crane lights blinking, reflections, trucks moving, a gentle wave pattern.
    """

    def build(self):
        W, H, WW, r = self.W, self.H, self.WW, self.rnd
        # Late blue hour rather than full night: keeps the frame inside the luma gate (M-30).
        sky = dither_grad(WW, 290, [(0, C["violet"]), (0.3, C["mauve"]), (0.6, C["rose"]), (0.85, C["coral"]),
                                    (1, C["gold_h"])])
        d = ImageDraw.Draw(sky)
        for _ in range(260):
            d.point((r.randrange(WW), r.randrange(0, 200)), fill=A(r.choice(["cream", "offwhite", "sky"])))
        light.streak_clouds(d, [(10, 140, 80), (150, 120, 90), (40, 190, 100), (180, 210, 70)], ("rose", "mauve"), r)
        self.sky = light.sun(sky, 150, 196, 18, core="offwhite", rim="cream", halo=("mauve", "rose"))
        bg, d = self.layer()
        for side in (0, 1):
            for k in range(9):
                x = (k * 13 if side == 0 else WW - 14 - k * 13)
                h_ = 20 + (k * 17) % 40
                d.rectangle([x, 290 - h_, x + 11, 290], fill=A("violet_d"))
                for yy in range(294 - h_, 288, 4):
                    for xx in range(x + 2, x + 10, 3):
                        if (xx * 5 + yy * 3 + k) % 7 < 4:
                            d.point((xx, yy), fill=A("window"))
        self.bg = bg
        sea, d = self.layer()
        sea.alpha_composite(dither_grad(WW, H - 290, [(0, C["rose"]), (0.4, C["mauve"]), (1, C["violet"])]), (0, 290))
        for _ in range(2600):
            x, y = r.randrange(WW), r.randrange(292, H)
            d.line([(x, y), (x + r.randint(1, 4), y)], fill=A(r.choice(["mauve", "violet_d", "navy", "rose"])))
        self.sea = sea
        br, d = self.layer()
        gap = (128, 150)
        for x0, x1, tx in ((0, gap[0], 60), (gap[1], WW, 210)):
            d.rectangle([x0, 262, x1, 268], fill=A("steel_d"))
            d.line([(x0, 262), (x1, 262)], fill=A("cream"))
            for x in range(x0, x1, 8):
                d.line([(x + 4, 268), (x + 4, 330)], fill=A("violet_d"))
            d.line([(tx, 262), (tx, 190)], fill=A("steel"), width=3)
            for k in range(1, 7):
                d.line([(tx, 194 + k * 4), (tx - k * 10, 262)], fill=A("cream"))
                d.line([(tx, 194 + k * 4), (tx + k * 10, 262)], fill=A("cream"))
        d.line([(gap[0], 258), (gap[0] + 8, 220)], fill=A("saffron"), width=2)   # crane at the gap
        d.line([(gap[0] + 8, 220), (gap[0] + 30, 222)], fill=A("saffron"), width=2)
        d.rectangle([gap[0] - 10, 300, gap[1] + 14, 310], fill=A("charcoal"))     # work barge
        for tx in (60, 210):                                                       # tower piers
            d.rectangle([tx - 6, 268, tx + 6, 336], fill=A("outline"))
            d.rectangle([tx - 4, 270, tx - 3, 334], fill=A("steel_d"))
        for x in range(4, WW, 7):                                                  # deck lights and their reflections
            if gap[0] <= x <= gap[1]:
                continue
            d.point((x, 264), fill=A("sunglow"))
            for k in range(r.randint(2, 6)):
                y = 296 + k * 7 + r.randint(0, 3)
                d.line([(x - 1, y), (x + 1, y)], fill=A("sunglow" if k < 2 else "gold_h"))
        self.br = br
        fg, d = self.layer(24)
        d.rectangle([0, 420, WW + 24, H], fill=A("navy"))
        grit(d, (0, 424, WW + 24, H), 2400, ["violet_d", "navy", "mauve", "wgrey"], r)
        for x in range(0, WW + 24, 10):
            d.line([(x, 404), (x, 420)], fill=A("steel"))
        d.line([(0, 404), (WW + 24, 404)], fill=A("steel"), width=2)
        for x in (30, 250):
            d.rectangle([x, 330, x + 2, 420], fill=A("charcoal"))
            d.rectangle([x - 4, 324, x + 6, 330], fill=A("window"))
        d.rectangle([110, 440, 170, 444], fill=A("wood"))
        d.line([(114, 444), (114, 452)], fill=A("charcoal"))
        d.line([(166, 444), (166, 452)], fill=A("charcoal"))
        self.fg = fg

    def frame(self, f, n, img):
        r = self.rnd
        img.alpha_composite(self.sky, (-int(3 * f / max(1, n - 1)), 0))
        d = ImageDraw.Draw(img)
        for k in range(12):
            if (f + k * 7) % 13 == 0:
                x, y = (k * 47) % self.W, (k * 29) % 160
                d.point([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fill=C["offwhite"])
        self.lay(img, self.bg, 4, f, n)
        o = self.lay(img, self.sea, 8, f, n)
        d = ImageDraw.Draw(img)
        light.reflection(d, 150 + o, 294, 400, 22, f, cols=("offwhite", "cream"))
        ob = self.lay(img, self.br, 10, f, n)
        d = ImageDraw.Draw(img)
        for k in range(3):
            x = (f * 2 + k * 40) % 128 + ob
            d.rectangle([x, 256, x + 8, 261], fill=C[["saffron", "sky", "offwhite"][k]])
            x2 = 150 + (300 - (f * 2 + k * 50)) % 130 + ob
            d.rectangle([x2, 256, x2 + 8, 261], fill=C[["flag_red", "golden", "teal"][k]])
        if (f // 3) % 2:
            d.point([(136 + ob, 220), (60 + ob, 188), (210 + ob, 188)], fill=C["flag_red"])

        def watchers(d):
            sp.villager(d, 126 + o, 438, C["saffron"], C["navy"], C["skin4"], C["hair1"], face=1, female=True)
            sp.villager(d, 150 + o, 438, C["teal"], C["charcoal"], C["skin2"], C["hair2"], face=-1, point=f > n * 0.5)
        self.lay(img, self.fg, 14, f, n, x0=8)
        self.sprites(img, watchers)
        # A goal, not a measured value, so the figure is shown whole rather than counted up from zero.
        text_lines(img, [("GOAL: $500B", C["signal"]), ("BY 2030", C["offwhite"])], 76, kind="hook")
        if f > n * 0.55:
            text_lines(img, [("NOT YET IN FORCE", C["cream"])], 120, kind="cap")
        return img

    def cues(self, n):
        return [(int(n * 0.55), "chime", -6)]


SCENES = [
    Scene("On December 14th, at the G20 in Florida, India and the United States announced an interim trade deal.", SummitSunset),
    Scene("Indian goods will face a seventeen percent US tariff, instead of twenty-five without a deal. Vietnam and China pay twenty.", TariffBoard),
    Scene("More than 1,850 products, worth about 16 billion dollars, are spared extra duties, from diamonds to toys.", ExemptGoods),
    Scene("India kept its farmers out of it. Dairy, poultry, grains and GM foods get no tariff cuts.", ProtectedFarms),
    Scene("In return, India says it intends to buy 500 billion dollars of American energy, aircraft and tech over five years.", BuyAmerican),
    Scene("The goal is to double trade to 500 billion dollars by 2030. But first, the deal still has to be signed into force.", BridgeAtNight, hold=0.6),
]

METADATA = dict(
    title="India and the US Just Made a Trade Deal #shorts",
    description=("On 14 December 2026, at the G20 Leaders' Meeting in Doral, Florida, India and the United States "
                 "announced the substantial conclusion of an interim trade agreement: a 17% US tariff on eligible Indian "
                 "goods (25% without a deal), more than 1,850 product categories worth about $16 billion exempt from "
                 "additional tariffs, dairy, poultry, cereals and GM foods protected, and an Indian intention (not "
                 "legally binding) to buy $500 billion of US energy, aircraft, technology and coal over five years. "
                 "The goal is $500 billion of bilateral trade by 2030. The agreement still has to be signed and enter "
                 "into force.\n\n"
                 "Sources: Business Standard (15 Dec 2026); The Week (15 Dec 2026); APN Live quoting USTR Jamieson "
                 "Greer (15 Dec 2026).\n\n"
                 "Pixel-art illustration drawn in code; places and people are stylised, no real person is depicted."),
    tags=["india us trade deal", "india us tariff", "17 percent tariff", "g20 2026", "trade deal", "india", "usa",
          "pixel art", "explained", "news shorts"],
    series="Pixel News",
    sources=[
        "https://www.business-standard.com/economy/news/india-us-interim-trade-deal-17-percent-tariff-indian-exports-benefits-modi-trump-dairy-pharma-126121500110_1.html",
        "https://www.theweek.in/news/biz-tech/2026/12/15/india-us-trade-agreement-explained.html",
        "https://apnlive.com/world-news/india-us-trade-deal-tariffs-industrial-goods/",
    ],
)
