"""5 Interface: a real web page, a home in 3D, five phone apps from one codebase, and the parts they share."""
from __future__ import annotations

from math import cos, pi, sin

from art.kit import (AMBER, BLUSH, FOREST, GLOW, INK, MINT, NAVY, OCHRE, PLUM, SAGE, SKY, TEAL, TERRA, ball, box, cylinder, disc,
                     eased, group, lathe, part, prism, ring, rounded, show, slab, soft, tube)
from art.things import TOP, books, keys, lamp, mug, plant, plaque, plate

ROLES = (NAVY, TERRA, FOREST, PLUM, TEAL)
PX = 5.3 / 1280  # one pixel of the page on the display
PAGE = (5.3, 860 * PX)


def piece(name: str, x: float, y: float, w: float, h: float, deep: float = .035, **look: float) -> None:
    """A piece of the page, at its place in pixels, as a thin tile."""
    with part(name, ((x + w / 2) * PX - PAGE[0] / 2, 0, PAGE[1] / 2 - (y + h / 2) * PX)):
        slab((0, 0, 0), w * PX, h * PX, deep, "gloss", r=.03, bevel=.006)
        show(name, (0, -deep - .002, 0), w * PX - .01, h * PX - .01, r=.03, glow=.55, rough=.3, **look)


def door_key(colour: str) -> None:
    """A door key as on the page, about 1.7 long, lying in the front plane."""
    outline = [(.46 * cos(a) - .55, .36 * sin(a)) for a in (pi * .12 + i * (2 * pi - pi * .24) / 22 for i in range(23))]
    outline = [(-.12, .13)] + outline[1:-1] + [(-.12, -.13), (.62, -.13), (.62, -.3), (.78, -.3), (.78, -.18), (.9, -.18), (.9, -.33), (1.08, -.33), (1.08, .02), (.98, .13)]
    prism(outline, (0, 0, 0), .11, colour, bevel=.025)
    disc((-.62, -.1, 0), .15, .03, "#5d4320")
    ring((-.62, -.125, 0), .16, .02, colour)


def web() -> None:
    """The page of a real product puts itself together on a wide display."""
    box((0, .3, 0), (6.6, 1.9, .16), "walnut", bevel=.04)
    with group((0, .62, 0)):
        box((0, .1, .16), (1.7, .8, .06), "steel", bevel=.02)
        box((0, .2, .2), (.5, .12, 1.1), "steel", bevel=.02)
    with group((0, .5, 2.72)):
        slab((0, .1, 0), PAGE[0] + .2, PAGE[1] + .2, .1, "graphite", r=.12, bevel=.03)
        show("page", (0, -.003, 0), PAGE[0], PAGE[1], r=.04, glow=.6, rough=.25)
        with part("screen", (0, -.01, 0)):
            piece("words", 20, 136, 480, 230)
            piece("bar", 38, 404, 1052, 90)
            piece("ask", 38, 518, 656, 244)
            piece("say0", 695, 520, 546, 120)
            piece("say1", 695, 641, 546, 120)
            piece("button", 1089, 407, 150, 84, .07)
            with part("key0", (.95, -.12, .78), lean=22):
                door_key("copper")
            with part("key1", (1.6, -.34, 1.0), lean=34):
                door_key("brass")
            with part("pointer", ((1164 * PX - PAGE[0] / 2), -.12, PAGE[1] / 2 - 470 * PX)):
                prism([(0, 0), (.12, -.46), (.2, -.27), (.36, -.52), (.45, -.46), (.3, -.22), (.5, -.17)], (0, 0, 0), .07, "ink", bevel=.015)
    keys_at = (-.55, -.42, .16)
    with group(keys_at):
        slab((0, 0, 0), 1.9, .62, .05, "steel", r=.06, flat=True, bevel=.015)
        keys((0, 0, .05), 1.8, .54)
    soft((.85, -.42, .16), (.3, .44, .13), "gloss", 4, 14)
    plaque("live", (2.3, -.665, .08), .9, .13)
    with group((2.62, -.1, .16), turn=-14):
        box((0, .06, 0), (.5, .4, .08), "brass", bevel=.02)
        with group((0, 0, .95), tilt=-8):
            slab((0, .05, 0), .88, 1.74, .08, "graphite", r=.12, bevel=.02)
            show("mobile", (0, -.034, 0), .8, 1.64, r=.09, glow=.6, rough=.2)


