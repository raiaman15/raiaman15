"""1 Foundations: a career in stone steps, a small laboratory for models, and a bench where new tools are tested."""
from __future__ import annotations

import random
from math import radians

from art.kit import (AMBER, CORAL, FOREST, GLOW, INK, MINT, NAVY, OCHRE, SKY, TERRA, ball, box, cylinder, disc, eased, group, lathe,
                     part, prism, ring, rounded, show, soft, tube)
from art.person import person
from art.things import TOP, books, cable, crate, lamp, laptop, monitor, mug, plant, plaque, plate, stool

WIDE, DEEP, RISE = 1.78, 2.5, .4  # of one step
NET = (3, 5, 5, 2)  # nodes in each layer of the small network


def backpack() -> None:
    soft((0, 0, 0), (.62, .4, .82), TERRA, 4.5, 20, rough=.85, tex="linen")
    soft((0, -.2, .06), (.46, .16, .38), "#b3512f", 4.5, 16, rough=.85, tex="linen")
    box((0, -.285, .34), (.34, .012, .02), "brass", bevel=0)
    tube([(-.08, 0, .8), (0, 0, .92), (.08, 0, .8)], .02, "leather")
    for x in (-.2, .2):
        tube([(x, .18, .74), (x * 1.3, .3, .45), (x, .2, .1)], .03, "leather")


def tower() -> None:
    """An office block with lit windows."""
    box((0, 0, 0), (1.1, .95, .06), "slate", bevel=.02)
    for x, w, d, h in ((-.16, .62, .62, 1.35), (.32, .4, .5, .92)):
        box((x, 0, .06), (w, d, h), "#1d2940", bevel=.015, rough=.2)
        show("tower", (x, -d / 2 - .004, .06 + h / 2), w - .05, h - .06, glow=.8, rough=.12)
        with group((x + w / 2, 0, 0), turn=90):
            show("tower", (0, -.004, .06 + h / 2), d - .05, h - .06, glow=.8, rough=.12)
        box((x, 0, .06 + h), (w + .04, d + .04, .05), "steel", bevel=.01)
    box((-.2, .05, 1.46), (.2, .2, .1), "dark steel", bevel=.01)
    cylinder((-.05, -.1, 1.46), .012, .38, "steel", bevel=0)


def solar() -> None:
    for x in (-.36, .36):
        for s in (-.2, .2):
            tube([(x + s, .22, 0), (x + s, .22, .62)], .02, "steel", smooth=False)
            tube([(x + s, -.24, 0), (x + s, -.24, .24)], .02, "steel", smooth=False)
        with group((x, 0, .44), tilt=38):
            box((0, 0, 0), (.68, .74, .035), "steel", bevel=.008)
            show("solar", (0, 0, .037), .64, .7, flat=True, rough=.08)
    soft((.0, -.42, 0), (.3, .16, .3), "shell", 6, 16)
    disc((0, -.5, .2), .035, .01, MINT, glow=2)


def tablet() -> None:
    with group((0, .05, .05), tilt=-16):
        prism(rounded(1.15, .84, .07), (0, .02, .42), .05, "graphite", bevel=.015)
        show("lesson", (0, -.0315, .42), 1.05, .74, r=.02, glow=.9, rough=.12)
    box((0, .12, 0), (.6, .4, .05), "walnut", bevel=.015)
    with group((.42, -.3, 0), turn=16):
        cylinder((0, 0, 0), .15, .14, INK, bevel=.02)
        with group((0, 0, .15), turn=45):
            box((0, 0, 0), (.46, .46, .03), INK, bevel=.008)
        tube([(0, 0, .185), (.2, -.06, .18), (.24, -.08, .02)], .009, "brass")
        ball((.24, -.08, .02), .025, "brass")


def analytics() -> None:
    for i, colour in enumerate((NAVY, SKY, OCHRE)):
        cylinder((-.36, .02, i * .23), .27, .2, colour, bevel=.03, rough=.3)
        ring((-.36, .02, i * .23 + .1), .272, .008, "steel", front=False)
    with group((.3, .02, 0)):
        monitor("bars", .86, .62, glow=.9)


def desk() -> None:
    """The desk of today's job."""
    box((0, .05, .72), (1.5, .62, .05), "walnut", bevel=.015)
    for x in (-.68, .68):
        box((x, .05, 0), (.05, .54, .72), "dark steel", bevel=.01)
    with group((-.05, .16, .77), scale=.78):
        monitor("desk", 1.3, .84)
    box((-.05, -.13, .77), (.5, .17, .018), "shell", bevel=.006)
    mug((.55, -.1, .77), TERRA)


