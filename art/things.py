"""Things that stand on more than one plate. Sizes are in plate units, feet at the origin."""
from __future__ import annotations

import random
from math import cos, pi, radians, sin

from art.kit import (FERN, GLOW, INK, LEAF, MINT, SOIL, TERRA, WHITE, Vec3, ball, box, cylinder, disc, eased, faces, group, lathe,
                     part, prism, ring, rounded, show, slab, soft, text, tube)

TOP = 0.62  # height of a plate's surface


def plate(name: str, number: str, body: str, top: str, **look: float | str) -> None:
    """A thick slab with a brass line around its surface, and its name on both sides that show."""
    box((0, 0, 0), (12, 12, .56), body, bevel=.09)
    box((0, 0, .02), (12.03, 12.03, .05), "brass", bevel=.02)
    prism(rounded(11.72, 11.72, .22), (0, 0, .5), .085, "brass", flat=True, bevel=.02)
    prism(rounded(11.5, 11.5, .16), (0, 0, .5), TOP - .5, top, flat=True, bevel=.025, **look)
    for turn in (0, 90):
        with group(turn=turn):
            if number:
                text(number, (-5.6, -6, .29), .3, "brass", side="LEFT", depth=.018)
            text(name, (-5.1 if number else -5.6, -6, .29), .3, "brass", side="LEFT", depth=.018)


def leaf(long: float, wide: float, bend: float, colour: str, steps: int = 6) -> None:
    """A blade that grows from the origin towards -Y and bends down, folded along its middle."""
    verts, polygons = [], []
    for i in range(steps + 1):
        t = i / steps
        w = wide * sin(pi * min(1, t * .92 + .08)) ** .8 * (1 - t * .25)
        y, z = -long * sin(t * bend) / bend if bend else -long * t, long * (1 - cos(t * bend)) / -bend if bend else 0
        verts += [(-w / 2, y, z + w * .16), (0, y, z), (w / 2, y, z + w * .16)]
    for i in range(steps):
        a = i * 3
        polygons += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
    top = len(verts)
    verts += [(x, y, z - .012) for x, y, z in verts]
    polygons += [tuple(top + c for c in reversed(p)) for p in polygons]
    faces(verts, polygons, colour, rough=.42)


def pot(radius: float, high: float, colour: str = TERRA, **look: float | str) -> None:
    lathe(eased([(1e-5, 0), (radius * .72, 0), (radius * .94, high * .8), (radius * 1.04, high * .8), (radius * 1.04, high), (radius * .9, high), (radius * .88, high * .86), (1e-5, high * .86)], .025, 2),
          (0, 0, 0), colour, **({"rough": .7, "tex": "grain"} | look))
    lathe([(1e-5, high * .84), (radius * .88, high * .87)], (0, 0, 0), SOIL, rough=1)


def plant(at: Vec3, k: float = 1, seed: int = 1, kind: str = "leafy", colour: str = TERRA) -> None:
    """A pot plant: `leafy` with broad leaves on stems, `sharp` with upright blades, `low` with small round leaves."""
    rng = random.Random(seed)
    with group(at, scale=k):
        pot(.34, .5, colour)
        if kind == "sharp":
            for i in range(11):
                with group((rng.uniform(-.1, .1), rng.uniform(-.1, .1), .42), turn=i * 137.5):
                    with group(tilt=-rng.uniform(62, 86)):
                        leaf(rng.uniform(.8, 1.35), .15, .5, rng.choice((FERN, "#4f8a5a", LEAF)))
        elif kind == "low":
            for _ in range(24):
                a, r = rng.uniform(0, 2 * pi), rng.uniform(.02, .3)
                soft((r * cos(a), r * sin(a), .44 + .16 * (1 - r / .3) + rng.uniform(0, .06)), (.19, .19, .1), rng.choice((LEAF, "#79a56b", FERN)), 2.4, 10)
        else:
            for i in range(13):
                high = .35 + .9 * (i / 13) + rng.uniform(-.05, .05)
                reach = .2 + .24 * sin(pi * i / 13)
                with group((0, 0, .42), turn=i * 137.5):
                    tube([(0, 0, 0), (0, -reach * .4, high * .6), (0, -reach, high)], .014, FERN)
                    with group((0, -reach, high), tilt=-24 + rng.uniform(-10, 14)):
                        leaf(.44, .27, 1.1, rng.choice((LEAF, FERN, "#6f9f62")))


