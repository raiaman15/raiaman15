"""2 Workshop: a brief, one shared context, a crew of agents, a check and a yes."""
from __future__ import annotations

from math import cos, pi, radians, sin

from art.kit import (AMBER, CHECK, FOREST, GLOW, INK, MINT, NAVY, OCHRE, SKY, TERRA, ball, box, cylinder, disc, eased, group,
                     lathe, part, prism, ring, rounded, scaled, show, slab, soft, tube)
from art.person import person
from art.things import TOP, cable, crate, lamp, mug, plant, plate, robot, stool

SEATS = ((-2.05, -.35), (-.15, -1.75), (1.75, -.75))  # where the three helpers stand around the shared context
BAYS = ((-1.75, -.5), (.1, -.5), (1.95, -.5))  # the places of the three builders


def brief() -> None:
    """A drafting table with the plan, three questions and good light."""
    for x in (-1.35, 1.35):
        for y in (-.62, .72):
            tube([(x * .82, y * .5, 1.02), (x, y, 0)], .055, "walnut", smooth=False)
        box((x * .9, .05, .42), (.06, 1.1, .08), "walnut", bevel=.015)
    box((0, .5, .44), (2.4, .07, .08), "walnut", bevel=.015)
    with group((0, 0, 1.05), tilt=16):
        box((0, 0, 0), (3.3, 2.05, .1), "oak", bevel=.03)
        box((0, -1.0, .1), (3.2, .07, .06), "brass", bevel=.012)
        with part("sheet", (-1.42, 0, .104)):
            show("blueprint", (1.42, .04, 0), 2.84, 1.72, flat=True, rough=.8)
        with part("roll", (-1.42, .04, .16)):
            cylinder((0, .86, 0), .065, 1.72, "#f0eadb", bevel=0, sides=14, rough=.8).rotation_euler = (radians(90), 0, 0)
        for i, (x, y, turn) in enumerate(((.62, -.52, -7), (1.1, -.42, 6), (1.18, .12, -4))):
            with part(f"note{i}", (x, y, .118), turn=turn):
                show(f"note{i}", (0, 0, 0), .42, .42, flat=True, rough=.8)
        with part("pencil", (0, 0, .11)):
            with group(tilt=34, lean=24):
                cylinder((0, 0, .07), .026, .5, OCHRE, bevel=0, sides=6)
                cylinder((0, 0, 0), .003, .07, "ash", top=.026, bevel=0, sides=6)
                cylinder((0, 0, .57), .027, .05, "steel", bevel=0, sides=8)
        prism([(0, 0), (.62, 0), (0, .62)], (-1.5, .22, .105), .02, "smoke", flat=True, bevel=0)
        box((-.9, -.88, .1), (1.2, .11, .02), "ash", bevel=.004)
    with group((-1.3, .8, 1.34)):
        lamp((0, 0, 0), turn=38, k=.95)
    with group((1.32, .84, 1.33)):
        cylinder((0, 0, 0), .13, .26, "leather", bevel=.015)
        for i, colour in enumerate((TERRA, NAVY, FOREST, OCHRE)):
            tube([(.04 * cos(i * 1.7), .04 * sin(i * 1.7), .1), (.1 * cos(i * 1.7), .1 * sin(i * 1.7), .52)], .018, colour, smooth=False)
    with group((1.75, .95, 0)):
        lathe(eased([(1e-5, 0), (.26, 0), (.3, .62), (.27, .62), (.24, .04), (1e-5, .04)], .02, 2), (0, 0, 0), "ash")
        for i in range(5):
            a = i * 1.26
            tube([(.08 * cos(a), .08 * sin(a), .05), (.17 * cos(a), .17 * sin(a), 1.02 + .09 * (i % 3))], .05, ("#f0eadb", "#2f5d9c")[i % 2], smooth=False)