def career() -> None:
    """One stone for each place. Each step stands higher than the last, and he stands on the top one."""
    things = (backpack, tower, solar, tablet, analytics, desk)
    for i, make in enumerate(things):
        high = .5 + RISE * i
        with part(f"stone{i}", (-4.62 + i * 1.82, 0, 0)):
            box((0, 0, 0), (WIDE, DEEP, high - .07), ("#6b6e79", "#777a83")[i % 2], bevel=.03, tex="slate", rough=.6)
            box((0, 0, high - .07), (WIDE + .03, DEEP + .05, .08), "limestone", bevel=.02)
            box((0, -DEEP / 2 - .022, high - .105), (WIDE, .012, .022), GLOW, bevel=0, glow=1.6)
            plaque(f"step{i}", (0, -DEEP / 2 - .001, max(.24, high * .5)), .98, .39)
            with group((0 if i != 0 else -.28, -.25 if i < 5 else .55, high + .01)):
                make()
            if i == 0:
                with group((.42, -.3, high + .01), turn=-14):
                    laptop("code", .82)
            if i == 5:
                with part("me", (.1, -.42, high + .01), turn=24):
                    person()


def board() -> None:
    """Points scatter over a screen and a line learns to follow them."""
    for x in (-1.5, 1.5):
        box((x, .12, 0), (.09, .09, 2.2), "brass", bevel=.015)
        box((x, .12, 0), (.16, .9, .07), "graphite", bevel=.02)
    prism(rounded(3.7, 2.36, .08), (0, .06, 1.72), .12, "walnut", bevel=.025)
    show("chart", (0, -.063, 1.72), 3.5, 2.18, r=.03, glow=.9, rough=.15)
    rng = random.Random(4)
    for i in range(22):
        x = -1.15 + i * .122
        with part(f"point{i}", (x, -.1, .98 + (x + 1.2) * .5 + .12 * (x + 1.2) ** 2 * .6 + rng.uniform(-.2, .2))):
            ball((0, 0, 0), .058, (AMBER, SKY, CORAL)[i % 3], glow=.5, rough=.25)
    with part("fit", (-1.2, -.14, .93)):
        tube([(0, 0, 0), (.6, 0, .34), (1.2, 0, .7), (1.9, 0, 1.17), (2.55, 0, 1.68)], .026, MINT, glow=2)


def network() -> None:
    """A small neural network of glass bulbs that light up from left to right."""
    prism(rounded(3.5, 1.15, .12), (0, 0, 0), .16, "walnut", flat=True, bevel=.03)
    box((0, -.578, .05), (3.1, .01, .03), "brass", bevel=0)
    places = [[(-1.32 + c * .88, .16 * (-1) ** r, .62 + (r - (n - 1) / 2) * .5 + .98) for r in range(n)] for c, n in enumerate(NET)]
    for left, right in zip(places, places[1:]):
        for a in left:
            for b in right:
                tube([a, b], .011, "#cfd6e6", smooth=False, glow=.25)
    for c, column in enumerate(places):
        for y in (-.16, .16):
            tube([(column[0][0], y, .12), (column[0][0], y, column[-1][2] + .22)], .018, "brass", smooth=False)
        for r, at in enumerate(column):
            ball(at, .2, "glass", sides=22)
            cylinder((at[0], at[1], at[2] - .19), .06, .05, "brass", bevel=.01)
            with part(f"node{c}{r}", at):
                ball((0, 0, 0), .115, (SKY, AMBER, AMBER, MINT)[c], glow=1.2, sides=16)


def study() -> None:
    """A low cabinet with books, two degrees and a lamp."""
    box((0, 0, .1), (2.5, .95, .95), "walnut", bevel=.03)
    for x in (-.62, .62):
        for z in (.18, .6):
            box((x, -.48, z), (1.16, .03, .38), "oak", bevel=.012)
            cylinder((x, -.5, z + .19), .025, .05, "brass", bevel=.008).rotation_euler = (radians(90), 0, 0)
    for x in (-1.1, 1.1):
        for y in (-.35, .35):
            cylinder((x, y, 0), .04, .12, "brass", bevel=0)
    books((-.62, -.02, 1.06), [("spine0", "#2f4a72", .17), ("spine2", FOREST, .15), ("spine1", "#a5492f", .13), ("spine4", "#4b3f63", .14), ("spine3", "#c9912f", .12)], wide=.98)
    for i, (name, x) in enumerate((("degree", .3), ("diploma", .92))):
        with group((x, .16 - i * .1, 1.05), turn=-6 + i * 14, tilt=-10):
            box((0, .03, 0), (.66, .05, .84), "walnut", bevel=.015)
            show(name, (0, .003, .42), .56, .73, rough=.25)
    lamp((-1.08, .2, 1.05), turn=28, k=.62)