def mug(at: Vec3, colour: str = WHITE, turn: float = 0) -> None:
    with group(at, turn=turn):
        lathe(eased([(1e-5, 0), (.12, 0), (.145, .3), (.125, .3), (.115, .06), (1e-5, .06)], .02, 2), (0, 0, 0), colour, rough=.25)
        lathe([(1e-5, .24), (.122, .24)], (0, 0, 0), "#3b2217", rough=.15)
        tube([(.13, 0, .25), (.22, 0, .22), (.22, 0, .1), (.125, 0, .07)], .022, colour, rough=.25)


def books(at: Vec3, titles: list[tuple[str, str, float]], turn: float = 0, wide: float = .95, deep: float = .68) -> None:
    """A pile, from the bottom up: (print of the spine, colour, thickness)."""
    rng = random.Random(len(titles))
    with group(at, turn=turn):
        z = 0.0
        for name, colour, thick in titles:
            with group((rng.uniform(-.04, .04), rng.uniform(-.03, .03), z), turn=rng.uniform(-9, 9)):
                box((0, 0, 0), (wide, deep, .025), colour, bevel=.01, rough=.6, tex="linen")
                box((.015, .02, .025), (wide - .05, deep - .06, thick - .05), "paper", bevel=0)
                box((0, 0, thick - .025), (wide, deep, .025), colour, bevel=.01, rough=.6, tex="linen")
                box((0, -deep / 2 + .012, 0), (wide, .024, thick), colour, bevel=.01, rough=.6, tex="linen")
                show(name, (0, -deep / 2 - .003, thick / 2), wide * .96, thick * .84)
            z += thick


def keys(at: Vec3, wide: float, deep: float, colour: str = "#23272f") -> None:
    """Five rows of keys on a top face."""
    pitch, row = wide / 14, deep / 5
    with group(at):
        for r in range(5):
            y, x = deep / 2 - (r + .5) * row, -wide / 2
            sizes = [1] * 14 if r < 4 else [1, 1, 1, 1.4, 5.2, 1.4, 1, 1, 1]
            for s in sizes:
                box((x + s * pitch / 2, y, 0), (s * pitch - .016, row - .016, .022), colour, bevel=0, rough=.6)
                x += s * pitch


def laptop(screen: str, wide: float = 2, glow: float = 1, body: str = "steel", tilt: float = -14) -> None:
    """Open towards -Y. `screen` is a picture from art/prints/."""
    deep, high = wide * .68, wide * .64
    prism(rounded(wide, deep, .1), (0, 0, .02), .055, body, flat=True, bevel=.018)
    prism(rounded(wide * .87, deep * .5, .03), (0, deep * .14, .071), .006, "#3a3e47", flat=True, bevel=0)
    keys((0, deep * .14, .074), wide * .85, deep * .47)
    prism(rounded(wide * .36, deep * .29, .03), (0, -deep * .31, .073), .005, "#b3b7be", flat=True, bevel=0, metal=.7, rough=.25)
    cylinder((-wide * .4, deep / 2 - .01, .07), .028, wide * .8, "dark steel", bevel=0, sides=10).rotation_euler = (0, radians(90), 0)
    with group((0, deep / 2 - .01, .075), tilt=tilt):
        prism(rounded(wide, high, .1), (0, .03, high / 2), .045, body, bevel=.016)
        prism(rounded(wide - .03, high - .03, .09), (0, -.014, high / 2), .008, "black glass", bevel=0)
        show(screen, (0, -.0235, high / 2 + .01), wide * .945, high * .9, r=.04, glow=glow, rough=.15)


def monitor(screen: str, wide: float, high: float, glow: float = 1, foot: bool = True) -> None:
    """A desk display, its lower edge `.5` above the ground when it has a foot."""
    z = high / 2 + (.55 if foot else 0)
    prism(rounded(wide, high, .1), (0, .06, z), .1, "graphite", bevel=.03)
    prism(rounded(wide - .03, high - .03, .09), (0, -.04, z), .012, "black glass", bevel=0)
    show(screen, (0, -.0535, z), wide - .14, high - .14, r=.03, glow=glow, rough=.15)
    soft((0, .1, z - high * .3), (wide * .6, .3, high * .6), "graphite", 5, 16)
    if foot:
        box((0, .2, .1), (.3, .09, z - .1), "steel", bevel=.03)
        prism(rounded(wide * .42, .8, .12), (0, .14, 0), .05, "steel", flat=True, bevel=.02)


