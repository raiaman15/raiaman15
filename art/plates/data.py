"""4 Data and tools: a pipeline, locked drawers, a plug for every assistant, and steps in the real world."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (BLUE, CHECK, CREAM, GLOW, GREEN, INK, LEAF, MINT, PAPER, PLUM, RED, SLATE, STEEL, WHITE, YELLOW, ball,
                     box, cylinder, disc, group, part, prism, scaled, slab, text, tube)
from art.things import TOP, house, key, padlock, plate

MIXED = (RED, YELLOW, BLUE, WHITE, PLUM, LEAF)
ASSISTANTS = (("ChatGPT", GREEN, MINT), ("Claude", "#d97757", "#f9ddd2"), ("Gemini", BLUE, "#dbe8fb"))


def hopper() -> None:
    """Raw records of every kind, tipped in from above."""
    rng = random.Random(7)
    cylinder((0, 0, 0), .5, .5, INK)
    cylinder((0, 0, .45), .5, 1.25, WHITE, top=1.45, bevel=.06)
    cylinder((0, 0, 1.6), 1.4, .16, INK, top=1.46, bevel=.03)
    for i in range(28):
        r, a = 1.05 * rng.random() ** .5, rng.random() * 2 * pi
        with part(f"raw{i}", (r * cos(a), r * sin(a), 1.6 + (1.1 - r) * rng.random()), turn=rng.random() * 90,
                  tilt=rng.random() * 70, lean=rng.random() * 50):
            box((0, 0, 0), (.4, .4, .4), MIXED[i % 6], bevel=.06)


def machine() -> None:
    """A pipeline step: gears on the side, state lights on top."""
    box((0, 0, 0), (2.2, 1.9, 1.7), WHITE, bevel=.16)
    box((0, 0, 1.7), (1.7, 1.4, .16), INK, bevel=.05)
    for x, colour in ((-.45, GLOW), (0, YELLOW), (.45, GLOW)):
        ball((x, -.2, 1.9), .13, colour, glow=1.6)
    for n, (cx, cz, r, colour) in enumerate(((-.38, .95, .46, YELLOW), (.45, .62, .34, GREEN))):
        teeth = [(rad * cos(2 * pi * (i + o) / 10), rad * sin(2 * pi * (i + o) / 10))
                 for i in range(10) for o, rad in ((0, r), (.22, r), (.32, r * 1.26), (.68, r * 1.26), (.78, r))]
        with part(f"gear{n}", (cx, -.95, cz)):
            prism(teeth, (0, 0, 0), .14, colour, bevel=.02)
            disc((0, -.14, 0), r * .34, .06, INK)


def pipeline() -> None:
    with part("hopper", (-4, 0, 0)):
        hopper()
    tube([(-3.7, 0, .25), (-2.6, -.1, .25), (-1.9, 0, .7)], .22, "#bfe8cc")
    with part("machine", (-1, 0, 0)):
        machine()
    box((1.5, 0, 0), (3, 1.2, .34), INK, bevel=.1)
    for i in range(9):
        cylinder((.25 + i * .31, 0, .3), .1, .08, STEEL, sides=16, bevel=.01)
    for i in range(3):
        with part(f"block{i}", (.2 + i * .95, 0, .4), loose=True):
            box((0, 0, 0), (.58, .58, .58), (RED, YELLOW, BLUE)[i], bevel=.08)
    slab((4.1, 0, 0), 2.2, 2.6, .16, WHITE, r=.2, flat=True)
    for col in range(3):
        for row in range(3):
            for level in range(3 - row):
                with part(f"tidy{col}{row}{level}", (3.45 + col * .65, .72 - row * .72, .14 + level * .58)):
                    box((0, 0, 0), (.55, .55, .55), (RED, YELLOW, BLUE)[col], bevel=.07)


def cabinet() -> None:
    """63 tables, 63 drawers, a lock on each one."""
    box((0, .5, 0), (4.5, 1.3, 3.5), "#dfe6e2", bevel=.1)
    for n in range(63):
        c, r = n % 9, n // 9
        with part(f"drawer{n}", (-1.96 + c * .49, -.15, 3.18 - r * .455)):
            slab((0, 0, 0), .45, .41, .07, WHITE if (c + r) % 2 else "#eef4f0", r=.05, bevel=.02)
            disc((0, -.07, 0), .075, .03, GREEN, glow=.5)
    with part("open", (0, -.1, 1.815)):
        box((0, .42, -.18), (.4, .8, .3), PAPER, bevel=.02)
        slab((0, 0, 0), .45, .41, .08, YELLOW, r=.05, bevel=.02)
        for i in range(3):
            box((0, .2 + i * .2, -.1), (.32, .04, .34), (RED, BLUE, LEAF)[i], bevel=.01)
    with part("key", (-.2, -2.3, .05), turn=90, loose=True):
        with group((-.9, 0, 0)):
            key((0, 0, 0), 0)


def assistants() -> None:
    """Three assistants plug into one app. 46 keys stand for the 46 tools they get."""
    cylinder((0, .1, 0), 1.35, .9, WHITE, sides=6, bevel=.1)
    cylinder((0, .1, .88), 1.15, .14, BLUE, sides=6, bevel=.04)
    with part("app", (0, .1, 1.02)):
        house((0, 0, 0), .62)
    for i, (name, colour, pale) in enumerate(ASSISTANTS):
        x = -1.75 + i * 1.75
        with part(f"chat{i}", (x, 1.75, 0)):
            box((0, .1, 0), (.9, .6, .12), STEEL)
            slab((0, 0, 1.2), 1.62, 2.1, .2, colour, r=.18, bevel=.06)
            slab((0, -.2, 1.05), 1.44, 1.56, .03, WHITE, r=.1, bevel=.01)
            text(name, (0, -.21, 2.02), .27, WHITE)
            for j, (dx, w, tone) in enumerate(((-.2, .85, pale), (.2, .9, colour), (-.15, 1, pale))):
                with part(f"message{j}", (dx, -.23, 1.6 - j * .4)):
                    slab((0, 0, 0), w, .28, .05, tone, r=.13)
        with part(f"plug{i}", (x * .86, .95, .42), turn=(-52, 0, 52)[i], loose=True):
            slab((0, 0, 0), .44, .4, .5, colour, r=.12, bevel=.05)
            for dx in (-.1, .1):
                box((dx, -.6, -.04), (.07, .2, .08), YELLOW, bevel=.01, metal=.8, rough=.3)
        tube([(x, 1.6, .1), (x * 1.05, 1.35, .1), (x * .95, 1.15, .4)], .07, colour)
    box((0, -1.7, 0), (4.9, 1.75, .26), INK, bevel=.1)
    for n in range(46):
        c, r = n % 12, n // 12
        with part(f"tool{n}", (-2.09 + c * .38, -1.12 - r * .38, .22)):
            box((0, 0, 0), (.32, .32, .2), (WHITE, MINT, "#8db9f3", WHITE, YELLOW, MINT, WHITE)[n * 5 % 7], bevel=.05)


def qr() -> list[tuple[int, int]]:
    """The look of a payment code. It is not a real one."""
    rng = random.Random(3)
    corner = {(c + dc, r + dr) for c, r in ((0, 0), (8, 0), (0, 8)) for dc in range(3) for dr in range(3) if (dc, dr) != (1, 1)}
    free = [(c, r) for c in range(11) for r in range(11) if not any(c0 - 1 <= c <= c0 + 3 and r0 - 1 <= r <= r0 + 3 for c0, r0 in ((0, 0), (8, 0), (0, 8)))]
    return sorted(corner) + rng.sample(free, 34)


def actions() -> None:
    """Sign in, pay, tell someone: three stops along one line."""
    tube([(-4.4, -.7, .05), (4.6, -.7, .05)], .07, CREAM, smooth=False, glow=.6)
    with part("lock", (-3.5, .1, 0), scale=.95):
        padlock()
    with part("signin", (-4.95, -.95, .1), loose=True):
        key((0, 0, 0), 0)
    with group((.1, .3, 0)):
        box((0, 0, 0), (1.6, .8, .16), STEEL)
        slab((0, 0, 1.4), 2.3, 2.6, .2, INK, r=.2, bevel=.06)
        slab((0, -.2, 1.5), 2, 2, .04, WHITE, r=.1)
        for c, r in qr():
            box((-.83 + c * .166, -.25, 2.25 - r * .166), (.15, .04, .15), INK, bevel=0)
        with part("scan", (0, -.3, 1.5)):
            slab((0, 0, 0), 2, .05, .04, GLOW, r=.02, bevel=0, glow=2)
        with part("paid", (.95, -.32, .5)):
            disc((0, 0, 0), .42, .1, GREEN)
            prism(scaled(CHECK, .6), (0, -.1, -.03), .07, WHITE, bevel=.01)
    with part("message", (3.9, .1, 1.75)):
        slab((0, 0, 0), 2.3, 1.35, .3, "#35b56a", r=.4, bevel=.09)
        prism([(-.8, -.45), (-.2, -.6), (-1, -1.05)], (0, 0, 0), .3, "#35b56a", bevel=.05)
        slab((-.15, -.3, .24), 1.4, .15, .05, WHITE, r=.07)
        slab((-.4, -.3, -.08), .9, .15, .05, WHITE, r=.07)
        for i in range(2):
            with part(f"tick{i}", (.52 + i * .24, -.3, -.28)):
                prism(scaled(CHECK, .36), (0, 0, 0), .06, "#bfe9ff", bevel=.01, glow=.5)
    cylinder((3.9, .1, 0), .5, .12, SLATE)
    cylinder((3.9, .1, .1), .06, 1, STEEL)


def scene() -> None:
    plate(GREEN, "#68b792")
    with part("pipeline", (0, 4.05, TOP)):
        pipeline()
    with part("cabinet", (-3, .35, TOP)):
        cabinet()
    with part("assistants", (2.75, -.05, TOP)):
        assistants()
    with part("actions", (0, -4.3, TOP)):
        actions()
