"""6 Live: a gate for every version, a vault for private data, and three server racks that stand in for each other."""
from __future__ import annotations

import random
from math import cos, pi, sin

from art.kit import (AMBER, CHECK, CORAL, MINT, NAVY, OCHRE, PLUM, SHIELD, SKY, TEAL, TERRA, ball, box, cylinder,
                     disc, eased, faces, group, lathe, part, prism, ring, rounded, scaled, show, slab, soft, tube)
from art.plates.plates import base
from art.things import TOP, belt, cable, face, monitor, mug, plant, plaque, stool, tick

PETALS = 8


def parcel(i: int) -> None:
    """A version on its way out: a round box with a face and a label."""
    colour = ("#ffb9ab", "#fbd98c", "#b5c9f7", "#a6e2b1")[i]
    box((0, 0, 0), (.92, .78, .8), colour, bevel=.16)
    box((0, 0, .765), (.2, .66, .05), "milk", bevel=.018)
    with group((0, -.39, .58)):
        face((0, 0, .02), .78, .19)
    show(f"version{i}", (0, -.3915, .24), .42, .274, r=.05, rough=.5)
    with part("tick", (.42, -.37, .74)):
        tick(.86)


def release() -> None:
    """A belt with versions, and an arch that stops what is not ready."""
    belt(10.2, 1.04, .53)
    for i in range(4):
        with part(f"parcel{i}", (-4 + i * 1.15, 0, .53), loose=True):
            parcel(i)
    with group((.2, 0, 0)):
        for y in (-.84, .84):
            box((0, y, 0), (.8, .36, 2.2), "milk", bevel=.16)
        soft((0, 0, 1.78), (1.0, 2.12, .9), "milk", 4, 40)
        with group((0, -1.035, 2.24)):
            face((0, -.008, .02), .86, .2, .2)
        for i in range(3):
            z = 1.44 - i * .42
            show(f"gate{i}", (0, -1.0215, z - .17), .4, .13, glow=.6, rough=.3)
            with part(f"lamp{i}", (0, -1.0, z + .02)):
                disc((0, 0, 0), .115, .08, MINT, glow=.9, rough=.2)
        with part("bar", (-.5, -.66, 1.12)):
            tube([(0, 0, 0), (0, 1.24, 0)], .075, TERRA, smooth=False)
            for i in range(3):
                tube([(0, .24 + i * .32, 0), (0, .38 + i * .32, 0)], .08, "milk", smooth=False)
        ball((0, 0, 2.76), .14, MINT, glow=.9)
    with group((3.5, 1.2, 0), turn=-6):
        monitor("pipeline", 1.95, 1.24, .85)


def database() -> None:
    """Private data: three soft discs, and the top one looks out."""
    for i, colour in enumerate((TEAL, SKY, OCHRE)):
        with part(f"tier{i}", (0, 0, .3 + i * .44)):
            cylinder((0, 0, 0), .78, .42, colour, bevel=.13)
            if i == 2:
                with group((0, -.77, .21)):
                    face((0, -.01, .03), .95, .22, .62)
            else:
                for j in range(3):
                    a = -pi / 2 + (j - 1) * .28
                    with group((.775 * cos(a), .775 * sin(a), .21), turn=a * 180 / pi + 90):
                        disc((0, .01, 0), .045, .03, "milk", glow=.5)


def petal() -> None:
    """One eighth of a glass dome, with its ribs."""
    half, steps = pi / PETALS, 12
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
        tube([points[2 * k + s] for k in range(0, steps + 1, 2)], .027, "milk")
    box((0, .04, -.04), (1.0, .1, .09), "brass", bevel=.035)


def stray() -> None:
    """Something that doesn't belong here: a spiky ball in a bad mood."""
    ball((0, 0, 0), .17, CORAL, sides=24)
    for i in range(12):
        up, a = 1 - 2 * (i + .5) / 12, i * 2.4
        out = (1 - up * up) ** .5
        ball((.18 * out * cos(a), .18 * out * sin(a), .18 * up), .045, "#e8705f", sides=12)
    for turn in (0, 180):
        with group(turn=turn):
            face((0, -.165, .02), .5, .15, 1, smile=False)


