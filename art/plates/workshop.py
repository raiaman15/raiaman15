"""2 Workshop: a brief, one shared context, a crew of agents, a check and a yes."""
from __future__ import annotations

from math import cos, radians, sin

from art.kit import (CHECK, CREAM, GLOW, GREEN, INK, LEAF, PAPER, RED, STEEL, WHITE, WOOD, YELLOW, ball, box, cylinder,
                     disc, group, part, prism, ring, scaled, slab, tube)
from art.things import TOP, lines, maker, plate, robot

BLUEPRINT = [  # strokes of the drawing on the brief: a home seen from the front
    [(-1.1, -.75), (-1.1, .25)], [(-1.1, .25), (-.3, .85)], [(-.3, .85), (.5, .25)], [(.5, .25), (.5, -.75)],
    [(.5, -.75), (-1.1, -.75)], [(-.5, -.75), (-.5, -.1), (-.1, -.1), (-.1, -.75)], [(.85, .6), (1.5, .6)],
    [(.85, .25), (1.35, .25)], [(.85, -.1), (1.5, -.1)],
]
FACTS, SEATS = 5, ((-2.05, -1.5, -30), (.2, -2.1, 5), (2.2, -1.2, 40))
CREW = ((-1.9, -1.35, -28), (.3, -1.95, 0), (2.2, -.9, 32))


def brief() -> None:
    """A drawing table. The blueprint unrolls and the drawing appears."""
    for x in (-1.75, 1.75):
        for y in (-1, 1):
            cylinder((x, y, 0), .1, 1.05, WHITE)
    box((0, 0, 1), (4.1, 2.7, .16), WOOD, bevel=.06)
    with part("sheet", (-1.8, 0, 1.17)):
        box((1.8, 0, 0), (3.6, 2.2, .03), "#3a6fc4", bevel=.01)
        for y in (-1.02, 1.02):
            box((1.8, y, .02), (3.5, .03, .02), "#a9d4fb", bevel=0)
    for i, points in enumerate(BLUEPRINT):
        x, y = points[0]
        with part(f"stroke{i}", (x, y, 1.215)):
            tube([(u - x, v - y, 0) for u, v in points], .035, WHITE, smooth=False)
    with part("roll", (-1.75, 0, 1.33)):
        with group((0, 1.12, 0), tilt=90):
            cylinder((0, 0, 0), .16, 2.24, "#5a8bdb", bevel=.02)
            cylinder((0, 0, -.01), .09, 2.26, WHITE, bevel=0)
    cylinder((1.75, .95, 1.16), .16, .34, WHITE, bevel=.03)
    for a, colour in ((-12, RED), (4, YELLOW), (16, GREEN)):
        with group((1.75, .95, 1.3), lean=a):
            cylinder((0, 0, 0), .035, .55, colour)


def terminal(colour: str) -> None:
    """A small robot at its own screen."""
    cylinder((0, 0, 0), .85, .08, "#c9422e", bevel=.03)
    robot((0, .28, .08), colour, k=.78)
    box((0, -.45, .08), (.8, .3, .3), WHITE, bevel=.05)
    with group((0, -.5, .4), tilt=16):
        slab((0, 0, .22), .72, .46, .05, INK, r=.06)
        with part("screen", (0, -.06, .22)):
            slab((0, 0, 0), .6, .34, .02, GLOW, r=.04, bevel=0, glow=.5)


def context() -> None:
    """One core holds the facts of a project and hands every agent the same ones."""
    cylinder((0, 1, 0), 1.35, .24, INK, sides=6, bevel=.07)
    cylinder((0, 1, .22), 1.05, .16, STEEL, sides=6, bevel=.04)
    with part("core", (0, 1, 1.75)):
        for i in range(4):
            with part(f"slice{i}", (0, 0, -.82 + i * .42)):
                cylinder((0, 0, 0), .78, .34, (YELLOW, "#ffd573", YELLOW, "#ffd573")[i], sides=6, bevel=.06, glow=.35)
    with part("orbit", (0, 1, 1.8)):
        for i in range(FACTS):
            a = radians(72 * i)
            with part(f"fact{i}", (1.6 * cos(a), 1.6 * sin(a), .24 * (i % 2) - .1), turn=20 - i * 9):
                slab((0, 0, 0), .56, .7, .06, WHITE, r=.07)
                lines(-.19, -.06, .18, [.38, .28, .34], (RED, GREEN, "#4a86dc", YELLOW, INK)[i], .15)
    for i, (x, y, turn) in enumerate(SEATS):
        tube([(0, .6, .16), (x * .5, y * .4, .06), (x, y + .3, .06)], .07, CREAM, glow=.6)
        with part(f"seat{i}", (x, y, 0), turn=turn):
            terminal(("#ffd2c8", WHITE, "#ffd2c8")[i])
        with part(f"page{i}", (0, 1, 1.7), loose=True):
            slab((0, 0, 0), .5, .62, .06, WHITE, r=.06)
            lines(-.17, -.06, .14, [.34, .24, .3], RED, .14)


