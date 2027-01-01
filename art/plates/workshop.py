"""2 Workshop: a brief, one shared context, a crew of agents, a check and a yes."""
from __future__ import annotations

from math import cos, radians, sin

from art.kit import (CORAL, FOREST, GLOW, MINT, NAVY, OCHRE, PLUM, SKY, TEAL, TERRA, ball, box, cylinder, disc,
                     eased, group, lathe, part, prism, ring, rounded, show, slab, soft, tube)
from art.plates.plates import base
from art.things import TOP, belt, cable, crate, face, lamp, mug, plant, robot, stool, tick

SEATS = ((-2.05, -.35), (-.15, -1.75), (1.75, -.75))  # where the three helpers stand around the shared context
BAYS = ((-1.75, -.5), (.1, -.5), (1.95, -.5))  # the places of the three builders


def brief() -> None:
    """A drafting table with the plan and three questions. A helper reads along."""
    for x in (-1.3, 1.3):
        for y in (-.6, .7):
            tube([(x * .82, y * .5, 1.0), (x, y, .07)], .08, "walnut", smooth=False)
    with group((0, 0, 1.0), tilt=16):
        prism(rounded(3.4, 2.15, .24), (0, 0, 0), .16, "oak", flat=True, bevel=.06)
        with part("sheet", (-1.42, 0, .168)):
            show("blueprint", (1.42, .04, 0), 2.84, 1.72, r=.1, flat=True, rough=.5)
        with part("roll", (-1.42, .04, .24)):
            cylinder((0, .86, 0), .08, 1.72, "#dfe6ff", bevel=.03, sides=20).rotation_euler = (radians(90), 0, 0)
        for i, (x, y, turn) in enumerate(((.62, -.52, -7), (1.1, -.42, 6), (1.18, .12, -4))):
            with part(f"note{i}", (x, y, .17), turn=turn):
                prism(rounded(.46, .46, .07), (0, 0, 0), .03, (OCHRE, SKY, "#ffb9ab")[i], flat=True, bevel=.01)
                show(f"note{i}", (0, 0, .0315), .42, .42, r=.05, flat=True, rough=.5)
        with part("pencil", (0, 0, .175)):
            with group(tilt=34, lean=24):
                lathe([(1e-5, 0), (.018, .03), (.055, .15)], (0, 0, 0), "ash", sides=18)
                lathe([(.055, .15), (.058, .17), (.058, .6)], (0, 0, 0), OCHRE, sides=18)
                lathe(eased([(.06, .6), (.062, .66), (.056, .76), (1e-5, .78)], .02, 3), (0, 0, 0), CORAL, sides=18)
    with group((-1.25, .84, 1.37)):
        lamp((0, 0, 0), turn=38, k=.9)
    with group((1.3, .86, 1.37)):
        lathe(eased([(1e-5, 0), (.14, 0), (.16, .3), (.12, .3), (.11, .05), (1e-5, .05)], .03, 3), (0, 0, 0), "milk")
        for i, colour in enumerate((TERRA, NAVY, FOREST)):
            a = i * 2.1
            tube([(.04 * cos(a), .04 * sin(a), .1), (.1 * cos(a), .1 * sin(a), .52)], .03, colour, smooth=False)
    with part("reader", (2.5, .1, 0), turn=-46):
        robot((0, 0, 0), OCHRE, k=.98)


def column() -> None:
    """A big glass jar that holds the facts, with a face on its foot."""
    lathe(eased([(1e-5, 0), (1.02, 0), (1.0, .62), (.74, .7), (1e-5, .7)], .16, 6), (0, 0, 0), "milk", sides=52)
    with group((0, -.99, .33)):
        face((0, -.01, .03), 1.25, .24, .5)
    ring((0, 0, .7), .8, .05, "brass", front=False)
    lathe(eased([(.7, .7), (.84, .95), (.84, 2.3), (.66, 2.62)], .22, 6), (0, 0, 0), "glass", sides=48)
    lathe(eased([(1e-5, 2.58), (.78, 2.58), (.74, 2.84), (1e-5, 2.9)], .1, 5), (0, 0, 0), TERRA, sides=48)
    ball((0, 0, 2.98), .14, "brass")


