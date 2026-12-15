"""Base class for Pixel Chronicle shots: static layers built once, whole-pixel parallax, sprite layer helpers."""

from __future__ import annotations

import random

from PIL import Image, ImageDraw

from fyt.pixel.core import outlined, paste, rgba


class Shot:
    """Subclasses fill `build()` (static layers, written after the 3A dressing plan in the class docstring)
    and `frame(f, n, img)` (moving things). Layers move left by `rate` px over the whole shot (a slow truck)."""

    PAD = 32

    def __init__(self, rnd: random.Random, W: int, H: int):
        self.rnd = random.Random(rnd.random())
        self.W, self.H = W, H
        self.WW = W + self.PAD
        self.state: dict = {}
        self.build()

    # -- helpers
    def layer(self, extra: int = 0) -> tuple[Image.Image, ImageDraw.ImageDraw]:
        im = rgba(self.WW + extra, self.H)
        return im, ImageDraw.Draw(im)

    def lay(self, img: Image.Image, layer: Image.Image, rate: float, f: int, n: int, x0: int = 0) -> int:
        off = -int(rate * f / max(1, n - 1)) - x0
        paste(img, layer, off, 0)
        return off

    def sprites(self, img: Image.Image, fn) -> None:
        """Draw sprites with `fn(d)` on their own layer and composite them with one shared outline."""
        sp = rgba(self.W, self.H)
        fn(ImageDraw.Draw(sp))
        paste(img, outlined(sp))

    # -- to override
    def build(self) -> None:
        pass

    def frame(self, f: int, n: int, img: Image.Image) -> Image.Image:
        return img

    def draw(self, f: int, n: int) -> Image.Image:
        return self.frame(f, n, rgba(self.W, self.H))

    def cues(self, n: int) -> list[tuple[int, str, float]]:
        return []
