"""The top plate: nine finished products, each on its own marble plinth with its name in brass."""
from __future__ import annotations

from collections.abc import Callable
from math import cos, pi, radians, sin

from art.kit import (AMBER, CHECK, FOREST, GLOW, HEART, INK, MINT, NAVY, OCHRE, SKY, TEAL, TERRA, ball, box, cylinder, disc,
                     eased, group, lathe, part, prism, ring, rounded, scaled, show, slab, soft, tube)
from art.plates.intelligence import camera
from art.plates.interface import door_key, sofa
from art.things import TOP, books, house, plant, plaque, plate, robot, vegetable

SIDE = 3.3  # of a plinth
HIGH = .34


def bush(x: float, y: float, k: float = .3) -> None:
    soft((x, y, 0), (k, k, k * 1.05), FOREST, 3, 10, tex="grain", rough=.95)


def lawn(w: float = 2.9, d: float = 2.9) -> None:
    prism(rounded(w, d, .16), (0, 0, 0), .05, "#6d9a62", flat=True, bevel=.012, tex="grain", rough=.95)


def easemylease() -> None:
    """A home to let, straight from its owner, and the keys to it."""
    lawn()
    with part("home", (-.12, .32, .05)):
        house(1.02, "#a94a34")
    for i in range(4):
        slab((-.58 + .03 * (i % 2), -.82 - i * .16, .05), .42, .13, .025, "limestone", r=.04, flat=True, bevel=.008)
    for x, y, k in ((-1.25, -.75, .3), (.55, -.82, .34), (.95, -.72, .26), (1.22, .3, .3), (-1.3, .9, .36)):
        with group((0, 0, .04)):
            bush(x, y, k)
    with part("sign", (.98, -1.08, .05)):
        box((0, .03, 0), (.06, .06, .92), "walnut", bevel=.01)
        slab((0, 0, .68), .66, .43, .04, "walnut", r=.02, bevel=.008)
        show("tolet", (0, -.042, .68), .61, .38, rough=.5)
    with part("keys", (-.2, -1.22, .42)):
        with group(scale=.38, lean=14):
            door_key("copper")
        with group((.12, -.1, .1), scale=.38, lean=34):
            door_key("brass")


def smart_home() -> None:
    """An open home. Its devices light up and answer each other."""
    prism(rounded(2.8, 2.6, .05), (0, 0, 0), .1, "oak", flat=True, bevel=.015)
    box((0, 1.24, .1), (2.8, .1, 1.62), "#fbf6ea", bevel=.015, rough=.85)
    box((-1.35, 0, .1), (.1, 2.58, 1.62), "#fbf6ea", bevel=.015, rough=.85)
    prism(rounded(1.7, 1.25, .05), (.05, -.1, .1), .014, "#5f7ba6", flat=True, bevel=0, tex="linen", rough=.95)
    with group((.05, -.72, .1), turn=180, scale=1.25):
        sofa(1.2, TERRA)
    cylinder((.05, -.02, .1), .05, .2, "brass", bevel=0, sides=10)
    cylinder((.05, -.02, .29), .3, .04, "walnut", bevel=.012)
    box((.1, 1.02, .1), (1.7, .3, .26), "walnut", bevel=.02)
    for i in range(3):
        slab((-.45 + i * .55, .87, .23), .5, .18, .015, "oak", r=.01, bevel=.004)
    with group((-1.295, -.35, 1.05), turn=90):
        slab((0, 0, 0), .8, .62, .03, "walnut", r=.01, bevel=.006)
        slab((0, -.031, 0), .72, .54, .006, "#ffdca3", r=.005, bevel=0, glow=.8)
    show("wallart", (-.98, 1.185, 1.2), .3, .375)
    plant((1.12, .95, .1), .55, 61, "leafy")
    with part("device0", (.1, 1.12, .88)):
        slab((0, 0, 0), 1.15, .68, .035, "black glass", r=.02, bevel=.008)
        show("tv", (0, -.038, 0), 1.1, .63, r=.015, glow=1.2)
    with part("device1", (-1.02, .72, .1)):
        cylinder((0, 0, 0), .14, .03, "brass", bevel=.01)
        cylinder((0, 0, .02), .014, .9, "brass", bevel=0, sides=8)
        ball((0, 0, .98), .17, GLOW, glow=2)
    with part("device2", (.82, .98, .36)):
        cylinder((0, 0, 0), .1, .28, TEAL, bevel=.025, tex="linen", rough=.9)
        ring((0, 0, .28), .065, .013, MINT, front=False, glow=2.2)
    with part("device3", (.95, 1.16, 1.4)):
        soft((0, -.06, -.1), (.62, .18, .22), "gloss", 7, 14)
        slab((0, -.155, -.07), .5, .025, .006, SKY, r=.01, bevel=0, glow=2)
    with part("device4", (.95, -.45, .1)):
        cylinder((0, 0, 0), .22, .09, "graphite", bevel=.025)
        ring((0, 0, .095), .12, .015, MINT, front=False, glow=2.2)


