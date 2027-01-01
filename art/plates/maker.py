"""The desk next to the stack: here the idea starts, and here it comes back at the end."""
from __future__ import annotations

from art.kit import FOREST, NAVY, OCHRE, SKY, TERRA, box, cylinder, group, part, prism, rounded, tube
from art.things import TOP, books, lamp, laptop, monitor, mug, plant, robot, stool


def desk() -> None:
    """A wide round desk with everything one person needs."""
    prism(rounded(6.6, 2.6, .6), (0, 0, 1.95), .26, "oak", flat=True, bevel=.1)
    for x in (-2.7, 2.7):
        for y in (-.85, .85):
            tube([(x * .98, y, 2.0), (x * 1.04, y * 1.05, .14)], .14, "walnut", smooth=False)
    box((2, .1, .95), (1.5, 1.9, 1.05), "milk", bevel=.16)
    for z in (1.04, 1.49):
        box((2, -.85, z), (1.24, .12, .38), "cloth", bevel=.055)
        cylinder((2, -.9, z + .19), .07, .1, "brass").rotation_euler = (1.5708, 0, 0)
    with group((-.35, .35, 2.2), scale=1.7):
        monitor("work", 2.0, 1.25)
    with group((-2.5, -.15, 2.2), turn=24, scale=1.2):
        laptop("agents", 1.35)
    prism(rounded(1.7, .52, .16), (-.3, -.8, 2.2), .09, "milk", flat=True, bevel=.04)
    for i in range(3):
        for k in range(9):
            prism(rounded(.15, .12, .04, 2), (-1.0 + k * .175, -.64 - i * .155, 2.28), .035, (SKY, "gloss")[(k + i) % 5 > 0], flat=True, bevel=.014)
    mug((1.15, -.7, 2.2), TERRA)
    books((2.15, .35, 2.2), [("spine0", NAVY, .2), ("spine1", TERRA, .17), ("spine2", FOREST, .19)], 8, 1.2, .85)
    lamp((2.95, .75, 2.2), turn=58, k=1.15)


def scene() -> None:
    prism(rounded(12, 12, .9), (0, 0, 0), .5, "oak", flat=True, bevel=.14)
    prism(rounded(11.7, 11.7, .8), (0, 0, .46), .1, "brass", flat=True, bevel=.03)
    prism(rounded(11.5, 11.5, .74), (0, 0, .46), TOP - .46, "#fdeecf", flat=True, bevel=.04)
    prism(rounded(9, 7.2, 2.4), (.2, -.6, TOP), .07, "#bcd6fa", flat=True, bevel=.03, rough=.7)
    prism(rounded(8.1, 6.3, 2), (.2, -.6, TOP + .05), .035, "#dbe9fd", flat=True, bevel=.012, rough=.7)
    with group((0, 2.2, TOP + .04), turn=8):
        desk()
    stool((-.6, -.3, TOP + .08), 1.5, OCHRE)
    for i, (x, y, turn, colour, k) in enumerate(((3.5, -1.7, 32, TERRA, 1.75), (-2.9, -2.5, 44, SKY, 1.55))):
        with part(f"aide{i}", (x, y, TOP + .08)):
            robot((0, 0, 0), colour, turn=turn, k=k)
    plant((4.7, 4.4, TOP), 2.5, 4, "leafy")
    plant((-4.8, 4.6, TOP), 2.2, 6, "sharp", "milk")
    plant((4.7, -4.7, TOP), 1.5, 9, "low", SKY)
