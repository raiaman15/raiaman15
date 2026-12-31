"""5 Interface: a web page, five phone apps, a home in 3D, and the parts they share."""
from __future__ import annotations

from art.kit import (ARROW, BLUE, CREAM, GLOW, GREEN, HEART, INK, LEAF, MINT, PAPER, PLUM, RED, SKY, STEEL, WHITE,
                     WOOD, YELLOW, ball, box, cylinder, disc, group, part, prism, ring, scaled, slab, text, tube)
from art.things import TOP, house, lines, plate, tree

APPS = (("Owner", YELLOW), ("Reception", RED), ("Doctor", BLUE), ("Nurse", GREEN), ("Patient", PLUM))


def browser() -> None:
    """A page that puts itself together, until the house stands out of the screen."""
    slab((0, 0, 2.55), 7.4, 4.7, .3, WHITE, r=.28, bevel=.08)
    box((0, .15, 0), (3, 1.3, .16), STEEL)
    slab((0, -.3, 4.6), 7.1, .42, .05, INK, r=.2)
    for i, colour in enumerate((RED, YELLOW, LEAF)):
        disc((-3.3 + i * .26, -.35, 4.6), .08, .04, colour)
    slab((.35, -.35, 4.6), 4.2, .24, .03, "#47526b", r=.1)
    text("easymylease.in", (.35, -.39, 4.6), .2, WHITE)
    with part("hero", (-1.45, -.3, 3.05)):
        slab((0, 0, 0), 3.7, 2.3, .06, SKY, r=.16)
        disc((-1.3, -.06, .7), .22, .05, YELLOW)
        slab((0, -.06, -.93), 3.6, .42, .05, LEAF, r=.12)
    with part("listing", (-1.3, -.8, 2.14)):
        house((0, 0, 0), .78)
        tree((-1.4, .2, .16), .62)
    with part("words", (.75, -.3, 3.98)):
        lines(0, 0, 0, [1.9, 1.3], INK, .3)
        lines(0, 0, -.68, [2.4, 2.1, 2.3], STEEL)
    with part("button", (1.35, -.3, 2.3)):
        slab((0, 0, 0), 1.3, .5, .16, RED, r=.24, bevel=.05)
    with part("second", (2.75, -.3, 2.3)):
        slab((0, 0, 0), 1.1, .5, .08, CREAM, r=.24)
    with part("pointer", (1.3, -1, 2.48), loose=True):
        prism(scaled(ARROW, 1.05), (0, 0, 0), .2, INK, bevel=.05)
    for i, colour in enumerate((YELLOW, BLUE, LEAF, RED)):
        with part(f"card{i}", (-2.6 + i * 1.75, -.3, 1.1)):
            slab((0, 0, 0), 1.55, 1.25, .07, "#e9e2d2", r=.12)
            slab((0, -.07, .23), 1.4, .62, .05, colour, r=.08)
            lines(-.62, -.07, -.26, [.9, .6], STEEL, .2)
            prism(scaled([(-.5, 0), (.5, 0), (.5, .5), (0, .95), (-.5, .5)], .36), (0, -.12, .03), .07, WHITE)


def screen(kind: int, colour: str) -> None:
    """What each of the five people sees."""
    slab((0, -.16, 1.86), 1.02, .34, .03, colour, r=.06)
    text(APPS[kind][0], (0, -.2, 1.86), .19, WHITE)
    if kind == 0:
        for i, h in enumerate((.25, .45, .35, .6, .8)):
            slab((-.4 + i * .2, -.16, .72 + h / 2), .14, h, .06, (colour, CREAM)[i % 2], r=.03, bevel=0)
        lines(-.45, -.16, .5, [.8, .6], STEEL, .18)
    elif kind == 1:
        for i in range(4):
            slab((0, -.16, 1.45 - i * .3), .98, .24, .05, ("#f9d2ca", MINT)[i % 2], r=.06)
            disc((-.36, -.21, 1.45 - i * .3), .07, .02, colour)
    elif kind == 2:
        ball((0, -.2, 1.38), .13, "#e0ad7f")
        slab((0, -.16, .98), .34, .56, .1, "#e0ad7f", r=.12)
        for x in (-.09, .09):
            slab((x, -.16, .55), .13, .5, .08, "#e0ad7f", r=.06)
            slab((x * 2.7, -.16, 1), .1, .5, .07, "#e0ad7f", r=.05)
        disc((.05, -.28, 1.05), .07, .03, RED, glow=1.2)
    elif kind == 3:
        for i in range(4):
            slab((.1, -.16, 1.45 - i * .3), .7, .12, .03, STEEL, r=.05, bevel=0)
            slab((-.38, -.16, 1.45 - i * .3), .17, .17, .05, (GREEN, GREEN, WHITE, WHITE)[i], r=.04)
    else:
        prism(scaled(HEART, .62), (0, -.16, 1.2), .1, RED, bevel=.02)
        tube([(-.45, -.2, .62), (-.18, -.2, .62), (-.08, -.2, .84), (.04, -.2, .44), (.14, -.2, .62), (.45, -.2, .62)], .025, colour, smooth=False)


def phones() -> None:
    """One codebase opens like a hand of cards into five apps."""
    with part("code", (0, -1.75, 0)):
        box((0, 0, 0), (1.5, .8, .5), INK, bevel=.12)
        text("{ }", (0, -.41, .27), .42, GLOW, glow=1)
    for i, (_, colour) in enumerate(APPS):
        x = -2.5 + i * 1.25
        with part(f"phone{i}", (x, .16 * (i - 2) ** 2 * -.6, 0), turn=(i - 2) * 6, loose=True):
            slab((0, 0, 1.12), 1.16, 2.24, .16, INK, r=.18, bevel=.05)
            slab((0, -.15, 1.12), 1.05, 2.1, .02, WHITE, r=.13, bevel=0)
            screen(i, colour)