def crew() -> None:
    """One agent plans. Three others build their pieces side by side."""
    slab((0, 1.6, 2.35), 4.6, 2.6, .2, INK, r=.2, bevel=.06)
    for x in (-1.8, 1.8):
        box((x, 1.65, 0), (.18, .45, 1.2), STEEL)
    for col in range(3):
        x = -1.45 + col * 1.45
        slab((x, 1.4, 3.35), 1.25, .2, .05, (RED, YELLOW, LEAF)[col], r=.08)
        for row in range(3):
            with part(f"task{col}{row}", (x, 1.4, 2.88 - row * .54)):
                slab((0, 0, 0), 1.25, .44, .08, ("#f9d2ca", CREAM, "#d3efdc")[col], r=.08)
                lines(-.5, -.08, .07, [.62, .44], WHITE, .16)
                with part("tick", (.42, -.08, 0)):
                    disc((0, 0, 0), .15, .05, GREEN)
                    prism(scaled(CHECK, .22), (0, -.05, -.01), .04, WHITE, bevel=0)
    with part("planner", (0, .35, 0)):
        cylinder((0, 0, 0), .95, .22, WHITE, bevel=.05)
        robot((0, 0, .22), WHITE, k=1.18, eyes=YELLOW)
    for i, (x, y, turn) in enumerate(CREW):
        with part(f"worker{i}", (x, y, 0), turn=turn):
            cylinder((0, 0, 0), 1.02, .1, "#c9422e", bevel=.03)
            robot((0, .4, .1), "#ffd2c8", k=.9)
            box((0, -.5, .1), (1.15, .62, .42), WHITE, bevel=.06)
        for j in range(4):
            colour = ((RED, "#f0917f"), (YELLOW, "#ffd573"), ("#4a86dc", "#8db9f3"))[i][j % 2]
            a = radians(turn)
            with part(f"piece{i}{j}", (x + .5 * sin(a), y - .5 * cos(a), .52 + j * .24), turn=turn, loose=True):
                box((0, 0, 0), (.62 - j * .04, .42, .22), colour, bevel=.04)


def checker() -> None:
    robot((0, 0, 0), INK, k=1.2, eyes=YELLOW)
    with part("lens", (.72, -.8, .7), turn=-10, tilt=-8):
        ring((0, 0, .75), .48, .085, YELLOW)
        disc((0, .03, .75), .44, .04, "#dff0ff", glass=.9, rough=.05)
        cylinder((0, 0, -.35), .085, .62, INK)


def product(good: bool) -> None:
    """A finished part: a small screen on a block. The faulty one is cracked."""
    box((0, 0, 0), (.86, .8, .72), WHITE if good else "#f5b3a6", bevel=.09)
    slab((0, -.4, .4), .6, .36, .04, LEAF if good else RED, r=.06)
    if good:
        prism(scaled(CHECK, .3), (0, -.44, .39), .04, WHITE, bevel=0)
    else:
        tube([(-.3, -.43, .7), (-.12, -.45, .52), (-.2, -.45, .4), (.08, -.45, .22), (0, -.43, .06)], .025, INK, smooth=False)


def gate() -> None:
    """A second agent tests each part. A person gives the final yes."""
    box((-.3, .2, 0), (5.4, 1.2, .4), INK, bevel=.12)
    for i in range(17):
        cylinder((-2.75 + i * .31, .2, .36), .1, .08, STEEL, sides=16, bevel=.01)
    with part("checker", (-1.5, 1.45, 0)):
        checker()
    for y in (-.62, 1.02):
        box((1.1, y, 0), (.34, .3, 1.15), WHITE, bevel=.07)
    with part("bar", (1.1, -.62, 1)):
        for i in range(5):
            box((0, .2 + i * .36, 0), (.14, .36, .2), RED if i % 2 else WHITE, bevel=.03)
    ball((1.1, 1.02, 1.26), .14, YELLOW, glow=1)
    for good, name, x in ((False, "faulty", -2.5), (True, "good", -.3)):
        with part(name, (x, .2, .44), loose=True):
            product(good)
    with group((2, 1.5, 0)):
        box((0, 0, 0), (1, .8, .72), WHITE, bevel=.12)
        cylinder((0, 0, .7), .34, .08, STEEL)
        with part("yes", (0, 0, .77)):
            cylinder((0, 0, 0), .27, .18, LEAF, bevel=.06, glow=.6)


def scene() -> None:
    plate(RED, "#ee7f6c")
    with part("brief", (-3.05, -3.1, TOP)):
        brief()
        with group((2.5, -1.8, 0)):
            box((0, 0, 0), (.9, .7, .5), WOOD, bevel=.05)
            slab((0, -.36, .26), .5, .2, .03, PAPER, r=.04)
    with part("me", (-3.2, -1.15, TOP), turn=4, loose=True):
        maker()
    with part("context", (-3.05, 3, TOP)):
        context()
    with part("crew", (3, 3.05, TOP)):
        crew()
    with part("gate", (2.75, -2.9, TOP)):
        gate()
