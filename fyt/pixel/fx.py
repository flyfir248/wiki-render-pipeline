"""Atmosphere systems for Pixel Chronicle shots (skill 3A layer 5): smoke, debris, leaves, birds, sparks.

Particles move in native pixels per drawing and are drawn as whole-pixel squares from a palette ramp.
"""

from __future__ import annotations

import math
import random

from PIL import ImageDraw

from fyt.pixel.core import C


class Particles:
    """A simple particle system: each particle is [x, y, vx, vy, age, life, ramp_index]."""

    def __init__(self, ramp: list[str], grow: int = 8, gravity: float = 0.0, drag: float = 0.985, seed: int = 1,
                 rmax: int = 6):
        self.ramp = [C[c] for c in ramp]
        self.grow = grow
        self.gravity = gravity
        self.drag = drag
        self.rmax = rmax
        self.p: list[list[float]] = []
        self.rnd = random.Random(seed)

    def emit(self, n: int, x: float, y: float, vx: tuple[float, float], vy: tuple[float, float], life: int = 60,
             spread: float = 3.0) -> None:
        r = self.rnd
        for _ in range(n):
            self.p.append([x + r.uniform(-spread, spread), y + r.uniform(-1, 1), r.uniform(*vx), r.uniform(*vy), 0, life])

    def step(self) -> None:
        for q in self.p:
            q[0] += q[2]
            q[1] += q[3]
            q[3] = q[3] * self.drag + self.gravity
            q[2] *= self.drag
            q[4] += 1
        self.p = [q for q in self.p if q[4] < q[5]]

    def draw(self, d: ImageDraw.ImageDraw, ox: float = 0, floor: float | None = None) -> None:
        for x, y, _, _, age, life in self.p:
            if floor is not None and y > floor:
                continue
            r = 0 if self.grow <= 0 else min(self.rmax, int(age // self.grow))
            col = self.ramp[min(len(self.ramp) - 1, int(age / life * len(self.ramp)))]
            xi, yi = int(round(x + ox)), int(round(y))
            if r == 0:
                d.point((xi, yi), fill=col)
            else:
                d.rectangle([xi - r, yi - r, xi + r, yi + r], fill=col)


def chimney_smoke(d, f: int, x: float, y: float, seed: int = 0, n: int = 6) -> None:
    for j in range(n):
        age = (f * 0.5 + j * 2.5 + seed * 2) % 15
        px = x + age * 0.6 + math.sin(age + seed) * 0.8
        py = y - age * 1.4
        d.point((int(px), int(py)), fill=[C["cream"], C["wgrey"], C["bluegrey"]][min(2, int(age / 5))])
        if age > 5:
            d.point((int(px) + 1, int(py)), fill=C["wgrey"])


def birds(d, f: int, x0: float, y0: float, n: int = 6, speed: float = -1.3, col: str = "navy") -> None:
    """A loose flock flapping on twos."""
    for i in range(n):
        bx = x0 + f * speed + i * 6 - (i % 2) * 3
        by = y0 + i * 2 + (i % 3) * 2
        up = (f // 2 + i) % 2
        d.point([(int(bx) - 1, int(by) - up), (int(bx), int(by)), (int(bx) + 1, int(by) - up)], fill=C[col])


def gulls(d, f: int, cx: float, cy: float, n: int = 4, r: float = 14) -> None:
    """Gulls circling over a point."""
    for i in range(n):
        a = f * 0.06 + i * 2 * math.pi / n
        bx, by = cx + r * math.cos(a) * 1.6, cy + r * 0.5 * math.sin(a) + i * 3
        up = (f // 2 + i) % 2
        d.point([(int(bx) - 1, int(by) - up), (int(bx), int(by)), (int(bx) + 1, int(by) - up)], fill=C["offwhite"])
        d.point((int(bx), int(by) + 1), fill=C["wgrey"])


def falling_leaves(state: list, d, f: int, w: int, h: int, rnd: random.Random, every: int = 4,
                   cols: tuple[str, str] = ("leafo", "leafb")) -> None:
    if f % every == 0:
        state.append([rnd.uniform(0, w), -2, rnd.uniform(0.6, 1.1), rnd.random() * 6])
    for L in state:
        L[1] += L[2]
        L[3] += 0.25
        x = L[0] + 3 * math.sin(L[3])
        d.point((int(x), int(L[1])), fill=C[cols[int(L[3]) % 2]])
        d.point((int(x) + (1 if math.sin(L[3]) > 0 else -1), int(L[1])), fill=C[cols[1]])
    state[:] = [L for L in state if L[1] < h]


def dust_motes(d, f: int, box: tuple[int, int, int, int], n: int, seed: int, col: str = "cream") -> None:
    """Slow drifting motes inside a light shaft or a room."""
    x0, y0, x1, y1 = box
    rnd = random.Random(seed)
    for i in range(n):
        bx, by = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        sp = rnd.uniform(0.1, 0.3)
        x = x0 + (bx - x0 + f * sp) % (x1 - x0)
        y = by + math.sin(f * 0.1 + i) * 2
        d.point((int(x), int(y)), fill=C[col])