def lamp(at: Vec3, turn: float = 0, k: float = 1, colour: str = "brass") -> None:
    """A desk lamp with two arms, its light towards -Y."""
    with group(at, turn=turn, scale=k):
        cylinder((0, 0, 0), .3, .07, "graphite", bevel=.03)
        tube([(0, 0, .05), (0, .35, .95)], .028, colour, smooth=False)
        ball((0, .35, .95), .06, "graphite")
        tube([(0, .35, .95), (0, -.35, 1.62)], .028, colour, smooth=False)
        ball((0, -.35, 1.62), .055, "graphite")
        with group((0, -.42, 1.6), tilt=-28):
            lathe(eased([(.05, .16), (.1, .14), (.27, -.12), (.255, -.12), (.09, .11), (.04, .12)], .02, 2), (0, 0, 0), colour)
            ball((0, 0, -.02), .09, "#fff0cf", glow=3)


def stool(at: Vec3, high: float = .95) -> None:
    with group(at):
        cylinder((0, 0, high - .08), .32, .09, "walnut", bevel=.03)
        for i in range(4):
            a = pi / 4 + i * pi / 2
            tube([(.2 * cos(a), .2 * sin(a), high - .06), (.32 * cos(a), .32 * sin(a), 0)], .03, "graphite", smooth=False)
        ring((0, 0, high * .36), .275, .016, "graphite", front=False)


def crate(at: Vec3, size: Vec3, turn: float = 0, colour: str = "ash") -> None:
    """An open wooden box made of boards."""
    w, d, h = size
    with group(at, turn=turn):
        box((0, 0, 0), (w - .06, d - .06, .04), colour, bevel=.008)
        for i in range(2):
            z = .03 + i * h / 2
            for s in (-1, 1):
                box((0, s * (d / 2 - .02), z), (w, .04, h / 2 - .05), colour, bevel=.01)
                box((s * (w / 2 - .02), 0, z), (.04, d - .08, h / 2 - .05), colour, bevel=.01)
        for x in (-1, 1):
            for y in (-1, 1):
                box((x * (w / 2 - .06), y * (d / 2 - .06), 0), (.05, .05, h), "oak", bevel=.008)


def screws(places: list[tuple[float, float]], y: float, radius: float = .025, colour: str = "steel") -> None:
    """Heads on a front face, at (x, z)."""
    for x, z in places:
        cylinder((x, y, z), radius, .012, colour, bevel=0, sides=10).rotation_euler = (radians(90), 0, 0)


def plaque(name: str, at: Vec3, wide: float, high: float) -> None:
    """A brass sign with a picture of its words, held by two screws."""
    slab(at, wide, high, .03, "brass", r=.04, bevel=.012)
    show(name, (at[0], at[1] - .0315, at[2]), wide - .05, high - .05, r=.03, rough=.35)