def furniture() -> None:
    """Four rooms seen from above: living room, kitchen, bedroom, bath."""
    box((-1.1, .95, .16), (1.5, .55, .3), RED, bevel=.08)
    box((-1.1, 1.17, .3), (1.5, .18, .4), RED, bevel=.07)
    box((-1.1, .1, .16), (.8, .45, .2), WOOD, bevel=.04)
    slab((-1.1, -.3, .75), 1.2, .62, .06, INK, r=.04)
    box((1.5, 1.2, .16), (1.1, .4, .62), WHITE, bevel=.03)
    box((.72, 1.2, .16), (.4, .42, 1.1), STEEL, bevel=.04)
    cylinder((1.3, .25, .16), .32, .42, WOOD, bevel=.03)
    box((-1.25, -1.15, .16), (1.1, 1, .26), WHITE, bevel=.06)
    box((-1.25, -1.3, .4), (1.06, .7, .1), BLUE, bevel=.04)
    box((-1.25, -.75, .42), (.8, .24, .12), PAPER, bevel=.05)
    box((1.45, -1.25, .16), (1, .55, .4), WHITE, bevel=.12)
    box((1.45, -1.25, .5), (.78, .36, .06), SKY, bevel=.03)
    cylinder((.55, -.65, .16), .2, .34, WHITE, bevel=.05)


def home3d() -> None:
    """A home whose roof lifts off. Its devices light up room by room."""
    slab((0, 0, 0), 5.1, 4.7, .14, LEAF, r=.4, flat=True)
    box((0, 0, .1), (4.4, 3.4, .08), CREAM, bevel=.02)
    furniture()
    for at, size in (((0, 1.65, .14), (4.4, .12, 1.25)), ((-2.15, 0, .14), (.12, 3.4, 1.25)), ((.15, .85, .14), (.1, 1.6, 1.1)),
                     ((.15, -1.1, .14), (.1, 1.1, 1.1)), ((-1.2, -.42, .14), (1.8, .1, .5)), ((1.3, -.3, .14), (1.7, .1, .5))):
        box(at, size, WHITE, bevel=.02)
    with part("front", (0, -1.7, .14)):
        box((0, 0, 0), (4.4, .12, 1.25), WHITE, bevel=.02)
        for x in (-1.2, 1.2):
            slab((x, -.06, .7), .7, .5, .04, "#9cc7f5", r=.04)
        slab((0, -.06, .48), .5, .92, .05, INK, r=.05)
    with part("side", (2.15, 0, .14)):
        box((0, 0, 0), (.12, 3.4, 1.25), WHITE, bevel=.02)
        with group((.06, 0, .7), turn=90):
            for x in (-.8, .8):
                slab((x, 0, 0), .8, .5, .04, "#9cc7f5", r=.04)
    with part("roof", (0, 0, 1.39)):
        with group((0, 1.95, 0)):
            prism([(-2.5, 0), (2.5, 0), (1.7, .95), (-1.7, .95)], (0, 0, 0), 3.9, RED, bevel=.05)
        box((1.2, .6, .5), (.4, .4, .9), PAPER, bevel=.03)
    for i, at in enumerate(((-1.7, .3, 1.15), (-.6, -.3, 1.2), (.75, .95, 1.42), (1.7, .5, 1.1), (-1.9, -1.2, .95), (.7, -1.4, .95))):
        with part(f"device{i}", at):
            ball((0, 0, 0), .1, GLOW, glow=2)
            ring((0, 0, 0), .22, .022, GLOW, front=False, glow=1.2)


def shared_parts() -> None:
    """A tray of parts. Copies of them fly to every screen."""
    slab((0, 0, 0), 4.2, 2.7, .16, WHITE, r=.3, flat=True)
    slab((-1.2, .75, .14), 1.2, .58, .16, LEAF, r=.28, flat=True)
    with part("knob", (-.9, .75, .26)):
        cylinder((0, 0, 0), .22, .14, WHITE)
    with part("press", (.9, .75, .14)):
        slab((0, 0, 0), 1.6, .58, .16, RED, r=.22, flat=True)
        text("Book", (0, 0, .16), .28, WHITE, flat=True)
    tube([(-1.75, 0, .22), (1.75, 0, .22)], .06, STEEL, smooth=False)
    with part("fill", (-1.75, 0, .22)):
        tube([(0, 0, 0), (2.1, 0, 0)], .08, BLUE, smooth=False)
    with part("slider", (.35, 0, .26)):
        ball((0, 0, 0), .22, BLUE)
    for i, colour in enumerate((INK, RED, YELLOW, LEAF, BLUE)):
        with part(f"swatch{i}", (-1.5 + i * .75, -.78, .14)):
            box((0, 0, 0), (.54, .54, .18), colour, bevel=.07)
    for i, (_, colour) in enumerate(APPS):
        with part(f"snap{i}", (-1.5 + i * .75, -.78, .34), loose=True):
            slab((0, 0, 0), .6, .2, .08, colour, r=.09, flat=True)


def scene() -> None:
    plate(YELLOW, "#f8cf6c")
    with part("web", (-1.5, 4.1, TOP)):
        browser()
        tree((6.4, -.2, 0), 1.1)
    with part("home", (-2.85, -1.1, TOP)):
        home3d()
        for x, y, k in ((-2, -3.3, 1), (-.8, -3.8, .7)):
            tree((x, y, 0), k)
    with part("tray", (2.75, .75, TOP)):
        shared_parts()
    with part("phones", (2.3, -3, TOP)):
        phones()
