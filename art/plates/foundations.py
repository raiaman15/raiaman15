"""1 Foundations: a career in soft steps, a small laboratory for models, and a friendly machine that tests new tools."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (AMBER, CORAL, FOREST, MINT, NAVY, OCHRE, PLUM, SKY, TEAL, TERRA, ball, box, cylinder, eased,
                     group, lathe, part, prism, rounded, show, slab, soft, tube)
from art.plates.plates import base
from art.things import TOP, belt, books, cable, crate, face, lamp, laptop, monitor, mug, plant, plaque, stool

WIDE, DEEP, RISE = 1.76, 2.5, .4  # of one step
NET = (3, 5, 5, 2)  # nodes in each layer of the small network
STEPS = ("#c3ccfb", "#b9d9fb", "#bfe8e0", "#fbe3b4", "#fccbb9", "#e0cdf8")  # one pastel for each place


def backpack() -> None:
    soft((0, 0, 0), (.68, .46, .84), TERRA, 3.2, 30)
    soft((0, -.2, .07), (.5, .22, .38), OCHRE, 3, 24)
    ball((0, -.315, .26), .045, "milk")
    tube([(-.1, .02, .8), (0, .02, .95), (.1, .02, .8)], .035, TERRA)
    for x in (-.2, .2):
        tube([(x, .2, .74), (x * 1.3, .32, .45), (x, .22, .1)], .045, OCHRE)


def tower() -> None:
    """Two round office blocks with lit windows."""
    for x, w, d, h, colour in ((-.2, .66, .62, 1.4, NAVY), (.36, .5, .5, .95, SKY)):
        box((x, 0, 0), (w, d, h), colour, bevel=.13)
        for r in range(int(h / .25)):
            for c in range(3 if w > .6 else 2):
                n = 3 if w > .6 else 2
                slab((x + (c - (n - 1) / 2) * .18, -d / 2 + .006, .2 + r * .24), .1, .13, .02, "#fff0c4", r=.035, bevel=0, glow=.9 if (r * 3 + c) % 4 else .25)
        with group((x + w / 2, 0, 0), turn=90):
            for r in range(int(h / .25)):
                for c in range(2):
                    slab(((c - .5) * .2, .006, .2 + r * .24), .1, .13, .02, "#fff0c4", r=.035, bevel=0, glow=.9 if (r + c) % 3 else .25)
    tube([(-.2, 0, 1.38), (-.2, 0, 1.62)], .028, "milk", smooth=False)
    ball((-.2, 0, 1.64), .06, CORAL, glow=.5)


def solar() -> None:
    """A tilted panel, and the sun it works for."""
    tube([(.05, .1, 0), (.05, .1, .5)], .07, "milk", smooth=False)
    with group((.05, 0, .46), tilt=40):
        prism(rounded(1.3, .86, .13), (0, 0, 0), .1, "milk", flat=True, bevel=.04)
        for c in range(4):
            for r in range(3):
                prism(rounded(.26, .22, .05), ((c - 1.5) * .295, (r - 1) * .255, .094), .022, NAVY, flat=True, bevel=.008, rough=.15)
    with group((-.5, .42, 1.25)):
        ball((0, 0, 0), .24, AMBER, glow=.55)
        for i in range(8):
            a = i * pi / 4
            ball((.36 * cos(a), .02, .36 * sin(a)), .05, OCHRE, glow=.5)
        face((0, -.235, .04), .5, .17, .5)


def lesson() -> None:
    """A screen with a lesson, and a graduation cap."""
    with group((-.12, .1, .02), tilt=-10):
        slab((0, .04, .48), 1.2, .86, .1, "milk", r=.13, bevel=.04)
        show("lesson", (0, -.062, .48), 1.05, .71, r=.08, glow=.8, rough=.2)
    with group((.48, -.42, 0), turn=18):
        lathe(eased([(1e-5, 0), (.2, 0), (.19, .17), (1e-5, .2)], .05, 4), (0, 0, 0), PLUM)
        with group((0, 0, .17), turn=45):
            box((0, 0, 0), (.54, .54, .07), PLUM, bevel=.03)
        ball((0, 0, .25), .035, OCHRE)
        tube([(0, 0, .25), (.25, -.05, .23), (.3, -.07, .07)], .02, OCHRE)
        ball((.3, -.07, .05), .045, OCHRE)


def analytics() -> None:
    for i, colour in enumerate((NAVY, SKY, OCHRE)):
        cylinder((-.42, .05, i * .25), .3, .23, colour, bevel=.08)
    face((-.42, -.235, .4), .5, .17, .6)
    with group((.34, .05, 0)):
        monitor("bars", .9, .68, glow=.85)


def today() -> None:
    """The desk of today's job, with a flag on the highest step."""
    prism(rounded(1.36, .72, .2), (-.12, .08, .66), .1, "oak", flat=True, bevel=.04)
    for x in (-.66, .42):
        for y in (-.14, .3):
            tube([(x, y, .68), (x * 1.04, y * 1.1, .05)], .05, "walnut", smooth=False)
    with group((-.14, .2, .75), scale=.74):
        monitor("desk", 1.35, .9)
    prism(rounded(.6, .2, .06), (-.14, -.12, .75), .035, "gloss", flat=True, bevel=.015)
    mug((.36, -.06, .75), TERRA)
    with part("flag", (.68, -.5, 0)):
        cylinder((0, 0, 0), .15, .1, "milk", bevel=.045)
        tube([(0, 0, .05), (0, 0, 1.5)], .035, "milk", smooth=False)
        ball((0, 0, 1.54), .065, "brass")
        wave = [(.03 + .6 * i / 8, .07 * sin(i * .8)) for i in range(9)]
        for (x0, y0), (x1, y1) in zip(wave, wave[1:]):
            tube([(x0, y0, 1.08), (x0, y0, 1.42)], .042, CORAL, smooth=False)
            tube([(x1, y1, 1.08), (x1, y1, 1.42)], .042, CORAL, smooth=False)
            with group(((x0 + x1) / 2, (y0 + y1) / 2, 1.06), turn=57.3 * (y1 - y0) / (x1 - x0)):
                box((0, 0, 0), (.1, .08, .38), CORAL, bevel=0)