def robot(at: Vec3, accent: str = TERRA, turn: float = 0, k: float = 1, eyes: str = MINT, shell: str = "gloss") -> None:
    """A small helper, 2.1 tall: soft white shell, dark visor, jointed arms. Parts: head, left, right."""
    with group(at, turn=turn, scale=k):
        for x in (-.23, .23):
            soft((x, -.05, 0), (.34, .52, .22), "graphite", 4, 16)
            cylinder((x, 0, .16), .095, .24, "rubber", bevel=.02)
            for z in (.2, .27, .34):
                ring((x, 0, z), .1, .014, "dark steel", front=False)
        soft((0, 0, .36), (.92, .72, .84), shell, 3.4, 26)
        soft((0, 0, .52), (.935, .735, .1), accent, 3.4, 26, rough=.35)
        soft((0, -.27, .72), (.44, .22, .34), "graphite", 5, 16)
        for i in range(3):
            disc((-.11 + i * .11, -.375, .97), .025, .012, (MINT, GLOW, "#e9eef5")[i], glow=1.6)
        for i in range(4):
            box((0, -.378, .79 + i * .035), (.26, .01, .014), "dark steel", bevel=0)
        for z in (1.17, 1.215, 1.26):
            ring((0, 0, z), .13, .024, "rubber", front=False)
        with part("head", (0, 0, 1.26)):
            soft((0, 0, .02), (1.16, .86, .8), shell, 3.2, 30)
            soft((0, -.12, .12), (.98, .66, .6), "black glass", 3.6, 26)
            for x in (-.2, .2):
                soft((x, -.435, .36), (.13, .05, .17), eyes, 3, 12, glow=2.4)
            tube([(-.08, -.448, .275), (0, -.452, .255), (.08, -.448, .275)], .012, eyes, glow=2)
            for x in (-1, 1):
                with group((.56 * x, .02, .42), turn=90 * x):
                    disc((0, .03, 0), .17, .08, accent, rough=.35)
                    disc((0, -.05, 0), .1, .03, "steel")
            tube([(0, .1, .78), (0, .12, 1.0)], .016, "dark steel", smooth=False)
            ball((0, .12, 1.03), .05, eyes, glow=2)
        for side, s in (("left", -1), ("right", 1)):
            with part(side, (.47 * s, 0, 1.0)):
                ball((0, 0, 0), .12, accent, rough=.35)
                tube([(0, 0, 0), (.13 * s, -.02, -.26)], .055, shell, smooth=False)
                ball((.13 * s, -.02, -.28), .075, "graphite")
                tube([(.13 * s, -.02, -.28), (.05 * s, -.34, -.32)], .05, shell, smooth=False)
                cylinder((.05 * s, -.34, -.32), .07, .07, "graphite", bevel=.015).rotation_euler = (radians(90), 0, 0)
                for a in (-1, 0, 1):
                    tube([(.05 * s + a * .045, -.4, -.32 + .045 * (a == 0)), (.05 * s + a * .055, -.47, -.32 + .05 * (a == 0)), (.05 * s + a * .03, -.53, -.32 + .02 * (a == 0))], .021, accent)


def house(k: float = 1, roof: str = TERRA) -> None:
    """A small brick house with a tiled roof. Part: door."""
    with group(scale=k):
        box((0, 0, 0), (2.1, 1.8, .1), "slate", bevel=.03)
        box((0, 0, .08), (2, 1.7, 1.17), "#efe6d6", bevel=.02, tex="grain", rough=.8)
        for s in (-1, 1):
            with group((s * .52, 0, 1.68), lean=s * 37):
                box((0, 0, 0), (1.42, 2, .06), roof, bevel=.015, tex="grain", rough=.7)
                for i in range(7):
                    box((-.6 + i * .2, 0, .05), (.17, 2.02, .03), roof, bevel=.012, tex="grain", rough=.7)
        prism([(-.98, 0), (.98, 0), (0, .76)], (0, .84, 1.22), 1.68, "#efe6d6", bevel=0, tex="grain", rough=.8)
        box((0, 0, 2.06), (.16, 2.06, .08), roof, bevel=.03, tex="grain", rough=.7)
        box((.5, .3, 1.5), (.3, .3, .72), "#b9674a", bevel=.015, tex="slate")
        box((.5, .3, 2.2), (.36, .36, .07), "slate", bevel=.015)
        window((.46, -.86, .74), .6, .56)
        with group((1.01, 0, 0), turn=90):
            window((-.36, 0, .74), .46, .56)
            window((.36, 0, .74), .46, .56)
        slab((-.45, -.852, .5), .5, .86, .03, "walnut", r=.02, bevel=.008)
        slab((-.45, -.875, .5), .4, .76, .012, GLOW, r=.02, glow=1.2, bevel=0)
        with part("door", (-.65, -.89, .5)):
            slab((.2, 0, 0), .4, .76, .04, TERRA, r=.02, bevel=.01)
            for z in (-.17, .17):
                slab((.2, -.041, z), .28, .24, .01, "#b14f32", r=.01, bevel=0)
            ball((.33, -.06, 0), .026, "brass")
        box((-.45, -1.0, 0), (.7, .3, .1), "slate", bevel=.02)