def sofa(w: float, colour: str) -> None:
    soft((0, 0, .06), (w, .5, .2), colour, 7, 16, tex="linen", rough=.95)
    soft((0, .2, .1), (w, .16, .42), colour, 7, 14, tex="linen", rough=.95)
    for s in (-1, 1):
        soft((s * (w / 2 - .06), 0, .06), (.14, .5, .32), colour, 7, 12, tex="linen", rough=.95)
        soft((s * w * .22, .06, .24), (.24, .12, .2), (OCHRE, "#f0e6d2")[s > 0], 4, 10, tex="linen", rough=.95)


def rooms() -> None:
    """Living room and kitchen in front, bedroom and bath behind."""
    # living room, front left
    prism(rounded(1.5, 1.15, .05), (-1.05, -.8, .1), .012, "#5f7ba6", flat=True, bevel=0, tex="linen", rough=.95)
    with group((-1.05, -1.28, .1), turn=180):
        sofa(1.15, TERRA)
    with group((-1.05, -.78, .1)):
        cylinder((0, 0, 0), .05, .18, "brass", bevel=0, sides=10)
        cylinder((0, 0, .17), .27, .035, "walnut", bevel=.012)
        soft((.08, .02, .2), (.09, .09, .08), FOREST, 3, 8)
    box((-1.05, .1, .1), (1.2, .2, .16), "walnut", bevel=.015)
    plant((-1.98, -.1, .1), .36, 3, "leafy")
    # kitchen, front right
    box((1.35, .02, .1), (1.5, .36, .4), "#f1ebdf", bevel=.012)
    box((1.35, .02, .5), (1.54, .4, .035), "marble", bevel=.008)
    for i in range(5):
        slab((.75 + i * .3, -.16, .3), .27, .34, .015, SAGE, r=.01, bevel=.004)
    for i in range(2):
        cylinder((1.05 + i * .24, 0, .535), .085, .012, "ink", bevel=0, sides=16)
    lathe([(1e-5, 0), (.08, 0), (.09, .1), (.075, .1), (.07, .015), (1e-5, .015)], (1.05, 0, .55), "copper", sides=18)
    box((1.98, .02, .1), (.36, .36, 1.0), "steel", bevel=.02)
    cylinder((1.15, -.95, .1), .04, .32, "walnut", bevel=0, sides=10)
    cylinder((1.15, -.95, .42), .34, .035, "oak", bevel=.012)
    for i in range(3):
        a = i * 2.1 + .5
        with group((1.15 + .47 * cos(a), -.95 + .47 * sin(a), .1)):
            cylinder((0, 0, 0), .025, .2, "walnut", bevel=0, sides=8)
            cylinder((0, 0, .2), .12, .04, OCHRE, bevel=.012, sides=18)
    # bedroom, back left
    box((-1.15, .98, .1), (1.0, 1.1, .16), "oak", bevel=.02)
    soft((-1.15, .94, .22), (.96, 1.02, .2), "#f7f2e8", 9, 18, tex="linen", rough=.95)
    soft((-1.15, .78, .27), (1.0, .74, .19), "#6c86b3", 9, 18, tex="linen", rough=.95)
    for s in (-1, 1):
        soft((-1.15 + s * .23, 1.3, .36), (.36, .22, .12), "gloss", 4, 12)
    box((-1.15, 1.5, .1), (1.1, .07, .62), "walnut", bevel=.02)
    box((-.35, 1.3, .1), (.3, .3, .26), "walnut", bevel=.015)
    box((-2.02, 1.0, .1), (.3, .9, .95), "oak", bevel=.015)
    # bath, back right
    with group((1.05, 1.18, .1)):
        soft((0, 0, 0), (1.1, .5, .32), "gloss", 6, 20)
        slab((0, 0, .29), .9, .32, .04, "#7fb7c4", r=.14, flat=True, bevel=0, rough=.05)
    box((1.98, .95, .1), (.3, .5, .42), "oak", bevel=.015)
    soft((1.96, .95, .5), (.26, .36, .09), "gloss", 4, 12)
    show("wallart", (.15, 1.615, .8), .3, .375)


