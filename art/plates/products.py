"""Finished products: one small building or object for each, on its own pad. The film calls them by their slug."""
from __future__ import annotations

from collections.abc import Callable
from math import cos, pi, radians, sin

from art.kit import (BLUE, CREAM, GLOW, GREEN, HEART, INK, LEAF, MINT, PAPER, RED, SKY, STAR, STEEL, TEAL, WHITE,
                     WOOD, YELLOW, ball, box, cylinder, disc, group, part, prism, ring, scaled, slab, text, tube)
from art.things import HAIR, SKIN, TOP, house, lines, plate, robot, tree


def easemylease() -> None:
    """A home to let, with the assistant that can run it."""
    with part("home", (-.15, .25, 0)):
        house((0, 0, 0), .95)
    tree((1.05, -.75, 0), .7)
    cylinder((-1.05, -1, 0), .05, .95, INK)
    with part("sign", (-1.05, -1.03, .82)):
        slab((0, 0, 0), .86, .46, .08, RED, r=.08)
        text("To let", (0, -.09, 0), .21, WHITE)


def myfoodcraving() -> None:
    """A pot on the stove. The lid lifts and the food comes up."""
    box((0, 0, 0), (2.3, 2, .62), WHITE, bevel=.1)
    for x in (-.6, 0, .6):
        disc((x, -1, .32), .12, .08, INK)
    cylinder((0, .05, .6), .82, .08, INK)
    cylinder((0, .05, .68), .74, .82, RED, top=.8, bevel=.06)
    for x in (-.92, .92):
        ring((x, .05, 1.2), .17, .055, INK, front=False)
    cylinder((0, .05, 1.42), .72, .06, "#e9873a", bevel=0)
    for i, colour in enumerate((LEAF, YELLOW, WHITE, RED, LEAF)):
        a = i * 2 * pi / 5
        with part(f"food{i}", (.38 * cos(a), .05 + .38 * sin(a), 1.5)):
            ball((0, 0, 0), .17, colour)
    with part("lid", (0, .05, 1.52)):
        cylinder((0, 0, 0), .82, .16, "#f0917f", top=.55, bevel=.04)
        ball((0, 0, .25), .13, INK)


def easemydisease() -> None:
    """A clinic with a beating heart."""
    box((0, .3, 0), (2.4, 1.6, 1.5), WHITE, bevel=.07)
    box((0, .3, 1.5), (2.5, 1.7, .14), TEAL, bevel=.04)
    for x in (-.8, .8):
        for z in (.45, 1.05):
            slab((x, -.51, z), .46, .38, .04, SKY, r=.05)
    slab((0, -.51, .42), .56, .84, .05, INK, r=.05)
    box((0, -.75, .88), (.9, .5, .08), TEAL, bevel=.03)
    with part("heart", (0, .1, 2.2)):
        prism(scaled(HEART, 1.05), (0, .12, 0), .26, RED, bevel=.08)
        tube([(-.42, -.16, 0), (-.18, -.16, 0), (-.08, -.16, .2), (.05, -.16, -.2), (.15, -.16, 0), (.42, -.16, 0)], .03, WHITE, smooth=False)