def myfoodcraving() -> None:
    """A copper pot on a stove. The lid lifts, fresh food comes up, and the app shows the dish."""
    prism(rounded(2.7, 2.5, .1), (0, 0, 0), .09, "walnut", flat=True, bevel=.025)
    with group((-.4, .3, .09)):
        soft((0, 0, 0), (1.75, 1.5, .24), "graphite", 9, 20)
        ring((0, 0, .27), .5, .03, "dark steel", front=False)
        for i in range(3):
            disc((-.45 + i * .45, -.75, .12), .075, .05, "brass")
        lathe(eased([(1e-5, .3), (.62, .3), (.7, .36), (.7, .98), (.76, 1.0), (.76, 1.05), (.66, 1.05), (.64, .4), (1e-5, .4)], .03, 3), (0, 0, 0), "copper", sides=44)
        cylinder((0, 0, .8), .64, .03, "#e2a13b", bevel=0, sides=32, rough=.25)
        for s in (-1, 1):
            tube([(s * .68, -.16, .86), (s * .88, -.12, .9), (s * .88, .12, .9), (s * .68, .16, .86)], .035, "brass")
        for i in range(6):
            a = i * 1.05
            with part(f"food{i}", (.36 * cos(a), .36 * sin(a), .82), turn=i * 60, tilt=20 * (i % 3)):
                vegetable((0, 1, 6, 5, 2, 3)[i], .95)
        with part("lid", (0, 0, 1.05)):
            lathe(eased([(1e-5, .2), (.2, .19), (.5, .11), (.74, .03), (.74, 0), (.7, 0)], .02, 2)[::-1], (0, 0, 0), "copper", sides=44)
            cylinder((0, 0, .18), .05, .08, "brass", bevel=.01)
            ball((0, 0, .31), .085, "brass")
    with group((.95, -.52, .09), turn=-14):
        box((0, .08, 0), (.6, .4, .07), "brass", bevel=.015)
        with group((0, 0, .76), tilt=-10):
            slab((0, .05, 0), 1.18, 1.3, .07, "graphite", r=.1, bevel=.02)
            show("dish", (0, -.0235, 0), 1.09, 1.19, r=.06, glow=.7, rough=.2)
    with group((-.55, -.98, .09), turn=8):
        prism(rounded(1.1, .5, .08), (0, 0, 0), .05, "oak", flat=True, bevel=.015)
        for i, (kind, x, y) in enumerate(((3, -.3, .02), (0, .02, .05), (7, .34, -.02))):
            with group((x, y, (.15, .17, .2)[i]), tilt=90 if kind == 3 else 0):
                vegetable(kind, .85)


