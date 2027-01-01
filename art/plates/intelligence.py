"""3 Intelligence: a language model at work, a search by meaning, and models on one's own computer."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (AMBER, CORAL, FOREST, MINT, NAVY, OCHRE, PLUM, SKY, TEAL, TERRA, ball, box, cylinder, disc,
                     eased, group, lathe, part, prism, ring, rounded, show, slab, soft, tube)
from art.plates.plates import base
from art.things import TOP, books, cable, laptop, mug, plant, tick, visor

WORDS = ("Our", "school", "needs", "40", "desks", "by", "June")
NEAR = ((.62, -.35, .3), (.95, .12, .05), (.42, .25, .62), (1.1, -.42, .62), (.7, .3, -.3))  # the points closest to the request
ASKED = (.5, -.3, .02)
# The right half of the balloon on the photo `cutout`, in points of its picture, from the basket up to the top.
BALLOON = [(19, 122), (22, 118), (22, 90), (30, 62), (62, 26)] + \
          [(84 * cos(a), -38 - 84 * sin(a)) for a in (pi * (i - 1.6) / 20.8 for i in range(12))] + [(0, -122)]


def outline() -> list[tuple[float, float]]:
    right = [(x / 240, -(y + 2) / 270) for x, y in BALLOON]
    return [(x, max(-.5, y)) for x, y in right + [(-x, y) for x, y in reversed(right[:-1])]]


def tokens() -> None:
    x = -5.75
    for i, word in enumerate(WORDS):
        wide = .18 + .085 * len(word)
        with part(f"token{i}", (x + wide / 2, 0, .62), loose=True):
            box((0, 0, 0), (wide, .34, .34), ("gloss", "#ffe3b0", "gloss", "#ffcdbf", "gloss", "#d8ccf8", "gloss")[i], bevel=.075)
            show(f"word{i}", (0, -.1715, .17), wide - .08, .22, rough=.4)
            show(f"word{i}", (0, 0, .3415), wide - .08, .22, flat=True, rough=.4)
        x += wide + .04


def model() -> None:
    """Six panes of glass with rows of small lights, on a base with a light for each. Words go in on the left, meaning comes out on the right."""
    box((-.1, 0, 0), (3.7, 2.1, .58), "milk", bevel=.2)
    with group((-.1, -1.05, .3)):
        visor(1.5, .24, *(MINT, SKY) * 3)
    rng = random.Random(2)
    for i in range(6):
        with part(f"layer{i}", (-1.4 + i * .52, 0, .54)):
            with group(turn=90):
                slab((0, .05, .98), 1.66, 1.94, .1, "glass", r=.3, bevel=.03)
            for r in range(5):
                for c in range(4):
                    lit = rng.random() < .6
                    ball((0, -.54 + c * .36, .3 + r * .34), .078 if lit else .05, (AMBER, SKY, MINT, CORAL)[(r + c + i) % 4] if lit else "#f3f7ff", glow=1.1 if lit else .4, sides=14)
    for y, colour in ((-.34, CORAL), (.34, SKY)):
        tube([(-1.45, y, 2.5), (-.1, y, 2.72), (1.25, y, 2.5)], .05, colour)


def form() -> None:
    """The filled form that software can use."""
    with group((0, 0, 0), turn=6):
        cylinder((0, .2, 0), .56, .1, "milk", bevel=.04)
        tube([(0, .24, .06), (0, .24, .7)], .09, "milk", smooth=False)
        slab((0, .17, 1.45), 1.86, 2.36, .17, "milk", r=.22, bevel=.065)
        show("form", (0, -.0015, 1.45), 1.64, 2.13, r=.14, glow=.7, rough=.2)
        for i in range(3):
            with part(f"field{i}", (0, .0, 1.79 - i * .545)):
                slab((0, 0, 0), 1.36, .36, .06, "gloss", r=.12, bevel=.02)
                show(f"field{i}", (0, -.0615, 0), 1.24, .28, r=.08, glow=.5)
        with part("done", (.84, -.04, .5)):
            tick(1.1)


def words() -> None:
    prism([(x, z + .36) for x, z in rounded(4.1, .3, .148, 10)], (-3.85, .33, 0), .66, "oak", bevel=.05)
    for x in (-5.3, -3.9, -2.6):
        tube([(x, 0, .3), (x, 0, .06)], .11, "walnut", smooth=False)
    tokens()
    model()
    for i, colour in enumerate((AMBER, MINT, CORAL)):
        tube([(1.5, -.34 + i * .34, .9 + i * .32), (2.1, -.15 + i * .17, 1.05 + i * .2), (2.8, .05, 1.15 + i * .2)], .045, colour, glow=.5)
    with group((3.65, .05, 0)):
        form()
    with group((-4.7, .85, 0), turn=10):
        cylinder((0, .15, 0), .42, .09, "milk", bevel=.035)
        tube([(0, .17, .06), (0, .17, 1.3)], .065, "milk", smooth=False)
        slab((0, .14, 1.62), 1.72, 1.12, .14, "milk", r=.17, bevel=.05)
        show("ask", (0, -.0015, 1.62), 1.52, .92, r=.12, glow=.9, rough=.2)


def cloud() -> None:
    """Meanings as places in space. Things that mean the same stand close together."""
    rng = random.Random(7)
    centres = (((.72, -.05, .2), "#6fd3a0", "tag1", 9), ((-.85, .45, .55), "#ff9d84", "tag0", 12), ((-.6, -.5, -.55), "#b7a0f0", "tag2", 12), ((.55, .65, -.75), "#6cc6d8", "tag3", 10))
    for (x, y, z), colour, tag, many in centres:
        for _ in range(many):
            ball((x + rng.gauss(0, .26), y + rng.gauss(0, .2), z + rng.gauss(0, .22)), rng.uniform(.06, .1), colour, glow=.45, sides=16)
        with group((x + .1, y - .1, z + .62)):
            slab((0, 0, 0), .56, .22, .05, "gloss", r=.1, bevel=.016)
            show(tag, (0, -.0515, 0), .46, .15, r=.03, glow=.4)
    for i, at in enumerate(NEAR):
        with part(f"near{i}", at):
            ball((0, 0, 0), .1, "#8ff5c4", glow=1, sides=20)
        with part(f"link{i}", ASKED):
            tube([(0, 0, 0), tuple(a - b for a, b in zip(at, ASKED))], .022, AMBER, smooth=False, glow=1.5)
    with part("query", ASKED, loose=True):
        ball((0, 0, 0), .15, AMBER, glow=1.8)
        ring((0, 0, 0), .24, .025, "brass", front=False)


def search() -> None:
    """A glass globe of meanings on a round foot."""
    lathe(eased([(1e-5, 0), (1.72, 0), (1.62, .66), (1.3, .72), (1e-5, .72)], .2, 7), (0, 0, 0), "milk", sides=60)
    ring((0, 0, .36), 1.68, .028, MINT, front=False, glow=.9)
    ring((0, 0, .72), 1.46, .07, "brass", front=False)
    big = 1.52
    lathe([(big * cos(a) * (1 if a > 0 else .99), 1.98 + big * 1.0 * sin(a)) for a in [-.93 + i * (pi / 2 + .929) / 26 for i in range(27)]], (0, 0, 0), "glass", sides=60)
    with part("cloud", (-.05, 0, 1.96)):
        with group(scale=.84):
            cloud()


def match() -> None:
    """The nearest three, and the one that fits best."""
    for i, (x, y, z, turn) in enumerate(((-.1, .35, 0, -8), (.62, .12, 0, 10))):
        with group((x, y, z), turn=turn):
            soft((0, .07, 0), (.56, .36, .12), (PLUM, TEAL)[i], 4, 20)
            slab((0, .1, .5), 1.06, .78, .08, "gloss", r=.11, bevel=.028)
            show(f"ngo{i + 1}", (0, .0185, .5), .94, .66, r=.07)
    with part("badge", (.1, -.55, .08)):
        soft((0, .07, -.05), (.74, .46, .16), OCHRE, 4, 22)
        slab((0, .1, .62), 1.44, 1.06, .1, "gloss", r=.15, bevel=.035)
        show("ngo0", (0, -.0015, .62), 1.28, .9, r=.1, glow=.25)
        with part("tick", (.62, -.02, 1.04)):
            tick(.84)


def camera() -> None:
    """A compact camera with a big lens."""
    soft((0, 0, 0), (1.3, .62, .9), TERRA, 4.2, 36)
    soft((0, 0, .2), (1.33, .64, .46), "milk", 4.6, 36)
    soft((.02, .02, .78), (.5, .42, .26), TERRA, 3.4, 22)
    cylinder((-.42, 0, .84), .11, .11, OCHRE, bevel=.04)
    with group((.0, -.24, .45), tilt=90):
        lathe(eased([(1e-5, 0), (.37, 0), (.36, .26), (.27, .28), (1e-5, .2)], .06, 4), (0, 0, 0), "dusk", sides=40)
        lathe([(1e-5, .315), (.1, .3), (.2, .26), (.262, .2)][::-1], (0, 0, 0), "eye", rough=.08, sides=36)
        ring((0, 0, .29), .15, .008, "dusk", front=False)
        ring((0, 0, .268), .215, .008, SKY, front=False)
    slab((.02, -.18, .93), .27, .12, .03, "night glass", r=.045, bevel=.01)
    ball((.49, -.3, .74), .035, AMBER, glow=1.2, sides=14)


def album() -> None:
    """An open photo book."""
    for s in (-1, 1):
        with group((0, 0, .05), lean=-3 * s):
            box((s * .8, 0, 0), (1.56, 1.2, .1), "paper", bevel=.035)
        for name, x, y, w in ((("lake", -.98, .2, .94), ("tea", -.56, -.36, .6)) if s < 0 else (("hills", .62, .22, .72), ("beach", 1.0, -.3, .84))):
            with group((0, 0, .1515), lean=-3 * s):
                show(name, (x, y, 0), w * .78, r=.05, flat=True, rough=.4)
    box((0, 0, 0), (3.3, 1.32, .06), TERRA, bevel=.025)


def own_computer() -> None:
    """Photos are picked on the laptop itself, and a balloon is cut out of one."""
    with group((0, 0, 0), scale=1.75):
        laptop("picker", 2.0, glow=.7, tilt=-12)
    with group((0, .98, .131), tilt=-12):
        for i, name in enumerate(("lake", "hills", "city", "beach", "tea", "portrait")):
            with part(f"photo{i}", (-1.03 + (i % 3) * 1.03, -.12, 1.36 - (i // 3) * .84)):
                slab((0, 0, 0), .95, .73, .05, "gloss", r=.09, bevel=.016)
                show(name, (0, -.0515, 0), .86, .64, r=.06, glow=.45)
                with part("star", (.36, -.07, .25)):
                    tick(.6, "#f7b23e")
    with part("picture", (.1, -.75, 1.42), turn=6):
        slab((0, .04, 0), 1.92, 1.46, .08, "gloss", r=.15, bevel=.025)
        show("empty", (0, -.0415, 0), 1.74, 1.28, r=.1, glow=.4)
        with part("cutout", (0, -.055, -.013)):
            shape = outline()
            show("cutout", (0, -.0615, 0), 1.09, 1.23, cut=shape, glow=.4)
            prism([(x * 1.15, y * 1.27) for x, y in shape], (0, 0, 0), .06, "gloss", bevel=.012)


def gpu() -> None:
    """The machine that does the thinking: a round cube with two fans."""
    box((0, 0, 0), (1.5, 1.3, 1.72), "milk", bevel=.24)
    with group((0, -.65, 1.2)):
        slab((0, .03, 0), 1.14, .62, .05, "night glass", r=.1, bevel=.02)
        show("gpu", (0, -.0215, 0), 1.04, .52, r=.07, glow=.9, rough=.2)
    for x in (-.34, .34):
        disc((x, -.63, .44), .25, .05, "#cfe0fb")
        for a in range(5):
            b = a * 2 * pi / 5
            with group((x + .11 * cos(b), -.685, .44 + .11 * sin(b))):
                ball((0, 0, 0), .065, NAVY, sides=14)
        disc((x, -.68, .44), .06, .05, "milk")
    for s in (-1, 1):
        ball((s * .42, 0, 1.76), .09, AMBER, glow=.8)


def scene() -> None:
    base("intelligence")
    with part("words", (0, 3.95, TOP)):
        words()
    with part("search", (-3.35, -.35, TOP)):
        search()
    with part("match", (-1.05, -2.35, TOP), turn=8):
        match()
    with part("laptop", (3, -.95, TOP), turn=4):
        own_computer()
    with part("album", (0, 0, TOP)):
        prism(rounded(5.2, 3.5, 1.3), (2.9, -1.1, 0), .05, "#e5dcfb", flat=True, bevel=.02, rough=.7)
        with group((1.1, -4.45, 0), turn=-9):
            album()
        with group((3.85, -4.25, 0), turn=18):
            camera()
        mug((.55, -1.5, .05), OCHRE, 200)
    with part("extras", (0, 0, TOP)):
        cylinder((-3.35, -.35, 0), 2.25, .05, "#c9defc", bevel=.02)
        plant((5.2, 5.1, 0), 1.2, 21, "leafy", "milk")
        plant((-5.1, -4.8, 0), 1.0, 22, "low", TERRA)
        with group((5.05, 1.25, 0), turn=10, scale=.74):
            gpu()
        cable([(4.6, 1.5, .1), (3.4, 2.1, .05), (1.6, 2.3, .05), (.6, 2.95, .1)], TEAL, .05)
        books((-3.4, -4.4, 0), [("tag1", FOREST, .18), ("tag2", PLUM, .16), ("tag3", TEAL, .17)], -14, 1.0, .72)
