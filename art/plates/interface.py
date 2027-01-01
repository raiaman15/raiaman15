"""5 Interface: a real web page, a home in 3D, five phone apps from one codebase, and the parts they share."""
from __future__ import annotations

from math import cos, pi, sin

from art.kit import (AMBER, BLUSH, CORAL, FERN, FOREST, GLOW, MINT, NAVY, OCHRE, PLUM, SAGE, SKY, TEAL, TERRA, ball, box, cylinder,
                     eased, group, lathe, part, prism, ring, rounded, show, slab, soft, tube)
from art.plates.plates import base
from art.things import TOP, books, face, keys, lamp, mug, plant

ROLES = (NAVY, TERRA, FOREST, PLUM, TEAL)
PX = 5.3 / 1280  # one pixel of the page on the display
PAGE = (5.3, 860 * PX)


def piece(name: str, x: float, y: float, w: float, h: float, deep: float = .06, **look: float) -> None:
    """A piece of the page, at its place in pixels, as a soft tile."""
    with part(name, ((x + w / 2) * PX - PAGE[0] / 2, 0, PAGE[1] / 2 - (y + h / 2) * PX)):
        slab((0, 0, 0), w * PX + .03, h * PX + .03, deep, "gloss", r=.06, bevel=.018)
        show(name, (0, -deep - .002, 0), w * PX - .02, h * PX - .02, r=.045, glow=.5, rough=.3, **look)


def door_key(colour: str) -> None:
    """A plump door key as on the page, about 1.7 long, lying in the front plane."""
    outline = [(.48 * cos(a) - .55, .4 * sin(a)) for a in (pi * .12 + i * (2 * pi - pi * .24) / 26 for i in range(27))]
    outline = [(-.1, .15)] + outline[1:-1] + [(-.1, -.13), (.6, -.13), (.62, -.3), (.79, -.3), (.81, -.17), (.88, -.17), (.9, -.33), (1.08, -.33), (1.11, .03), (.99, .15)]
    prism(outline, (0, 0, 0), .17, colour, bevel=.05)
    for s in (-1, 1):
        ball((-.6 + s * .13, -.175, .04), .05, "eye", sides=16)
        ball((-.615 + s * .13, -.215, .06), .016, "#ffffff", glow=.9, sides=10)
    tube([(-.66, -.18, -.08), (-.6, -.185, -.11), (-.54, -.18, -.08)], .016, "eye")


def web() -> None:
    """The page of a real product puts itself together on a wide display."""
    with group((0, .62, 0)):
        lathe(eased([(1e-5, 0), (1.15, 0), (1.05, .14), (.3, .22), (1e-5, .22)], .07, 5), (0, 0, 0), TEAL, sides=52)
        tube([(0, .15, .1), (0, .2, 1.3)], .17, TEAL, smooth=False)
    with group((0, .5, 2.72)):
        slab((0, .17, 0), PAGE[0] + .3, PAGE[1] + .3, .2, TEAL, r=.27, bevel=.075)
        show("page", (0, -.0315, 0), PAGE[0], PAGE[1], r=.16, glow=.6, rough=.25)
        with part("screen", (0, -.04, 0)):
            piece("words", 20, 136, 480, 230)
            piece("bar", 38, 404, 1052, 90)
            piece("ask", 38, 518, 656, 244)
            piece("say0", 695, 520, 546, 120)
            piece("say1", 695, 641, 546, 120)
            piece("button", 1089, 407, 150, 84, .1)
            with part("key0", (.95, -.12, .78), lean=22):
                door_key("copper")
            with part("key1", (1.6, -.36, 1.0), lean=34):
                door_key("brass")
            with part("pointer", ((1164 * PX - PAGE[0] / 2), -.15, PAGE[1] / 2 - 470 * PX)):
                prism([(0, 0), (.12, -.46), (.21, -.27), (.37, -.5), (.45, -.43), (.31, -.21), (.5, -.15)], (0, 0, 0), .1, CORAL, bevel=.032)
    with group((-.6, -.3, 0)):
        prism(rounded(2.1, .78, .2), (0, 0, 0), .1, "milk", flat=True, bevel=.04)
        keys((0, 0, .1), 1.84, .58, "#fde3a6")
    soft((.85, -.3, 0), (.34, .5, .18), TERRA, 2.8, 24)
    with group((2.45, -.1, 0), turn=-14):
        soft((0, .06, -.03), (.7, .52, .2), TERRA, 3.4, 22)
        with group((0, 0, 1.06), tilt=-8):
            slab((0, .08, 0), .96, 1.8, .13, TERRA, r=.19, bevel=.045)
            show("mobile", (0, -.0515, 0), .8, 1.64, r=.14, glow=.6, rough=.2)


