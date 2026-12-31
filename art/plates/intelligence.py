"""3 Intelligence: a language model at work, a search by meaning, and models on one's own computer."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (AMBER, CHECK, FOREST, GLOW, MINT, NAVY, PLUM, SKY, TEAL, TERRA, ball, box, cylinder, disc, eased, group, lathe,
                     part, prism, ring, rounded, scaled, show, slab, soft, tube)
from art.things import TOP, books, cable, laptop, mug, plant, plate, screws

WORDS = ("Our", "school", "needs", "40", "desks", "by", "June")
NEAR = ((.62, -.35, .3), (.95, .12, .05), (.42, .25, .62), (1.1, -.42, .62), (.7, .3, -.3))  # the points closest to the request
ASKED = (.5, -.3, .02)
BUST = ((-.46, -.5), (-.45, -.3), (-.35, -.18), (-.13, -.1), (-.13, 0), (-.22, .1), (-.25, .24), (-.22, .38), (-.12, .46), (0, .485),
        (.12, .46), (.22, .38), (.25, .24), (.22, .1), (.13, 0), (.13, -.1), (.35, -.18), (.45, -.3), (.46, -.5))


def tokens() -> None:
    x = -5.75
    for i, word in enumerate(WORDS):
        wide = .18 + .085 * len(word)
        with part(f"token{i}", (x + wide / 2, 0, .62), loose=True):
            box((0, 0, 0), (wide, .3, .3), "#f3ecdb", bevel=.035, rough=.4)
            show(f"word{i}", (0, -.1515, .15), wide - .05, .22, rough=.5)
            show(f"word{i}", (0, 0, .3015), wide - .05, .22, flat=True, rough=.5)
        x += wide + .04


def model() -> None:
    """Six sheets of glass with rows of small lights. Words go in on the left, meaning comes out on the right."""
    box((-.1, 0, 0), (3.4, 1.9, .3), "walnut", bevel=.05)
    box((-.1, 0, .3), (3.2, 1.7, .06), "dark steel", bevel=.02)
    box((-.1, -.955, .12), (3, .012, .03), GLOW, bevel=0, glow=1.5)
    rng = random.Random(2)
    for i in range(6):
        with part(f"layer{i}", (-1.4 + i * .52, 0, .36)):
            for y in (-.76, .76):
                box((0, y, 0), (.1, .06, 1.95), "brass", bevel=.012)
            for z in (0, 1.92):
                box((0, 0, z), (.1, 1.56, .06), "brass", bevel=.012)
            box((0, 0, .06), (.05, 1.46, 1.86), "glass", bevel=0)
            for r in range(6):
                for c in range(5):
                    lit = rng.random() < .55
                    ball((0, -.58 + c * .29, .27 + r * .29), .05 if lit else .032, (AMBER, SKY, MINT)[(r + c + i) % 3] if lit else "#e8eef8", glow=1.7 if lit else .5, sides=8)
    for y in (-.4, 0, .4):
        tube([(-1.5, y, 2.36), (-.2, y, 2.52), (1.3, y, 2.36)], .022, "copper")


def form() -> None:
    """The filled form that software can use."""
    with group((0, 0, 0), turn=6):
        box((0, .1, 0), (1.3, .8, .08), "walnut", bevel=.025)
        box((0, .16, .06), (.16, .1, .5), "steel", bevel=.02)
        slab((0, .12, 1.45), 1.78, 2.28, .1, "graphite", r=.1, bevel=.025)
        show("form", (0, .0175, 1.45), 1.64, 2.13, r=.05, glow=.75, rough=.2)
        for i in range(3):
            with part(f"field{i}", (0, .01, 1.79 - i * .545)):
                slab((0, 0, 0), 1.32, .34, .05, "gloss", r=.06, bevel=.012)
                show(f"field{i}", (0, -.052, 0), 1.28, .31, r=.05, glow=.5)
        with part("done", (.82, -.02, .5)):
            disc((0, 0, 0), .27, .09, FOREST, rough=.3)
            prism(scaled(CHECK, .3), (0, -.09, 0), .03, "gloss", bevel=.008)


def words() -> None:
    for x in (-5.4, -3.7, -2.3):
        box((x, 0, 0), (.1, .3, .5), "brass", bevel=.015)
    box((-3.85, 0, .48), (3.9, .46, .08), "walnut", bevel=.02)
    for y in (-.2, .2):
        box((-3.85, y, .56), (3.9, .03, .05), "brass", bevel=.008)
    tokens()
    model()
    box((2.15, 0, .3), (1.2, .5, .1), "walnut", bevel=.02)
    for i in range(5):
        tube([(1.35, -.4 + i * .2, .8 + i * .2), (1.9, -.2 + i * .1, .95 + i * .12), (2.75, 0, 1.0 + i * .14)], .018, (AMBER, SKY, MINT)[i % 3], glow=1.1)
    with group((3.65, .05, 0)):
        form()
    with group((-4.7, .75, 0), turn=10):
        box((0, .1, 0), (.7, .45, .06), "graphite", bevel=.02)
        box((0, .1, .06), (.07, .07, 1.1), "steel", bevel=.012)
        slab((0, .08, 1.6), 1.62, 1.02, .08, "graphite", r=.07, bevel=.02)
        show("ask", (0, -.0035, 1.6), 1.52, .92, r=.03, glow=1, rough=.2)


def cloud() -> None:
    """Meanings as places in space. Things that mean the same stand close together."""
    rng = random.Random(7)
    centres = (((.72, -.05, .2), "#59c794", "tag1", 9), ((-.85, .45, .55), CORALS, "tag0", 13), ((-.6, -.5, -.55), "#a68cd0", "tag2", 13), ((.55, .65, -.75), "#58b7c6", "tag3", 11))
    for (x, y, z), colour, tag, many in centres:
        for _ in range(many):
            ball((x + rng.gauss(0, .3), y + rng.gauss(0, .24), z + rng.gauss(0, .26)), rng.uniform(.045, .075), colour, glow=.9, sides=10)
        with group((x + .1, y - .1, z + .62)):
            slab((0, 0, 0), .5, .17, .02, "gloss", r=.03, bevel=0)
            show(tag, (0, -.021, 0), .49, .165, r=.03, glow=.5)
    for i, at in enumerate(NEAR):
        with part(f"near{i}", at):
            ball((0, 0, 0), .085, "#7dffbe", glow=1.4, sides=14)
        with part(f"link{i}", ASKED):
            tube([(0, 0, 0), tuple(a - b for a, b in zip(at, ASKED))], .016, AMBER, smooth=False, glow=2)
    with part("query", ASKED, loose=True):
        ball((0, 0, 0), .13, AMBER, glow=2.4)
        ring((0, 0, 0), .2, .014, "brass", front=False)


CORALS = "#ee8a66"


def search() -> None:
    lathe(eased([(1e-5, 0), (1.55, 0), (1.55, .16), (1.3, .24), (1.3, .5), (1.62, .56), (1.62, .7), (1e-5, .7)], .04, 2), (0, 0, 0), "walnut")
    ring((0, 0, .63), 1.625, .03, "brass", front=False)
    ring((0, 0, .72), 1.42, .02, AMBER, front=False, glow=1.4)
    side = 2.36
    for x in (-side / 2, side / 2):
        for y in (-side / 2, side / 2):
            box((x, y, .7), (.045, .045, side), "brass", bevel=.01)
        for z in (.7, .7 + side):
            box((x, 0, z), (.045, side, .045), "brass", bevel=.01)
    for y in (-side / 2, side / 2):
        for z in (.7, .7 + side):
            box((0, y, z), (side, .045, .045), "brass", bevel=.01)
    for turn in range(4):
        with group((0, 0, .72), turn=turn * 90):
            slab((0, side / 2, side / 2), side, side, .01, "glass", r=.01, bevel=0)
    with part("cloud", (0, 0, .7 + side / 2)):
        cloud()


def match() -> None:
    """The nearest three, and the one that fits best."""
    for i, (x, y, z, turn) in enumerate(((-.1, .35, 0, -8), (.62, .12, 0, 10))):
        with group((x, y, z), turn=turn):
            box((0, .05, 0), (.5, .3, .05), "walnut", bevel=.015)
            slab((0, .06, .5), 1.0, .72, .04, "gloss", r=.05, bevel=.012)
            show(f"ngo{i + 1}", (0, .018, .5), .96, .68, r=.04)
    with part("badge", (.1, -.55, .08)):
        box((0, .06, 0), (.66, .4, .06), "brass", bevel=.015)
        slab((0, .06, .62), 1.36, .98, .06, "gloss", r=.06, bevel=.016)
        show("ngo0", (0, -.002, .62), 1.3, .92, r=.045, glow=.25)
        with part("tick", (.6, -.03, 1.02)):
            disc((0, 0, 0), .2, .07, FOREST, rough=.3)
            prism(scaled(CHECK, .23), (0, -.07, 0), .025, "gloss", bevel=0)


def camera() -> None:
    soft((0, 0, 0), (1.15, .5, .78), "graphite", 7, 24)
    soft((-.42, -.1, 0), (.34, .62, .76), "#33302e", 5, 18, tex="leather")
    box((0, 0, .74), (1.0, .4, .06), "steel", bevel=.02)
    soft((.08, 0, .74), (.4, .4, .28), "graphite", 6, 16)
    cylinder((-.4, -.02, .78), .1, .09, "steel", bevel=.015)
    cylinder((.44, 0, .78), .11, .07, "dark steel", bevel=.015)
    with group((.1, -.2, .4), tilt=90):
        lathe(eased([(1e-5, 0), (.33, 0), (.33, .24), (.3, .26), (.3, .5), (.255, .5), (.22, .4), (1e-5, .4)], .015, 2), (0, 0, 0), "graphite")
        ring((0, 0, .27), .315, .018, TERRA, front=False)
        for z in (.08, .13, .18, .36, .42):
            ring((0, 0, z), .325 if z < .25 else .3, .012, "rubber", front=False)
        lathe([(1e-5, .47), (.1, .46), (.215, .42)][::-1], (0, 0, 0), "#26406e", rough=.05)


def album() -> None:
    """An open photo book."""
    for s in (-1, 1):
        with group((0, 0, .03), lean=-3 * s):
            box((s * .8, 0, 0), (1.6, 1.2, .07), "paper", bevel=.012)
        for name, x, y, w in ((("lake", -.98, .2, .94), ("tea", -.56, -.36, .6)) if s < 0 else (("hills", .62, .22, .72), ("beach", 1.0, -.3, .84))):
            with group((0, 0, .109), lean=-3 * s):
                show(name, (x, y, 0), w * .78, flat=True, rough=.4)
    box((0, 0, 0), (3.3, 1.28, .035), TERRA, bevel=.012, tex="linen", rough=.8)


def own_computer() -> None:
    """Photos are picked on the laptop itself, and a person is cut out of one."""
    with group((0, 0, 0), scale=1.75):
        laptop("picker", 2.0, glow=.8, tilt=-12)
    with group((0, .98, .131), tilt=-12):
        for i, name in enumerate(("lake", "hills", "city", "beach", "tea", "portrait")):
            with part(f"photo{i}", (-1.03 + (i % 3) * 1.03, -.09, 1.36 - (i // 3) * .84)):
                slab((0, 0, 0), .95, .72, .03, "gloss", r=.03, bevel=.008)
                show(name, (0, -.032, 0), .88, .65, r=.015, glow=.45)
                with part("star", (.38, -.05, .27)):
                    disc((0, 0, 0), .14, .04, AMBER, glow=.3)
                    prism(scaled(CHECK, .16), (0, -.04, 0), .015, "ink", bevel=0)
    with part("picture", (.1, -.75, 1.42), turn=6):
        slab((0, .02, 0), 1.86, 1.4, .05, "gloss", r=.05, bevel=.012)
        show("empty", (0, -.033, 0), 1.74, 1.28, r=.02, glow=.4)
        with part("person", (0, -.045, -.013)):
            show("cutout", (0, -.03, 0), 1.09, 1.23, cut=BUST, glow=.4)
            prism([(x * 1.13, y * 1.265) for x, y in BUST], (0, 0, 0), .028, "gloss", bevel=0)


def gpu() -> None:
    """The machine that does the thinking, with a glass door."""
    box((0, 0, 0), (1.25, 1.1, 1.7), "graphite", bevel=.04)
    slab((0, -.552, .84), 1.08, 1.5, .012, "black glass", r=.04, bevel=0)
    for z in (.42, 1.02):
        ring((0, -.57, z), .24, .02, SKY, glow=1.3)
        for a in range(7):
            with group((0, -.568, z)):
                b = a * 2 * pi / 7
                slab((.12 * cos(b), 0, .12 * sin(b)), .13, .06, .008, "#3c4660", r=.02, bevel=0)
    show("gpu", (0, -.567, 1.45), .84, .3, glow=1, rough=.2)
    with group((.625, 0, 0), turn=90):
        for i in range(12):
            box((0, -.006, .3 + i * .1), (.8, .012, .035), "ink", bevel=0)
        screws([(-.46, .1), (.46, .1), (-.46, 1.6), (.46, 1.6)], 0)


def scene() -> None:
    plate("Intelligence", "3", "#22355f", "#33518a", tex="grain", rough=.42)
    with part("words", (0, 3.95, TOP)):
        words()
    with part("search", (-3.35, -.35, TOP)):
        search()
    with part("match", (-1.05, -2.35, TOP), turn=8):
        match()
    with part("laptop", (3, -.95, TOP), turn=4):
        own_computer()
    with part("extras", (0, 0, TOP)):
        prism(rounded(5.2, 3.3, .1), (2.9, -1.1, 0), .025, "#5a3f33", flat=True, bevel=0, tex="leather")
        with group((1.1, -4.55, 0), turn=-9):
            album()
        with group((3.75, -4.35, 0), turn=26):
            camera()
        for i, (name, x, y, turn) in enumerate((("city", 4.9, -3.4, 30), ("beach", 4.75, -5.05, -14), ("tea", -.9, -4.7, 18))):
            with group((x, y, .01 + i * .004), turn=turn):
                slab((0, 0, 0), .86, .66, .012, "gloss", r=.01, flat=True, bevel=0)
                show(name, (0, 0, .013), .78, .57, flat=True, rough=.3)
        mug((.62, -1.35, .02), NAVY, 200)
        plant((5.2, 5.1, 0), 1.2, 21, "leafy", "#d9d3c6")
        plant((-5.2, -4.9, 0), 1.0, 22, "low")
        plant((-5.15, 1.8, 0), 1.05, 23, "sharp")
        with group((.1, .35, 0), turn=6, scale=.74):
            gpu()
        cable([(.1, .75, .08), (.2, 1.9, .03), (-.1, 3, .1)])
        cable([(-.35, .35, .08), (-1.1, .5, .03), (-1.9, .1, .1)], TERRA)
        books((-3.7, -4.35, 0), [("tag1", FOREST, .18), ("tag2", PLUM, .16), ("tag3", TEAL, .17)], -14, 1.0, .72)