def camera() -> None:
    """A round camera that watches from a pole."""
    with group(tilt=-22):
        soft((0, -.1, -.19), (.44, .66, .38), "milk", 3, 28)
        with group((0, -.4, 0), tilt=90):
            lathe(eased([(1e-5, 0), (.15, 0), (.15, .08), (1e-5, .05)], .03, 3), (0, 0, 0), "dusk", sides=28)
            lathe([(1e-5, .1), (.05, .09), (.1, .05)][::-1], (0, 0, 0), "eye", rough=.08, sides=24)
            ball((-.035, .04, .095), .022, "#ffffff", glow=.9, sides=10)
        ball((.13, -.36, .13), .035, CORAL, glow=1.4)


def security() -> None:
    """Private data under closed glass, with a shield, a keypad and a camera that watches."""
    lathe(eased([(1e-5, 0), (1.95, 0), (1.88, .24), (1.6, .3), (1e-5, .3)], .1, 6), (0, 0, 0), "milk", sides=72)
    ring((0, 0, .29), 1.62, .05, "brass", front=False)
    with part("store", (0, 0, 0)):
        database()
    for i in range(PETALS):
        a = i * 2 * pi / PETALS
        with part(f"petal{i}", (1.42 * sin(a), -1.42 * cos(a), .3), turn=a * 180 / pi):
            petal()
    with part("shield", (0, -1.78, .95)):
        prism(scaled(SHIELD, 1.2), (0, .1, 0), .16, "milk", bevel=.055)
        prism(scaled(SHIELD, .94), (0, -.05, 0), .06, NAVY, bevel=.022, rough=.2)
        prism(scaled(CHECK, .5), (0, -.1, .02), .06, "brass", bevel=.02)
    for i in range(4):
        with part(f"stray{i}", (0, 0, .3), loose=True):
            stray()
    with group((2.4, -.85, 0), turn=14):
        cylinder((0, .1, 0), .3, .09, TERRA, bevel=.035)
        tube([(0, .12, .05), (0, .12, 1.0)], .07, TERRA, smooth=False)
        with group((0, .02, 1.2), tilt=-18):
            slab((0, .09, 0), .72, .94, .13, TERRA, r=.14, bevel=.045)
            show("keypad", (0, -.0415, 0), .55, .75, r=.08, glow=.8, rough=.2)
    with group((-2.3, -1.0, 0), turn=-16):
        soft((0, .1, -.03), (.62, .46, .2), OCHRE, 3.4, 20)
        with group((0, 0, .64), tilt=-12):
            slab((0, .07, 0), .88, 1.1, .1, OCHRE, r=.14, bevel=.035)
            show("audit", (0, -.0315, -.01), .74, .92, r=.07, rough=.5)
            box((0, -.01, .46), (.32, .1, .12), "milk", bevel=.045)
    with group((-1.95, 1.4, 0)):
        tube([(0, 0, .05), (0, 0, 2.2), (.1, -.05, 2.42), (.24, -.13, 2.46)], .065, "milk")
        cylinder((0, 0, 0), .26, .1, "milk", bevel=.04)
        with part("camera", (.3, -.18, 2.46), turn=38):
            camera()


def rack(r: int) -> None:
    """A round cabinet with nine servers and a face above them."""
    rng = random.Random(r + 3)
    colour = (SKY, "#a5dfe2", "#b5c9f7")[r]
    for x in (-.62, .62):
        for y in (-.35, .55):
            cylinder((x, y, 0), .14, .16, "walnut", bevel=.05)
    box((0, .1, .08), (1.96, 1.5, 3.62), "milk", bevel=.27)
    slab((0, -.63, 1.58), 1.66, 2.56, .035, colour, r=.2, bevel=.012)
    with group((0, -.65, 3.26)):
        face((0, 0, .03), 1.35, .25)
    for i in range(9):
        with part(f"blade{i}", (0, -.05, .36 + i * .268)):
            slab((0, -.58, .134), 1.52, .225, .11, "gloss", r=.09, bevel=.032)
            for c in range(3):
                slab((-.56 + c * .25, -.688, .134), .19, .055, .012, colour, r=.026, bevel=.003)
            for c in range(4):
                lit = (MINT, SKY, AMBER)[rng.choice((0, 0, 0, 1, 2))]
                ball((.27 + c * .125, -.69, .134), .036, lit, glow=1.2, sides=12)
    for s in (-1, 1):
        box((s * .55, .1, 3.66), (.5, .7, .1), colour, bevel=.04)
    plaque(f"zone{r}", (0, -.71, .2), .56, .17)


