"""Things that stand on more than one plate. Sizes are in Blender units, feet at the origin."""
from __future__ import annotations

import random
from math import cos, pi, radians, sin

from art.kit import (GLOW, INK, LEAF, PAPER, RED, SLATE, STEEL, WHITE, WOOD, YELLOW, Vec3, ball, box,
                     cylinder, disc, group, part, prism, ring, slab, tube)

TOP = 0.62  # height of a plate's surface


def plate(colour: str, tint: str) -> None:
    box((0, 0, 0), (12, 12, .5), colour, bevel=.16)
    slab((0, 0, .46), 11.3, 11.3, .16, tint, r=.5, flat=True, bevel=.05, rough=.6)
    for x in (-5.72, 5.72):
        for y in (-5.72, 5.72):
            cylinder((x, y, .5), .13, .16, WHITE)


def lines(x: float, y: float, z: float, widths: list[float], colour: str = STEEL, gap: float = .24) -> None:
    """Rows of 'text' on a front face, left-aligned at x."""
    for i, w in enumerate(widths):
        slab((x + w / 2, y, z - i * gap), w, .1, .04, colour, r=.05, bevel=.01)


def tree(at: Vec3, k: float = 1) -> None:
    with group(at, scale=k):
        cylinder((0, 0, 0), .09, .5, WOOD)
        ball((0, 0, .85), .46, LEAF, squash=1.15)
        ball((.2, -.18, .62), .28, "#74cc88")


SKIN, HAIR = "#d99a6c", "#241f2b"


def maker(colour: str = YELLOW) -> None:
    """The person who builds it all, 2.6 units tall. Parts: head, left, right."""
    for x in (-.21, .21):
        box((x, -.08, 0), (.32, .56, .2), WHITE, bevel=.08)
        cylinder((x, 0, .16), .17, .72, INK, top=.2, bevel=.05)
    cylinder((0, 0, .8), .46, .98, colour, top=.31, bevel=.17)
    ring((0, .02, 1.68), .27, .1, colour, front=False)
    slab((0, -.4, 1.06), .46, .26, .08, colour, r=.08, bevel=.03)
    for x in (-.07, .07):
        tube([(x, -.33, 1.6), (x * 1.2, -.41, 1.36)], .02, WHITE, smooth=False)
    with part("head", (0, 0, 1.76)):
        cylinder((0, 0, -.06), .14, .2, SKIN)
        ball((0, 0, .44), .41, SKIN, squash=1.08)
        ball((0, .07, .58), .43, HAIR, squash=.86)
        ball((-.12, -.2, .84), .2, HAIR, squash=.7)
        for x in (-.15, .15):
            ball((x, -.39, .44), .05, INK)
            ball((x * 2.75, .02, .4), .09, SKIN)
        tube([(-.09, -.39, .3), (0, -.41, .265), (.09, -.39, .3)], .014, "#8a4b33")
    for side, x in (("left", -.4), ("right", .4)):
        with part(side, (x, 0, 1.6)):
            tube([(0, 0, 0), (x * .6, -.06, -.36), (x * .4, -.36, -.6)], .125, colour)
            ball((x * .37, -.45, -.63), .135, SKIN)


def house(at: Vec3, k: float = 1, roof: str = RED) -> None:
    with group(at, scale=k):
        box((0, 0, 0), (2, 1.7, 1.25), WHITE, bevel=.03)
        with group((0, .98, 1.2)):
            prism([(-1.25, 0), (1.25, 0), (0, 1)], (0, 0, 0), 1.96, roof, bevel=.05)
        box((.55, .3, 1.5), (.28, .28, .75), PAPER, bevel=.02)
        slab((-.45, -.845, .4), .42, .8, .02, YELLOW, r=.06, glow=.5)
        with part("door", (-.66, -.86, .4)):
            slab((.21, 0, 0), .42, .8, .06, INK, r=.06)
            ball((.35, -.07, 0), .035, YELLOW)
        slab((.45, -.85, .7), .62, .5, .05, "#9cc7f5", r=.05)
        slab((.45, -.89, .7), .05, .5, .03, WHITE, r=.01, bevel=0)
        with group((1, 0, 0), turn=90):
            slab((0, 0, .7), .7, .5, .05, "#9cc7f5", r=.05)
            slab((0, -.04, .7), .05, .5, .03, WHITE, r=.01, bevel=0)


