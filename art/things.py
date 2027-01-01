"""Things that stand on more than one plate. Sizes are in plate units, feet at the origin.

Everything is soft: round edges, smooth surfaces, a few warm colours. Helpers and machines have a `face`."""
from __future__ import annotations

import random
from math import cos, pi, radians, sin

from art.kit import (AMBER, FERN, GLOW, INK, LEAF, OCHRE, SOIL, TERRA, Vec3, ball, box, cylinder, disc, eased, group,
                     lathe, part, prism, rounded, show, slab, soft, text, tube)

TOP = 0.62  # height of a plate's surface


def plate(name: str, number: str, body: str, top: str) -> None:
    """A thick soft slab with a golden line around its surface, and its name on both sides that show."""
    prism(rounded(12, 12, .5), (0, 0, 0), .56, body, flat=True, bevel=.14)
    prism(rounded(11.74, 11.74, .42), (0, 0, .5), .085, "brass", flat=True, bevel=.03)
    prism(rounded(11.5, 11.5, .36), (0, 0, .5), TOP - .5, top, flat=True, bevel=.04)
    for turn in (0, 90):
        with group(turn=turn):
            if number:
                text(number, (-5.45, -6, .28), .3, "brass", side="LEFT", depth=.018)
            text(name, (-4.95 if number else -5.45, -6, .28), .3, "brass", side="LEFT", depth=.018)


def face(at: Vec3, k: float = 1, apart: float = .2, curve: float = 0, smile: bool = True, blush: str = "#ffa48c", nod: float = 0) -> None:
    """Two shining eyes, a small smile and a little colour on the cheeks, all on a front side. `k` is the size,
    1 for a head about 1.1 wide. `curve`: how round the side is, so that the face follows it. Part: eyes."""
    def back(x: float) -> float:
        return curve * x * x
    with group(at, scale=k, tilt=nod):
        with part("eyes", (0, 0, 0)):
            for s in (-1, 1):
                with group((s * apart, back(apart), 0), turn=s * curve * apart * 90):
                    soft((0, 0, -.1), (.145, .09, .2), "eye", 2.2, 20)
                    ball((-.026, -.042, .046), .025, "#ffffff", glow=.9, sides=12)
                    ball((.026, -.043, -.036), .012, "#ffffff", glow=.9, sides=10)
        for s in (-1, 1):
            with group((s * (apart + .135), back(apart + .135) - .004, -.13), turn=s * curve * (apart + .135) * 100):
                soft((0, 0, -.036), (.13, .03, .072), blush, 2, 14, rough=.6)
        if smile:
            tube([(x, back(x) - .012, -.105 + 3.6 * x * x) for x in (-.07, -.045, -.02, 0, .02, .045, .07)], .0135, "eye", smooth=False)


def leaf(long: float, wide: float, bend: float, colour: str) -> None:
    """A thick smooth leaf that grows from the origin towards -Y and bends down."""
    from art.kit import faces
    verts, polygons, around, steps = [], [], 10, 10
    for i in range(steps + 1):
        t = i / steps
        w = max(.006, wide * sin(pi * min(1, t * .9 + .1)) ** .75 * (1 - t * .15))
        y, z = -long * sin(t * bend) / bend, long * (1 - cos(t * bend)) / -bend
        verts += [(w / 2 * cos(a), y, z + w * (.17 * sin(a) + .22 * cos(a) ** 2)) for a in (2 * pi * k / around for k in range(around))]
    for i in range(steps):
        polygons += [(i * around + k, (i + 1) * around + k, (i + 1) * around + (k + 1) % around, i * around + (k + 1) % around) for k in range(around)]
    polygons += [tuple(range(around)), tuple(reversed(range(steps * around, (steps + 1) * around)))]
    faces(verts, polygons, colour, rough=.38)


def pot(radius: float, high: float, colour: str = TERRA) -> None:
    lathe(eased([(1e-5, 0), (radius * .74, 0), (radius * 1.02, high * .72), (radius * 1.12, high * .74), (radius * 1.12, high), (radius * .92, high), (radius * .88, high * .86), (1e-5, high * .86)], .06, 4), (0, 0, 0), colour)
    lathe([(1e-5, high * .9), (radius * .6, high * .9), (radius * .9, high * .84)], (0, 0, 0), SOIL, rough=.8)


