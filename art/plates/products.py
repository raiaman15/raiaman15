"""The top plate: nine finished products, each on its own round-edged plinth with its name in gold."""
from __future__ import annotations

from collections.abc import Callable
from math import cos, pi, sin

from art.kit import (CHECK, CORAL, FERN, FOREST, GLOW, HEART, INK, MINT, NAVY, OCHRE, PLUM, SKY, TEAL, TERRA, ball,
                     box, cylinder, disc, eased, group, lathe, part, prism, ring, rounded, scaled, show, slab, soft,
                     tube)
from art.plates.intelligence import camera
from art.plates.interface import door_key, sofa
from art.plates.plates import base
from art.things import TOP, books, face, house, plant, plaque, robot, tick, vegetable

SIDE = 3.3  # of a plinth
HIGH = .34
ROSE = "#f4705f"


def bush(x: float, y: float, k: float = .3) -> None:
    ball((x, y, .05 + k * .4), k * .55, FERN)


def lawn(w: float = 2.95, d: float = 2.95) -> None:
    prism(rounded(w, d, .5), (0, 0, -.13), .2, "#a6e2b1", flat=True, bevel=.07)


def mat(colour: str) -> None:
    prism(rounded(2.9, 2.8, .5), (0, 0, -.13), .2, colour, flat=True, bevel=.07, rough=.6)


def easemylease() -> None:
    """A home to let, straight from its owner, and the keys to it."""
    lawn()
    with part("home", (-.12, .32, .06)):
        house(1.02, TERRA)
    for i in range(3):
        slab((-.55 + .04 * (i % 2), -.9 - i * .2, .06), .44, .16, .035, "ash", r=.078, flat=True, bevel=.014)
    for x, y, k in ((-1.25, -.75, .34), (-1.02, -.95, .22), (.95, -.72, .3), (1.22, .3, .34)):
        bush(x, y, k)
    with part("sign", (.98, -1.08, .06)):
        tube([(0, .05, 0), (0, .05, .7)], .05, "walnut", smooth=False)
        slab((0, .04, .68), .74, .5, .08, "walnut", r=.11, bevel=.028)
        show("tolet", (0, -.0415, .68), .6, .37, r=.06, rough=.5)
    with part("keys", (-.2, -1.22, .42)):
        with group(scale=.42, lean=14):
            door_key("copper")
        with group((.12, -.12, .1), scale=.42, lean=34):
            door_key("brass")


def smart_home() -> None:
    """An open home. Its devices light up and answer each other."""
    prism(rounded(2.9, 2.7, .2), (0, 0, -.1), .22, "oak", flat=True, bevel=.045)
    box((0, 1.22, .08), (2.84, .16, 1.68), "milk", bevel=.065)
    box((-1.33, 0, .08), (.16, 2.56, 1.68), "milk", bevel=.065)
    prism(rounded(1.9, 1.4, .5), (.1, -.1, .11), .025, "#d3e6fb", flat=True, bevel=.008, rough=.7)
    with group((-.82, -.34, .12), turn=90, scale=1.25):
        sofa(1.2, TERRA)
    cylinder((.25, -.25, .12), .08, .2, "walnut", bevel=.02)
    cylinder((.25, -.25, .3), .32, .07, "oak", bevel=.03)
    box((.1, 1.0, .12), (1.7, .34, .27), "walnut", bevel=.07)
    for i in range(3):
        slab((-.45 + i * .55, .84, .25), .48, .17, .025, "oak", r=.06, bevel=.008)
    with group((-1.25, -.35, 1.2), turn=90):
        slab((0, 0, 0), .84, .66, .045, "walnut", r=.13, bevel=.015)
        slab((0, -.047, 0), .7, .52, .008, "#ffe6b3", r=.08, bevel=0, glow=.75)
    slab((-.92, 1.145, 1.2), .4, .48, .045, "walnut", r=.08, bevel=.014)
    show("wallart", (-.92, 1.0985, 1.2), .3, .375, r=.05)
    plant((1.12, .9, .11), .52, 61, "low", TERRA)
    with part("device0", (.1, 1.1, .9)):
        slab((0, 0, 0), 1.24, .78, .07, "milk", r=.1, bevel=.022)
        show("tv", (0, -.0715, 0), 1.1, .64, r=.07, glow=1.05)
    with part("device1", (-1.0, .72, .12)):
        cylinder((0, 0, 0), .15, .05, "brass", bevel=.02)
        cylinder((0, 0, .02), .022, .9, "brass", bevel=0, sides=12)
        ball((0, 0, .98), .19, GLOW, glow=1.7)
    with part("device2", (.8, .96, .38)):
        lathe(eased([(1e-5, 0), (.115, 0), (.1, .28), (1e-5, .3)], .045, 4), (0, 0, 0), TEAL, sides=32)
        ring((0, 0, .295), .055, .014, MINT, front=False, glow=1.8)
    with part("device3", (.95, 1.13, 1.38)):
        soft((0, -.06, -.1), (.7, .24, .27), "gloss", 3.6, 24)
        slab((0, -.172, .0), .42, .035, .012, SKY, r=.017, bevel=0, glow=1.6)
    with part("device4", (.95, -.45, .12)):
        cylinder((0, 0, 0), .25, .12, "milk", bevel=.05)
        ring((0, 0, .12), .13, .018, MINT, front=False, glow=1.8)


