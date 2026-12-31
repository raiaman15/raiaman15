"""The person who builds it all: blazer, white crew neck, chinos, leather shoes, short side-parted hair.

Modelled in metres from smooth functions (negative inside), 1.76 tall with the feet at the
origin and the face towards -Y. Parts: head, left, right, each turning around its own joint.
"""
from __future__ import annotations

import numpy as np

from art.kit import ball, cylinder, group, part, prism, sculpt, tube

A = np.ndarray
SKIN, HAIR, BLAZER, SHIRT, CHINO = "#b87b55", "#231b19", "#2b4066", "#f4f0e8", "#a39a86"
TALL = 1.9  # plate units for one metre


def mix(a: A, b: A, k: float) -> A:
    """Union of two bodies that melt into each other over the distance k."""
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def egg(x: A, y: A, z: A, at: tuple, size: tuple) -> A:
    p = np.stack([(x - at[0]) / size[0], (y - at[1]) / size[1], (z - at[2]) / size[2]])
    q = p / np.array(size).reshape(3, *[1] * (p.ndim - 1))
    far = np.sqrt((p ** 2).sum(0))
    return far * (far - 1) / np.maximum(np.sqrt((q ** 2).sum(0)), 1e-6)


def bone(x: A, y: A, z: A, a: tuple, b: tuple, ra: float, rb: float) -> A:
    """A limb from a to b that gets thinner on its way."""
    p, d = np.stack([x - a[0], y - a[1], z - a[2]]), np.array(b) - np.array(a)
    t = np.clip(np.tensordot(d, p, 1) / (d @ d), 0, 1)
    away = p - d.reshape(3, *[1] * (p.ndim - 1)) * t
    return np.sqrt((away ** 2).sum(0)) - (ra + (rb - ra) * t)


def face(x: A, y: A, z: A) -> A:
    s = np.abs(x)
    d = mix(egg(x, y, z, (0, .012, .165), (.075, .094, .09)), egg(x, y, z, (0, -.028, .118), (.061, .066, .08)), .03)
    d = mix(d, egg(x, y, z, (0, -.034, .076), (.049, .05, .042)), .03)
    d = mix(d, egg(x, y, z, (0, -.07, .046), (.021, .019, .017)), .025)
    d = mix(d, egg(s, y, z, (.04, -.06, .1), (.026, .026, .026)), .03)
    d = mix(d, egg(x, y, z, (0, -.08, .148), (.052, .015, .011)), .018)
    d = -mix(-d, egg(s, y, z, (.031, -.106, .13), (.02, .02, .014)), .014)
    d = mix(d, bone(x, y, z, (0, -.09, .142), (0, -.113, .101), .0075, .0115), .012)
    d = mix(d, egg(s, y, z, (.011, -.1, .096), (.009, .011, .008)), .007)
    d = mix(d, egg(x, y, z, (0, -.0895, .07), (.022, .009, .0045)), .006)
    d = mix(d, egg(x, y, z, (0, -.0885, .0615), (.019, .009, .005)), .006)
    ear = egg(s - .25 * (y - .01), y, z - .25 * y, (.0745, .012, .122), (.0075, .0165, .028))
    ear = -mix(-ear, egg(s, y, z, (.088, .008, .124), (.0085, .0095, .017)), .004)
    d = mix(d, ear, .006)
    return mix(d, bone(x, y, z, (0, .022, -.09), (0, .012, .05), .051, .047), .022)


def hair(x: A, y: A, z: A) -> A:
    """Short at the sides, longer on top and combed from the parting to the other side."""
    line = np.interp(y, [-.12, -.07, -.045, -.022, -.012, .02, .045, .075, .11], [.213, .208, .19, .165, .118, .114, .075, .06, .058])
    d = egg(x, y, z, (0, .014, .166), (.0785, .1, .0955))
    top = mix(egg(x, y, z, (.01, -.034, .235), (.061, .057, .026)), egg(x, y, z, (.002, .012, .243), (.064, .07, .024)), .025)
    top = mix(top, egg(x, y, z, (.024, -.069, .226), (.04, .02, .016)), .02)
    comb = (y + .55 * x) * 520 + 3 * np.sin(x * 38 + y * 22) + 1.6 * np.sin(x * 90)
    strands = (np.sin(comb) + .6 * np.sin(comb * .37 + 2)) * np.clip((z - .185) / .04, 0, 1) * .00085
    d = mix(d, top, .022) + strands
    d += .005 * np.exp(-((x + .042) / .004) ** 2) * np.clip(-(y - .03) / .02, 0, 1) * np.clip((z - .19) / .02, 0, 1)  # the parting
    return -mix(-d, (z - line) * .8, .005)