def career() -> None:
    """One step for each place, and each stands higher than the last."""
    for i, make in enumerate((backpack, tower, solar, lesson, analytics, today)):
        high = .5 + RISE * i
        with part(f"stone{i}", (-4.62 + i * 1.82, 0, 0)):
            box((0, 0, 0), (WIDE, DEEP, high), STEPS[i], bevel=.15)
            plaque(f"step{i}", (0, -DEEP / 2 + .012, max(.27, high * .5)), 1.02, .42)
            with group((0 if i else -.36, -.1 if i < 5 else .1, high - .01)):
                make()
            if i == 0:
                with group((.36, -.28, high), turn=-14):
                    laptop("code", .86)


def board() -> None:
    """Points scatter over a screen and a line learns to follow them."""
    for x in (-1.35, 1.35):
        tube([(x, .14, 1.2), (x * 1.04, .3, .08)], .085, "walnut", smooth=False)
        tube([(x, .14, 1.2), (x * 1.04, -.14, .08)], .085, "walnut", smooth=False)
    slab((0, .1, 1.74), 3.78, 2.44, .18, "milk", r=.26, bevel=.07)
    show("chart", (0, -.0825, 1.74), 3.48, 2.14, r=.17, glow=.85, rough=.2)
    rng = random.Random(4)
    for i in range(22):
        x = -1.15 + i * .122
        with part(f"point{i}", (x, -.12, .98 + (x + 1.2) * .5 + .12 * (x + 1.2) ** 2 * .6 + rng.uniform(-.2, .2))):
            ball((0, 0, 0), .072, (AMBER, SKY, CORAL)[i % 3], glow=.45, rough=.2)
    with part("fit", (-1.2, -.16, .93)):
        tube([(0, 0, 0), (.6, 0, .34), (1.2, 0, .7), (1.9, 0, 1.17), (2.55, 0, 1.68)], .042, MINT, glow=1)


def network() -> None:
    """A small neural network of candy balls that light up from left to right."""
    prism(rounded(3.6, 1.2, .5), (0, 0, 0), .24, "milk", flat=True, bevel=.1)
    places = [[(-1.32 + c * .88, .16 * (-1) ** r, .66 + (r - (n - 1) / 2) * .5 + .98) for r in range(n)] for c, n in enumerate(NET)]
    for left, right in zip(places, places[1:]):
        for a in left:
            for b in right:
                tube([a, b], .017, "#dfe6ff", smooth=False, glow=.3)
    for c, column in enumerate(places):
        x = column[0][0]
        tube([(x, 0, .2), (x, 0, column[0][2] - .1)], .06, "walnut", smooth=False)
        for r, at in enumerate(column):
            with part(f"node{c}{r}", at):
                ball((0, 0, 0), .185, (SKY, AMBER, CORAL, MINT)[c], glow=.55, rough=.16)


def study() -> None:
    """A low cabinet with books, two degrees and a lamp."""
    box((0, 0, .14), (2.5, .98, .95), "milk", bevel=.16)
    for x in (-.59, .59):
        for z in (.24, .67):
            box((x, -.47, z), (1.08, .1, .38), ("#c3ccfb", "#fbe3b4")[z > .5], bevel=.045)
            ball((x, -.54, z + .19), .055, "brass")
    for x in (-1, 1):
        for y in (-.3, .3):
            cylinder((x, y, 0), .09, .2, "walnut", bevel=.03)
    books((-.6, 0, 1.08), [("spine0", NAVY, .16), ("spine2", FOREST, .15), ("spine1", TERRA, .13), ("spine4", PLUM, .14), ("spine3", OCHRE, .12)], wide=.98)
    for i, (name, x) in enumerate((("degree", .3), ("diploma", .94))):
        with group((x, .16 - i * .1, 1.07), turn=-6 + i * 14, tilt=-10):
            slab((0, .05, .43), .68, .86, .09, "walnut", r=.1, bevel=.035)
            show(name, (0, -.0425, .43), .54, .72, r=.06, rough=.4)
    lamp((-1.02, .22, 1.08), turn=28, k=.66)