def context() -> None:
    """One glass column with the facts of a project. Three helpers read the same."""
    cylinder((0, .85, 0), 1.0, .16, "walnut", bevel=.03)
    cylinder((0, .85, .16), .86, .1, "dark steel", bevel=.03)
    ring((0, .85, .27), .74, .03, AMBER, front=False, glow=1.6)
    for z in (.26, 2.6):
        cylinder((0, .85, z), .7, .12, "brass", bevel=.03)
    cylinder((0, .85, 2.72), .5, .1, "graphite", bevel=.03)
    lathe([(.62, .36), (.62, 2.62)], (0, .85, 0), "glass", sides=36)
    for i in range(3):
        a = pi / 6 + i * 2 * pi / 3
        tube([(.66 * cos(a), .85 + .66 * sin(a), .3), (.66 * cos(a), .85 + .66 * sin(a), 2.65)], .025, "brass", smooth=False)
    with part("core", (0, .85, 1.5)):
        cylinder((0, 0, -1.1), .05, 2.2, GLOW, bevel=0, glow=2.4, sides=12)
        for i in range(4):
            with part(f"page{i}", (0, 0, 0), turn=i * 90):
                show(f"page{i}", (0, -.4, .32), .5, .64, r=.03, glow=.7)
                with group((0, -.4, .32), turn=180):
                    slab((0, .004, 0), .5, .64, .004, "paper", r=.03, bevel=0)
                show(f"page{(i + 2) % 4}", (0, -.34, -.45), .5, .64, r=.03, glow=.7)
    for i, (x, y) in enumerate(SEATS):
        away = (x * .72, .85 + (y - .85) * .72)
        cable([(x * .35, .85 + (y - .85) * .35, .2), (x * .5, .85 + (y - .85) * .5, .04), (*away, .04), (x, y, .08)], "graphite", .045)
        with part(f"pulse{i}", (0, .85, .12), loose=True):
            ball((0, 0, 0), .09, GLOW, glow=3)
        cylinder((x, y, 0), .62, .09, "walnut", bevel=.025)
        ring((x, y, .095), .55, .018, AMBER, front=False, glow=1.2)
        with part(f"seat{i}", (x, y, .09), turn=(10, 6, -6)[i]):
            robot((0, 0, 0), (SKY, OCHRE, TERRA)[i], k=.68)
            with part("screen", (.02, -.62, .86), tilt=-14):
                slab((0, .02, 0), .76, .54, .03, "graphite", r=.05, bevel=.01)
                show("same", (0, -.012, 0), .7, .48, r=.03, glow=1)


def crew() -> None:
    """The planner fills a board, and three builders work side by side, each in its own bay."""
    with group((.1, 1.75, .35)):
        for x in (-1.9, 1.9):
            box((x, .16, -.35), (.1, .1, 2.6), "brass", bevel=.015)
        slab((0, .12, 1.35), 4.3, 2.3, .12, "graphite", r=.08, bevel=.025)
        show("board", (0, -.004, 1.35), 4.14, 2.14, r=.04, glow=.9, rough=.2)
        for c in range(3):
            for r in range(3):
                with part(f"task{c}{r}", (-1.37 + c * 1.37, -.03, 1.88 - r * .53)):
                    slab((0, 0, 0), 1.12, .44, .03, "paper", r=.03, bevel=.008)
                    show(f"task{(c + r) % 3}", (0, -.032, 0), 1.1, .42, r=.025, glow=.35)
                    with part("tick", (.42, -.045, .02)):
                        disc((0, 0, 0), .11, .03, FOREST)
                        prism(scaled(CHECK, .14), (0, -.03, 0), .015, "gloss", bevel=0)
    with part("planner", (-2.72, .75, 0), turn=-4):
        robot((0, 0, 0), TERRA, k=.95)
    for i, (x, y) in enumerate(BAYS):
        box((x, y - .62, 0), (1.5, .62, .5), "walnut", bevel=.025)
        box((x, y - .62, .5), (1.58, .7, .05), "ash", bevel=.012)
        box((x, y - .94, .16), (1.3, .012, .2), "ebony", bevel=0)
        box((x, y - .955, .39), (1.4, .012, .02), GLOW, bevel=0, glow=1.4)
        for s in (-1, 1):
            box((x + s * .86, y - .2, 0), (.035, 1.5, 1.35), "glass", bevel=0)
            box((x + s * .86, y - .2, 1.35), (.05, 1.52, .04), "brass", bevel=.008)
        with part(f"worker{i}", (x, y + .05, 0)):
            robot((0, 0, 0), (SKY, OCHRE, "#8ca58a")[i], k=.64)
        with group((x, y - .66, .55)):
            product(i)


def product(kind: int) -> None:
    """What a builder makes, in four pieces that arrive one by one: a page, a store of records, an app."""
    for j in range(4):
        with part(f"piece{kind}{j}", (0, 0, 0)):
            if kind == 0:
                if j == 0:
                    box((0, .05, 0), (.5, .3, .04), "steel", bevel=.012)
                elif j == 1:
                    box((0, .1, .04), (.08, .05, .2), "steel", bevel=.01)
                elif j == 2:
                    slab((0, .1, .5), .92, .64, .05, "graphite", r=.05, bevel=.012)
                else:
                    show("appweb", (0, .046, .5), .85, .57, r=.03, glow=.8)
            elif kind == 1:
                if j < 3:
                    cylinder((0, 0, .02 + j * .23), .3, .2, (NAVY, SKY, OCHRE)[j], bevel=.03, rough=.3)
                    ring((0, 0, .12 + j * .23), .303, .01, "steel", front=False)
                else:
                    cylinder((0, 0, .71), .2, .04, "brass", bevel=.012)
            elif j == 0:
                box((0, .06, 0), (.44, .34, .05), "oak", bevel=.015)
            elif j == 1:
                slab((0, .1, .5), .46, .86, .06, "graphite", r=.08, bevel=.018)
            elif j == 2:
                show("apptall", (0, .036, .5), .41, .8, r=.06, glow=.8)
            else:
                slab((0, .032, .86), .12, .025, .006, INK, r=.012, bevel=0)