def across(z: A, wide: list, deep: list) -> tuple[A, A]:
    at = [.79, .86, .95, 1.05, 1.18, 1.3, 1.385, 1.435, 1.47, 1.5]
    return np.interp(z, at, wide), np.interp(z, at, deep)


def torso(x: A, y: A, z: A, less: float = 0) -> A:
    a, b = across(z, [.186, .184, .176, .167, .182, .202, .206, .165, .1, .062], [.128, .126, .118, .109, .118, .125, .118, .1, .075, .058])
    a, b = a - less, b - less
    d = ((np.abs(x / a) ** 2.5 + np.abs((y - .004) / b) ** 2.5) ** .4 - 1) * np.minimum(a, b)
    return np.maximum(mix(d, egg(np.abs(x), y, z, (.158, .004, 1.388), (.056 - less, .062 - less, .05 - less)), .04), z - 1.5)


def opening(z: A) -> A:
    """Half width of the blazer's front opening at a height."""
    return np.interp(z, [.79, .93, 1.0, 1.04, 1.25, 1.44, 1.5], [.035, .004, 0, .004, .045, .078, .085])


def band(v: A, half: A | float, soft: float = .004) -> A:
    """1 where v is within `half` of zero, with soft edges."""
    return np.clip((half - np.abs(v)) / soft + .5, 0, 1)


def blazer(x: A, y: A, z: A) -> A:
    s, w, front = np.abs(x), opening(z), np.clip(-y / .02, 0, 1)
    lapel = np.interp(z, [1.02, 1.08, 1.3, 1.345, 1.36, 1.44], [.004, .02, .062, .066, .05, .034])
    raised = band(s - w - lapel / 2, lapel / 2) * np.clip((z - 1.02) / .01, 0, 1) * front
    raised = raised * (1 - band(z - 1.35 - (s - w) * .3, .004) * np.clip((s - w - .028) / .006, 0, 1))
    flap = band(s - .108, .046) * band(z - .925, .017) * front
    welt = band(x - .1, .032) * band(z - 1.235 - .1 * (x - .1), .007) * front
    seam = np.exp(-((s - .1 - .08 * np.abs(z - 1.05)) / .004) ** 2) * front * np.clip((1.2 - z) / .03, 0, 1) * .002
    d = torso(x, y, z) - .0075 * raised - .0042 * np.maximum(flap, welt) + seam
    collar = -mix(-torso(x, y, z, -.007), -(np.abs(z - .1 * y - 1.45) - .026), .006)
    cut = -mix(-(s - w), -(y + .02), .004)
    return np.maximum(-mix(-mix(d, collar, .004), cut, .005), .79 - z)


def trousers(x: A, y: A, z: A) -> A:
    s = np.abs(x)
    d = mix(bone(s, y, z, (.083, .004, .84), (.092, -.006, .47), .089, .066), bone(s, y, z, (.092, -.006, .47), (.096, .012, .075), .066, .054), .03)
    d = mix(d, egg(x, y, z, (0, .002, .86), (.172, .115, .11)), .03)
    crease = np.exp(-((s - .092) / .004) ** 2) * (y < 0) * .003
    fold = np.sin(z * 95 + s * 20) * np.clip((.2 - z) / .1, 0, 1) * .0025
    return np.maximum(d - crease + fold, .055 - z)


def shoe(x: A, y: A, z: A) -> A:
    d = mix(egg(x, y, z, (0, -.085, .04), (.043, .1, .034)), egg(x, y, z, (0, .035, .058), (.038, .058, .054)), .035)
    laces = np.sin(y * 420) * np.exp(-(x / .013) ** 2) * (z > .055) * (y > -.085) * (y < -.015) * .0024
    return np.maximum(d + laces, .018 - z)


def sleeve(side: int):
    def shape(x: A, y: A, z: A) -> A:
        x = x * side
        d = mix(bone(x, y, z, (0, 0, -.01), (.045, .012, -.27), .056, .048), bone(x, y, z, (.045, .012, -.27), (.035, -.075, -.5), .049, .037), .03)
        fold = np.sin(z * 120 + y * 60) * np.exp(-((z + .27) / .06) ** 2) * .0022
        return np.maximum(d + fold, -.51 - z - .3 * y)
    return shape