def window(at: Vec3, w: float, h: float, lit: bool = True) -> None:
    x, y, z = at
    slab((x, y, z), w, h, .03, "walnut", r=.01, bevel=.006)
    slab((x, y - .031, z), w - .08, h - .08, .006, "#ffdca3" if lit else "#7fa3c4", r=.005, glow=.7 if lit else 0, bevel=0, rough=.1)
    box((x, y - .04, z - h / 2 + .03), (.025, .02, h - .06), "walnut", bevel=0)
    box((x, y - .04, z - .012), (w - .06, .02, .025), "walnut", bevel=0)
    box((x, y - .04, z - h / 2 - .035), (w + .08, .09, .035), "shell", bevel=.008)


def cable(points: list[Vec3], colour: str = INK, thick: float = .03) -> None:
    tube(points, thick, colour, rough=.7)


def vegetable(kind: int, k: float = 1) -> None:
    """Fresh food around the origin: tomato, carrot, chilli, lemon, aubergine, onion, peas, mushroom."""
    with group(scale=k):
        if kind == 0:
            ball((0, 0, 0), .2, "#d5412c", squash=.84, sides=18, rough=.18)
            prism([(r * cos(a), r * sin(a)) for i in range(10) for r, a in ((.12 if i % 2 else .035, i * pi / 5),)], (0, 0, .16), .015, FERN, flat=True, bevel=0)
            cylinder((0, 0, .16), .014, .07, FERN, bevel=0, sides=6)
        elif kind == 1:
            lathe([(1e-5, -.34), (.025, -.3), (.06, -.05), (.085, .12), (.07, .19), (1e-5, .2)], (0, 0, 0), "#e8803a", sides=14, rough=.5)
            for i in range(4):
                tube([(0, 0, .18), (.03 * cos(i * 1.6), .03 * sin(i * 1.6), .3), (.09 * cos(i * 1.6), .09 * sin(i * 1.6), .42)], .014, LEAF)
        elif kind == 2:
            tube([(-.26, 0, .1), (-.16, 0, .0), (0, 0, -.04), (.14, 0, .0)], .045, "#c8281f", rough=.15)
            tube([(.14, 0, .0), (.2, 0, .03), (.24, 0, .1)], .016, FERN)
        elif kind == 3:
            lathe([(1e-5, -.21), (.04, -.18), (.12, -.1), (.145, 0), (.12, .1), (.04, .18), (1e-5, .21)], (0, 0, 0), "#f0c63a", sides=16, tex="grain", rough=.4)
        elif kind == 4:
            lathe([(1e-5, -.27), (.09, -.25), (.15, -.13), (.13, .03), (.08, .17), (1e-5, .2)], (0, 0, 0), "#4a2350", sides=16, rough=.12)
            lathe([(.09, .14), (.05, .21), (.02, .23), (.018, .31), (1e-5, .31)], (0, 0, 0), FERN, sides=12)
        elif kind == 5:
            lathe([(1e-5, -.17), (.1, -.14), (.17, -.02), (.13, .09), (.04, .15), (.02, .25), (1e-5, .26)], (0, 0, 0), "#a8466a", sides=16, rough=.3)
        elif kind == 6:
            for i in range(4):
                ball((-.13 + i * .09, 0, .01), .058, LEAF, sides=10, rough=.35)
            tube([(-.24, 0, .03), (-.1, .02, -.05), (.08, .02, -.05), (.22, 0, .04)], .035, FERN, rough=.5)
        else:
            lathe([(1e-5, .16), (.1, .13), (.17, .03), (.15, -.01), (.06, 0), (.055, -.16), (1e-5, -.17)][::-1], (0, 0, 0), "#eadcc4", sides=16, rough=.6)


def jar(at: Vec3, label: str, colour: str, high: float = .52, wide: float = .19) -> None:
    """A glass jar with something in it, a label and a lid."""
    x, y, z = at
    cylinder((x, y, z + .02), wide * .88, high * .72, colour, bevel=.02, sides=18, tex="grain", rough=.9)
    lathe(eased([(1e-5, 0), (wide, 0), (wide, high * .86), (wide * .78, high)], .03, 2), at, "glass", sides=22)
    cylinder((x, y, z + high * .97), wide * .86, .09, "brass", bevel=.015, sides=22)
    show(label, (x, y - wide - .006, z + high * .4), wide * 1.5, wide * .78, rough=.8)