def sofa(w: float, colour: str) -> None:
    soft((0, 0, .04), (w, .52, .24), colour, 4.5, 22, rough=.6)
    soft((0, .2, .08), (w, .2, .46), colour, 4, 20, rough=.6)
    for s in (-1, 1):
        soft((s * (w / 2 - .06), 0, .04), (.18, .54, .34), colour, 3.6, 18, rough=.6)
        soft((s * w * .22, .06, .24), (.26, .14, .22), (OCHRE, "#fff0dd")[s > 0], 3, 14, rough=.6)


def rooms() -> None:
    """Living room and kitchen in front, bedroom and bath behind."""
    # living room, front left
    prism(rounded(1.6, 1.2, .4), (-1.05, -.8, .1), .025, "#d3e6fb", flat=True, bevel=.008, rough=.7)
    with group((-1.05, -1.28, .1), turn=180):
        sofa(1.2, TERRA)
    with group((-1.05, -.78, .12)):
        cylinder((0, 0, 0), .07, .18, "walnut", bevel=.02)
        cylinder((0, 0, .15), .28, .06, "oak", bevel=.025)
        ball((.06, .02, .27), .065, SKY)
    box((-1.05, .08, .1), (1.2, .24, .17), "walnut", bevel=.05)
    plant((-1.98, -.1, .1), .36, 3, "low")
    # kitchen, front right
    box((1.3, .0, .1), (1.4, .4, .42), "milk", bevel=.06)
    box((1.3, -.01, .5), (1.46, .46, .06), "oak", bevel=.025)
    for i in range(4):
        slab((.8 + i * .33, -.2, .31), .28, .32, .03, SAGE, r=.06, bevel=.01)
    for i in range(2):
        cylinder((1.02 + i * .24, 0, .555), .09, .016, "dusk", bevel=.005, sides=20)
    lathe(eased([(1e-5, 0), (.09, 0), (.1, .12), (.08, .12), (.07, .02), (1e-5, .02)], .015, 2), (1.02, 0, .57), CORAL, sides=24)
    box((2.0, .0, .1), (.38, .42, 1.05), SKY, bevel=.1)
    tube([(1.88, -.225, .75), (1.88, -.225, .95)], .018, "milk", smooth=False)
    cylinder((1.15, -.95, .1), .05, .32, "walnut", bevel=.015)
    cylinder((1.15, -.95, .4), .36, .065, "oak", bevel=.027)
    for i in range(3):
        a = i * 2.1 + .5
        with group((1.15 + .5 * cos(a), -.95 + .5 * sin(a), .1)):
            lathe(eased([(1e-5, 0), (.1, 0), (.12, .22), (1e-5, .25)], .04, 3), (0, 0, 0), (OCHRE, CORAL, TEAL)[i], sides=24)
    # bedroom, back left
    box((-1.15, .98, .1), (1.06, 1.14, .18), "oak", bevel=.06)
    soft((-1.15, .94, .2), (.98, 1.04, .24), "milk", 5, 26, rough=.6)
    soft((-1.15, .76, .25), (1.03, .76, .24), PLUM, 5, 26, rough=.6)
    for s in (-1, 1):
        soft((-1.15 + s * .23, 1.3, .38), (.38, .24, .14), "gloss", 3, 16, rough=.6)
    box((-1.15, 1.5, .1), (1.14, .12, .66), "walnut", bevel=.05)
    cylinder((-.35, 1.3, .1), .15, .28, "walnut", bevel=.05)
    box((-2.02, 1.0, .1), (.34, .9, .95), OCHRE, bevel=.09)
    # bath, back right
    with group((1.05, 1.18, .1)):
        soft((0, 0, 0), (1.14, .54, .36), "gloss", 4, 28)
        for x, y, r in ((-.22, .04, .1), (-.05, -.05, .12), (.13, .05, .11), (.27, -.03, .08), (-.34, -.05, .07)):
            ball((x, y, .36), r, "#dff1fb", rough=.2, sides=16)
    box((1.98, .95, .1), (.34, .52, .42), TEAL, bevel=.07)
    soft((1.96, .95, .5), (.28, .38, .1), "gloss", 3.4, 18)
    slab((.15, 1.63, .8), .38, .46, .04, "walnut", r=.08, bevel=.014)
    show("wallart", (.15, 1.5885, .8), .3, .375, r=.05)