def plant(at: Vec3, k: float = 1, seed: int = 1, kind: str = "leafy", colour: str = TERRA) -> None:
    """A pot plant: `leafy` with round leaves on stems, `sharp` with plump upright leaves, `low` a round bush."""
    rng = random.Random(seed)
    with group(at, scale=k):
        pot(.34, .5, colour)
        if kind == "sharp":
            for i in range(9):
                with group((.1 * cos(i * 2.4), .1 * sin(i * 2.4), .4), turn=i * 137.5):
                    with group(tilt=-(84 - 4.2 * i)):
                        leaf(1.12 - .05 * i, .27, .55, (FERN, LEAF, "#6fc996")[i % 3])
        elif kind == "low":
            soft((0, 0, .36), (.74, .74, .5), FERN, 2.2, 28)
            for i in range(14):
                a, up = i * 2.4, .12 + .8 * (i / 14)
                out = .34 * (1 - up * up) ** .5
                ball((out * cos(a), out * sin(a), .56 + .32 * up), rng.uniform(.13, .165), (LEAF, "#98dca2", FERN)[i % 3])
        else:
            for i in range(10):
                high, reach = .32 + .85 * (i / 10), .2 + .22 * sin(pi * i / 10)
                with group((0, 0, .42), turn=i * 137.5):
                    tube([(0, 0, 0), (0, -reach * .4, high * .6), (0, -reach, high)], .022, FERN)
                    with group((0, -reach * .9, high), tilt=-26 + rng.uniform(-8, 10)):
                        leaf(.5, .36, .9, (LEAF, FERN, "#98dca2")[i % 3])


def mug(at: Vec3, colour: str = "milk", turn: float = 0) -> None:
    with group(at, turn=turn):
        lathe(eased([(1e-5, 0), (.13, 0), (.155, .3), (.125, .3), (.11, .06), (1e-5, .06)], .035, 4), (0, 0, 0), colour, rough=.22)
        lathe([(1e-5, .245), (.125, .24)], (0, 0, 0), "#9a6a50", rough=.2)
        tube([(.14, 0, .25), (.25, 0, .22), (.25, 0, .1), (.135, 0, .07)], .03, colour, rough=.22)


def books(at: Vec3, titles: list[tuple[str, str, float]], turn: float = 0, wide: float = .95, deep: float = .68) -> None:
    """A pile, from the bottom up: (print of the spine, colour, thickness)."""
    rng = random.Random(len(titles))
    with group(at, turn=turn):
        z = 0.0
        for name, colour, thick in titles:
            thick *= 1.12
            with group((rng.uniform(-.03, .03), rng.uniform(-.02, .02), z), turn=rng.uniform(-8, 8)):
                box((.0, .02, .03), (wide - .07, deep - .05, thick - .06), "paper", bevel=.02)
                for h in (0, thick - .035):
                    box((0, 0, h), (wide, deep, .035), colour, bevel=.016)
                box((0, -deep / 2 + .02, 0), (wide, .05, thick), colour, bevel=.024)
                if name:
                    show(name, (0, -deep / 2 - .0065, thick / 2), wide * .8, thick * .6)
            z += thick


def keys(at: Vec3, wide: float, deep: float, colour: str = "gloss") -> None:
    """Four rows of round keys on a top face."""
    pitch, row = wide / 11, deep / 4
    with group(at):
        for r in range(4):
            y, x = deep / 2 - (r + .5) * row, -wide / 2
            for s in ([1] * 11 if r < 3 else [1, 1, 1.5, 4, 1.5, 1, 1]):
                prism(rounded(s * pitch - .024, row - .022, .03, 2), (x + s * pitch / 2, y, 0), .024, colour, flat=True, bevel=.009)
                x += s * pitch