def myfoodcraving() -> None:
    """A smiling pot on a stove. The lid lifts, fresh food comes up, and the app shows the dish."""
    mat("#fdeccb")
    with group((-.4, .3, .07)):
        soft((0, 0, 0), (1.8, 1.56, .3), "milk", 5, 34)
        for i in range(3):
            ball((-.45 + i * .45, -.76, .15), .075, OCHRE)
        lathe(eased([(1e-5, .3), (.68, .3), (.74, 1.0), (.66, 1.05), (.62, .42), (1e-5, .42)], .11, 6), (0, 0, 0), TERRA, sides=56)
        with group((0, -.715, .66)):
            face((0, -.01, .04), 1.15, .22, .55)
        cylinder((0, 0, .84), .63, .04, OCHRE, bevel=0, sides=40, rough=.25)
        for s in (-1, 1):
            tube([(s * .68, -.16, .84), (s * .9, -.12, .88), (s * .9, .12, .88), (s * .68, .16, .84)], .06, OCHRE)
        for i in range(6):
            a = i * 1.05
            with part(f"food{i}", (.34 * cos(a), .34 * sin(a), .84), turn=i * 60, tilt=20 * (i % 3), loose=True):
                vegetable((0, 1, 6, 5, 2, 3)[i], 1.0)
        with part("lid", (0, 0, 1.05), loose=True):
            lathe([(1e-5, .27), (.2, .255), (.42, .2), (.6, .12), (.73, .02), (.74, -.01), (.7, -.02)][::-1], (0, 0, 0), TERRA, sides=56)
            ball((0, 0, .34), .12, OCHRE)
    with group((.98, -.5, .07), turn=-14):
        soft((0, .08, -.03), (.74, .5, .18), FOREST, 3.4, 20)
        with group((0, 0, .8), tilt=-10):
            slab((0, .07, 0), 1.24, 1.36, .12, FOREST, r=.17, bevel=.042)
            show("dish", (0, -.0515, 0), 1.09, 1.19, r=.12, glow=.65, rough=.2)
    with group((-.55, -1.0, .06), turn=8):
        prism(rounded(1.2, .54, .2), (0, 0, 0), .08, "oak", flat=True, bevel=.03)
        for i, (kind, x, y) in enumerate(((3, -.34, .02), (0, .02, .05), (7, .38, -.02))):
            with group((x, y, (.2, .22, .25)[i]), tilt=90 if kind == 3 else 0):
                vegetable(kind, .95)


def picartist() -> None:
    """A camera with one big eye, and the prints that come out of it."""
    mat("#e5dcfb")
    lathe(eased([(1e-5, 0), (1.12, 0), (1.06, .44), (1e-5, .44)], .13, 6), (-.05, .52, .05), PLUM, sides=52)
    with part("camera", (-.05, .5, .49)):
        with group(scale=1.4):
            camera()
    for i, name in enumerate(("lake", "hills", "beach")):
        with part(f"print{i}", (-.9 + i * .9, -.88, .07), turn=(9, 0, -8)[i]):
            soft((0, .06, -.03), (.5, .32, .13), (SKY, OCHRE, TEAL)[i], 3.4, 18)
            with group((0, 0, .38), tilt=-14):
                slab((0, .04, 0), .84, .7, .06, "gloss", r=.1, bevel=.02)
                show(name, (0, -.0215, .03), .72, .5, r=.06, glow=.3)
                with part("star", (.33, -.04, .27)):
                    tick(.56, "#f7b23e")