def device(i: int) -> None:
    """Six devices that light up one after another."""
    if i == 0:  # television
        slab((0, .01, 0), 1.02, .62, .06, "milk", r=.08, bevel=.02)
        show("tv", (0, -.0515, 0), .92, .52, r=.055, glow=1.1)
    elif i == 1:  # floor lamp
        cylinder((0, 0, 0), .12, .04, "brass", bevel=.015, sides=24)
        cylinder((0, 0, .02), .018, .62, "brass", bevel=0, sides=12)
        ball((0, 0, .7), .15, GLOW, glow=1.8)
    elif i == 2:  # speaker
        lathe(eased([(1e-5, 0), (.09, 0), (.08, .2), (1e-5, .22)], .035, 4), (0, 0, 0), TEAL, sides=28)
        ring((0, 0, .215), .045, .012, MINT, front=False, glow=2)
    elif i == 3:  # hood over the hob
        box((0, 0, 0), (.46, .34, .09), "milk", bevel=.035)
        cylinder((0, .04, .06), .09, .3, "milk", bevel=.02)
        box((0, 0, -.016), (.34, .22, .02), GLOW, bevel=0, glow=2)
    elif i == 4:  # bedside lamp
        cylinder((0, 0, 0), .07, .04, "brass", bevel=.015, sides=18)
        ball((0, 0, .12), .1, "#ffd08f", glow=1.7)
    else:  # robot vacuum
        cylinder((0, 0, 0), .19, .1, "milk", bevel=.04, sides=34)
        ring((0, 0, .1), .1, .014, SKY, front=False, glow=1.8)


PLACES = ((-1.05, .18, .62), (-.3, -.75, .1), (-.35, 1.28, .38), (1.14, .03, .98), (1.98, .95, .62), (.25, -1.05, .1))


def wall(x: float, y: float, w: float, d: float, h: float) -> None:
    box((x, y, .1), (w, d, h), "milk", bevel=.045)


def windows(*places: float) -> None:
    """Windows in a wall that folds down, so they show on both of its sides."""
    for turn in (0, 180):
        with group(turn=turn):
            for x in places:
                x = -x if turn else x
                slab((x, -.055, .66), .86, .64, .045, "walnut", r=.13, bevel=.016)
                slab((x, -.102, .66), .74, .52, .008, "#ffe6b3", r=.09, bevel=0, glow=.75)