def device(i: int) -> None:
    """Six devices that light up one after another."""
    if i == 0:  # television
        slab((0, 0, 0), .98, .58, .03, "black glass", r=.02, bevel=.006)
        show("tv", (0, -.033, 0), .94, .54, r=.015, glow=1.3)
    elif i == 1:  # floor lamp
        cylinder((0, 0, 0), .11, .025, "brass", bevel=.008, sides=18)
        cylinder((0, 0, .02), .012, .62, "brass", bevel=0, sides=8)
        ball((0, 0, .7), .13, GLOW, glow=2.2)
    elif i == 2:  # speaker
        cylinder((0, 0, 0), .075, .2, TEAL, bevel=.02, sides=20, tex="linen", rough=.9)
        ring((0, 0, .2), .05, .01, MINT, front=False, glow=2.4)
    elif i == 3:  # hood over the hob
        box((0, 0, 0), (.44, .3, .06), "steel", bevel=.012)
        box((0, .04, .06), (.18, .18, .3), "steel", bevel=.012)
        box((0, 0, -.012), (.36, .22, .012), GLOW, bevel=0, glow=2.4)
    elif i == 4:  # bedside lamp
        cylinder((0, 0, 0), .06, .03, "brass", bevel=.008, sides=14)
        ball((0, 0, .11), .09, "#ffc98a", glow=2)
    else:  # robot vacuum
        cylinder((0, 0, 0), .17, .075, "graphite", bevel=.02, sides=26)
        ring((0, 0, .08), .09, .012, SKY, front=False, glow=2.4)


PLACES = ((-1.05, .2, .62), (-.3, -.75, .1), (-.35, 1.28, .36), (1.17, .03, .96), (1.98, .95, .6), (.25, -1.05, .1))


def wall(x: float, y: float, w: float, d: float, h: float) -> None:
    box((x, y, .1), (w, d, h), "#fbf6ea", bevel=.012, rough=.85)


def home() -> None:
    """A furnished house whose roof lifts and whose walls fold down."""
    w, d, h = 4.7, 3.5, 1.2
    box((0, 0, 0), (w + .5, d + .5, .05), "#6d9a62", bevel=.02, tex="grain", rough=.95)
    box((0, 0, .03), (w, d, .07), "oak", bevel=.01)
    for x, y, a, b in ((0, d / 2 - .05, w, .1), (-w / 2 + .05, 0, .1, d)):
        wall(x, y, a, b, h)
    wall(-1.45, .28, 1.75, .07, .85)
    wall(1.0, .28, 2.6, .07, .85)
    wall(.05, 1.05, .07, 1.35, .85)
    for x in (-1.15, 1.1):
        slab((x, d / 2 - .1, .9), .62, .46, .02, "#ffe3b0", r=.02, bevel=0, glow=.9)
        slab((x, d / 2 - .115, .9), .03, .46, .012, "walnut", r=.004, bevel=0)
    rooms()
    with part("front", (0, -d / 2 + .05, .1)):
        box((0, 0, 0), (w, .09, h), "#fbf6ea", bevel=.012, rough=.85)
        slab((-.25, -.045, .5), .56, .98, .04, TERRA, r=.02, bevel=.008)
        ball((-.06, -.1, .5), .03, "brass")
        for x in (-1.45, 1.2):
            slab((x, -.045, .66), .86, .6, .03, "walnut", r=.01, bevel=.006)
            slab((x, -.076, .66), .78, .52, .006, "#ffdca3", r=.005, bevel=0, glow=.8)
            box((x, -.085, .4), (.03, .012, .52), "walnut", bevel=0)
    with part("side", (w / 2 - .05, 0, .1)):
        box((0, 0, 0), (.09, d, h), "#fbf6ea", bevel=.012, rough=.85)
        with group((.045, 0, 0), turn=90):
            for x in (-.9, .85):
                slab((x, 0, .66), .8, .6, .03, "walnut", r=.01, bevel=.006)
                slab((x, -.031, .66), .72, .52, .006, "#ffdca3", r=.005, bevel=0, glow=.8)
    with part("roof", (0, 0, h + .1)):
        for s in (-1, 1):
            with group((0, s * .98, .47), tilt=-s * 25):
                box((0, 0, 0), (w + .5, 2.2, .07), "#a94a34", bevel=.015, tex="grain", rough=.7)
                for i in range(9):
                    box((0, -.97 + i * .243, .06), (w + .52, .2, .04), "#b5533b", bevel=.014, tex="grain", rough=.7)
        box((0, 0, .93), (w + .54, .2, .08), "#8f3d2a", bevel=.03)
        for s in (-1, 1):
            with group((s * (w / 2 - .02), 0, 0), turn=90):
                prism([(-d / 2, 0), (d / 2, 0), (0, .83)], (0, .05, 0), .09, "#f3ecdf", bevel=0, tex="grain", rough=.85)
        box((1.3, .6, .5), (.4, .4, .8), "#b9674a", bevel=.015, tex="slate")
        box((1.3, .6, 1.3), (.48, .48, .07), "slate", bevel=.015)
    for i, at in enumerate(PLACES):
        with part(f"device{i}", at):
            device(i)
    for x, y in ((-2.45, -1.9), (-1.0, -1.93), (2.45, -1.9)):
        soft((x, y, .04), (.3, .3, .3), FOREST, 3, 10, tex="grain", rough=.95)