def easemydisease() -> None:
    """A clinic with a beating heart."""
    lawn()
    with group((0, .28, .06)):
        prism(rounded(2.5, 1.7, .2), (0, 0, 0), .09, "ash", flat=True, bevel=.035)
        box((0, 0, .06), (2.24, 1.44, 1.04), "milk", bevel=.15)
        box((0, .1, 1.0), (1.54, 1.12, .74), "milk", bevel=.15)
        for x in (-.75, .75):
            slab((x, -.71, .58), .6, .62, .04, TEAL, r=.14, bevel=.014)
            slab((x, -.752, .58), .49, .51, .008, "#cdeefa", r=.1, bevel=0, glow=.5, rough=.1)
        with group((0, -.46, 1.42)):
            face((0, -.0, .0), 1.0, .22)
        with group((1.12, 0, 0), turn=90):
            for x in (-.34, .34):
                slab((x, .01, .58), .5, .54, .04, TEAL, r=.13, bevel=.014)
                slab((x, -.032, .58), .4, .44, .008, "#cdeefa", r=.09, bevel=0, glow=.45, rough=.1)
        slab((0, -.71, .47), .64, .82, .05, TEAL, r=.2, bevel=.018)
        slab((0, -.762, .46), .5, .68, .008, "#cdeefa", r=.15, bevel=0, glow=.6, rough=.1)
        box((0, -.84, .96), (.98, .44, .11), TEAL, bevel=.045)
        slab((0, -.86, 1.17), .92, .27, .09, TEAL, r=.1, bevel=.03)
        show("clinic", (0, -.9515, 1.17), .74, .19, r=.05, glow=.3)
    with part("heart", (0, .38, 2.38)):
        prism(scaled(HEART, .98), (0, .17, 0), .34, ROSE, bevel=.14, rough=.18)
        face((0, -.175, .08), .95, .17)
    for x, y, k in ((-1.25, -.9, .38), (-.95, -1.1, .24), (1.2, -.95, .4)):
        bush(x, y, k)
    for i in range(3):
        slab((0, -.82 - i * .23, .06), .6, .18, .035, "ash", r=.088, flat=True, bevel=.014)


def desk(i: int) -> None:
    """A school desk, and what lies on it."""
    prism(rounded(.82, .54, .12), (0, 0, .48), .09, "oak", flat=True, bevel=.035)
    for a in (-.3, .3):
        for b in (-.16, .16):
            tube([(a, b, .5), (a * 1.08, b * 1.1, .04)], .04, (SKY, OCHRE, CORAL)[i], smooth=False)
    if i == 0:
        books((0, .02, .57), [("note0", NAVY, .09), ("note1", TERRA, .08)], 10, .4, .28)
    elif i == 1:
        soft((0, 0, .55), (.4, .28, .42), OCHRE, 3.2, 24)
        soft((0, -.13, .59), (.28, .12, .18), TERRA, 3, 18)
    else:
        lathe(eased([(1e-5, .57), (.08, .57), (.085, .72), (1e-5, .72)], .02, 3), (0, 0, 0), SKY, sides=24)
        for k in range(3):
            tube([(0, 0, .62), (.05 * (k - 1), .02, .88)], .022, (OCHRE, TERRA, NAVY)[k], smooth=False)