def gate() -> None:
    """A belt from right to left, tests on the way, and his button at the end."""
    box((.75, .1, .4), (4.2, .98, .12), "dark steel", bevel=.025)
    box((.75, .1, .51), (4.1, .72, .025), "rubber", bevel=0)
    for i in range(20):
        box((-1.2 + i * .205, .1, .533), (.018, .7, .008), "#3d424d", bevel=0)
    for y in (-.35, .55):
        box((.75, y, .5), (4.2, .06, .09), "steel", bevel=.012)
    for x in (-1.1, 2.6):
        for y in (-.25, .45):
            box((x, y, 0), (.09, .09, .42), "dark steel", bevel=.012)
    with part("checker", (1.55, 1.05, 0)):
        robot((0, 0, 0), NAVY, k=.8)
        with part("lens", (-.5, -.55, .9)):
            ring((0, 0, .3), .27, .035, "brass")
            disc((0, .012, .3), .25, .02, "glass")
            cylinder((0, 0, -.28), .035, .32, "walnut", bevel=.01)
    with group((.35, 1.05, 0)):
        box((0, .05, 0), (.08, .08, 1.3), "brass", bevel=.012)
        box((0, .05, 0), (.5, .4, .05), "graphite", bevel=.015)
        slab((0, .05, 1.75), 1.12, 1, .06, "graphite", r=.06, bevel=.015)
        show("tests", (0, -.013, 1.75), 1.04, .92, r=.03, glow=1, rough=.2)
    for name, label in (("faulty", "labelbad"), ("good", "labelgood")):
        with part(name, (2.4, .1, .53), loose=True):
            box((0, 0, 0), (.62, .56, .5), "card", bevel=.015)
            box((0, 0, .5), (.14, .565, .006), "#e4cda2", bevel=0)
            box((0, -.281, .3), (.14, .004, .2), "#e4cda2", bevel=0)
            show(label, (0, -.288, .2), .4, .3, rough=.8)
    with group((-1.72, -.05, 0)):
        soft((0, 0, 0), (.72, .62, .8), "graphite", 6, 22)
        with group((0, 0, .78), tilt=14):
            cylinder((0, 0, 0), .3, .07, "brass", bevel=.02)
            with part("yes", (0, 0, .07)):
                lathe(eased([(1e-5, 0), (.22, 0), (.22, .1), (1e-5, .13)], .05, 3), (0, 0, 0), "#3fae78", glow=.9, rough=.25)
        show("approve", (0, -.316, .42), .5, .155, r=.03, rough=.35)
    ring((-1.0, .1, .54), .36, .02, MINT, front=False, glow=1.5)


def scene() -> None:
    plate("Workshop", "2", "walnut", "#84624a", tex="wood", rough=.5)
    with part("brief", (-3.65, -2.75, TOP), turn=5):
        brief()
    with part("me", (-1.05, -2.5, TOP), turn=-42):
        person()
    with part("context", (-2.95, 2.55, TOP)):
        context()
    with part("crew", (2.9, 2.75, TOP)):
        crew()
    with part("gate", (2.75, -2.95, TOP)):
        gate()
    with part("extras", (0, 0, TOP)):
        prism(rounded(5, 3.4, .1), (-3, -2.8, 0), .02, "#d9c6a5", flat=True, bevel=0, tex="linen", rough=.95)
        prism(rounded(4.6, 3, .06), (-3, -2.8, .015), .012, "#4b5f86", flat=True, bevel=0, tex="linen", rough=.95)
        plant((5.2, -4.9, 0), .85, 4, "low")
        plant((-5.25, -.75, 0), 1.2, 11, "leafy")
        plant((.35, 5.1, 0), 1.1, 2, "sharp", "#d9d3c6")
        crate((4.9, -1.15, 0), (.95, .75, .6), 14)
        for i, x in enumerate((4.72, 5.05)):
            box((x, -1.15, .06), (.26, .5, .4 + .1 * i), ("card", TERRA)[i], bevel=.015)
        stool((-.9, -.55, 0), .72)
        mug((-.9, -.55, .73), TERRA)
        crate((.55, -.9, 0), (.7, .5, .32), 24, "oak")