def picartist() -> None:
    """A camera, and the photo book that comes out of it."""
    prism(rounded(2.8, 2.6, .1), (0, 0, 0), .06, "leather", flat=True, bevel=.02)
    with part("camera", (-.1, .52, .06)):
        with group(scale=1.55):
            camera()
    for i, name in enumerate(("lake", "hills", "beach")):
        with part(f"print{i}", (-.88 + i * .86, -.88, .07), turn=(9, 0, -8)[i]):
            box((0, .05, 0), (.4, .22, .04), "brass", bevel=.01)
            with group((0, 0, .36), tilt=-14):
                slab((0, .02, 0), .8, .66, .025, "gloss", r=.02, bevel=.006)
                show(name, (0, -.007, .03), .72, .5, r=.01, glow=.3)
                with part("star", (.32, -.03, .26)):
                    disc((0, 0, 0), .13, .035, AMBER, glow=.2)
                    prism(scaled(CHECK, .15), (0, -.035, 0), .012, INK, bevel=0)


def easemydisease() -> None:
    """A clinic with a beating heart."""
    lawn()
    with group((0, .28, .05)):
        box((0, 0, 0), (2.4, 1.6, .08), "limestone", bevel=.02)
        box((0, 0, .08), (2.2, 1.4, 1.0), "#fbf8f1", bevel=.03, rough=.7)
        box((0, .1, 1.08), (1.5, 1.1, .62), "#fbf8f1", bevel=.03, rough=.7)
        for z, w, d in ((1.06, 2.28, 1.48), (1.69, 1.58, 1.18)):
            box((0, 0 if z < 1.5 else .1, z), (w, d, .06), TEAL, bevel=.015)
        for x in (-.75, .75):
            slab((x, -.7, .6), .56, .62, .02, "dark steel", r=.02, bevel=.004)
            slab((x, -.721, .6), .5, .56, .006, "#bfe0ee", r=.01, bevel=0, glow=.5, rough=.05)
            box((x, -.73, .33), (.02, .01, .54), "dark steel", bevel=0)
        for x in (-.4, 0, .4):
            slab((x, -.45, 1.4), .28, .34, .02, "#bfe0ee", r=.02, bevel=0, glow=.5, rough=.05)
        with group((1.1, 0, 0), turn=90):
            for x in (-.38, .3):
                slab((x, 0, .6), .46, .5, .02, "#bfe0ee", r=.02, bevel=0, glow=.45, rough=.05)
        slab((0, -.7, .5), .62, .84, .03, "dark steel", r=.02, bevel=.006)
        for s in (-1, 1):
            slab((s * .145, -.731, .5), .26, .76, .008, "#cfeaf3", r=.01, bevel=0, glow=.7, rough=.05)
        box((0, -.86, 1.0), (.9, .4, .06), TEAL, bevel=.02)
        show("clinic", (0, -1.062, 1.035), .3, .08)
        slab((0, -.86, 1.2), .84, .23, .04, TEAL, r=.03, bevel=.01)
        show("clinic", (0, -.902, 1.2), .78, .2, glow=.3)
    with part("heart", (0, .38, 2.28)):
        prism(scaled(HEART, .98), (0, .13, 0), .26, "#d5412c", bevel=.09, rough=.14)
        prism([(-.5, .02), (-.2, .02), (-.1, .2), (.03, -.2), (.13, .06), (.2, .02), (.5, .02), (.5, -.04), (.17, -.04), (.12, -.02), (.03, -.32), (-.11, .07), (-.16, -.04), (-.5, -.04)],
              (0, -.12, .02), .03, "gloss", bevel=0)
    for x, y, k in ((-1.25, -.9, .34), (-.85, -1.12, .26), (1.2, -.95, .36), (1.28, .6, .3), (-1.3, .7, .32)):
        with group((0, 0, .04)):
            bush(x, y, k)
    for i in range(3):
        slab((0, -.75 - i * .22, .05), .62, .17, .02, "limestone", r=.03, flat=True, bevel=.006)