def robot(at: Vec3, colour: str, turn: float = 0, k: float = 1, eyes: str = GLOW) -> None:
    with group(at, turn=turn, scale=k):
        for x in (-.24, .24):
            box((x, -.04, 0), (.32, .5, .2), INK, bevel=.08)
            cylinder((x, 0, .15), .1, .25, STEEL)
        box((0, 0, .36), (.98, .74, .82), colour, bevel=.2)
        slab((0, -.36, .78), .5, .34, .05, WHITE if colour != WHITE else RED, r=.1)
        cylinder((0, 0, 1.12), .15, .18, STEEL)
        with part("head", (0, 0, 1.24)):
            box((0, 0, .02), (1.2, .86, .82), colour, bevel=.27)
            slab((0, -.4, .44), .94, .5, .08, INK, r=.22, bevel=.03)
            for x in (-.22, .22):
                disc((x, -.47, .45), .1, .03, eyes, glow=2.5)
            for x in (-.64, .64):
                ball((x, 0, .43), .14, STEEL)
            cylinder((0, 0, .81), .03, .28, STEEL)
            ball((0, 0, 1.16), .1, eyes, glow=2)
        for side, x in (("left", -.64), ("right", .64)):
            with part(side, (x * .78, 0, 1)):
                tube([(0, 0, 0), (x * .34, -.1, -.22), (x * .17, -.42, -.28)], .085, STEEL)
                ball((x * .17, -.46, -.28), .13, colour)


def padlock() -> None:
    """OAuth sign-in."""
    pts = [(.52 * cos(a), 0, 1.5 + .62 * sin(a)) for a in (pi * i / 16 for i in range(17))]
    with part("shackle"):
        tube([(.52, 0, .9), *pts, (-.52, 0, .9)], .13, STEEL, smooth=False, metal=.7, rough=.25)
    slab((0, .38, .68), 1.7, 1.36, .76, YELLOW, r=.26, bevel=.12)
    disc((0, -.38, .8), .2, .05, INK)
    prism([(-.09, 0), (.09, 0), (.15, -.42), (-.15, -.42)], (0, -.38, .78), .05, INK, bevel=.01)


def key(at: Vec3, turn: float) -> None:
    with group(at, turn=turn):
        ring((0, 0, .12), .32, .1, YELLOW, front=False, metal=.6, rough=.3)
        box((.95, 0, .04), (1.3, .17, .17), YELLOW, bevel=.05, metal=.6, rough=.3)
        for x in (1.2, 1.48):
            box((x, -.2, .04), (.15, .3, .17), YELLOW, bevel=.03, metal=.6, rough=.3)


def store(at: Vec3, tiers: int, radius: float, colour: str, trim: str) -> None:
    with group(at):
        for i in range(tiers):
            with part(f"tier{i}", (0, 0, i * .82)):
                cylinder((0, 0, 0), radius, .72, colour, bevel=.1)
                cylinder((0, 0, .66), radius * .93, .2, trim, bevel=.02)
                for j, a in enumerate((-100, -84, -68, -20, -4)):
                    x, y = radius * cos(radians(a)), radius * sin(radians(a))
                    ball((x, y, .36), .06, GLOW if (i + j) % 4 else YELLOW, glow=2)
                if i == tiers - 1:
                    cylinder((0, 0, .76), radius * .62, .08, trim, bevel=.02)


def rack(at: Vec3, seed: int) -> None:
    rng = random.Random(seed)
    with part(f"rack{seed}", at):
        box((0, 0, 0), (2.3, 2.1, 4.9), INK, bevel=.1)
        for i in range(9):
            with part(f"blade{i}", (0, -1.05, .42 + i * .5)):
                box((0, .75, -.18), (1.9, 1.5, .34), "#8f97b8", bevel=0)
                slab((0, 0, 0), 2, .4, .08, ("#e3e5f0", "#c3c7dc", "#e3e5f0")[i % 3], r=.05, bevel=.02)
                if i % 3 == 1:
                    for j in range(4):
                        slab((-.72 + j * .32, -.08, 0), .24, .26, .05, SLATE, r=.03, bevel=.01)
                else:
                    for j in range(5):
                        slab((-.75 + j * .16, -.08, 0), .06, .24, .02, SLATE, r=.02, bevel=0)
                for j in range(3):
                    colour = rng.choice((GLOW, GLOW, "#7fc4ff", YELLOW))
                    disc((.45 + j * .18, -.08, 0), .05, .03, colour, glow=3)
        with group((1.15, 0, 0), turn=90):
            for i in range(11):
                slab((0, 0, .9 + i * .3), 1.4, .1, .03, "#3a445c", r=.04, bevel=0)
        box((0, .2, 4.9), (1.5, 1.2, .14), SLATE, bevel=.04)