def laptop(screen: str, wide: float = 2, glow: float = 1, body: str = "milk", tilt: float = -14) -> None:
    """Open towards -Y. `screen` is a picture from art/prints/."""
    deep, high = wide * .68, wide * .66
    prism(rounded(wide, deep, .1 * wide), (0, 0, 0), .05 * wide, body, flat=True, bevel=.022 * wide)
    prism(rounded(wide * .88, deep * .5, .05), (0, deep * .14, .05 * wide - .004), .008, "dusk", flat=True, bevel=0)
    keys((0, deep * .14, .05 * wide), wide * .84, deep * .46)
    prism(rounded(wide * .34, deep * .26, .05), (0, -deep * .31, .05 * wide - .004), .008, "#e7dfe9", flat=True, bevel=0)
    cylinder((-wide * .36, deep / 2 - .02, .05 * wide), .026 * wide, wide * .72, "dusk", sides=16).rotation_euler = (0, radians(90), 0)
    with group((0, deep / 2 - .02, .055 * wide), tilt=tilt):
        slab((0, .03, high / 2), wide, high, .05 * wide, body, r=.1 * wide, bevel=.022 * wide)
        show(screen, (0, .027 - .05 * wide, high / 2), wide * .9, high * .86, r=.07 * wide, glow=glow, rough=.2)


def monitor(screen: str, wide: float, high: float, glow: float = 1, foot: bool = True, body: str = "milk") -> None:
    """A desk display, its lower edge `.55` above the ground when it has a foot."""
    z = high / 2 + (.55 if foot else 0)
    slab((0, .08, z), wide, high, .13, body, r=.13 * high, bevel=.055)
    show(screen, (0, -.052, z), wide - .17, high - .17, r=.1 * high, glow=glow, rough=.2)
    if foot:
        tube([(0, .16, .05), (0, .18, z - .1)], .075, body, smooth=False)
        cylinder((0, .14, 0), .34, .08, body, bevel=.035)


def lamp(at: Vec3, turn: float = 0, k: float = 1, colour: str = OCHRE) -> None:
    """A desk lamp with two arms and a round shade, its light towards -Y."""
    with group(at, turn=turn, scale=k):
        cylinder((0, 0, 0), .32, .1, colour, bevel=.045)
        tube([(0, 0, .05), (0, .3, .9)], .04, colour, smooth=False)
        ball((0, .3, .9), .085, "milk")
        tube([(0, .3, .9), (0, -.32, 1.55)], .04, colour, smooth=False)
        with group((0, -.4, 1.52), tilt=-28):
            lathe(eased([(1e-5, .24), (.12, .22), (.24, .08), (.31, -.13), (.27, -.13), (.1, .12), (1e-5, .14)], .05, 4)[::-1], (0, 0, 0), colour)
            ball((0, 0, -.04), .13, "#fff3d6", glow=2.6)


def stool(at: Vec3, high: float = .95, colour: str = "walnut") -> None:
    with group(at):
        cylinder((0, 0, high - .13), .35, .15, colour, bevel=.06)
        for i in range(4):
            a = pi / 4 + i * pi / 2
            tube([(.2 * cos(a), .2 * sin(a), high - .1), (.3 * cos(a), .3 * sin(a), .05)], .05, colour, smooth=False)


def crate(at: Vec3, size: Vec3, turn: float = 0, colour: str = "ash") -> None:
    """An open box with thick round walls."""
    w, d, h = size
    with group(at, turn=turn):
        box((0, 0, 0), (w, d, .1), colour)
        for s in (-1, 1):
            box((0, s * (d / 2 - .045), 0), (w, .09, h), colour)
            box((s * (w / 2 - .045), 0, 0), (.09, d, h), colour)


def plaque(name: str, at: Vec3, wide: float, high: float) -> None:
    """A golden sign with a picture of its words."""
    slab(at, wide, high, .05, "brass", r=.3 * high, bevel=.02)
    show(name, (at[0], at[1] - .0515, at[2]), wide - .07, high - .06, r=.28 * high, rough=.35)