def ngo_help() -> None:
    """A giving jar with a smile. A coin drops in, and desks for a school stand behind it."""
    mat("#d5f1de")
    for i, x in enumerate((-.86, .1, 1.0)):
        with group((x, .88, .06), turn=(6, -3, 5)[i]):
            desk(i)
    with part("box", (-.1, -.42, .07)):
        lathe(eased([(1e-5, 0), (.72, 0), (.74, .42), (1e-5, .46)], .13, 6), (0, 0, 0), FOREST, sides=52)
        with group((0, -.73, .22)):
            face((0, -.01, .02), 1.0, .2, .6)
        lathe(eased([(.68, .4), (.7, .6), (.7, 1.0), (.5, 1.22)], .16, 6), (0, 0, 0), "glass", sides=48)
        for i in range(26):
            a, r = i * 2.4, .5 * (i / 26) ** .5
            with group((r * cos(a), r * sin(a), .46 + .045 * (i % 4) + .1 * (1 - r)), tilt=((i * 37) % 50) - 25, turn=i * 40):
                cylinder((0, 0, 0), .12, .045, ("brass", "brass", "milk")[i % 3], bevel=.018, sides=22)
        lathe(eased([(.4, 1.18), (.64, 1.18), (.62, 1.44), (.4, 1.44)], .07, 5), (0, 0, 0), FOREST, sides=48)
        for s in (-1, 1):
            soft((0, s * .27, 1.24), (.9, .4, .19), FOREST, 4, 24)
        with group((0, -.66, 1.3)):
            slab((0, .04, 0), .98, .32, .07, "gloss", r=.13, bevel=.024)
            show("give", (0, -.0315, 0), .84, .235, r=.06)
    with part("coin", (-.1, -.4, 1.72), loose=True):
        disc((0, .05, 0), .3, .1, "brass")
        prism(scaled(HEART, .32), (0, -.045, 0), .04, ROSE, bevel=.014)