def context() -> None:
    """One jar with the facts of a project. Three helpers read the same."""
    with group((0, .85, 0)):
        column()
    with part("core", (0, .85, 1.62)):
        ball((0, 0, 0), .15, GLOW, glow=2)
        for i in range(4):
            with part(f"page{i}", (0, 0, 0), turn=i * 90):
                for name, z in ((f"page{i}", .36), (f"page{(i + 2) % 4}", -.42)):
                    slab((0, -.42, z), .54, .68, .04, "paper", r=.08, bevel=.014)
                    show(name, (0, -.4615, z), .48, .62, r=.05, glow=.5)
                    with group((0, -.4185, z), turn=180):
                        show(name, (0, 0, 0), .48, .62, r=.05, glow=.5)
    for i, (x, y) in enumerate(SEATS):
        away = (x * .72, .85 + (y - .85) * .72)
        cable([(x * .35, .85 + (y - .85) * .35, .12), (x * .5, .85 + (y - .85) * .5, .05), (*away, .05), (x, y, .08)], (SKY, OCHRE, CORAL)[i], .055)
        with part(f"pulse{i}", (0, .85, .14), loose=True):
            ball((0, 0, 0), .11, GLOW, glow=2.6)
        cylinder((x, y, 0), .68, .13, "milk", bevel=.05)
        with part(f"seat{i}", (x, y, .12), turn=(10, 6, -6)[i]):
            robot((0, 0, 0), (SKY, OCHRE, TERRA)[i], k=.72)
            with part("screen", (.02, -.68, .86), tilt=-14):
                slab((0, .02, 0), .78, .56, .07, "milk", r=.1, bevel=.025)
                show("same", (0, -.0515, 0), .68, .46, r=.07, glow=.9)


def crew() -> None:
    """The planner fills a board, and three builders work side by side, each at its own round desk."""
    with group((.1, 1.75, .35)):
        for x in (-1.8, 1.8):
            tube([(x, .2, 1.0), (x, .2, -.29)], .09, "walnut", smooth=False)
        slab((0, .17, 1.35), 4.44, 2.44, .18, "milk", r=.26, bevel=.07)
        show("board", (0, -.0115, 1.35), 4.14, 2.14, r=.17, glow=.85, rough=.2)
        for c in range(3):
            for r in range(3):
                with part(f"task{c}{r}", (-1.37 + c * 1.37, -.03, 1.88 - r * .53)):
                    slab((0, 0, 0), 1.14, .45, .05, "gloss", r=.1, bevel=.018)
                    show(f"task{(c + r) % 3}", (0, -.0515, 0), 1.06, .38, r=.08, glow=.35)
                    with part("tick", (.42, -.055, .02)):
                        tick(.5)
    with part("planner", (-2.72, .75, 0), turn=-4):
        robot((0, 0, 0), TERRA, k=1)
    for i, (x, y) in enumerate(BAYS):
        cylinder((x, y - .1, 0), .88, .05, ("#d3e6fb", "#fdebc2", "#d5f1de")[i], bevel=.02)
        lathe(eased([(1e-5, 0), (.36, 0), (.2, .12), (.16, .4), (1e-5, .4)], .06, 4), (x, y - .6, .03), "milk")
        prism(rounded(1.42, .72, .34), (x, y - .6, .42), .13, "oak", flat=True, bevel=.05)
        with part(f"worker{i}", (x, y + .05, .04)):
            robot((0, 0, 0), (SKY, OCHRE, FOREST)[i], k=.68)
        with group((x, y - .64, .55)):
            product(i)


def product(kind: int) -> None:
    """What a builder makes, in four pieces that arrive one by one: a page, a store of records, an app."""
    for j in range(4):
        with part(f"piece{kind}{j}", (0, 0, 0)):
            if kind == 0:
                if j == 0:
                    cylinder((0, .08, 0), .22, .06, "milk", bevel=.025)
                elif j == 1:
                    tube([(0, .1, .04), (0, .1, .3)], .05, "milk", smooth=False)
                elif j == 2:
                    slab((0, .12, .52), .98, .7, .1, "milk", r=.11, bevel=.035)
                else:
                    show("appweb", (0, .0185, .52), .86, .58, r=.07, glow=.8)
            elif kind == 1:
                if j < 3:
                    cylinder((0, 0, .01 + j * .24), .33, .225, (NAVY, SKY, OCHRE)[j], bevel=.08)
                    if j == 1:
                        face((0, -.345, .38), .55, .18, .5)
                else:
                    ball((0, 0, .79), .08, CORAL)
            elif j == 0:
                cylinder((0, .06, 0), .24, .07, "milk", bevel=.03)
            elif j == 1:
                slab((0, .12, .5), .52, .92, .11, TERRA, r=.13, bevel=.04)
            elif j == 2:
                show("apptall", (0, .0085, .5), .42, .8, r=.09, glow=.8)
            else:
                ball((0, .01, .96), .035, "milk")