def robot(at: Vec3, accent: str = TERRA, turn: float = 0, k: float = 1, shell: str = "milk") -> None:
    """A small round helper, 2.1 tall: big head with a face, ear caps, a scarf and mittens. Parts: head, head/eyes, left, right."""
    with group(at, turn=turn, scale=k):
        for x in (-.2, .2):
            soft((x, -.07, 0), (.36, .5, .24), accent, 2.6, 24)
        soft((0, 0, .12), (.96, .8, 1.06), shell, 2.6, 36)
        with group((0, -.385, .64), tilt=-6):
            disc((0, .03, 0), .135, .05, "brass")
            disc((0, -.01, 0), .09, .025, GLOW, glow=1.3)
        with group((0, 0, 1.08)):
            tube([(.33 * cos(a), .28 * sin(a), 0) for a in (2 * pi * i / 28 for i in range(29))], .075, accent, smooth=False)
        with part("head", (0, 0, 1.12)):
            soft((0, 0, 0), (1.26, 1.04, .96), shell, 2.7, 44)
            face((0, -.487, .45), 1.12, .2, .42, nod=-3)
            for s in (-1, 1):
                with group((.6 * s, .03, .46), turn=90 * s):
                    disc((0, .05, 0), .2, .13, accent)
                    disc((0, -.07, 0), .12, .04, "milk")
            tube([(0, .05, .92), (0, .05, 1.1)], .028, "brass", smooth=False)
            ball((0, .05, 1.16), .085, accent)
        for side, s in (("left", -1), ("right", 1)):
            with part(side, (.44 * s, 0, .96)):
                tube([(0, 0, 0), (.16 * s, -.02, -.16), (.17 * s, -.16, -.34), (.07 * s, -.36, -.36)], .085, shell)
                ball((.05 * s, -.41, -.35), .135, accent)
                ball((-.06 * s, -.45, -.28), .05, accent)


def house(k: float = 1, roof: str = TERRA) -> None:
    """A small plump house with a smiling front. Parts: door, eyes."""
    with group(scale=k):
        box((0, 0, 0), (2.16, 1.86, .14), "ash", bevel=.06)
        box((0, 0, .08), (2, 1.7, 1.2), "milk", bevel=.13)
        prism([(-.96, 0), (.96, 0), (.08, .74), (-.08, .74)], (0, .82, 1.2), 1.64, "milk", bevel=.05)
        for s in (-1, 1):
            with group((s * .5, 0, 1.68), lean=s * 37):
                for i in range(4):
                    box((-.5 + i * .33, 0, -.01), (.42, 2.06, .15), roof, bevel=.07)
        tube([(0, -1.0, 2.08), (0, 1.0, 2.08)], .1, roof, smooth=False)
        box((.52, .3, 1.55), (.34, .34, .72), "ash", bevel=.06)
        box((.52, .3, 2.2), (.44, .44, .12), roof, bevel=.05)
        with group((0, -.82, 1.52)):
            face((0, 0, 0), .66, .2)
        window((.42, -.85, .74), .58, .56)
        with group((1.0, 0, 0), turn=90):
            window((-.38, 0, .74), .46, .56)
            window((.38, 0, .74), .46, .56)
        slab((-.42, -.845, .52), .56, .92, .04, "walnut", r=.24, bevel=.016)
        slab((-.42, -.882, .5), .42, .76, .012, GLOW, r=.19, glow=1.1, bevel=0)
        with part("door", (-.64, -.89, .5)):
            slab((.22, 0, 0), .44, .8, .07, OCHRE, r=.2, bevel=.03)
            ball((.35, -.09, 0), .04, "milk")
        soft((-.42, -1.02, .02), (.8, .36, .14), "ash", 5, 24)


def window(at: Vec3, w: float, h: float, lit: bool = True) -> None:
    x, y, z = at
    slab((x, y + .01, z), w, h, .05, "walnut", r=.1, bevel=.02)
    slab((x, y - .041, z), w - .11, h - .11, .006, "#ffe6b3" if lit else "#b9dcf5", r=.07, glow=.75 if lit else .2, bevel=0, rough=.15)
    tube([(x, y - .045, z - h / 2 + .06), (x, y - .045, z + h / 2 - .06)], .016, "walnut", smooth=False)
    tube([(x - w / 2 + .06, y - .045, z), (x + w / 2 - .06, y - .045, z)], .016, "walnut", smooth=False)
    soft((x, y - .03, z - h / 2 - .06), (w + .12, .14, .08), "milk", 5, 16)


def cable(points: list[Vec3], colour: str = INK, thick: float = .04) -> None:
    tube(points, thick, colour, rough=.4)


