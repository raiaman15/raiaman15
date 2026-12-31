"""6 Live: a gate for every version, a vault for private data, and three server racks that stand in for each other."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (AMBER, CHECK, CORAL, FOREST, INK, MINT, NAVY, OCHRE, SHIELD, SKY, TEAL, TERRA, ball, box, cylinder, disc,
                     eased, faces, group, lathe, part, prism, ring, rounded, scaled, show, slab, soft, tube)
from art.things import TOP, cable, crate, monitor, mug, plant, plaque, plate, screws, stool

PETALS = 8


def parcel(i: int) -> None:
    box((0, 0, 0), (.86, .72, .7), "card", bevel=.015)
    box((0, 0, .7), (.16, .725, .007), "#e6cfa6", bevel=0)
    for s in (-1, 1):
        box((0, s * .363, .42), (.16, .004, .28), "#e6cfa6", bevel=0)
    show(f"version{i}", (.02, -.368, .32), .56, .365, rough=.85)
    with group((.431, 0, 0), turn=90):
        prism(scaled(((-.1, -.16), (.1, -.16), (.1, .02), (.2, .02), (0, .22), (-.2, .02), (-.1, .02)), .7), (0, 0, .38), .004, "#7d5a34", bevel=0)
    with part("tick", (.36, -.37, .64)):
        disc((0, 0, 0), .2, .06, FOREST, rough=.25)
        prism(scaled(CHECK, .24), (0, -.06, 0), .025, "gloss", bevel=0)


def release() -> None:
    """A belt with versions, and an arch that stops what is not ready."""
    box((0, 0, .34), (10.2, 1.02, .16), "dark steel", bevel=.03)
    box((0, 0, .49), (10.1, .78, .03), "rubber", bevel=0)
    for i in range(48):
        box((-4.95 + i * .2106, 0, .518), (.018, .76, .008), "#3d424d", bevel=0)
    for y in (-.5, .5):
        box((0, y, .47), (10.2, .07, .12), "steel", bevel=.015)
    for i in range(6):
        for y in (-.36, .36):
            box((-4.8 + i * 1.92, y, 0), (.12, .12, .36), "dark steel", bevel=.015)
    for i in range(4):
        with part(f"parcel{i}", (-4 + i * 1.15, 0, .53), loose=True):
            parcel(i)
    with group((.2, 0, 0)):
        for y in (-.78, .78):
            box((0, y, 0), (.62, .3, 2.05), "gloss", bevel=.05)
            box((0, y, 0), (.7, .38, .14), "walnut", bevel=.02)
        box((0, 0, 1.95), (.7, 1.94, .52), "gloss", bevel=.07)
        with group((0, -.93, .92)):
            slab((0, 0, 0), .44, 1.3, .02, "graphite", r=.05, bevel=.006)
        for i in range(3):
            with group((0, -.952, 1.32 - i * .4)):
                show(f"gate{i}", (0, -.001, -.13), .36, .12, glow=.8, rough=.3)
            with part(f"lamp{i}", (0, -.955, 1.38 - i * .4)):
                disc((0, 0, 0), .095, .05, MINT, glow=.9, rough=.2)
        with part("bar", (-.36, -.6, 1.12)):
            box((0, .58, -.05), (.07, 1.16, .1), TERRA, bevel=.02)
            for i in range(3):
                box((-.002, .24 + i * .36, -.051), (.076, .16, .104), "gloss", bevel=.015)
        ring((0, 0, 2.62), .24, .035, "brass")
        prism(scaled(CHECK, .3), (0, .02, 2.62), .05, FOREST, bevel=.01)
        cylinder((0, 0, 2.44), .06, .08, "brass", bevel=.01)
    with group((3.55, 1.15, 0), turn=-6):
        monitor("pipeline", 1.9, 1.18, .9)
    with group((-3.3, 1.2, 0), turn=5):
        crate((0, 0, 0), (1.2, .8, .5), 0, "oak")
        with group((-.2, 0, .52), turn=12):
            box((0, 0, 0), (.6, .5, .42), "card", bevel=.012)


def database() -> None:
    for i, colour in enumerate((TEAL, SKY, OCHRE)):
        with part(f"tier{i}", (0, 0, .3 + i * .42)):
            cylinder((0, 0, 0), .72, .36, colour, bevel=.05, rough=.25)
            ring((0, 0, .18), .725, .018, "steel", front=False)
            for j in range(5):
                a = -pi / 2 + (j - 2) * .3
                with group((.725 * cos(a), .725 * sin(a), .28), turn=a * 180 / pi + 90):
                    disc((0, 0, 0), .028, .012, MINT, glow=1.6)
    cylinder((0, 0, 1.56), .5, .05, "brass", bevel=.015)


def security() -> None:
    """Private data under closed glass, with a shield, a keypad and a guard that watches."""
    lathe(eased([(1e-5, 0), (1.95, 0), (1.95, .14), (1.75, .2), (1e-5, .2)], .03, 2), (0, 0, 0), "walnut", sides=64)
    lathe(eased([(1e-5, .2), (1.62, .2), (1.62, .3), (1e-5, .3)], .03, 2), (0, 0, 0), "dark steel", sides=64)
    ring((0, 0, .3), 1.5, .025, MINT, front=False, glow=1.5)
    with part("store", (0, 0, 0)):
        database()
    for i in range(PETALS):
        a = i * 2 * pi / PETALS
        with part(f"petal{i}", (1.42 * sin(a), -1.42 * cos(a), .3), turn=a * 180 / pi):
            half = pi / PETALS
            steps = 7
            points, polygons = [], []
            for k in range(steps + 1):
                up = k / steps * pi / 2
                r, z = 1.42 * cos(up), 2.05 * sin(up)
                w = max(.012, r * sin(half) - .012)
                points += [(-w, 1.42 - r * cos(half), z), (w, 1.42 - r * cos(half), z)]
                if k:
                    n = 2 * k
                    polygons.append((n, n + 1, n - 1, n - 2))
            faces(points, polygons, "glass")
            for s in (0, 1):
                tube([points[2 * k + s] for k in range(steps + 1)], .016, "brass")
            box((0, .04, -.03), (1.0, .07, .06), "brass", bevel=.01)
    with part("shield", (0, -1.72, .95)):
        prism(scaled(SHIELD, 1.15), (0, .08, 0), .1, "steel", bevel=.035)
        prism(scaled(SHIELD, .95), (0, -.02, 0), .04, NAVY, bevel=.015, rough=.2)
        prism(scaled(CHECK, .5), (0, -.06, .02), .04, "brass", bevel=.012)
    for i in range(4):
        with part(f"stray{i}", (0, 0, .3), loose=True):
            box((0, 0, -.11), (.22, .22, .22), CORAL, bevel=.04, rough=.2)
            for turn in (0, 90, 180, 270):
                with group(turn=turn):
                    slab((0, -.111, 0), .1, .03, .004, INK, r=.01, bevel=0)
    with group((2.35, -.85, 0), turn=14):
        box((0, .08, 0), (.5, .4, .06), "walnut", bevel=.015)
        box((0, .1, .05), (.1, .1, .9), "brass", bevel=.015)
        with group((0, .02, 1.2), tilt=-18):
            slab((0, .06, 0), .62, .84, .07, "graphite", r=.07, bevel=.02)
            show("keypad", (0, -.0125, 0), .55, .75, r=.04, glow=.9, rough=.2)
    with group((-2.25, -1.0, 0), turn=-16):
        box((0, .1, 0), (.5, .4, .06), "walnut", bevel=.015)
        with group((0, 0, .62), tilt=-12):
            slab((0, .04, 0), .84, 1.08, .04, "walnut", r=.03, bevel=.012)
            show("audit", (0, -.003, -.01), .74, .94, rough=.8)
            box((0, -.01, .48), (.3, .05, .09), "steel", bevel=.015)
    with group((-1.9, 1.35, 0)):
        tube([(0, 0, 0), (0, 0, 2.3), (.2, -.12, 2.42)], .05, "steel", smooth=False)
        cylinder((0, 0, 0), .2, .06, "dark steel", bevel=.015)
        with part("camera", (.28, -.16, 2.42), turn=38):
            with group(tilt=-22):
                soft((0, -.12, -.14), (.32, .62, .28), "gloss", 6, 16)
                disc((0, -.42, 0), .11, .04, "ink")
                disc((0, -.46, 0), .06, .02, "#26406e", rough=.05)
                disc((.1, -.42, .08), .022, .03, CORAL, glow=2)


def rack(r: int) -> None:
    """A cabinet with nine servers behind a glass door."""
    rng = random.Random(r + 3)
    w, d, h = 1.72, 1.35, 3.35
    box((0, .1, 0), (w + .14, d + .16, .14), "dark steel", bevel=.02)
    for x in (-w / 2, w / 2):
        box((x, .1, .14), (.08, d, h), "graphite", bevel=.02)
    box((0, .1 + d / 2 - .04, .14), (w, .06, h), "graphite", bevel=0)
    box((0, .1, h + .14), (w + .1, d + .04, .12), "graphite", bevel=.025)
    for i in range(3):
        cylinder((-.5 + i * .5, .1, h + .26), .19, .03, "ink", bevel=.006, sides=24)
        ring((-.5 + i * .5, .1, h + .29), .15, .012, "steel", front=False)
    for i in range(9):
        z = .24 + i * .355
        with part(f"blade{i}", (0, -.05, z)):
            box((0, .1, 0), (w - .12, 1.05, .3), "dark steel", bevel=.018)
            for c in range(4):
                slab((-.56 + c * .27, -.426, .15), .24, .2, .012, "#2a2f3b", r=.02, bevel=0)
                for k in range(3):
                    slab((-.56 + c * .27, -.439, .1 + k * .05), .17, .016, .003, "#11151d", r=.006, bevel=0)
            for c in range(5):
                for k in range(2):
                    lit = (MINT, SKY, AMBER, "#39435a")[rng.choice((0, 0, 0, 1, 1, 2, 3))]
                    slab((.47 + c * .058, -.426, .11 + k * .08), .034, .034, .01, lit, r=.012, bevel=0, glow=0 if lit[1] == "3" else 2)
            box((-.74, -.44, .07), (.03, .05, .16), "steel", bevel=.006)
            box((.79, -.44, .07), (.03, .05, .16), "steel", bevel=.006)
    slab((0, -.62, h / 2 + .14), w - .02, h - .06, .02, "glass", r=.02, bevel=0)
    for x in (-w / 2 + .02, w / 2 - .02):
        box((x, -.64, .16), (.05, .05, h - .06), "steel", bevel=.01)
    box((w / 2 - .12, -.69, 1.6), (.04, .05, .5), "brass", bevel=.012)
    plaque(f"zone{r}", (0, -.6, h + .195), .5, .14)


def recovery() -> None:
    """Requests run to one rack. When it fails, the arrow turns and the next one takes them."""
    for r in range(3):
        x = (r - 1) * 3
        with part(f"rack{r}", (x, 1.1, 0)):
            rack(r)
        with part(f"state{r}", (x, .3, .02)):
            ring((0, 0, 0), .3, .035, MINT, front=False, glow=1.2)
        tube([(0, -1.6, .04), (x * .5, -.7, .04), (x, .05, .04)], .06, "#2f5d66")
    with part("alarm", (0, .3, 3.78)):
        cylinder((0, .5, 0), .16, .06, "dark steel", bevel=.015)
        ball((0, .5, .14), .15, CORAL, glow=2.4)
    cylinder((0, -1.72, 0), .82, .12, "walnut", bevel=.03)
    cylinder((0, -1.72, .12), .7, .1, "graphite", bevel=.03)
    ring((0, -1.72, .22), .62, .022, AMBER, front=False, glow=1.4)
    with part("switch", (0, -1.72, .23)):
        prism([(-.1, -.36), (.1, -.36), (.1, .12), (.26, .12), (0, .52), (-.26, .12), (-.1, .12)], (0, 0, 0), .09, "brass", flat=True, bevel=.02)
        cylinder((0, 0, .09), .1, .05, "steel", bevel=.015)
    for i in range(12):
        with part(f"request{i}", (0, -1.72, .3), loose=True):
            ball((0, 0, 0), .1, AMBER, glow=2.2, sides=12)


def backups() -> None:
    """A shelf that gets one more copy every night."""
    box((0, 0, 0), (2.0, .9, .1), "walnut", bevel=.02)
    for x in (-.95, .95):
        box((x, 0, .1), (.08, .86, 1.0), "walnut", bevel=.015)
    box((0, 0, .58), (1.86, .84, .05), "walnut", bevel=.01)
    box((0, 0, 1.08), (2.0, .9, .08), "walnut", bevel=.02)
    plaque("backups", (0, -.455, .05), .72, .085)
    for i in range(4):
        with part(f"copy{i}", (-.44 + (i % 2) * .88, -.02, .11 + (i // 2) * .52)):
            box((0, 0, 0), (.8, .72, .36), ("dark steel", "graphite")[i % 2], bevel=.03)
            show(f"day{i}", (-.17, -.362, .2), .3, .14, rough=.8)
            for k in range(3):
                disc((.12 + k * .1, -.36, .2), .026, .012, MINT, glow=1.6)
            screws([(-.35, .07), (.35, .07), (-.35, .3), (.35, .3)], -.36, .018)


def scene() -> None:
    plate("Live", "6", "#2c6f7b", "#b9d3d3", tex="terrazzo", rough=.35)
    with part("release", (0, -4.45, TOP)):
        release()
    with part("security", (-2.85, -.75, TOP)):
        security()
    with part("recovery", (0, 3.45, TOP)):
        recovery()
    with part("backups", (3.7, .1, TOP), turn=-12):
        backups()
    with part("extras", (0, 0, TOP)):
        with group((2.25, -2.2, 0), turn=-8):
            box((0, 0, 0), (2.5, 1.1, .1), "walnut", bevel=.02)
            box((0, .05, .1), (2.3, .9, .66), "oak", bevel=.03)
            for i in range(3):
                slab((-.76 + i * .76, -.4, .43), .68, .5, .02, "ash", r=.02, bevel=.006)
                box((-.76 + i * .76, -.44, .5), (.24, .03, .03), "brass", bevel=.008)
            with group((.1, .1, .76)):
                monitor("monitoring", 1.5, .8, .95)
            mug((-.9, -.1, .76), TERRA)
        stool((4.55, -2.35, 0), .7)
        plant((5.1, -1.35, 0), 1.0, 51, "leafy", "#d9d3c6")
        plant((-5.2, 1.7, 0), 1.0, 52, "sharp")
        plant((-5.25, -2.9, 0), .8, 53, "low")
        cable([(4.4, 4.6, .1), (5.2, 4.3, .03), (5.3, 2.2, .03), (4.3, .7, .06)], TERRA, .045)
        cable([(4.4, 4.75, .1), (5.35, 4.5, .03), (5.45, 2.1, .03), (4.6, .5, .06)], INK, .045)
        prism(rounded(3.1, 1.8, .1), (2.3, -2.3, 0), .02, "#38606a", flat=True, bevel=0, tex="linen", rough=.95)


