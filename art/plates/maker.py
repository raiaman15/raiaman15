"""The maker's own plate next to the stack: where the idea starts, and where he stands at the end."""
from __future__ import annotations

from art.kit import MINT, SKY, TERRA, box, cylinder, group, part, prism, rounded, tube
from art.person import person
from art.things import TOP, books, lamp, laptop, monitor, mug, plant, robot, stool


def desk() -> None:
    """A wide walnut desk with everything one person needs."""
    box((0, 0, 2.05), (6.6, 2.6, .16), "walnut", bevel=.04)
    for x in (-2.9, 2.9):
        for y in (-1.05, 1.05):
            tube([(x * .96, y, 2.05), (x, y * 1.05, 0)], .08, "graphite", smooth=False)
    box((2.1, .1, 1.35), (1.7, 2, .7), "oak", bevel=.03)
    for z in (1.42, 1.74):
        box((2.1, -.92, z), (1.6, .04, .28), "ash", bevel=.012)
        cylinder((2.1, -.96, z + .14), .035, .06, "brass", bevel=0).rotation_euler = (1.5708, 0, 0)
    with group((-.5, .35, 2.21), scale=1.75):
        monitor("work", 1.95, 1.2)
    with group((-2.55, -.1, 2.21), turn=24, scale=1.2):
        laptop("agents", 1.35)
    box((-.5, -.75, 2.21), (1.6, .5, .05), "shell", bevel=.015)
    prism(rounded(.26, .4, .12), (.75, -.75, 2.21), .1, "gloss", flat=True, bevel=.04)
    mug((1.35, -.6, 2.21), TERRA)
    books((2.35, .35, 2.21), [("spine0", "#2f4a72", .2), ("spine1", "#a5492f", .16), ("spine2", "#2f6650", .18)], 8, 1.2, .85)
    lamp((2.9, .8, 2.21), turn=58, k=1.3)


def scene() -> None:
    box((0, 0, 0), (12, 12, .5), "oak", bevel=.09)
    prism(rounded(11.7, 11.7, .22), (0, 0, .46), .1, "brass", flat=True, bevel=.02)
    prism(rounded(11.5, 11.5, .16), (0, 0, .46), TOP - .46, "ash", flat=True, bevel=.025)
    prism(rounded(8.6, 7, .1), (.3, -.5, TOP), .05, "#33466e", flat=True, bevel=0, tex="linen", rough=.95)
    prism(rounded(8.1, 6.5, .06), (.3, -.5, TOP + .045), .02, "#e2d6bf", flat=True, bevel=0, tex="linen", rough=.95)
    with part("me", (1.25, -2, TOP + .07), turn=30, scale=2.05):
        person()
    with group((-1.2, 2.3, TOP + .06), turn=8):
        desk()
    stool((-2.2, -.35, TOP + .06), 1.45)
    for i, (x, y, turn, colour, k) in enumerate(((4.2, .9, 24, TERRA, 1.75), (-3.9, -2.6, 48, SKY, 1.55))):
        with part(f"aide{i}", (x, y, TOP + .06)):
            robot((0, 0, 0), colour, turn=turn, k=k, eyes=MINT)
    plant((4.9, 4.2, TOP), 2.6, 4, "leafy")
    plant((-4.9, 4.7, TOP), 2.2, 6, "sharp", "#d9d3c6")
    plant((4.7, -4.6, TOP), 1.5, 9, "low", "#33466e")
