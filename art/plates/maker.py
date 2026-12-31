"""The maker's own plate next to the stack: where the idea starts, and where he stands at the end."""
from __future__ import annotations

from art.kit import GLOW, INK, LEAF, RED, STEEL, WHITE, WOOD, YELLOW, ball, box, cylinder, group, part, slab, tube
from art.things import TOP, maker, plate, robot


def desk() -> None:
    box((0, 0, 1.7), (5, 2.2, .24), WOOD, bevel=.08)
    for x in (-2.25, 2.25):
        box((x, 0, 0), (.22, 1.8, 1.72), WHITE, bevel=.05)
    box((-.9, 0, 1.94), (1.9, 1.15, .1), INK, bevel=.04)
    with group((-.9, .55, 2), tilt=-14):
        slab((0, 0, .68), 1.9, 1.3, .08, INK, r=.1)
        slab((0, -.09, .68), 1.7, 1.1, .02, GLOW, r=.06, bevel=0, glow=.25)
    cylinder((1.1, .1, 1.94), .26, .48, WHITE, bevel=.05)
    cylinder((1.1, .1, 2.38), .21, .05, "#5b3a26", bevel=0)
    cylinder((1.95, -.4, 1.94), .4, .12, STEEL)
    cylinder((1.95, -.4, 2.05), .3, .2, LEAF, bevel=.07, glow=.5)


def plant() -> None:
    cylinder((0, 0, 0), .62, .9, WHITE, top=.74)
    for a, h in ((0, 2.1), (72, 1.7), (144, 2.3), (216, 1.8), (288, 2)):
        with group((0, 0, .8), turn=a):
            tube([(0, 0, 0), (.2, 0, h * .6), (.7, 0, h)], .07, "#3f9a5b")
            ball((.78, 0, h + .05), .34, LEAF, squash=1.3)
    ball((0, 0, 2.5), .48, "#74cc88")


def scene() -> None:
    plate(WHITE, "#f7f4ec")
    slab((.4, -.4, TOP), 8.6, 8.2, .08, "#e6dfcf", r=.8, flat=True)
    with part("me", (1.1, -1.5, TOP + .08), turn=38, scale=2.7):
        maker()
    with group((-2.6, 1.9, TOP + .08), turn=20):
        desk()
    for i, (x, y, turn, colour) in enumerate(((3.9, 2.4, 20, RED), (-3.4, -3.1, 62, YELLOW))):
        with part(f"aide{i}", (x, y, TOP + .08)):
            robot((0, 0, 0), colour, turn=turn, k=1.6)
    with part("plant", (4.4, -.9, TOP)):
        plant()