def phones() -> None:
    """One codebase opens into five apps."""
    lathe(eased([(1e-5, 0), (2.6, 0), (2.6, .12), (1e-5, .12)], .03, 2), (0, .55, 0), "walnut", sides=64)
    lathe(eased([(1e-5, .12), (2.35, .12), (2.35, .2), (1e-5, .2)], .02, 2), (0, .55, 0), "ash", sides=64)
    plaque("flutter", (0, -2.06, .06), .95, .1)
    with part("code", (0, .95, 1.05)):
        with group(tilt=-10):
            slab((0, .05, 0), 1.75, 1.05, .08, "graphite", r=.09, bevel=.02)
            show("code", (0, -.034, 0), 1.65, .96, r=.06, glow=1.1, rough=.2)
            ring((0, .02, -.6), .1, .02, AMBER, glow=2)
    for i in range(5):
        a = (i - 2) * .42
        x, y = 1.98 * sin(a), .55 - 1.75 * cos(a) + .15
        with part(f"phone{i}", (x, y, .2), turn=-a * 180 / pi * -.55):
            box((0, .06, 0), (.5, .34, .06), "brass", bevel=.015)
            with group((0, 0, .8), tilt=-8):
                slab((0, .05, 0), .76, 1.5, .08, "graphite", r=.11, bevel=.02)
                show(f"phone{i}", (0, -.034, 0), .69, 1.41, r=.085, glow=.7, rough=.18)
                slab((0, -.035, .64), .18, .04, .005, INK, r=.02, bevel=0)
                with part("snap", (0, -.036, -.57)):
                    slab((0, 0, 0), .56, .165, .03, ROLES[i], r=.05, bevel=.008)
                    show(f"snap{i}", (0, -.0315, 0), .54, .155, r=.045, glow=.4)


