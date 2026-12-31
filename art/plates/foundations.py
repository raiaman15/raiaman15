"""1 Foundations: a career in stone steps, a model that learns, and new tools under test."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (BLUE, BOLT, CREAM, GLOW, GREEN, INK, LEAF, PAPER, PLUM, RED, SLATE, STEEL, WHITE, YELLOW, ball, box,
                     cylinder, disc, group, part, prism, ring, scaled, slab, text, tube)
from art.things import TOP, maker, plate

STEPS = (("Infosys", "2017", "#c9cde0"), ("Prescinto", "2020", CREAM), ("MontBit", "2020", "#a9d4fb"),
         ("Oostelijke", "2021", "#d3efdc"), ("Acquia", "2022", "#f5a08f"))
NET = (3, 4, 4, 2)  # nodes in each layer of the small network


def career() -> None:
    """One stone for each employer. Each step stands higher than the last."""
    for i, (name, year, colour) in enumerate(STEPS):
        high = .75 + .52 * i
        with part(f"stone{i}", (-4.3 + i * 2.06, 0, 0)):
            box((0, 0, 0), (2, 2.4, high), colour, bevel=.09)
            box((0, 0, 0), (2.02, 2.42, .16), SLATE, bevel=.04)
            text(name, (0, -1.21, high - .3), .38, INK)
            if i:
                text(year, (0, -1.21, high - .72), .26, SLATE)
    with part("me", (-4.3, 0, .75), turn=12):
        maker()


def board() -> None:
    """Points scatter over the board and a line learns to follow them."""
    slab((0, 0, 2), 4.5, 3.1, .22, INK, r=.2, bevel=.06)
    for x in (-1.7, 1.7):
        box((x, .1, 0), (.2, .8, .6), STEEL)
    for a, b in (((-1.95, .75), (-1.95, 3.25)), ((-1.95, .75), (1.95, .75))):
        tube([(a[0], -.26, a[1]), (b[0], -.26, b[1])], .03, STEEL, smooth=False)
    rng = random.Random(4)
    for i in range(18):
        x = -1.7 + i * .2
        with part(f"point{i}", (x, -.24, 1.05 + (x + 1.7) * .52 + rng.uniform(-.34, .34))):
            disc((0, 0, 0), .095, .08, (YELLOW, "#8db9f3", "#f0917f")[i % 3], glow=.5)
    with part("fit", (-1.8, -.36, 1.02)):
        tube([(0, 0, 0), (3.6, 0, 1.85)], .05, GLOW, smooth=False, glow=1.6)


def network() -> None:
    """A small neural network that lights up from left to right."""
    slab((0, 0, 0), 4.5, 1.5, .18, INK, r=.3, flat=True)
    places = [[(-1.65 + c * 1.1, 0, 1.55 + (r - (n - 1) / 2) * .66) for r in range(n)] for c, n in enumerate(NET)]
    for left, right in zip(places, places[1:]):
        for a in left:
            for b in right:
                tube([a, b], .018, "#c9cde0", smooth=False)
    for c, column in enumerate(places):
        tube([(column[0][0], 0, .1), column[-1]], .035, STEEL, smooth=False)
        for r, at in enumerate(column):
            with part(f"node{c}{r}", at):
                ball((0, 0, 0), .23, (BLUE, YELLOW, YELLOW, LEAF)[c], glow=.55)


def tool(kind: int) -> None:
    if kind == 0:
        box((0, 0, 0), (.62, .62, .62), YELLOW, bevel=.08)
        prism(scaled(BOLT, .4), (0, -.31, .31), .05, INK, bevel=.01)
    elif kind == 1:
        for z in (0, .22, .44):
            cylinder((0, 0, z), .34, .18, GREEN, bevel=.04)
    elif kind == 2:
        teeth = [((.4 if i % 4 < 2 else .3) * cos(pi * i / 16), (.4 if i % 4 < 2 else .3) * sin(pi * i / 16)) for i in range(32)]
        prism(teeth, (0, .12, .4), .24, RED, bevel=.02)
        disc((0, -.12, .4), .13, .04, INK)
    elif kind == 3:
        cylinder((0, 0, 0), .36, .6, BLUE, sides=6, bevel=.05)
        ball((0, 0, .62), .16, WHITE)
    elif kind == 4:
        ring((0, 0, .36), .27, .1, PLUM)
    else:
        cylinder((0, 0, 0), .38, .66, "#e9873a", top=.05, bevel=.03)


def learning() -> None:
    """New tools ride through a tester. The best go on the shelf, the rest in the bin."""
    box((-2.3, 0, 0), (5.7, 1.3, .42), INK, bevel=.12)
    for i in range(18):
        cylinder((-4.9 + i * .305, 0, .38), .1, .08, STEEL, sides=16, bevel=.01)
    for y in (-.9, .9):
        box((-1.6, y, 0), (.6, .3, 2), WHITE, bevel=.08)
    box((-1.6, 0, 1.9), (.86, 2.2, .5), WHITE, bevel=.12)
    for name, y, colour in (("good", -.42, GLOW), ("bad", .1, "#ff6a55")):
        with part(name, (-1.16, y, 2.15)):
            ball((0, 0, 0), .15, colour, glow=1.5)
    with part("ray", (-1.6, 0, .5)):
        box((0, 0, 0), (.1, 1.4, 1.4), "#8ec5ff", bevel=0, glass=.9, glow=.6)
    for i in range(6):
        with part(f"tool{i}", (-4.9, 0, .46), loose=True):
            tool(i)
    with group((1.35, -.5, 0)):
        cylinder((0, 0, 0), .44, .8, SLATE, top=.58, bevel=.04)
        cylinder((0, 0, .72), .5, .1, INK, top=.52, bevel=.02)
    with group((3.75, .1, 0)):
        box((0, .3, 0), (2.9, .16, 2.75), WHITE, bevel=.05)
        for x in (-1.4, 1.4):
            box((x, -.1, 0), (.14, .95, 2.75), WHITE, bevel=.04)
        for z in (.12, 1.28, 2.62):
            box((0, -.1, z), (2.9, .95, .12), PAPER, bevel=.03)


def scene() -> None:
    plate(SLATE, "#8186ab")
    with part("career", (0, 4, TOP)):
        career()
    with part("board", (-3.1, .35, TOP)):
        board()
    with part("net", (2.5, .1, TOP)):
        network()
        tube([(-3.45, .1, .1), (-2.8, -.2, .1), (-2.2, 0, .1)], .08, YELLOW)
    with part("learning", (0, -3.9, TOP)):
        learning()