def home() -> None:
    """A furnished house whose roof lifts and whose walls fold down."""
    w, d, h = 4.7, 3.5, 1.2
    prism(rounded(w + .7, d + .7, .5), (0, 0, 0), .07, "#a6e2b1", flat=True, bevel=.03)
    box((0, 0, .02), (w, d, .08), "oak", bevel=.02)
    for x, y, a, b in ((0, d / 2 - .06, w, .13), (-w / 2 + .06, 0, .13, d)):
        wall(x, y, a, b, h)
    wall(-1.45, .28, 1.75, .1, .85)
    wall(1.0, .28, 2.6, .1, .85)
    wall(.05, 1.05, .1, 1.35, .85)
    for x in (-1.15, 1.1):
        slab((x, d / 2 - .125, .9), .66, .5, .03, "walnut", r=.09, bevel=.01)
        slab((x, d / 2 - .157, .9), .56, .4, .008, "#ffe6b3", r=.06, bevel=0, glow=.8)
    rooms()
    with part("front", (0, -d / 2 + .06, .1), loose=True):
        box((0, 0, 0), (w, .12, h), "milk", bevel=.045)
        slab((-.25, -.055, .5), .6, .98, .06, TERRA, r=.2, bevel=.022)
        ball((-.06, -.13, .5), .04, "brass")
        with group(turn=180):
            slab((.25, -.055, .5), .6, .98, .06, TERRA, r=.2, bevel=.022)
            ball((.44, -.13, .5), .04, "brass")
        windows(-1.45, 1.2)
    with part("side", (w / 2 - .06, 0, .1), loose=True):
        box((0, 0, 0), (.12, d, h), "milk", bevel=.045)
        with group(turn=90):
            windows(-.9, .85)
    with part("roof", (0, 0, h + .1), loose=True):
        for s in (-1, 1):
            with group((0, s * .98, .47), tilt=-s * 25):
                for i in range(6):
                    box((0, -.9 + i * .36, 0), (w + .5, .42, .16), TERRA, bevel=.07)
        tube([(-w / 2 - .25, 0, .96), (w / 2 + .25, 0, .96)], .13, TERRA, smooth=False)
        for s in (-1, 1):
            with group((s * (w / 2 - .02), 0, 0), turn=90):
                prism([(-d / 2, 0), (d / 2, 0), (.05, .83), (-.05, .83)], (0, .05, 0), .11, "milk", bevel=.03)
        box((1.3, .6, .5), (.42, .42, .8), "ash", bevel=.07)
        box((1.3, .6, 1.24), (.52, .52, .14), TERRA, bevel=.06)
    for i, at in enumerate(PLACES):
        with part(f"device{i}", at):
            device(i)
    for x, y, r in ((-2.4, -1.85, .2), (-2.1, -1.95, .14), (2.4, -1.88, .18)):
        ball((x, y, .05 + r * .8), r, FERN)


def phones() -> None:
    """One codebase opens into five apps."""
    lathe(eased([(1e-5, 0), (2.6, 0), (2.56, .2), (1e-5, .2)], .09, 6), (0, .55, 0), "milk", sides=76)
    ring((0, .55, .2), 2.3, .03, "brass", front=False)
    with part("code", (0, .95, 1.1)):
        with group(tilt=-10):
            slab((0, .09, 0), 1.86, 1.16, .14, "milk", r=.18, bevel=.05)
            show("code", (0, -.0515, 0), 1.65, .96, r=.12, glow=.9, rough=.2)
            ball((0, .02, -.66), .1, AMBER, glow=1.5)
    for i in range(5):
        a = (i - 2) * .42
        x, y = 1.98 * sin(a), .55 - 1.75 * cos(a) + .15
        with part(f"phone{i}", (x, y, .2), turn=-a * 180 / pi * -.55):
            soft((0, .07, -.04), (.58, .42, .18), ROLES[i], 3.4, 18)
            with group((0, 0, .82), tilt=-8):
                slab((0, .08, 0), .82, 1.55, .12, ROLES[i], r=.17, bevel=.042)
                show(f"phone{i}", (0, -.0415, 0), .69, 1.41, r=.12, glow=.65, rough=.18)
                with part("snap", (0, -.045, -.57)):
                    slab((0, 0, 0), .58, .18, .055, ROLES[i], r=.08, bevel=.018)
                    show(f"snap{i}", (0, -.0565, 0), .48, .13, r=.04, glow=.4)