def tool(name: str) -> None:
    """A round toy block with a sign on its front and its top."""
    colour = {"mcp": "#4f76cf", "dagster": "#846dd2", "embed": "#2c9873", "flutter": "#2b9aa4", "old0": "#a7a9cf"}.get(name, "#b8b3cf")
    box((0, 0, 0), (.64, .64, .64), colour, bevel=.13)
    show(name, (0, -.3215, .32), .4, .4, r=.06, rough=.3)
    show(name, (0, 0, .6415), .4, .4, r=.06, flat=True, rough=.3)


def tester() -> None:
    """The machine that every new tool rides through. It has a face, and two lamps for yes and no."""
    for y in (-.68, .68):
        box((0, y, 0), (1.06, .36, 1.9), "milk", bevel=.15)
    soft((0, 0, 1.42), (1.24, 1.92, 1.02), "milk", 4.2, 40)
    with group((0, -.9, 1.98)):
        face((0, -.055, .02), 1.0, .22, .16)
    slab((0, -.845, .86), .66, .5, .03, "#c3ccfb", r=.12, bevel=.01)
    for i in range(4):
        slab((-.18 + i * .12, -.873, .86), .06, (.16, .3, .22, .34)[i], .02, (MINT, SKY, AMBER, CORAL)[i], r=.03, bevel=.006, glow=.5)
    for name, x, colour in (("good", -.3, MINT), ("bad", .3, CORAL)):
        with part(name, (x, 0, 2.38)):
            cylinder((0, 0, 0), .15, .1, "brass", bevel=.04)
            lathe([(.11, .08), (.12, .16), (.1, .25), (.055, .3), (1e-5, .315)], (0, 0, 0), colour, glow=.9)
    with part("ray", (0, 0, .5)):
        box((0, 0, 0), (.07, .9, .94), "#a9d6ff", bevel=0, glass=.9, glow=.6)


def learning() -> None:
    """New tools ride through a tester. The best go on the shelf, the rest in the basket."""
    belt(5, .92, .5, -2.8)
    with group((-1.9, 0, 0)):
        tester()
    for i, name in enumerate(("old0", "mcp", "dagster", "old1", "embed", "flutter")):
        with part(f"tool{i}", (-4.9, 0, .5), loose=True):
            tool(name)
    with group((.55, -.35, 0)):
        lathe(eased([(1e-5, 0), (.4, 0), (.54, .8), (.6, .84), (.6, .96), (.46, .96), (.34, .1), (1e-5, .1)], .05, 4), (0, 0, 0), SKY)
    with group((3.35, .15, 0)):
        box((0, .42, .06), (2.96, .16, 2.3), "#fdeccb", bevel=.06)
        for x in (-1.47, 0, 1.47):
            box((x, .1, 0), (.17, .88, 2.42), "walnut", bevel=.07)
        for z in (.02, 1.08, 2.12):
            box((0, .1, z), (3.1, .9, .17), "oak", bevel=.07)
        plant((-.95, .1, 2.28), .62, 3, "low", "milk")
        crate((.75, .1, 2.28), (.8, .5, .3), 4)
    cable([(-1.9, .9, .12), (-1.2, 1.3, .05), (0, 1.1, .05), (1.5, .8, .05)], TEAL, .05)


def scene() -> None:
    base("foundations")
    with part("career", (0, 4.2, TOP)):
        career()
    with part("board", (-3.35, .95, TOP), turn=8):
        board()
    with part("net", (.75, .35, TOP)):
        network()
    with part("study", (4.15, .7, TOP), turn=6):
        study()
    with part("learning", (0, -3.7, TOP)):
        learning()
    with part("extras", (0, 0, TOP)):
        prism(rounded(6.8, 2.7, 1.1), (.3, .2, 0), .05, "#fccbb9", flat=True, bevel=.02, rough=.7)
        prism(rounded(6.3, 2.2, .9), (.3, .2, .035), .03, "#fde0d4", flat=True, bevel=.01, rough=.7)
        plant((-5.0, -1.2, 0), 1.2, 5, "sharp", "milk")
        plant((5.35, .9, 0), .8, 8, "leafy")
        stool((-1.2, -.75, .05), .8, OCHRE)
        crate((5, -1.4, 0), (.95, .75, .5), 12)
        for i, (x, y, colour) in enumerate(((4.82, -1.4, TERRA), (5.15, -1.3, SKY), (5.0, -1.55, OCHRE))):
            ball((x, y, .42 + .06 * i), .19, colour)
        books((-1.2, -.75, .84), [("spine1", TERRA, .12), ("spine0", NAVY, .13)], 20, .6, .44)