def vegetable(kind: int, k: float = 1) -> None:
    """Fresh food around the origin: tomato, carrot, chilli, lemon, aubergine, onion, peas, mushroom."""
    with group(scale=k):
        if kind == 0:
            ball((0, 0, 0), .21, "#f2705a", squash=.86, sides=26, rough=.2)
            for i in range(5):
                with group((0, 0, .165), turn=i * 72):
                    soft((0, -.06, 0), (.05, .13, .03), FERN, 2.2, 10)
            tube([(0, 0, .16), (0, .01, .25)], .02, FERN, smooth=False)
        elif kind == 1:
            lathe([(1e-5, -.34), (.035, -.325), (.07, -.2), (.105, .05), (.1, .15), (.06, .2), (1e-5, .21)], (0, 0, 0), "#fb9c56", sides=22)
            for i in range(3):
                tube([(0, 0, .18), (.05 * cos(i * 2.1), .05 * sin(i * 2.1), .3), (.11 * cos(i * 2.1), .11 * sin(i * 2.1), .4)], .03, LEAF)
        elif kind == 2:
            tube([(-.24, 0, .1), (-.15, 0, .0), (0, 0, -.04), (.14, 0, .0)], .065, "#ef6a5c", rough=.2)
            tube([(.15, 0, .0), (.22, 0, .04), (.25, 0, .11)], .024, FERN)
        elif kind == 3:
            lathe([(1e-5, -.22), (.035, -.205), (.1, -.14), (.15, -.03), (.15, .03), (.1, .14), (.035, .205), (1e-5, .22)], (0, 0, 0), "#fbd75e", sides=24)
        elif kind == 4:
            lathe([(1e-5, -.27), (.09, -.25), (.16, -.13), (.14, .03), (.09, .17), (1e-5, .2)], (0, 0, 0), "#9a7bd6", sides=24, rough=.18)
            lathe([(.1, .13), (.06, .21), (.028, .23), (.026, .31), (1e-5, .32)], (0, 0, 0), FERN, sides=16)
        elif kind == 5:
            lathe([(1e-5, -.17), (.1, -.145), (.175, -.03), (.14, .09), (.05, .16), (.025, .25), (1e-5, .26)], (0, 0, 0), "#e58bb0", sides=24)
        elif kind == 6:
            for i in range(4):
                ball((-.14 + i * .095, -.01, .015), .068, LEAF)
            tube([(-.24, 0, .03), (-.1, .03, -.045), (.08, .03, -.045), (.23, 0, .04)], .05, FERN)
        else:
            soft((0, 0, -.02), (.38, .38, .2), "#f6b9a2", 2.3, 24)
            lathe(eased([(1e-5, -.17), (.085, -.17), (.065, .02), (1e-5, .02)], .03, 3), (0, 0, 0), "milk", sides=20)


def jar(at: Vec3, label: str, colour: str, high: float = .52, wide: float = .19) -> None:
    """A round glass jar with something in it, a label and a lid."""
    x, y, z = at
    cylinder((x, y, z + .03), wide * .86, high * .7, colour, bevel=.05, rough=.6)
    lathe(eased([(1e-5, 0), (wide, 0), (wide, high * .9), (wide * .8, high)], .07, 4), at, "glass", sides=30)
    cylinder((x, y, z + high * .93), wide * .9, .13, "brass", bevel=.045)
    if label:
        show(label, (x, y - wide - .004, z + high * .42), wide * 1.34, wide * .8, r=.05, rough=.5)


def tick(k: float = 1, colour: str = FERN) -> None:
    """A round badge with a check mark, at the origin of a front side."""
    from art.kit import CHECK, scaled
    with group(scale=k):
        disc((0, 0, 0), .27, .11, colour, rough=.24)
        prism(scaled(CHECK, .3), (0, -.1, 0), .05, "gloss", bevel=.016)


def belt(wide: float, deep: float, high: float, at: float = 0) -> None:
    """A conveyor with a round end on both sides, its top at `high`, its middle at x = `at`."""
    with group((at, 0, 0)):
        prism([(x, z + high - .17) for x, z in rounded(wide, .34, .165, 10)], (0, deep / 2, 0), deep, "belt", bevel=.03)
        for y in (-deep / 2 - .02, deep / 2 + .02):
            prism([(x, z + high - .19) for x, z in rounded(wide + .1, .26, .125, 10)], (0, y + .05, 0), .1, "milk", bevel=.045)
        many = max(2, round(wide / 2.2) + 1)
        for i in range(many):
            x = (i / (many - 1) - .5) * (wide - .8)
            for y in (-deep / 2 + .1, deep / 2 - .1):
                cylinder((x, y, 0), .085, high - .2, "dusk", bevel=.03)
            ball((x, -deep / 2 - .07, high - .19), .065, AMBER)