def tray() -> None:
    """Enamel parts in a tray with a felt floor: every screen is made of these."""
    box((0, 0, 0), (4.4, 2.7, .12), "walnut", bevel=.03)
    for s in (-1, 1):
        box((0, s * 1.32, .1), (4.4, .1, .16), "walnut", bevel=.02)
        box((s * 2.17, 0, .1), (.1, 2.7, .16), "walnut", bevel=.02)
    box((0, 0, .115), (4.24, 2.54, .012), "#2f4f46", bevel=0, tex="linen", rough=1)
    with group((-1.5, .82, .13)):
        slab((0, 0, 0), .86, .44, .1, "gloss", r=.21, flat=True, bevel=.03)
        slab((0, 0, .1), .7, .3, .02, "#3fae78", r=.14, flat=True, bevel=0, glow=.4)
        with part("knob", (.18, 0, .11)):
            cylinder((0, 0, 0), .16, .1, "gloss", bevel=.03)
    with group((.2, .82, .13)):
        slab((0, 0, 0), 2.0, .16, .06, "gloss", r=.08, flat=True, bevel=.02)
        with part("fill", (-.95, 0, .061)):
            slab((.5, 0, 0), 1.0, .1, .02, TERRA, r=.05, flat=True, bevel=0)
        with part("slider", (-.95, 0, .06)):
            cylinder((0, 0, 0), .17, .12, "brass", bevel=.03)
    with group((1.68, .82, .13)):
        cylinder((0, 0, 0), .32, .09, "gloss", bevel=.03)
        with part("press", (0, 0, .09)):
            cylinder((0, 0, 0), .24, .1, TERRA, bevel=.04, rough=.15)
            for a in (0, 90):
                slab((0, 0, .1), .2 if a else .04, .04 if a else .2, .01, "gloss", r=.01, flat=True, bevel=0)
    with group((-1.42, -.32, .13)):
        slab((0, 0, 0), 1.1, .38, .1, OCHRE, r=.1, flat=True, bevel=.025, rough=.2)
        show("onoff", (0, 0, .102), .95, .3, flat=True, rough=.2)
        slab((0, -.55, 0), 1.1, .38, .1, "gloss", r=.1, flat=True, bevel=.025)
        slab((0, -.55, .1), 1.0, .28, .012, "#ece5d6", r=.07, flat=True, bevel=0)
        slab((-.18, -.55, .112), .5, .05, .008, "#a89f8d", r=.02, flat=True, bevel=0)
    for name, x, turn in (("aa", -.32, 4), ("grid", .52, -5)):
        with group((x, -.6, .13), turn=turn):
            slab((0, 0, 0), .8, .8, .04, "gloss", r=.04, flat=True, bevel=.01)
            show(name, (0, 0, .042), .75, .75, flat=True, rough=.6)
    for i, colour in enumerate((NAVY, TERRA, OCHRE, FOREST, BLUSH, SKY)):
        with part(f"swatch{i}", (1.55, -1.02, .13 + i * .022), turn=52 - i * 17):
            slab((0, .52, 0), .34, 1.12, .018, "gloss", r=.03, flat=True, bevel=0)
            slab((0, .62, .018), .3, .84, .004, colour, r=.02, flat=True, bevel=0, rough=.3)
    cylinder((1.55, -1.02, .13), .05, .16, "brass", bevel=.01)
    plaque("parts", (0, -1.375, .1), .8, .15)


def scene() -> None:
    plate("Interface", "5", "oak", "ash")
    with part("web", (-1.75, 4.25, TOP)):
        web()
    with part("home", (-3.0, -1.35, TOP), turn=0):
        home()
    with part("phones", (2.75, -3.45, TOP)):
        phones()
    with part("tray", (3.15, .55, TOP), turn=-3):
        tray()
    with part("extras", (0, 0, TOP)):
        with group((3.2, 4.6, 0), turn=-10):
            box((0, 0, 0), (1.9, 1.1, .5), "walnut", bevel=.03)
            for s in (-1, 1):
                slab((s * .46, -.55, .26), .84, .36, .02, "oak", r=.02, bevel=.006)
                ball((s * .46, -.6, .26), .035, "brass")
            books((-.45, 0, .5), [("parts", NAVY, .15), ("live", TERRA, .13), ("flutter", OCHRE, .14)], 8, .8, .56)
            plant((.5, .05, .5), .8, 41, "leafy", "#d9d3c6")
        lamp((-5.1, 3.2, 0), 60, 1.0)
        plant((5.15, 2.9, 0), 1.05, 42, "sharp")
        mug((.35, -.95, 0), NAVY)
        with group((-4.6, -4.75, 0), turn=20):
            slab((0, 0, 0), 1.2, .9, .03, "paper", r=.02, flat=True, bevel=0)
            show("grid", (-.25, 0, .032), .6, .6, flat=True, rough=.8)
            tube([(.3, -.2, .06), (.52, .3, .06)], .025, OCHRE, smooth=False)