def hand(side: int):
    def shape(x: A, y: A, z: A) -> A:
        x = x * side
        d = mix(egg(x, y, z, (.03, -.09, -.56), (.018, .036, .045)), bone(x, y, z, (.034, -.076, -.49), (.032, -.083, -.53), .024, .024), .02)
        for i in range(4):
            top, tip = -.118 + i * .0185, -.124 + i * .0165
            d = mix(d, mix(bone(x, y, z, (.03, top, -.585), (.022, tip, -.62), .0095, .0088), bone(x, y, z, (.022, tip, -.62), (.008, tip - .002, -.642), .0088, .0075), .004), .005)
        return mix(d, bone(x, y, z, (.026, -.115, -.545), (.008, -.142, -.585), .0125, .0085), .01)
    return shape


def arm(side: int, name: str) -> None:
    with part(name, (.182 * side, .004, 1.4)):
        x = sorted((-.08 * side, .13 * side))
        sculpt(sleeve(side), (x[0], -.15, -.55), (x[1], .09, .08), .007, 1100, BLAZER, tex="linen", rough=.85, fine=2.6)
        with group((.034 * side, -.078, -.508), tilt=-20):
            cylinder((0, 0, 0), .034, .03, SHIRT, bevel=.004, sides=18)
        sculpt(hand(side), (x[0], -.17, -.67), (x[1], -.03, -.46), .0045, 900, SKIN, rough=.55)
        for i in range(3):
            ball((.078 * side, -.046 - i * .009, -.42 - i * .02), .005, "#1f2a44", sides=8)


def head() -> None:
    with part("head", (0, 0, 1.47), scale=1.1):
        sculpt(face, (-.1, -.135, -.075), (.1, .12, .275), .004, 4200, SKIN, rough=.52)
        sculpt(hair, (-.1, -.12, .03), (.1, .13, .3), .0036, 3600, HAIR, rough=.48)
        for s in (-1, 1):
            ball((.0315 * s, -.079, .1285), .0122, "#f3efe9", sides=14, rough=.2)
            ball((.0308 * s, -.0866, .128), .0062, "#2a1a14", sides=12, rough=.1)
            ball((.0315 * s, -.0785, .1318), .0132, SKIN, sides=16, rough=.52)
            ball((.0315 * s, -.0775, .1232), .0124, SKIN, sides=16, rough=.52)
            tube([(.0185 * s, -.0895, .1315), (.0315 * s, -.0925, .1335), (.0445 * s, -.0845, .1312)], .0013, "#3a241b")
            tube([(.0145 * s, -.0945, .1475), (.031 * s, -.0945, .1522), (.0485 * s, -.081, .1488)], .0026, HAIR, rough=.8)
        tube([(-.021, -.092, .0675), (0, -.0985, .0652), (.021, -.092, .0675)], .0014, "#7a4636")


def body() -> None:
    sculpt(blazer, (-.26, -.17, .77), (.26, .16, 1.51), .0052, 7600, BLAZER, tex="linen", rough=.85, fine=2.6)
    sculpt(lambda x, y, z: np.maximum(np.maximum(torso(x, y, z, .013), .9 - z), z - 1.468 - .22 * y), (-.23, -.14, .88), (.23, .14, 1.51), .008, 1100, SHIRT, tex="linen", rough=.9, fine=3)
    with group((0, .006, 1.468), tilt=13):
        tube([(.069 * np.cos(a), .071 * np.sin(a) - .006, 0) for a in np.linspace(0, 2 * np.pi, 21)], .0075, SHIRT, smooth=False, rough=.9)
    for z in (1.0, .925):
        ball((.012, -.121, z), .0085, "#1f2a44", sides=10)
    sculpt(trousers, (-.2, -.13, .04), (.2, .14, .97), .008, 2200, CHINO, tex="linen", rough=.9, fine=2.6)
    for s in (-1, 1):
        with group((.097 * s, .012, 0), turn=9 * s):
            sculpt(shoe, (-.05, -.19, .01), (.05, .1, .12), .005, 900, "#6f432a", tex="leather", rough=.35)
            sole = [(.044 * np.sin(a) * (1 - .12 * np.cos(a)), -.043 - .138 * np.cos(a)) for a in np.linspace(0, 2 * np.pi, 24, endpoint=False)]
            prism(sole, (0, 0, 0), .021, "#2a211c", flat=True, bevel=0)


def person() -> None:
    """Feet at the origin, about 3.3 plate units tall."""
    with group(scale=TALL):
        body()
        head()
        arm(-1, "left")
        arm(1, "right")