def recovery() -> None:
    """Requests run to one rack. When it fails, the arrow turns and the next one takes them."""
    for r in range(3):
        x = (r - 1) * 3
        with part(f"rack{r}", (x, 1.1, 0)):
            rack(r)
        with part(f"state{r}", (x, .2, .03)):
            ring((0, 0, 0), .3, .05, MINT, front=False, glow=1)
        tube([(0, -1.6, .05), (x * .5, -.7, .05), (x, .05, .05)], .09, "milk")
    with part("alarm", (0, .6, 3.72)):
        cylinder((0, .5, 0), .2, .09, "brass", bevel=.035)
        lathe([(.15, .07), (.16, .18), (.13, .29), (.07, .35), (1e-5, .365)], (0, .5, 0), CORAL, glow=1.6)
    lathe(eased([(1e-5, 0), (.92, 0), (.86, .22), (1e-5, .22)], .09, 6), (0, -1.72, 0), "milk", sides=52)
    ring((0, -1.72, .22), .68, .035, AMBER, front=False, glow=.9)
    with part("switch", (0, -1.72, .23)):
        prism([(-.11, -.36), (.11, -.36), (.11, .1), (.29, .1), (0, .54), (-.29, .1), (-.11, .1)], (0, 0, 0), .13, TERRA, flat=True, bevel=.045)
        ball((0, 0, .13), .09, "milk")
    for i in range(12):
        with part(f"request{i}", (0, -1.72, .3), loose=True):
            ball((0, 0, 0), .115, AMBER, glow=1.5, sides=18)


def backups() -> None:
    """A shelf that gets one more copy every night."""
    for x in (-1.0, 1.0):
        box((x, 0, 0), (.15, .94, 1.24), "walnut", bevel=.065)
    for z in (0, .55, 1.1):
        box((0, 0, z), (2.06, .9, .12), "oak", bevel=.05)
    plaque("backups", (0, -.43, 1.3), .9, .22)
    for i in range(4):
        with part(f"copy{i}", (-.46 + (i % 2) * .92, -.02, .12 + (i // 2) * .55)):
            box((0, 0, 0), (.82, .74, .38), (SKY, "#fbd98c", "#ffb9ab", "#a6e2b1")[i], bevel=.1)
            show(f"day{i}", (-.17, -.3715, .2), .3, .14, r=.04, rough=.5)
            for k in range(3):
                ball((.1 + k * .1, -.36, .2), .032, "milk", glow=.6, sides=12)


def scene() -> None:
    base("live")
    with part("release", (0, -4.45, TOP)):
        release()
    with part("security", (-2.85, -.75, TOP)):
        security()
    with part("recovery", (0, 3.45, TOP)):
        recovery()
    with part("backups", (3.7, .1, TOP), turn=-12):
        backups()
    with part("extras", (0, 0, TOP)):
        prism(rounded(3.4, 2.1, .9), (2.35, -2.2, 0), .05, "#fff3d8", flat=True, bevel=.02, rough=.7)
        prism(rounded(2.9, 1.6, .7), (2.35, -2.2, .035), .03, "#fbd3c2", flat=True, bevel=.01, rough=.7)
        with group((2.25, -2.0, .05), turn=-8):
            prism(rounded(2.4, .95, .3), (0, 0, .68), .13, "oak", flat=True, bevel=.05)
            for x in (-.9, .9):
                for y in (-.25, .25):
                    tube([(x, y, .7), (x * 1.06, y * 1.2, .05)], .065, "walnut", smooth=False)
            with group((.1, .1, .8), scale=.9):
                monitor("monitoring", 1.6, .96, .85)
            mug((-.85, -.1, .81), TERRA)
        stool((4.6, -2.35, 0), .7, OCHRE)
        plant((5.1, -1.35, 0), 1.0, 51, "leafy", "milk")
        plant((-5.2, 1.7, 0), 1.0, 52, "sharp", TERRA)
        plant((-5.2, -2.9, 0), .8, 53, "low", OCHRE)
        cable([(4.2, 4.6, .1), (5.2, 4.3, .05), (5.3, 2.2, .05), (4.5, .7, .08)], PLUM, .055)