def scanner() -> None:
    """The gate itself: everything goes through its mouth, and it looks closely."""
    for y in (-.62, .82):
        box((0, y, 0), (.66, .3, 1.3), "milk", bevel=.12)
    soft((0, .1, 1.08), (.9, 1.86, .86), "milk", 4, 36)
    with group((0, -.805, 1.5)):
        face((0, -.005, .02), .78, .19, .2)
    ball((0, .1, 2.0), .12, MINT, glow=1.2)


def gate() -> None:
    """A belt from right to left, tests on the way, and his button at the end."""
    belt(4.5, .96, .54, .75)
    with group((-.35, 0, 0)):
        scanner()
    with part("checker", (1.7, 1.12, 0)):
        robot((0, 0, 0), NAVY, k=.84)
        with part("lens", (-.5, -.55, .9)):
            ring((0, 0, .3), .27, .06, OCHRE)
            disc((0, .012, .3), .25, .03, "glass")
            tube([(0, 0, .02), (0, 0, -.28)], .055, "walnut", smooth=False)
    with group((.5, 1.15, 0)):
        cylinder((0, .05, 0), .32, .08, "milk", bevel=.03)
        tube([(0, .08, .05), (0, .08, 1.4)], .07, "milk", smooth=False)
        slab((0, .08, 1.85), 1.2, 1.08, .14, "milk", r=.15, bevel=.05)
        show("tests", (0, -.0615, 1.85), 1.04, .92, r=.1, glow=.9, rough=.2)
    for name, label, colour in (("faulty", "labelbad", "#ffb3a3"), ("good", "labelgood", "#a8e6c0")):
        with part(name, (2.4, .1, .54), loose=True):
            box((0, 0, 0), (.64, .6, .54), colour, bevel=.11)
            box((0, 0, .505), (.15, .5, .04), "milk", bevel=.015)
            show(label, (0, -.3015, .25), .42, .32, r=.06, rough=.5)
    with group((-1.95, -.1, 0)):
        soft((0, 0, 0), (.95, .86, .84), TERRA, 3.4, 36)
        cylinder((0, 0, .76), .35, .12, "milk", bevel=.045)
        with part("yes", (0, 0, .86)):
            lathe(eased([(1e-5, 0), (.27, 0), (.26, .13), (1e-5, .18)], .08, 5), (0, 0, 0), "#5fd6a0", glow=.9, rough=.2, sides=36)
        show("approve", (0, -.4315, .44), .58, .18, r=.07, rough=.35)


def scene() -> None:
    base("workshop")
    with part("brief", (-3.65, -2.75, TOP), turn=5):
        brief()
    with part("context", (-2.95, 2.55, TOP)):
        context()
    with part("crew", (2.9, 2.75, TOP)):
        crew()
    with part("gate", (2.75, -2.95, TOP)):
        gate()
    with part("extras", (0, 0, TOP)):
        prism(rounded(5.2, 3.5, 1.3), (-3, -2.8, 0), .05, "#fff0dd", flat=True, bevel=.02, rough=.7)
        prism(rounded(4.7, 3, 1.1), (-3, -2.8, .035), .03, "#fcd9a4", flat=True, bevel=.01, rough=.7)
        cylinder((-2.95, 3.3, 0), 2.35, .05, "#fbcab8", bevel=.02)
        plant((5.1, -4.95, 0), .9, 4, "low", TEAL)
        plant((-5.25, -.7, 0), 1.2, 11, "leafy", "milk")
        plant((.35, 5.1, 0), 1.1, 2, "sharp", OCHRE)
        crate((4.95, -1.1, 0), (.95, .75, .5), 14)
        for x, y, colour in ((4.75, -1.15, SKY), (5.1, -1.0, CORAL), (5.0, -1.25, PLUM)):
            ball((x, y, .46), .19, colour)
        stool((.3, -.95, 0), .74, SKY)
        mug((.3, -.95, .76), TERRA)
