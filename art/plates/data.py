"""4 Data and tools: a food mill, a wall of locked drawers, three assistants on one app, and three real actions."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (AMBER, CHECK, CORAL, FERN, FOREST, LEAF, MINT, NAVY, OCHRE, PLUM, SKY, TEAL, TERRA, ball, box, cylinder, disc,
                     eased, gear, group, lathe, part, prism, ring, rounded, scaled, show, slab, soft, tube)
from art.plates.plates import base
from art.things import TOP, books, cable, crate, house, jar, mug, plant, plaque, tick, vegetable, visor

FOOD = ("#f09a62", "#fbd06a", "#f2705a", "#6cc483", "#fbb183", "#fff0d2", "#ef7f6a", "#9bdba6")
RAW = 28  # pieces that fall in
ACROSS, ROWS = 9, 7  # drawers


def hopper() -> None:
    """A big round bowl on top of a chute, full of food."""
    rng = random.Random(4)
    lathe(eased([(.2, 0), (.3, 0), (.34, .34), (1.16, .8), (1.24, 1.14), (1.06, 1.16), (.96, .84), (.2, .42)], .1, 5), (0, 0, 0), "milk", sides=52)
    ring((0, 0, .78), 1.11, .04, "brass", front=False)
    for i in range(RAW):
        a, r = i * 2.4, .16 + .62 * (i / RAW) ** .5
        with part(f"raw{i}", (r * cos(a), r * sin(a), .84 + .2 * (i % 4) - .16 * r), turn=rng.uniform(0, 360), tilt=rng.uniform(-60, 60), loose=True):
            vegetable(i % 8, 1.1)


def machine() -> None:
    """The mill has a round window where wheels turn, and 42 small lamps that show the jobs."""
    for x in (-.8, .8):
        for y in (-.45, .45):
            cylinder((x, y, 0), .16, .2, "walnut", bevel=.05)
    box((0, 0, .12), (2.56, 1.66, 2.0), "milk", bevel=.34)
    with group((-.5, -.83, 1.72)):
        visor(.84, .2, MINT, MINT, AMBER)
    ring((-.5, -.82, .86), .52, .07, "brass")
    disc((-.5, -.8, .86), .5, .035, "#d3efdc")
    for i, (x, z, r, colour) in enumerate(((-.64, .96, .27, CORAL), (-.28, .7, .2, SKY))):
        with part(f"gear{i}", (x, -.84, z)):
            prism(gear(10 if i == 0 else 8, r, .055), (0, 0, 0), .07, colour, bevel=.018)
            disc((0, -.07, 0), r * .34, .035, OCHRE)
    slab((.62, -.81, 1.04), 1.02, 1.5, .07, FOREST, r=.16, bevel=.025)
    show("jobs", (.62, -.8815, 1.6), .86, .15, r=.03, glow=.9, rough=.2)
    for r in range(7):
        with part(f"jobs{r}", (.62, -.875, 1.42 - r * .152)):
            for c in range(6):
                slab(((c - 2.5) * .142, 0, 0), .108, .108, .035, MINT, r=.04, glow=.7, bevel=.01)
    cylinder((-.55, 0, 2.08), .32, .16, OCHRE, bevel=.06)
    tube([(.8, .2, 2.05), (.8, .2, 2.5), (.35, .2, 2.62), (-.2, .2, 2.5), (-.35, .15, 2.1)], .09, TERRA)


def rack() -> None:
    """Shelves where every jar has its place, and the recipes stand in order."""
    box((0, .3, .1), (2.9, .12, 2.62), "#fdeccb", bevel=.05)
    for x in (-1.44, 1.44):
        box((x, 0, 0), (.16, .78, 2.8), "walnut", bevel=.07)
    for r in range(4):
        box((0, 0, .06 + r * .86), (3.0, .8, .13), "oak", bevel=.055)
    for r in range(3):
        for c in range(6):
            with part(f"tidy{r}{c}", (-1.1 + c * .44, -.1, .19 + r * .86)):
                if r < 2:
                    i = r * 4 + c // 2 if r == 0 else 3 + c // 2
                    jar((0, 0, 0), f"jar{i}", FOOD[i], .52, .185)
                else:
                    with group((0, 0, .29), tilt=-9):
                        slab((0, 0, 0), .4, .5, .05, "gloss", r=.07, bevel=.016)
                        show(f"recipe{c // 2}", (0, -.0515, 0), .33, .42, r=.04, rough=.5)
    with group((0, 0, 2.77)):
        box((0, 0, 0), (1.7, .5, .32), OCHRE, bevel=.09)
        for i in range(7):
            slab((-.6 + i * .2, .08, .34), .06, .32, .3, ("paper", CORAL, "paper", SKY)[i % 4], r=.03, bevel=.01)
        show("recipes", (0, -.2515, .16), .96, .19, r=.06, rough=.35)


def pipeline() -> None:
    with part("hopper", (-4.05, .05, .95)):
        hopper()
    for a in range(3):
        b = a * 2 * pi / 3 + .5
        x, y = -4.05 + .8 * cos(b), .05 + .8 * sin(b)
        tube([(x, y, 1.7), (-4.05 + 1.05 * cos(b), .05 + 1.05 * sin(b), .07)], .085, "walnut", smooth=False)
    tube([(-4.05, .05, 1.0), (-4.05, .05, .62), (-3.55, .05, .46), (-2.7, .05, .46)], .2, TERRA)
    with part("machine", (-1.6, .05, 0)):
        machine()
    prism([(x, z + .32) for x, z in rounded(3.1, .26, .125, 10)], (1.0, .28, 0), .68, "belt", bevel=.03)
    for y in (-.4, .3):
        prism([(x, z + .3) for x, z in rounded(3.2, .2, .095, 10)], (1.0, y + .05, 0), .1, "milk", bevel=.04)
    for x in (-.1, 2.1):
        cylinder((x, -.05, 0), .12, .24, "milk", bevel=.03)
    for i in range(3):
        with part(f"jar{i}", (-.35 + i * .95, -.05, .455), loose=True):
            jar((0, 0, 0), f"jar{(1, 3, 6)[i]}", FOOD[(1, 3, 6)[i]], .52, .19)
    with group((3.95, .1, 0), turn=-4):
        rack()


def cabinet() -> None:
    """Nine by seven round drawers, each with its own number and lock. One key opens one drawer."""
    wide, high = .37, .42
    w, h = ACROSS * wide, ROWS * high
    for x in (-w / 2, w / 2):
        for y in (.15, .9):
            cylinder((x, y, 0), .16, .3, "walnut", bevel=.05)
    box((0, .53, .14), (w + .52, 1.1, h + .46), "milk", bevel=.2)
    for n in range(ACROSS * ROWS):
        c, r = n % ACROSS, n // ACROSS
        with part("open" if n == 31 else f"drawer{n}", ((c - 4) * wide, -.012, .32 + (ROWS - 1 - r) * high + high / 2)):
            slab((0, 0, 0), wide - .045, high - .045, .075, (LEAF, "#b9ecd0", "#a5e0e0", "#fde3a6", "#ffcdbf")[(c + r * 2) % 5] if n != 31 else OCHRE, r=.09, bevel=.028)
            show(f"num{n}", (0, -.0765, .085), .15, .09, r=.03, rough=.35)
            disc((0, -.07, -.07), .062, .03, "milk")
            slab((0, -.1, -.075), .018, .05, .006, "ink", r=.008, bevel=0)
            if n == 31:
                box((0, .45, -.16), (wide - .07, .84, .03), "milk", bevel=0)
                for s in (-1, 1):
                    box((s * (wide / 2 - .045), .45, -.16), (.03, .84, .24), "milk", bevel=.01)
                for i in range(5):
                    with group((0, .12 + i * .14, 0), tilt=-8):
                        slab((0, 0, -.02), .25, .24, .03, ("paper", "#ffe2a4", "paper")[i % 3], r=.04, bevel=.008)
    with part("key", (0, -.1, .32 + 3 * high + high / 2 - .07), loose=True):
        with group(tilt=90):  # the shaft points into the drawer
            cylinder((0, 0, .02), .045, .5, "brass", bevel=.015, sides=20)
            cylinder((0, 0, .4), .08, .08, "brass", bevel=.03, sides=20)
        ring((0, -.74, 0), .17, .055, "brass")
        with group((0, -.74, -.2)):
            tube([(0, 0, 0), (.02, -.02, -.14)], .02, TERRA)
            slab((.03, -.02, -.34), .28, .38, .06, TERRA, r=.1, bevel=.02)
    with group((0, .36, h + .6)):
        slab((0, .1, .2), 1.94, .42, .14, OCHRE, r=.17, bevel=.045)
        show("tables", (0, -.0415, .2), 1.62, .24, r=.06)
        plant((1.35, .16, -.02), .66, 5, "low", TERRA)
        for i, (x, colour) in enumerate(((-1.58, NAVY), (-1.34, CORAL), (-1.1, FOREST))):
            box((x, .16, -.02), (.21, .6, .66 - .07 * (i % 2)), colour, bevel=.05)


def tablet(i: int) -> None:
    """One assistant on its stand."""
    colour = (FOREST, TERRA, NAVY)[i]
    with part(f"chat{i}", (0, 0, 0)):
        cylinder((0, .12, 0), .4, .09, colour, bevel=.035)
        tube([(0, .16, .05), (0, .18, .75)], .075, colour)
        with group((0, 0, 1.12), tilt=-10):
            slab((0, .1, 0), 1.32, 1.7, .14, colour, r=.22, bevel=.05)
            show(f"chat{i}", (0, -.0415, 0), 1.14, 1.52, r=.15, glow=.7, rough=.2)
            for j, (name, x, z) in enumerate(((f"ask{i}", .1, .28), (f"answer{i}", -.1, -.14))):
                with part(f"message{j}", (x, -.045, z)):
                    slab((0, 0, 0), .88, .35, .05, "gloss", r=.13, bevel=.016)
                    show(name, (0, -.0515, 0), .8, .28, r=.08, glow=.6)


def assistants() -> None:
    """Three assistants, one plug each, 46 keys, and the app at the other end."""
    prism(rounded(4.6, 2.2, .34), (0, -.05, 0), .25, "milk", flat=True, bevel=.09)
    for i in range(3):
        colour = (FOREST, TERRA, NAVY)[i]
        with group(((i - 1) * 1.55, 1.75, 0), turn=(8, 0, -8)[i]):
            tablet(i)
        cable([((i - 1) * 1.55, 1.8, .06), ((i - 1) * 1.55 + .2, 1.5, .08), ((i - 1) * 1.55, 1.32, .15), ((i - 1) * 1.55, 1.12, .14)], colour, .055)
        with part(f"plug{i}", ((i - 1) * 1.55, .98, .13)):
            soft((0, .07, -.1), (.36, .34, .24), colour, 3.2, 20)
            box((0, -.14, -.05), (.2, .12, .1), "brass", bevel=.03)
        ring(((i - 1) * 1.55, 1.045, .125), .16, .025, AMBER, glow=.9)
    for n in range(46):
        row = n // 12
        many = 12 if row < 3 else 10
        with part(f"tool{n}", ((n % 12 - (many - 1) / 2) * .345, .66 - row * .4, .24)):
            box((0, 0, 0), (.31, .355, .13), ("gloss", "#d5f1de", "gloss", "#fdebc2", "gloss", "#ffdcd2", "gloss", "#d3e6fb")[(n * 3 + row) % 8], bevel=.045)
            show(f"cap{(n * 5 + row) % 11}", (0, 0, .1315), .24, .21, r=.05, flat=True, glow=.12, rough=.4)
    plaque("tools", (1.35, -1.13, .125), .74, .15)
    with part("app", (0, -1.95, 0)):
        cylinder((0, 0, 0), 1.0, .14, "#8fdaa5", bevel=.055)
        with group((0, .12, .13)):
            house(.58, TERRA)
        for x, y, r in ((-.7, -.25, .16), (.72, -.2, .17), (.78, .14, .12)):
            ball((x, y, .12 + r * .8), r, FERN)
    for x in (-.5, 0, .5):
        tube([(x * .8, -1.08, .12), (x, -1.22, .05), (x * .6, -1.4, .08)], .035, AMBER, glow=.9)


def padlock() -> None:
    """A round golden lock, as tall as a chair. Part of it: the shackle."""
    with part("shackle", (-.36, 0, .98), loose=True):
        tube([(0, 0, -.3), (0, 0, .28), (.1, 0, .56), (.36, 0, .7), (.62, 0, .56), (.72, 0, .28), (.72, 0, -.02)], .105, "milk")
    soft((0, 0, 0), (1.36, .68, 1.1), "brass", 3.6, 40)
    disc((0, -.325, .6), .13, .04, "#8a5c28")
    slab((0, -.335, .45), .1, .25, .03, "#8a5c28", r=.04, bevel=.006)


def actions() -> None:
    """Sign in, pay, tell someone."""
    with group((-3.7, 0, 0)):
        prism(rounded(2.7, 1.4, .5), (0, 0, 0), .13, "milk", flat=True, bevel=.05)
        with group((-.62, .1, .12), turn=6):
            slab((0, .16, .84), 1.2, 1.44, .14, FOREST, r=.18, bevel=.05)
            show("signin", (0, .0185, .84), 1.03, 1.25, r=.13, glow=.85, rough=.2)
            soft((0, .12, -.02), (.6, .46, .2), "milk", 3.4, 20)
        with part("lock", (.62, -.05, .12)):
            padlock()
        with part("signin", (.62, -.42, .5), loose=True):
            with group(tilt=90):
                cylinder((0, 0, -.02), .055, .6, CORAL, bevel=.02, sides=20)
            box((.08, -.02, -.05), (.15, .1, .09), CORAL, bevel=.03)
            ring((0, -.84, 0), .22, .07, CORAL)
    with group((.05, .1, 0)):
        prism(rounded(2.5, 1.3, .5), (0, 0, 0), .13, "milk", flat=True, bevel=.05)
        with group((-.35, .18, .12)):
            soft((0, .05, -.03), (1.1, .6, .2), TEAL, 3.6, 24)
            with group((0, 0, .98), tilt=-7):
                slab((0, .1, 0), 1.48, 1.86, .12, TEAL, r=.2, bevel=.045)
                show("qr", (0, -.0215, 0), 1.3, 1.66, r=.13, rough=.25)
                with part("scan", (0, -.05, .05)):
                    tube([(-.56, 0, 0), (.56, 0, 0)], .025, MINT, smooth=False, glow=1.8)
        with group((.8, .02, .12), turn=-8):
            box((0, 0, 0), (.66, .44, .96), TERRA, bevel=.12)
            with group((0, -.22, .68)):
                visor(.5, .32, MINT)
            for i in range(9):
                slab(((i % 3 - 1) * .16, -.215, .17 + i // 3 * .11), .11, .07, .025, "milk", r=.03, bevel=.008)
            with part("paid", (0, -.3, 1.2)):
                tick(1.15)
        for i, (x, y, n) in enumerate(((.38, -.46, 3), (-1.0, -.3, 2))):
            for j in range(n):
                cylinder((x + .015 * (j % 2), y, .12 + j * .062), .14, .058, "brass", bevel=.022, sides=28)
    with group((3.75, 0, 0), turn=-4):
        prism(rounded(2.4, 1.3, .5), (0, 0, 0), .13, "milk", flat=True, bevel=.05)
        with group((-.35, .22, .12)):
            soft((0, .05, -.03), (.8, .58, .2), PLUM, 3.6, 22)
            with group((0, 0, 1.13), tilt=-9):
                slab((0, .07, 0), 1.12, 2.1, .14, PLUM, r=.23, bevel=.05)
                show("phonechat", (0, -.0715, 0), .95, 1.92, r=.17, glow=.65, rough=.15)
        with part("message", (.42, -.42, 1.06)):
            slab((0, 0, 0), 1.42, .8, .12, "#d2f5d6", r=.2, bevel=.042)
            soft((-.5, -.07, -.56), (.26, .1, .3), "#d2f5d6", 2.4, 16)
            show("sent", (0, -.1215, 0), 1.24, .66, r=.1, glow=.35)
            for i in range(2):
                with part(f"tick{i}", (.36 + i * .11, -.125, -.22)):
                    prism(scaled(CHECK, .2), (0, 0, 0), .035, "#4f9be8", bevel=.008, glow=.3)


def scene() -> None:
    base("data")
    with part("pipeline", (0, 4.1, TOP)):
        pipeline()
    with part("cabinet", (-3.35, .75, TOP), turn=5):
        cabinet()
    with part("assistants", (2.75, .15, TOP)):
        assistants()
    with part("actions", (0, -4.35, TOP)):
        actions()
    with part("extras", (0, 0, TOP)):
        prism(rounded(4.4, 2.3, .9), (-3.2, -1.35, 0), .05, "#fff3d8", flat=True, bevel=.02, rough=.7)
        prism(rounded(3.9, 1.8, .7), (-3.2, -1.35, .035), .03, "#fbd3c2", flat=True, bevel=.01, rough=.7)
        with group((-4.6, -1.5, .05), turn=12):
            lathe(eased([(1e-5, 0), (.44, 0), (.48, .56), (1e-5, .58)], .14, 6), (0, 0, 0), SKY, sides=40)
            mug((.1, -.1, .58), OCHRE)
        books((-1.6, -1.75, .06), [("num7", NAVY, .16), ("num3", OCHRE, .14), ("num9", TERRA, .15)], 18, .8, .58)
        plant((-.55, -1.95, 0), .9, 31, "leafy", "milk")
        plant((5.25, -2.5, 0), .9, 32, "low", OCHRE)
        crate((-5.0, 2.55, 0), (1.0, .72, .42), 6)
        for i, (x, y) in enumerate(((-5.25, 2.5), (-5.0, 2.68), (-4.78, 2.45), (-5.1, 2.35))):
            with group((x, y, .44), turn=i * 50, tilt=30 * (i % 2)):
                vegetable((0, 5, 3, 0)[i], 1)