def ngo_help() -> None:
    """A glass giving box. A coin drops in, and desks for a school stand behind it."""
    prism(rounded(2.8, 2.6, .1), (0, 0, 0), .07, "ash", flat=True, bevel=.02)
    for i, x in enumerate((-.82, .1, 1.0)):
        with group((x, .85, .07), turn=(6, -3, 5)[i]):
            box((0, 0, .5), (.76, .5, .05), "oak", bevel=.012)
            box((0, .05, .36), (.68, .36, .13), "ash", bevel=.008)
            for a in (-.33, .33):
                for b in (-.2, .2):
                    cylinder((a, b, 0), .022, .5, "dark steel", bevel=0, sides=8)
            if i == 0:
                books((0, .02, .55), [("note0", NAVY, .07), ("note1", TERRA, .06)], 10, .36, .26)
            elif i == 1:
                with group((0, 0, .55)):
                    soft((0, 0, 0), (.34, .22, .36), (OCHRE), 5, 14, tex="linen", rough=.9)
                    soft((0, -.11, .03), (.24, .08, .16), TERRA, 5, 12, tex="linen", rough=.9)
            else:
                cylinder((0, 0, .55), .06, .13, SKY, bevel=.01)
                for k in range(3):
                    tube([(0, 0, .6), (.03 * (k - 1), .02, .8)], .012, (OCHRE, TERRA, NAVY)[k], smooth=False)
    with part("box", (-.1, -.42, .07)):
        box((0, 0, 0), (1.45, 1.05, .14), "walnut", bevel=.03)
        for turn in range(4):
            with group((0, 0, .14), turn=turn * 90):
                long, off = (1.3, .45) if turn % 2 == 0 else (.9, .65)
                slab((0, -off, .5), long, 1.0, .02, "glass", r=.01, bevel=0)
        for x in (-.65, .65):
            for y in (-.45, .45):
                box((x, y, .14), (.05, .05, 1.0), "brass", bevel=.01)
        box((0, .24, 1.12), (1.45, .57, .1), "walnut", bevel=.025)
        box((0, -.32, 1.12), (1.45, .41, .1), "walnut", bevel=.025)
        for i in range(34):
            a, r = i * 2.4, .52 * (i / 34) ** .5
            with group((r * cos(a) * 1.05, r * sin(a) * .7, .17 + .035 * (i % 4) + .12 * (1 - r)), tilt=((i * 37) % 50) - 25, turn=i * 40):
                cylinder((0, 0, 0), .1, .025, ("brass", "brass", "steel")[i % 3], bevel=.006, sides=18)
        slab((0, -.475, .55), 1.0, .32, .03, FOREST, r=.04, bevel=.008)
        show("give", (0, -.507, .55), .96, .288, r=.03)
        prism(scaled(HEART, .36), (0, -.475, .92), .05, "#d5412c", bevel=.015, rough=.15)
    with part("coin", (-.1, -.47, 1.72), loose=True):
        disc((0, .03, 0), .3, .06, "brass")
        prism(scaled(HEART, .3), (0, -.03, 0), .02, "#a87a3c", bevel=.005, metal=.9)


