"""3 Intelligence: a language model at work, a search by meaning, and models on one's own computer."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (BLUE, CHECK, CREAM, GREEN, INK, LEAF, PLUM, RED, SKY, STAR, STEEL, WHITE, YELLOW, ball, box, cylinder,
                     disc, group, part, prism, scaled, slab, text, tube)
from art.things import HAIR, SKIN, TOP, plate

TOKENS = ("Our", "school", "needs", "40", "desks", "by", "June")
FIELDS = (("What", "Desks"), ("Count", "40"), ("By", "June"))
NEAR = ((.55, -.25, 1.75), (-.45, .3, 1.5), (.3, .6, 2.3), (-.3, -.55, 2.35), (.75, .35, 1.25))
CENTRE = (.1, 0, 1.9)


def language_model() -> None:
    """Words go in as tokens, light runs through the layers, and a filled form comes out."""
    box((-4, 0, 0), (3.6, 1, .5), INK, bevel=.12)
    x = -5.75
    for i, word in enumerate(TOKENS):
        wide = .18 + .085 * len(word)
        with part(f"token{i}", (x + wide / 2, 0, .52), loose=True):
            box((0, 0, 0), (wide, .4, .36), (CREAM, SKY, "#d3efdc", "#f9d2ca")[i % 4], bevel=.06)
            text(word, (0, -.21, .18), .19, INK)
        x += wide + .04
    box((-.35, 0, 0), (3.3, 2.5, .3), INK, bevel=.1)
    for i in range(6):
        with part(f"layer{i}", (-1.6 + i * .5, 0, .3)):
            slab((0, 0, 0), .01, .01, .01, INK, bevel=0)
            box((0, 0, 0), (.16, 2.1, 2.7), ("#cfe0fa", "#a9d4fb")[i % 2], bevel=.05, glow=.12)
            for r in range(4):
                for c in range(3):
                    ball((.09, -.62 + c * .62, .5 + r * .56), .1, (BLUE, YELLOW)[(r + c + i) % 2], glow=.8)
    box((3.4, .1, 0), (2, 1, .16), STEEL, bevel=.05)
    slab((3.4, .1, 1.72), 3, 3.05, .22, WHITE, r=.22, bevel=.07)
    slab((3.4, -.12, 2.86), 2.7, .42, .05, INK, r=.12)
    for i, (label, value) in enumerate(FIELDS):
        z = 2.24 - i * .62
        text(label, (2.1, -.13, z), .24, "#596073", side="LEFT")
        slab((3.85, -.12, z), 1.65, .46, .04, "#e8edf6", r=.1)
        with part(f"field{i}", (3.1, -.17, z)):
            slab((.75, 0, 0), 1.6, .42, .04, ("#d3efdc", CREAM, SKY)[i], r=.09)
            text(value, (.75, -.05, 0), .25, INK)
    with part("done", (4.6, -.2, .42)):
        disc((0, 0, 0), .3, .08, GREEN)
        prism(scaled(CHECK, .42), (0, -.08, -.02), .05, WHITE, bevel=.01)


def retrieval() -> None:
    """Every point is one organisation. A request finds the ones that lie closest in meaning."""
    slab((0, 0, 0), 4.7, 4.3, .22, INK, r=.4, flat=True, bevel=.05)
    for x in (-2, 2):
        for y in (-1.8, 1.8):
            tube([(x, y, .2), (x, y, 3.7)], .03, STEEL, smooth=False)
    for z in (.24, 3.7):
        tube([(-2, -1.8, z), (2, -1.8, z), (2, 1.8, z), (-2, 1.8, z), (-2, -1.8, z)], .03, STEEL, smooth=False)
    rng = random.Random(11)
    groups = ((-1.2, .9, 2.8, PLUM), (1.3, .8, 2.9, GREEN), (-1.2, -.9, 1, RED), (1.3, -1, .9, "#ff9d4d"), (.2, 1.2, .8, "#8db9f3"))
    with part("cloud", (0, 0, 0)):
        for n in range(45):
            x, y, z, colour = groups[n % 5]
            ball((max(-1.8, min(1.8, x + rng.gauss(0, .34))), max(-1.6, min(1.6, y + rng.gauss(0, .3))),
                  max(.5, min(3.5, z + rng.gauss(0, .34)))), .085 + .05 * rng.random(), colour, glow=.3)
        for i, at in enumerate(NEAR):
            with part(f"near{i}", at):
                ball((0, 0, 0), .15, CREAM, glow=.4)
            with part(f"link{i}", CENTRE):
                tube([(0, 0, 0), tuple(a - c for a, c in zip(at, CENTRE))], .035, YELLOW, smooth=False, glow=1.4)
        with part("query", CENTRE, loose=True):
            ball((0, 0, 0), .24, YELLOW, glow=1.6)
    with part("match", (3.05, -1.2, 0)):
        cylinder((0, 0, 0), .62, .5, WHITE, bevel=.08)
        with part("badge", (0, 0, 1.25)):
            slab((0, .06, 0), 1.25, 1.35, .14, WHITE, r=.16, bevel=.04)
            box((0, -.12, -.35), (.7, .1, .5), "#8db9f3", bevel=.02)
            prism([(-.48, 0), (.48, 0), (0, .36)], (0, -.06, .14), .14, BLUE, bevel=.02)
            with part("tick", (.52, -.2, .56)):
                disc((0, 0, 0), .26, .07, GREEN)
                prism(scaled(CHECK, .36), (0, -.07, -.02), .05, WHITE, bevel=.01)


def photo(kind: int) -> None:
    """A print with a small landscape. `kind` changes the light and the place."""
    sky, hill = ((SKY, LEAF), (CREAM, "#e9873a"), ("#c9b8f0", PLUM), (SKY, "#e0ad7f"))[kind % 4]
    slab((0, 0, 0), 1.24, 1, .06, WHITE, r=.05)
    slab((0, -.06, .04), 1.08, .78, .02, sky, r=.03, bevel=0)
    prism([(-.54, -.35), (.54, -.35), (.54, -.12), (.2, .1 + .08 * (kind % 3)), (-.14, -.14), (-.36, .04), (-.54, -.1)], (0, -.07, .0), .02, hill, bevel=0)
    disc((.3 - .2 * (kind % 3), -.075, .26), .09, .02, YELLOW if kind % 4 != 1 else WHITE)


def portrait(cut: bool) -> None:
    """Head and shoulders as a flat shape."""
    body = [(-.62, -.62), (.62, -.62), (.58, -.3), (.36, -.1), (.14, -.02), (-.14, -.02), (-.36, -.1), (-.58, -.3)]
    face = [(.34 * cos(2 * pi * i / 24), .3 + .38 * sin(2 * pi * i / 24)) for i in range(24)]
    hair = [(.4 * cos(pi * i / 14), .4 + .36 * sin(pi * i / 14)) for i in range(15)]
    depth = .14 if cut else .02
    prism(body, (0, 0, 0), depth, RED if cut else "#eef1f6", bevel=.03 if cut else 0)
    prism(face, (0, 0 if not cut else -.02, 0), depth, SKIN if cut else "#eef1f6", bevel=.03 if cut else 0)
    if cut:
        prism(hair, (0, -.05, 0), depth, HAIR, bevel=.03)


def own_computer() -> None:
    """Photos are sorted on the laptop itself: the best get a star, and a person is lifted out of the picture."""
    box((0, 0, 0), (4.4, 2.6, .2), STEEL, bevel=.08)
    box((0, .25, .2), (3.7, 1.3, .03), INK, bevel=.01)
    for r in range(4):
        for c in range(11):
            box((-1.6 + c * .32, .72 - r * .32, .22), (.26, .25, .05), "#3a445c", bevel=0)
    slab((0, -.85, .2), 1.4, .62, .02, "#b3bbc8", r=.08, flat=True, bevel=0)
    with group((0, 1.3, .2), tilt=-12):
        slab((0, .04, 1.5), 4.4, 2.95, .14, STEEL, r=.16, bevel=.04)
        slab((0, -.1, 1.5), 4.16, 2.7, .03, INK, r=.1, bevel=0)
        for i in range(6):
            with part(f"photo{i}", (-1.35 + i % 3 * 1.35, -.16, 2.1 - i // 3 * 1.18)):
                photo(i)
                with part("star", (.48, -.1, .4)):
                    disc((0, 0, 0), .19, .05, INK)
                    prism(scaled(STAR, .3), (0, -.05, 0), .05, YELLOW, bevel=0, glow=.8)
        with part("picture", (0, -.3, 1.5)):
            slab((0, 0, 0), 2.7, 2.2, .08, WHITE, r=.08)
            slab((0, -.08, .02), 2.44, 1.94, .02, SKY, r=.05, bevel=0)
            prism([(-1.22, -.93), (1.22, -.93), (1.22, -.1), (.7, .3), (.1, -.2), (-.5, .15), (-1.22, -.25)], (0, -.1, 0), .02, LEAF, bevel=0)
            with group((0, -.12, -.3), scale=1.05):
                portrait(False)
            with part("person", (0, -.15, -.3), scale=1.05):
                portrait(True)


def scene() -> None:
    plate(BLUE, "#7aa8ea")
    with part("words", (.3, 4.05, TOP)):
        language_model()
    with part("search", (-3, -.75, TOP)):
        retrieval()
    with part("laptop", (2.95, -2.5, TOP), turn=10):
        own_computer()