def picartist() -> None:
    """A camera and the prints that come out of it."""
    with part("camera", (0, .35, 0)):
        box((0, 0, .1), (2.1, .85, 1.3), INK, bevel=.14)
        box((0, 0, .95), (2.12, .87, .22), STEEL, bevel=.04)
        box((-.1, 0, 1.38), (.7, .6, .26), INK, bevel=.07)
        cylinder((.72, 0, 1.4), .15, .13, RED, bevel=.03)
        with part("lens", (-.05, -.4, .68)):
            disc((0, 0, 0), .52, .34, STEEL)
            disc((0, -.34, 0), .43, .06, INK)
            disc((0, -.38, 0), .27, .04, "#3f66c9", glow=.25)
            ball((-.1, -.42, .12), .06, WHITE, glow=.6)
    for i in range(3):
        with part(f"print{i}", (-.72 + i * .72, -1.02, .02), tilt=-14, turn=(i - 1) * -9):
            slab((0, 0, .42), .68, .84, .04, WHITE, r=.04)
            slab((0, -.04, .48), .56, .56, .02, (SKY, CREAM, "#d9cdf5")[i], r=.02, bevel=0)
            prism([(-.2, .2), (.2, .2), (.16, .36), (-.16, .36)], (0, -.06, 0), .02, (RED, BLUE, GREEN)[i], bevel=0)
            disc((0, -.06, .5), .12, .03, SKIN)
            prism([(.13 * cos(pi * k / 8), .52 + .11 * sin(pi * k / 8)) for k in range(9)], (0, -.09, 0), .02, HAIR, bevel=0)
            with part("star", (.26, -.07, .82)):
                prism(scaled(STAR, .34), (0, 0, 0), .06, YELLOW, bevel=.01, glow=.4)


def ngo_help() -> None:
    """A giving box: a coin drops in and a home for help stands behind it."""
    with group((0, .55, 0)):
        box((0, 0, 0), (2.1, 1, 1.25), CREAM, bevel=.05)
        prism([(-1.25, 0), (1.25, 0), (0, .85)], (0, .6, 1.22), 1.2, GREEN, bevel=.05)
        for x in (-.7, 0, .7):
            slab((x, -.51, .5), .38, .8, .05, WOOD if x == 0 else SKY, r=.12)
        prism(scaled(HEART, .5), (0, -.62, 1.55), .08, WHITE, bevel=.02)
    with part("box", (0, -.75, 0)):
        box((0, 0, 0), (1.05, .8, .7), RED, bevel=.08)
        box((0, 0, .69), (.5, .12, .03), INK, bevel=0)
        prism(scaled(HEART, .4), (0, -.41, .36), .05, WHITE, bevel=.01)
    with part("coin", (0, -.75, 1.25), loose=True):
        disc((0, .05, 0), .26, .1, YELLOW, metal=.4, rough=.3)
        prism(scaled(HEART, .24), (0, -.05, 0), .03, WOOD, bevel=0)


def contexthub() -> None:
    """One core of facts, with pages in orbit."""
    cylinder((0, 0, 0), 1.25, .26, INK, sides=6, bevel=.07)
    with part("core", (0, 0, 1.45)):
        for i in range(3):
            cylinder((0, 0, -.66 + i * .44), .66, .36, (YELLOW, "#ffd573", YELLOW)[i], sides=6, bevel=.06, glow=.3)
    with part("pages", (0, 0, 1.45)):
        for i in range(5):
            a = radians(72 * i)
            with group((1.15 * cos(a), 1.15 * sin(a), .22 * (i % 2) - .1), turn=72 * i + 90):
                slab((0, 0, 0), .46, .58, .05, WHITE, r=.06)
                lines(-.15, -.05, .14, [.3, .22, .26], (RED, GREEN, BLUE, YELLOW, INK)[i], .13)


def claude_code_plugins() -> None:
    """A robot that hands out parts which fit into each other."""
    with part("robot", (-.45, .3, 0), turn=10):
        robot((0, 0, 0), "#ffd2c8", k=1.12)
    for i, (x, y, colour) in enumerate(((.85, .5, BLUE), (.85, -.55, YELLOW), (-.35, -.95, GREEN))):
        with part(f"plug{i}", (x, y, 0), turn=(0, 0, 90)[i]):
            box((0, 0, 0), (.82, .82, .5), colour, bevel=.08)
            cylinder((0, 0, .48), .2, .14, colour, bevel=.04)
            cylinder((0, -.5, .1), .15, .3, colour, bevel=.03)