def temporal_framework() -> None:
    """An hourglass whose sand is blocks of data, and a clock that keeps the plan."""
    prism(rounded(2.7, 2.5, .1), (0, 0, 0), .07, "ebony", flat=True, bevel=.02)
    with group((-.35, .2, .07)):
        for z in (0, 2.3):
            lathe(eased([(1e-5, 0), (.98, 0), (.98, .1), (.86, .2), (1e-5, .2)] if z == 0 else [(1e-5, 0), (.86, 0), (.98, .1), (.98, .2), (1e-5, .2)], .03, 2), (0, 0, z), "walnut", sides=48)
        for a in (45, 135, 225, 315):
            x, y = .8 * cos(radians(a)), .8 * sin(radians(a))
            lathe(eased([(1e-5, .15), (.045, .15), (.045, .6), (.075, .75), (.045, .9), (.045, 1.65), (.075, 1.8), (.045, 1.95), (.045, 2.35), (1e-5, 2.35)], .02, 2), (x, y, 0), "brass", sides=14)
        outline = [(.62, .2), (.66, .34), (.62, .66), (.4, .98), (.09, 1.2), (.09, 1.3), (.4, 1.52), (.62, 1.84), (.66, 2.16), (.62, 2.3)]
        lathe(outline, (0, 0, 0), "glass", sides=40)
        ring((0, 0, 1.25), .12, .03, "brass", front=False)
        for i in range(18):
            a, r = i * 2.4, .42 * ((i % 9) / 9) ** .5
            with part(f"grain{i}", (r * cos(a), r * sin(a), .22 + (i // 9) * .19), turn=i * 31):
                box((0, 0, 0), (.19, .19, .17), (FOREST, OCHRE, NAVY, TERRA, SKY)[i % 5], bevel=.03, rough=.3)
        for i in range(9):
            a, r = i * 2.4 + 1, .34 * (i / 9) ** .5
            with group((r * cos(a), r * sin(a), 1.62 + .16 * (i % 3) + r * .35), turn=i * 47):
                box((0, 0, 0), (.17, .17, .15), (TERRA, NAVY, OCHRE, FOREST)[i % 4], bevel=.03, rough=.3)
    with part("clock", (.92, -.72, .66)):
        cylinder((0, .08, -.59), .22, .06, "brass", bevel=.015)
        cylinder((0, .08, -.55), .035, .14, "brass", bevel=0)
        disc((0, .16, 0), .47, .16, "brass")
        with group((0, -.004, 0)):
            show("clock", (0, 0, 0), .82, .82, r=.4, rough=.7)
        with part("hand", (0, -.02, 0)):
            tube([(0, 0, -.06), (0, 0, .31)], .018, TERRA, smooth=False)
        tube([(0, -.015, 0), (.17, -.015, .1)], .022, INK, smooth=False)
        disc((0, -.01, 0), .04, .035, "brass")


def contexthub() -> None:
    """One core of facts, with the pages of a project around it."""
    lathe(eased([(1e-5, 0), (1.25, 0), (1.25, .14), (.95, .24), (.95, .34), (1e-5, .34)], .03, 3), (0, 0, 0), "walnut", sides=56)
    ring((0, 0, .35), .86, .025, AMBER, front=False, glow=1.6)
    for i in range(3):
        a = i * 2 * pi / 3 + .5
        tube([(.9 * cos(a), .9 * sin(a), .3), (1.18 * cos(a), 1.18 * sin(a), .8), (.98 * cos(a), .98 * sin(a), 1.4)], .035, "brass")
        ball((.98 * cos(a), .98 * sin(a), 1.4), .055, "brass")
    ring((0, 0, 1.4), .98, .03, "brass", front=False)
    ball((0, 0, 1.4), .74, "smoke", sides=36)
    with part("core", (0, 0, 1.4)):
        for i in range(4):
            with group(turn=i * 45 + 10):
                box((0, 0, -.34 + i * .18), (.52 - .07 * abs(i - 1.5), .52 - .07 * abs(i - 1.5), .14), (AMBER, "#ffd08a", "#ffe2a4", AMBER)[i], bevel=.03, glow=1.1)
    with part("pages", (0, 0, 1.4)):
        for i in range(6):
            with group(turn=60 * i):
                with group((0, -1.28, .24 * (i % 2) - .1), tilt=-6):
                    slab((0, .02, 0), .58, .72, .03, "paper", r=.03, bevel=.008)
                    show(f"note{i % 4}", (0, -.012, 0), .54, .684, r=.02, glow=.25)
                with group((0, -1.24, .24 * (i % 2) - .1), turn=180):
                    show(f"note{(i + 1) % 4}", (0, 0, 0), .54, .684, r=.02, glow=.25)


def claude_code_plugins() -> None:
    """A robot with a tool case, and parts that fit into each other."""
    prism(rounded(2.7, 2.5, .1), (0, 0, 0), .07, "graphite", flat=True, bevel=.02)
    with part("robot", (-.45, .35, .07), turn=8):
        robot((0, 0, 0), TERRA, k=1.12)
    with group((.92, .55, .07), turn=-16):
        box((0, 0, 0), (1.0, .66, .56), "#b8482f", bevel=.04, rough=.35)
        box((0, 0, .56), (.98, .64, .05), "steel", bevel=.012)
        tube([(-.28, 0, .6), (-.28, 0, .84), (.28, 0, .84), (.28, 0, .6)], .04, "dark steel")
        for x in (-.3, .3):
            box((x, -.345, .36), (.13, .03, .18), "steel", bevel=.01)
    for i, (x, y, colour) in enumerate(((.95, -.45, NAVY), (.25, -.85, OCHRE), (-.62, -.88, FOREST))):
        with part(f"plug{i}", (x, y, .07), turn=(-12, 4, 14)[i]):
            box((0, 0, 0), (.6, .6, .42), colour, bevel=.06, rough=.25)
            for a in (-.14, .14):
                for b in (-.14, .14):
                    cylinder((a, b, .41), .085, .08, colour, bevel=.015, rough=.25)
            slab((0, -.3, .21), .34, .2, .012, "gloss", r=.03, bevel=0)
            with group((0, -.312, .21)):
                if i == 0:
                    prism([(-.07, .06), (-.02, 0), (-.07, -.06), (-.045, -.075), (.015, 0), (-.045, .075)], (0, 0, 0), .008, INK, bevel=0)
                    box((.05, -.004, -.065), (.07, .008, .018), INK, bevel=0)
                elif i == 1:
                    prism(scaled(CHECK, .15), (0, 0, 0), .008, FOREST, bevel=0)
                else:
                    ring((-.02, -.004, .015), .04, .01, INK)
                    tube([(.01, -.004, -.015), (.06, -.004, -.06)], .01, INK, smooth=False)


# In the order of the grid: back row from left to right, then the middle one, then the front one.
PRODUCTS: dict[str, tuple[Callable[[], None], str]] = {
    "claude-code-plugins": (claude_code_plugins, "#e7c6b9"), "contexthub": (contexthub, "#c5cbe0"),
    "temporal-framework": (temporal_framework, "#cfe0d2"), "ngo-help": (ngo_help, "#cfe0d2"),
    "easemydisease": (easemydisease, "#c3dfe2"), "picartist": (picartist, "#d8cfe6"),
    "myfoodcraving": (myfoodcraving, "#ecd0c0"), "easemylease": (easemylease, "#efe3c8"), "smart-home": (smart_home, "#c9d8ea")}
WIDE = {"temporal-framework": 1.9, "ngo-help": 1.7, "claude-code-plugins": 1.65}


def scene() -> None:
    plate("Finished products", "", "marble", "#f4efe4", tex="terrazzo", rough=.3)
    for i, (slug, (build, colour)) in enumerate(PRODUCTS.items()):
        with part(slug, (-3.75 + i % 3 * 3.75, 3.75 - i // 3 * 3.75, TOP)):
            prism(rounded(SIDE, SIDE, .12), (0, 0, 0), HIGH, colour, flat=True, bevel=.03, tex="marble", rough=.25)
            prism(rounded(SIDE + .06, SIDE + .06, .13), (0, 0, 0), .07, "brass", flat=True, bevel=.015)
            for turn in (0, 90):
                with group(turn=turn):
                    plaque(slug, (0, -SIDE / 2, HIGH / 2 + .03), WIDE.get(slug, 1.25), .22)
            with part("thing", (0, 0, HIGH)):
                build()


