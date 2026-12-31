"""4 Data and tools: a food mill, a wall of locked drawers, three assistants on one app, and three real actions."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (AMBER, CHECK, FOREST, MINT, NAVY, OCHRE, TERRA, ball, box, cylinder, disc, eased, gear, group,
                     lathe, part, prism, ring, rounded, scaled, show, slab, soft, tube)
from art.things import TOP, books, cable, crate, house, jar, mug, plant, plaque, plate, vegetable

FOOD = ("#b06a3a", "#d9a03f", "#c23f2c", "#3f7347", "#d98a5a", "#e9e2cf", "#b8341f", "#5f9258")
RAW = 28  # pieces that fall in
ACROSS, ROWS = 9, 7  # drawers


def hopper() -> None:
    """A steel funnel on brass legs, full of food."""
    rng = random.Random(4)
    lathe([(.24, 0), (.26, 0), (.26, .3), (1.12, 1.02), (1.16, 1.02), (1.16, 1.12), (1.09, 1.12), (.22, .36)], (0, 0, 0), "steel", sides=36)
    ring((0, 0, 1.1), 1.13, .035, "brass", front=False)
    for i in range(RAW):
        a, r = i * 2.4, .16 + .66 * (i / RAW) ** .5
        with part(f"raw{i}", (r * cos(a), r * sin(a), .82 + .2 * (i % 4) - .16 * r), turn=rng.uniform(0, 360), tilt=rng.uniform(-60, 60), loose=True):
            vegetable(i % 8, 1.05)


def machine() -> None:
    """The mill: food goes in at the top, wheels turn behind glass, and 42 small lamps show the jobs."""
    box((0, 0, 0), (2.5, 1.7, .16), "walnut", bevel=.04)
    box((0, 0, .16), (2.3, 1.5, 1.72), "#e9e2d2", bevel=.14, tex="grain", rough=.35)
    box((0, 0, 1.88), (2.0, 1.2, .1), "brass", bevel=.03)
    cylinder((-.35, 0, 1.94), .3, .22, "steel", bevel=.02)
    disc((-.52, -.75, .98), .64, .05, "brass")
    disc((-.52, -.79, .98), .57, .02, "#22303a")
    for i, (x, z, r, colour) in enumerate(((-.7, 1.1, .3, "copper"), (-.3, .8, .23, "steel"))):
        with part(f"gear{i}", (x, -.83, z)):
            prism(gear(12 if i == 0 else 9, r, .06), (0, 0, 0), .05, colour, bevel=.008)
            disc((0, -.05, 0), r * .3, .03, "brass")
    disc((-.52, -.9, .98), .57, .012, "glass")
    slab((.62, -.75, 1.0), .98, 1.34, .05, "graphite", r=.06, bevel=.015)
    show("jobs", (.62, -.802, 1.55), .88, .15, glow=1, rough=.2)
    for r in range(7):
        with part(f"jobs{r}", (.62, -.8, 1.38 - r * .152)):
            for c in range(6):
                slab(((c - 2.5) * .142, 0, 0), .105, .105, .03, MINT, r=.025, glow=.75, bevel=0)
    tube([(1.0, .35, 1.9), (1.0, .35, 2.35), (.6, .5, 2.6), (0, .5, 2.4), (0, .5, 1.9)], .07, "copper")
    ball((1.0, .35, 2.1), .11, "brass")


def rack() -> None:
    """Shelves where every jar has its place, and the recipes stand in order."""
    for x in (-1.42, 1.42):
        box((x, 0, 0), (.09, .72, 2.72), "walnut", bevel=.02)
    box((0, .33, .1), (2.8, .04, 2.6), "ash", bevel=0)
    for r in range(4):
        box((0, 0, .12 + r * .84), (2.8, .7, .07), "walnut", bevel=.015)
        box((0, -.35, .13 + r * .84), (2.76, .02, .05), "brass", bevel=.004)
    for r in range(3):
        for c in range(6):
            with part(f"tidy{r}{c}", (-1.14 + c * .456, -.08, .19 + r * .84)):
                if r < 2:
                    i = r * 4 + c // 2 if r == 0 else 3 + c // 2
                    jar((0, 0, 0), f"jar{i}", FOOD[i], .5, .185)
                else:
                    with group((0, 0, .27), tilt=-9):
                        slab((0, 0, 0), .4, .47, .03, "paper", r=.02, bevel=.006)
                        show(f"recipe{c // 2}", (0, -.032, 0), .37, .432, rough=.8)
    with group((0, 0, 2.72)):
        box((0, 0, 0), (1.7, .5, .32), "oak", bevel=.02)
        for i in range(9):
            slab((-.7 + i * .175, .08, .3), .02, .34, .3, ("paper", OCHRE, "paper", TERRA)[i % 4], r=.004, bevel=0)
        plaque("recipes", (0, -.26, .16), 1.0, .24)


def pipeline() -> None:
    with part("hopper", (-4.05, .05, .95)):
        hopper()
    for a in range(4):
        x, y = -4.05 + .72 * cos(a * pi / 2 + .785), .05 + .72 * sin(a * pi / 2 + .785)
        tube([(x, y, 1.7), (-4.05 + (x + 4.05) * 1.25, .05 + (y - .05) * 1.25, 0)], .045, "brass", smooth=False)
    tube([(-4.05, .05, 1.0), (-4.05, .05, .62), (-3.55, .05, .42), (-2.7, .05, .42)], .17, "steel")
    with part("machine", (-1.6, .05, 0)):
        machine()
    box((.95, -.05, .34), (2.9, .74, .1), "dark steel", bevel=.02)
    box((.95, -.05, .43), (2.85, .56, .025), "rubber", bevel=0)
    for x in (-.2, 2.1):
        box((x, -.05, 0), (.08, .6, .36), "dark steel", bevel=.01)
    for i in range(15):
        box((-.4 + i * .193, -.05, .455), (.016, .54, .007), "#3d424d", bevel=0)
    for i in range(3):
        with part(f"jar{i}", (-.35 + i * .95, -.05, .46), loose=True):
            jar((0, 0, 0), f"jar{(1, 3, 6)[i]}", FOOD[(1, 3, 6)[i]], .5, .185)
    with group((3.95, .1, 0), turn=-4):
        rack()


def cabinet() -> None:
    """Nine by seven drawers of steel, each with its own number and lock. One key opens one drawer."""
    wide, high = .37, .42
    w, h = ACROSS * wide, ROWS * high
    box((0, .5, 0), (w + .5, 1.12, .24), "walnut", bevel=.03)
    box((0, .5, .24), (w + .3, 1.0, h + .16), "walnut", bevel=.02)
    box((0, .5, h + .4), (w + .56, 1.16, .14), "walnut", bevel=.04)
    box((0, .5, h + .54), (w + .4, 1.0, .05), "brass", bevel=.015)
    for x in (-w / 2 - .09, w / 2 + .09):
        box((x, -.02, .24), (.09, .06, h + .16), "brass", bevel=.012)
    for n in range(ACROSS * ROWS):
        c, r = n % ACROSS, n // ACROSS
        with part("open" if n == 31 else f"drawer{n}", ((c - 4) * wide, -.012, .32 + (ROWS - 1 - r) * high + high / 2)):
            slab((0, 0, 0), wide - .025, high - .025, .035, "steel", r=.02, bevel=.008)
            show(f"num{n}", (0, -.037, .09), .15, .09, rough=.35)
            disc((0, -.034, -.07), .058, .025, "brass")
            slab((0, -.06, -.075), .016, .05, .004, "ink", r=.006, bevel=0)
            if n == 31:
                box((0, .45, -.16), (wide - .07, .84, .02), "steel", bevel=0)
                for s in (-1, 1):
                    box((s * (wide / 2 - .04), .45, -.16), (.012, .84, .24), "steel", bevel=0)
                for i in range(7):
                    with group((0, .1 + i * .11, 0), tilt=-8):
                        slab((0, 0, -.02), .27, .24, .012, ("paper", "#ffe2a4", "paper")[i % 3], r=.01, bevel=0)
    with part("key", (0, -.07, .32 + 3 * high + high / 2 - .07), loose=True):
        with group(tilt=90):  # the shaft points into the drawer
            cylinder((0, 0, .02), .035, .5, "brass", bevel=.008, sides=14)
            cylinder((0, 0, .4), .06, .06, "brass", bevel=.015, sides=14)
        ring((0, -.72, 0), .17, .035, "brass")
        with group((0, -.72, -.17)):
            tube([(0, 0, 0), (.02, -.02, -.16)], .012, TERRA)
            slab((.03, -.02, -.36), .26, .38, .02, "leather", r=.05, bevel=.006)
    plaque("tables", (0, -.085, h + .47 - .02), 1.7, .25)
    with group((0, 0, h + .59)):
        for i, (x, colour) in enumerate(((-1.35, FOREST), (-1.12, NAVY), (-.9, TERRA), (-.68, OCHRE))):
            box((x, .5, 0), (.2, .62, .72 - .06 * (i % 3)), colour, bevel=.02, tex="linen")
        soft((-.42, .5, 0), (.2, .5, .4), "brass", 5, 12)
        plant((1.2, .5, 0), .72, 5, "low", "#d9d3c6")


def tablet(i: int) -> None:
    """One assistant on its stand."""
    with part(f"chat{i}", (0, 0, 0)):
        box((0, .1, 0), (.7, .5, .06), "dark steel", bevel=.02)
        tube([(0, .16, .05), (0, .16, .75)], .05, "steel")
        with group((0, 0, 1.12), tilt=-10):
            slab((0, .06, 0), 1.24, 1.62, .07, "graphite", r=.12, bevel=.02)
            show(f"chat{i}", (0, -.0135, 0), 1.14, 1.52, r=.08, glow=.75, rough=.2)
            for j, (name, x, z) in enumerate(((f"ask{i}", .1, .28), (f"answer{i}", -.1, -.14))):
                with part(f"message{j}", (x, -.02, z)):
                    slab((0, 0, 0), .86, .33, .025, "paper", r=.07, bevel=.006)
                    show(name, (0, -.027, 0), .85, .32, r=.066, glow=.7)


def assistants() -> None:
    """Three assistants, one plug each, 46 keys, and the app at the other end."""
    box((0, -.05, 0), (4.5, 2.1, .2), "walnut", bevel=.05)
    box((0, -.05, .2), (4.3, 1.9, .03), "graphite", bevel=.01)
    for i in range(3):
        with group(((i - 1) * 1.55, 1.75, 0), turn=(8, 0, -8)[i]):
            tablet(i)
        cable([((i - 1) * 1.55, 1.8, .05), ((i - 1) * 1.55 + .2, 1.45, .06), ((i - 1) * 1.55, 1.25, .16), ((i - 1) * 1.55, 1.08, .16)], (FOREST, TERRA, NAVY)[i], .04)
        with part(f"plug{i}", ((i - 1) * 1.55, .98, .13)):
            soft((0, .06, -.09), (.32, .3, .2), (FOREST, TERRA, NAVY)[i], 6, 14)
            box((0, -.14, -.05), (.2, .12, .1), "steel", bevel=.01)
        ring(((i - 1) * 1.55, 1.005, .12), .17, .014, AMBER, glow=1.4)
    for n in range(46):
        row = n // 12
        many = 12 if row < 3 else 10
        with part(f"tool{n}", ((n % 12 - (many - 1) / 2) * .345, .66 - row * .4, .23)):
            box((0, 0, 0), (.31, .35, .1), "gloss", bevel=.03)
            show(f"cap{(n * 5 + row) % 11}", (0, 0, .102), .26, .23, flat=True, glow=.12, rough=.5)
    plaque("tools", (1.35, -1.135, .1), .74, .135)
    with part("app", (0, -1.95, 0)):
        cylinder((0, 0, 0), .98, .1, "walnut", bevel=.03)
        cylinder((0, 0, .1), .9, .05, "#6d9a62", bevel=.02, tex="grain", rough=.95)
        with group((0, .12, .14)):
            house(.58, "#a94a34")
        for x, y in ((-.68, -.25), (.7, -.2), (.76, .1)):
            soft((x, y, .13), (.24, .24, .24), FOREST, 3, 10, tex="grain", rough=.95)
    for x in (-.5, 0, .5):
        tube([(x * .8, -1.05, .1), (x, -1.2, .03), (x * .6, -1.35, .05)], .022, AMBER, glow=1.2)


def padlock() -> None:
    """A brass lock, as tall as a chair. Part of it: the shackle."""
    with part("shackle", (-.36, 0, .98)):
        tube([(0, 0, -.3), (0, 0, .28), (.1, 0, .56), (.36, 0, .7), (.62, 0, .56), (.72, 0, .28), (.72, 0, -.02)], .085, "steel")
    soft((0, 0, 0), (1.3, .52, 1.02), "brass", 9, 26)
    slab((0, -.25, .5), .9, .66, .03, "#a87a3c", r=.08, bevel=.01, metal=.95, tex="brushed", rough=.35)
    disc((0, -.28, .56), .13, .02, "ink")
    prism([(-.045, 0), (.045, 0), (.075, -.26), (-.075, -.26)], (0, -.28, .54), .02, "ink", bevel=0)
    screws_at = ((-.37, .27), (.37, .27), (-.37, .73), (.37, .73))
    for x, z in screws_at:
        disc((x, -.28, z), .032, .012, "steel")


def actions() -> None:
    """Sign in, pay, tell someone."""
    with group((-3.7, 0, 0)):
        box((0, 0, 0), (2.6, 1.3, .12), "walnut", bevel=.03)
        with group((-.62, .1, .12), turn=6):
            slab((0, .12, .84), 1.12, 1.36, .07, "graphite", r=.09, bevel=.02)
            show("signin", (0, .0495, .84), 1.03, 1.25, r=.06, glow=.95, rough=.2)
            box((0, .16, 0), (.5, .3, .2), "steel", bevel=.02)
        with part("lock", (.62, -.05, .12)):
            padlock()
        with part("signin", (.62, -.36, .68), loose=True):
            with group(tilt=90):
                cylinder((0, 0, -.02), .045, .6, "steel", bevel=.01, sides=14)
            box((.07, -.02, -.04), (.13, .1, .07), "steel", bevel=.01)
            ring((0, -.82, 0), .22, .045, "steel")
            disc((0, -.8, 0), .1, .03, TERRA)
    with group((.05, .1, 0)):
        box((0, 0, 0), (2.4, 1.2, .12), "walnut", bevel=.03)
        with group((-.35, .18, .12)):
            box((0, .06, 0), (1.0, .5, .08), "brass", bevel=.02)
            with group((0, 0, .98), tilt=-7):
                slab((0, .06, 0), 1.4, 1.78, .05, "gloss", r=.07, bevel=.015)
                show("qr", (0, .0085, 0), 1.3, 1.66, r=.04, rough=.25)
                with part("scan", (0, -.02, .05)):
                    box((0, 0, -.015), (1.16, .02, .03), MINT, bevel=0, glow=2)
        with group((.8, .02, .12), turn=-8):
            soft((0, 0, 0), (.62, .5, .86), TERRA, 5, 18)
            for r in range(5):
                for c in range(5):
                    disc(((c - 2) * .075, -.243, .3 + r * .075), .019, .012, "ink")
            slab((0, -.235, .68), .3, .07, .015, "#7d2f1b", r=.03, bevel=0)
            with part("paid", (0, -.3, 1.16)):
                disc((0, 0, 0), .27, .08, FOREST, rough=.25)
                prism(scaled(CHECK, .32), (0, -.08, 0), .03, "gloss", bevel=.006)
        for i, (x, y, n) in enumerate(((.42, -.42, 4), (.68, -.45, 2), (-1.02, -.25, 3))):
            for j in range(n):
                cylinder((x + .01 * (j % 2), y, .12 + j * .035), .12, .032, "brass", bevel=.008, sides=20)
    with group((3.75, 0, 0), turn=-4):
        box((0, 0, 0), (2.3, 1.2, .12), "walnut", bevel=.03)
        with group((-.35, .22, .12)):
            box((0, .05, 0), (.62, .46, .09), "brass", bevel=.02)
            with group((0, 0, 1.13), tilt=-9):
                slab((0, .05, 0), 1.06, 2.06, .1, "graphite", r=.17, bevel=.03)
                show("phonechat", (0, -.053, 0), .95, 1.92, r=.12, glow=.7, rough=.15)
                slab((0, -.054, .88), .26, .055, .006, "ink", r=.027, bevel=0)
        with part("message", (.42, -.42, 1.06)):
            slab((0, 0, 0), 1.36, .74, .07, "#cdeecb", r=.12, bevel=.02)
            prism([(-.5, -.36), (-.24, -.36), (-.52, -.56)], (0, 0, 0), .07, "#cdeecb", bevel=.01)
            show("sent", (0, -.0715, 0), 1.3, .69, r=.1, glow=.35)
            for i in range(2):
                with part(f"tick{i}", (.36 + i * .11, -.08, -.22)):
                    prism(scaled(CHECK, .19), (0, 0, 0), .025, "#3a86d6", bevel=0, glow=.4)


def scene() -> None:
    plate("Data and tools", "4", FOREST, "green marble")
    with part("pipeline", (0, 4.1, TOP)):
        pipeline()
    with part("cabinet", (-3.35, .75, TOP), turn=5):
        cabinet()
    with part("assistants", (2.75, .15, TOP)):
        assistants()
    with part("actions", (0, -4.35, TOP)):
        actions()
    with part("extras", (0, 0, TOP)):
        prism(rounded(4.3, 2.2, .1), (-3.2, -1.3, 0), .02, "#e2d8c0", flat=True, bevel=0, tex="linen", rough=.95)
        prism(rounded(3.9, 1.8, .06), (-3.2, -1.3, .015), .012, "#8a5a44", flat=True, bevel=0, tex="linen", rough=.95)
        with group((-4.75, -1.5, 0), turn=12):
            box((0, 0, 0), (.9, .75, .62), "oak", bevel=.02)
            with group((0, 0, .63), turn=-14):
                slab((0, 0, 0), .5, .6, .02, "paper", r=.01, flat=True, bevel=0)
                show("ledger", (0, 0, .022), .47, .565, flat=True)
        mug((-4.5, -1.2, .62), TERRA)
        books((-1.55, -1.85, .03), [("num7", NAVY, .16), ("num3", OCHRE, .14), ("num9", TERRA, .15)], 18, .8, .58)
        plant((-.62, .9, 0), 1.0, 31, "leafy", "#d9d3c6")
        plant((5.25, -2.5, 0), .9, 32, "low")
        crate((-5.0, 2.55, 0), (1.0, .72, .42), 6)
        for i, (x, y) in enumerate(((-5.25, 2.5), (-5.0, 2.68), (-4.78, 2.45), (-5.1, 2.35))):
            with group((x, y, .44), turn=i * 50, tilt=30 * (i % 2)):
                vegetable((0, 5, 3, 0)[i], 1)