def smart_home() -> None:
    """An open home. Its devices glow and talk to each other."""
    box((0, 0, 0), (2.5, 2.1, .1), CREAM, bevel=.02)
    for at, size in (((0, 1, .1), (2.5, .1, 1.3)), ((-1.2, 0, .1), (.1, 2.1, 1.3)), ((.1, .5, .1), (.08, .95, 1.1))):
        box(at, size, WHITE, bevel=.02)
    slab((.75, .93, .85), .8, .5, .05, INK, r=.04)
    box((-.6, .55, .1), (.8, .5, .3), RED, bevel=.07)
    box((-.6, .74, .25), (.8, .16, .36), RED, bevel=.06)
    box((.75, -.4, .1), (.75, .6, .26), WHITE, bevel=.06)
    box((.75, -.4, .34), (.6, .45, .08), BLUE, bevel=.03)
    cylinder((-.55, -.5, .1), .28, .34, WOOD, bevel=.03)
    for i, at in enumerate(((-1.1, .1, 1), (.2, .4, 1.3), (-.55, -.5, .56), (1.05, .85, 1.32), (.75, -.15, .62))):
        with part(f"device{i}", at):
            ball((0, 0, 0), .1, GLOW, glow=2)
            ring((0, 0, 0), .2, .022, GLOW, front=False, glow=1.2)


def temporal_framework() -> None:
    """An hourglass whose sand is blocks of data."""
    for z in (0, 2.3):
        cylinder((0, 0, z), .95, .2, WOOD, bevel=.05)
    for a in (45, 135, 225, 315):
        tube([(.78 * cos(radians(a)), .78 * sin(radians(a)), .1), (.78 * cos(radians(a)), .78 * sin(radians(a)), 2.4)], .055, INK, smooth=False)
    cylinder((0, 0, .2), .66, 1.05, "#cfeaf5", top=.1, bevel=0, glass=.9, rough=.05)
    cylinder((0, 0, 1.25), .1, 1.05, "#cfeaf5", top=.66, bevel=0, glass=.9, rough=.05)
    for i in range(8):
        a = i * 2.4
        with part(f"grain{i}", (.24 * cos(a) * (i % 3 > 0), .24 * sin(a) * (i % 3 > 0), .22 + (i // 3) * .19), turn=i * 31):
            box((0, 0, 0), (.2, .2, .18), (GREEN, YELLOW, BLUE, RED)[i % 4], bevel=.03)
    with part("clock", (.62, -.85, .42)):
        disc((0, 0, 0), .4, .1, WHITE)
        ring((0, -.08, 0), .4, .045, INK)
        with part("hand", (0, -.13, 0)):
            tube([(0, 0, 0), (0, 0, .28)], .028, RED, smooth=False)
        disc((0, -.1, 0), .05, .05, INK)


# In the order of the grid: back row from left to right, then the middle one, then the front one.
PRODUCTS: dict[str, tuple[Callable[[], None], str]] = {
    "claude-code-plugins": (claude_code_plugins, "#f7b7aa"), "contexthub": (contexthub, "#c9cde0"),
    "temporal-framework": (temporal_framework, MINT), "ngo-help": (ngo_help, "#cfe6d6"),
    "easemydisease": (easemydisease, "#bfe3e8"), "picartist": (picartist, "#d9cdf5"),
    "myfoodcraving": (myfoodcraving, "#f9d2ca"), "easemylease": (easemylease, CREAM), "smart-home": (smart_home, SKY)}


def scene() -> None:
    plate(WHITE, "#f7f4ec")
    for i, (slug, (build, colour)) in enumerate(PRODUCTS.items()):
        with part(slug, (-3.7 + i % 3 * 3.7, 3.7 - i // 3 * 3.7, TOP)):
            slab((0, 0, 0), 3.2, 3.2, .16, colour, r=.35, flat=True, bevel=.04)
            with part("thing", (0, 0, .16)):
                build()
    for x in (-1.85, 1.85):
        tube([(x, -5.2, TOP + .02), (x, 5.2, TOP + .02)], .035, PAPER, smooth=False)