def tool(name: str) -> None:
    """A cartridge with a sign on its front and its top."""
    colour = {"mcp": NAVY, "dagster": "#6f5a8f", "embed": FOREST, "flutter": "#2f7f8c"}.get(name, "#8a8478")
    box((0, 0, 0), (.62, .62, .62), colour, bevel=.07, rough=.35)
    show(name, (0, -.3115, .31), .5, .5, r=.05, rough=.35)
    show(name, (0, 0, .6215), .5, .5, r=.05, flat=True, rough=.35)
    with group(turn=90):
        for z in (.18, .26, .34, .42):
            box((0, -.312, z), (.36, .01, .03), "dark steel", bevel=0)


def learning() -> None:
    """New tools ride through a tester. The best go on the shelf, the rest in the bin."""
    for x in (-5, -2.9, -.6):
        for y in (-.42, .42):
            box((x, y, 0), (.09, .09, .4), "dark steel", bevel=.015)
    box((-2.8, 0, .36), (4.9, 1.12, .12), "dark steel", bevel=.025)
    box((-2.8, 0, .47), (4.8, .82, .03), "rubber", bevel=.01)
    for i in range(24):
        box((-5.08 + i * .2, 0, .5), (.02, .8, .008), "#3d424d", bevel=0)
    for y in (-.5, .5):
        box((-2.8, y, .46), (4.9, .07, .1), "steel", bevel=.015)
    for x in (-5.22, -.38):
        cylinder((x, .42, .42), .09, .84, "steel", bevel=.01).rotation_euler = (radians(90), 0, 0)
    for y in (-.72, .72):
        soft((-1.9, y, 0), (.95, .34, 1.72), "gloss", 7, 24)
    soft((-1.9, 0, 1.5), (1.1, 1.8, .52), "gloss", 6, 28)
    box((-1.9, -.9, .62), (.6, .012, .72), "black glass", bevel=0)
    for i in range(6):
        box((-1.9 - .2 + .02 * i, -.908, .74 + i * .09), (.16 + .04 * ((i * 5) % 4), .006, .03), (MINT, SKY)[i % 2], bevel=0, glow=1.2)
    for name, y, colour in (("good", -.3, MINT), ("bad", .1, CORAL)):
        with part(name, (-1.42, y, 1.92)):
            cylinder((0, 0, 0), .1, .05, "steel", bevel=.01)
            lathe(eased([(1e-5, .22), (.085, .2), (.085, .05), (1e-5, .05)][::-1], .05, 3), (0, 0, 0), colour, glow=1.4)
    with part("ray", (-1.9, 0, .5)):
        box((0, 0, 0), (.05, .9, 1.02), "#8ec5ff", bevel=0, glass=.9, glow=.7)
    for i, name in enumerate(("old0", "mcp", "dagster", "old1", "embed", "flutter")):
        with part(f"tool{i}", (-4.9, 0, .5), loose=True):
            tool(name)
    with group((.55, -.35, 0)):
        lathe(eased([(1e-5, 0), (.36, 0), (.5, .86), (.47, .86), (.34, .05), (1e-5, .05)], .02, 2), (0, 0, 0), "dark steel")
        ring((0, 0, .86), .485, .022, "brass", front=False)
    with group((3.35, .15, 0)):
        for x in (-1.42, 0, 1.42):
            box((x, .1, 0), (.07, .86, 2.55), "walnut", bevel=.012)
        for z in (.12, 1.18, 2.2):
            box((0, .1, z), (2.9, .84, .07), "oak", bevel=.012)
        box((0, .5, .1), (2.86, .04, 2.4), "ebony", bevel=0)
        for x in (-.71, .71):
            for z in (1.18, 2.2):
                box((x, -.325, z + .02), (.6, .012, .03), GLOW, bevel=0, glow=1.3)
        plant((-.95, .1, 2.27), .62, 3, "low", "#d9d3c6")
        crate((.75, .1, 2.27), (.8, .5, .3), 4)
    cable([(-1.9, .9, .1), (-1.2, 1.3, .03), (0, 1.1, .03), (1.6, .9, .03)])


def scene() -> None:
    plate("Foundations", "1", "slate", "#6a6e7b", tex="slate", rough=.6)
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
        prism(rounded(6.6, 2.5, .1), (.3, .2, 0), .025, "#b56a4b", flat=True, bevel=0, tex="linen", rough=.95)
        prism(rounded(6.3, 2.2, .06), (.3, .2, .02), .012, "#d8c3a4", flat=True, bevel=0, tex="linen", rough=.95)
        plant((-5.1, -1.2, 0), 1.25, 5, "sharp", "#d9d3c6")
        plant((2.55, 1.75, 0), 1.05, 8, "leafy")
        stool((-1.2, -.75, .03), .8)
        crate((5, -1.35, 0), (.9, .7, .55), 12)
        books((-1.2, -.75, .83), [("spine1", "#a5492f", .12), ("spine0", "#2f4a72", .14)], 20, .7, .5)