def temporal_framework() -> None:
    """An hourglass whose sand is blocks of data, and a clock that keeps the plan."""
    mat("#d3e6fb")
    with group((-.35, .2, .07)):
        lathe(eased([(1e-5, 0), (1.0, 0), (.95, .36), (1e-5, .36)], .13, 6), (0, 0, 0), "milk", sides=56)
        with group((0, -.965, .18)):
            face((0, -.01, .02), .84, .2, .5)
        lathe(eased([(1e-5, 2.3), (.9, 2.3), (.9, 2.58), (1e-5, 2.58)], .11, 6), (0, 0, 0), "milk", sides=56)
        for a in (pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4):
            tube([(.78 * cos(a), .78 * sin(a), .3), (.78 * cos(a), .78 * sin(a), 2.4)], .06, OCHRE, smooth=False)
        line = [(.6, .34), (.66, .5), (.62, .74), (.42, 1.02), (.15, 1.24), (.12, 1.32), (.15, 1.4), (.42, 1.62), (.62, 1.9), (.66, 2.14), (.6, 2.32)]
        lathe(line, (0, 0, 0), "glass", sides=48)
        ring((0, 0, 1.32), .15, .045, "brass", front=False)
        colours = (FOREST, OCHRE, NAVY, TERRA, SKY)
        for i in range(18):
            a, r = i * 2.4, .42 * ((i % 9) / 9) ** .5
            with part(f"grain{i}", (r * cos(a), r * sin(a), .37 + (i // 9) * .19), turn=i * 31):
                box((0, 0, 0), (.19, .19, .18), colours[i % 5], bevel=.055)
        for i in range(9):
            a, r = i * 2.4 + 1, .34 * (i / 9) ** .5
            with group((r * cos(a), r * sin(a), 1.68 + .16 * (i % 3) + r * .35), turn=i * 47):
                box((0, 0, 0), (.17, .17, .16), colours[(i + 2) % 5], bevel=.05)
    with part("clock", (.95, -.74, .7)):
        for s in (-1, 1):
            tube([(s * .2, .08, -.36), (s * .3, .08, -.6)], .06, TERRA, smooth=False)
            ball((s * .3, .1, .43), .14, OCHRE)
        disc((0, .22, 0), .52, .26, TERRA)
        show("clock", (0, -.0415, 0), .84, .84, r=.41, rough=.5)
        with part("hand", (0, -.06, 0)):
            tube([(0, 0, -.06), (0, 0, .31)], .026, CORAL, smooth=False)
        tube([(0, -.05, 0), (.17, -.05, .1)], .03, NAVY, smooth=False)
        ball((0, -.07, 0), .05, OCHRE)


def contexthub() -> None:
    """One core of facts on a friendly base, with the pages of a project around it."""
    mat("#fbd3c2")
    lathe(eased([(1e-5, 0), (1.0, 0), (.9, .56), (.6, .64), (1e-5, .64)], .17, 7), (0, 0, .05), "milk", sides=56)
    with group((0, -.955, .32), tilt=-9):
        face((0, -.01, .02), 1.1, .22, .5)
    ring((0, 0, .69), .5, .05, "brass", front=False)
    ball((0, 0, 1.45), .78, "glass", sides=44)
    with part("core", (0, 0, 1.45)):
        for i in range(4):
            wide = .54 - .07 * abs(i - 1.5)
            with group(turn=i * 45 + 10):
                box((0, 0, -.36 + i * .185), (wide, wide, .165), (SKY, FERN, OCHRE, TERRA)[i], bevel=.06, glow=.3)
    with part("pages", (0, 0, 1.45)):
        for i in range(6):
            with group(turn=60 * i):
                with group((0, -1.28, .24 * (i % 2) - .1), tilt=-6):
                    slab((0, .03, 0), .64, .78, .07, (SKY, CORAL, FERN, PLUM, OCHRE, TEAL)[i], r=.11, bevel=.025)
                    show(f"note{i % 4}", (0, -.0415, 0), .54, .66, r=.06, glow=.25)
                with group((0, -1.245, .24 * (i % 2) - .1), turn=180):
                    show(f"note{(i + 1) % 4}", (0, 0, 0), .54, .66, r=.06, glow=.25)


def claude_code_plugins() -> None:
    """A robot with a tool case, and round bricks that fit into each other."""
    mat("#fdeccb")
    with part("robot", (-.45, .35, .07), turn=8):
        robot((0, 0, 0), TERRA, k=1.12)
    with group((.92, .55, .07), turn=-16):
        box((0, 0, 0), (1.06, .72, .62), TERRA, bevel=.15)
        box((0, 0, .36), (1.08, .74, .08), "milk", bevel=.03)
        tube([(-.28, 0, .58), (-.28, 0, .84), (.28, 0, .84), (.28, 0, .58)], .06, OCHRE)
        box((0, -.37, .31), (.2, .07, .18), OCHRE, bevel=.03)
    for i, (x, y, colour) in enumerate(((.95, -.45, NAVY), (.25, -.85, OCHRE), (-.62, -.88, FOREST))):
        with part(f"plug{i}", (x, y, .07), turn=(-12, 4, 14)[i]):
            box((0, 0, 0), (.64, .64, .46), colour, bevel=.11)
            for a in (-.15, .15):
                for b in (-.15, .15):
                    cylinder((a, b, .44), .095, .1, colour, bevel=.035)
            slab((0, -.31, .23), .36, .23, .025, "gloss", r=.07, bevel=.008)
            with group((0, -.337, .23)):
                if i == 0:
                    tube([(-.08, 0, .055), (-.02, 0, 0), (-.08, 0, -.055)], .013, INK, smooth=False)
                    tube([(.02, 0, -.06), (.09, 0, -.06)], .013, INK, smooth=False)
                elif i == 1:
                    prism(scaled(CHECK, .17), (0, .005, 0), .016, FOREST, bevel=.004)
                else:
                    ring((-.02, 0, .018), .045, .014, PLUM)
                    tube([(.015, 0, -.018), (.07, 0, -.07)], .014, PLUM, smooth=False)


# In the order of the grid: back row from left to right, then the middle one, then the front one.
PRODUCTS: dict[str, tuple[Callable[[], None], str]] = {
    "claude-code-plugins": (claude_code_plugins, "#ffcdbf"), "contexthub": (contexthub, "#c9d3fb"),
    "temporal-framework": (temporal_framework, "#a9cff6"), "ngo-help": (ngo_help, "#aee3c1"),
    "easemydisease": (easemydisease, "#b2e5e8"), "picartist": (picartist, "#cfc0f6"),
    "myfoodcraving": (myfoodcraving, "#ffd2a8"), "easemylease": (easemylease, "#fbe09c"), "smart-home": (smart_home, "#b9d9fb")}
WIDE = {"temporal-framework": 1.9, "ngo-help": 1.7, "claude-code-plugins": 1.65}


def scene() -> None:
    base("products")
    for i, (slug, (build, colour)) in enumerate(PRODUCTS.items()):
        with part(slug, (-3.75 + i % 3 * 3.75, 3.75 - i // 3 * 3.75, TOP)):
            prism(rounded(SIDE, SIDE, .6), (0, 0, 0), HIGH, colour, flat=True, bevel=.11)
            for turn in (0, 90):
                with group(turn=turn):
                    plaque(slug, (0, -SIDE / 2 + .012, HIGH / 2), WIDE.get(slug, 1.25), .22)
            with part("thing", (0, 0, HIGH)):
                build()
