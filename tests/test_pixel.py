"""Pixel Chronicle kit (style skill section 20): grid, palette and story smoke tests."""

import importlib
import random

import numpy as np
import pytest
from PIL import Image

from fyt.pixel import core
from fyt.pixel.build import caption_chunks, clean
from fyt.models import Word


def test_dither_uses_only_the_two_stop_colours():
    img = np.array(core.dither_grad(16, 16, [(0, core.C["navy"]), (1, core.C["sky"])]).convert("RGB"))
    colours = {tuple(c) for c in img.reshape(-1, 3)}
    assert colours <= {core.C["navy"], core.C["sky"]}
    assert len(colours) == 2


def test_outline_rings_opaque_pixels_only():
    layer = core.rgba(5, 5)
    layer.putpixel((2, 2), (*core.C["brick"], 255))
    out = np.array(core.outlined(layer))
    assert tuple(out[2, 2, :3]) == core.C["brick"]
    assert tuple(out[1, 2, :3]) == core.C["outline"] and out[1, 2, 3] == 255
    assert out[0, 0, 3] == 0


def test_dissolve_never_blends_colours():
    a = Image.new("RGB", (8, 8), core.C["navy"])
    b = Image.new("RGB", (8, 8), core.C["golden"])
    mid = np.array(core.dither_dissolve(a, b, 2))
    assert {tuple(c) for c in mid.reshape(-1, 3)} == {core.C["navy"], core.C["golden"]}


def test_digits_switch_captions_to_the_press_start_font():
    assert core.caption_kind("SIX STATES") == "cap"
    assert core.caption_kind("IN 1965") == "hook"


def test_caption_chunks_break_on_punctuation_and_length():
    words = [Word(word=w, start=i * 0.3, end=i * 0.3 + 0.2) for i, w in enumerate("Today a giant model acorn stands. Nobody knows.".split())]
    chunks = [t for _, t in caption_chunks(words)]
    assert all(len(c) <= 26 for c in chunks)
    assert any(c.endswith("stands.") for c in chunks)
    assert clean("it’s") == "IT'S"


@pytest.mark.parametrize("name", ["kecksburg", "whale", "india_us_deal", "emu_war"])
def test_every_shot_draws_a_full_native_frame(name):
    story = importlib.import_module(f"fyt.pixel.stories.{name}")
    W, H = core.SIZES[story.FORMAT]
    rnd = random.Random(1)
    assert 4 <= len(story.SCENES) <= 8
    for sc in story.SCENES:
        shot = sc.shot(rnd, W, H)
        for f in (0, 20):
            img = shot.draw(f, 40)
            assert img.size == (W, H)
            a = np.array(img)
            assert (a[..., 3] == 255).all(), f"{sc.shot.__name__} leaves transparent pixels"
        assert sc.shot.__doc__ and "Dressing plan" in sc.shot.__doc__