def tray() -> None:
    """Candy-like parts on a soft tray: every screen is made of these."""
    prism(rounded(4.5, 2.8, .4), (0, 0, 0), .16, "milk", flat=True, bevel=.06)
    prism(rounded(4.22, 2.52, .3), (0, 0, .11), .06, "#d8efe4", flat=True, bevel=.012, rough=.6)
    with group((-1.5, .82, .165)):
        slab((0, 0, 0), .9, .46, .13, "#5fd6a0", r=.229, flat=True, bevel=.05)
        with part("knob", (.18, 0, .11)):
            lathe(eased([(1e-5, 0), (.18, 0), (.17, .12), (1e-5, .14)], .05, 5), (0, 0, 0), "gloss", sides=32)
    with group((.2, .82, .165)):
        slab((0, 0, 0), 2.04, .2, .08, "gloss", r=.099, flat=True, bevel=.035)
        with part("fill", (-.95, 0, .075)):
            slab((.5, 0, 0), 1.0, .11, .025, CORAL, r=.054, flat=True, bevel=.008)
        with part("slider", (-.95, 0, .06)):
            lathe(eased([(1e-5, 0), (.19, 0), (.18, .14), (1e-5, .16)], .055, 5), (0, 0, 0), OCHRE, sides=32)
    with group((1.68, .82, .165)):
        cylinder((0, 0, 0), .35, .1, "gloss", bevel=.045)
        with part("press", (0, 0, .09)):
            lathe(eased([(1e-5, 0), (.26, 0), (.25, .12), (1e-5, .15)], .06, 5), (0, 0, 0), TERRA, sides=36, rough=.2)
            for a in (0, 90):
                slab((0, 0, .135), .22 if a else .055, .055 if a else .22, .022, "gloss", r=.027, flat=True, bevel=.006)
    with group((-1.42, -.32, .165)):
        slab((0, 0, 0), 1.14, .42, .13, OCHRE, r=.17, flat=True, bevel=.05, rough=.2)
        show("onoff", (0, 0, .1315), .86, .24, r=.05, flat=True, rough=.2)
        slab((0, -.57, 0), 1.14, .42, .13, "gloss", r=.17, flat=True, bevel=.05)
        slab((-.16, -.57, .128), .56, .07, .014, "#d9d2ea", r=.034, flat=True, bevel=.004)
    for name, x, turn in (("aa", -.32, 4), ("grid", .52, -5)):
        with group((x, -.6, .165), turn=turn):
            slab((0, 0, 0), .8, .8, .08, "gloss", r=.14, flat=True, bevel=.03)
            show(name, (0, 0, .0815), .68, .68, r=.08, flat=True, rough=.5)
    for i, colour in enumerate((NAVY, TERRA, OCHRE, FOREST, BLUSH, SKY)):
        with part(f"swatch{i}", (1.55, -1.02, .165 + i * .03), turn=52 - i * 17):
            slab((0, .52, 0), .36, 1.14, .028, colour, r=.12, flat=True, bevel=.01)
    ball((1.55, -1.02, .36), .07, "gloss")


def pencil_friend() -> None:
    """A round pencil pot that smiles, with two pencils and a ruler."""
    lathe(eased([(1e-5, 0), (.34, 0), (.38, .62), (.28, .62), (.26, .1), (1e-5, .1)], .07, 5), (0, 0, 0), SKY, sides=40)
    with group((0, -.36, .34)):
        face((0, -.0, .02), .7, .17, .4)
    for x, y, colour in ((-.1, .06, CORAL), (.12, .1, OCHRE), (.02, -.08, FOREST)):
        tube([(x, y, .2), (x * 2.4, y * 1.6, 1.0)], .055, colour, smooth=False)
        ball((x * 2.44, y * 1.62, 1.02), .05, "ash")


def scene() -> None:
    base("interface")
    with part("web", (-1.75, 4.25, TOP)):
        web()
    with part("home", (-3.0, -1.35, TOP), turn=0):
        home()
    with part("phones", (2.75, -3.45, TOP)):
        phones()
    with part("tray", (3.15, .55, TOP), turn=-3):
        tray()
    with part("extras", (0, 0, TOP)):
        prism(rounded(6.6, 2.3, .9), (-1.6, 4.4, 0), .05, "#ffe9d6", flat=True, bevel=.02, rough=.7)
        with group((3.4, 4.5, 0), turn=-10):
            box((0, 0, .08), (2.0, 1.2, .62), "milk", bevel=.14)
            for s in (-1, 1):
                box((s * .47, -.56, .2), (.84, .1, .38), ("#fcd9a4", "#ffcdbf")[s > 0], bevel=.04)
                ball((s * .47, -.63, .39), .05, "brass")
                cylinder((s * .75, 0, 0), .1, .14, "walnut", bevel=.03)
            books((-.45, 0, .7), [("parts", NAVY, .15), ("live", TERRA, .13), ("flutter", TEAL, .14)], 8, .8, .56)
            plant((.5, .05, .7), .8, 41, "leafy", "milk")
        lamp((-5.05, 3.0, 0), 60, 1.0, TERRA)
        plant((5.2, 2.75, 0), 1.0, 42, "sharp", TERRA)
        mug((.3, -1.0, 0), NAVY)
        with group((-4.75, -4.65, 0), turn=14):
            pencil_friend()
