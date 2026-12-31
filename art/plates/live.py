"""6 Live: every version passes a gate, a dome closes over private data, and a spare server takes over."""
from __future__ import annotations

from math import cos, pi, radians, sin

import bmesh

from art import kit
from art.kit import (BLUE, CHECK, GLOW, GREEN, INK, PAPER, RED, SHIELD, SLATE, STEEL, TEAL, WHITE, WOOD, YELLOW, ball, box,
                     cylinder, disc, group, part, prism, ring, scaled, slab, text, tube)
from art.things import TOP, plate, rack, store

PETALS = 8
RACKS = (-3.6, -.6, 2.4)


def release_line() -> None:
    """Versions roll through a gate that lets only checked ones pass."""
    box((0, 0, 0), (9.6, 1.4, .4), INK, bevel=.12)
    for i in range(30):
        cylinder((-4.55 + i * .312, 0, .36), .1, .08, STEEL, sides=16, bevel=.01)
    for y in (-.95, .95):
        box((-.4, y, 0), (.7, .3, 2.25), WHITE, bevel=.08)
    box((-.4, 0, 2.15), (.9, 2.3, .56), WHITE, bevel=.12)
    with group((-.4, -1.16, 2.43)):
        slab((0, 0, 0), .7, .36, .05, INK, r=.1)
    for i in range(3):
        with part(f"lamp{i}", (-.62 + i * .22, -1.24, 2.43)):
            ball((0, 0, 0), .085, GLOW, glow=1.8)
    with part("bar", (.05, -.8, 1.15)):
        for i in range(5):
            box((0, .16 + i * .32, 0), (.14, .32, .18), RED if i % 2 else WHITE, bevel=.03)
    for i in range(4):
        with part(f"parcel{i}", (-4 + i * 1.15, 0, .46), loose=True):
            box((0, 0, 0), (.95, .95, .85), WOOD, bevel=.05)
            box((0, 0, .01), (.2, .97, .86), PAPER, bevel=.01)
            text(f"v{4 - i}", (-.28, -.49, .22), .26, INK)
            with part("tick", (.2, -.49, .5)):
                disc((0, 0, 0), .24, .05, GREEN)
                prism(scaled(CHECK, .38), (0, -.05, -.02), .04, WHITE, bevel=.01)


def petal(wide: float, radius: float) -> None:
    """A curved piece of glass, one slice of a dome. It turns around its foot."""
    bm = bmesh.new()
    rows, columns = 7, 4
    grid = []
    for r in range(rows + 1):
        up = radians(88 * r / rows)
        grid.append([bm.verts.new((radius * cos(up) * sin(a), -radius * cos(up) * cos(a) + radius, radius * sin(up)))
                     for a in (wide * (c / columns - .5) for c in range(columns + 1))])
    for low, high in zip(grid, grid[1:]):
        for c in range(columns):
            bm.faces.new((low[c], low[c + 1], high[c + 1], high[c]))
    kit._add(kit._mesh(bm), (0, 0, 0), kit.material("#7fe0ff", .1, 0, .25, .9))


def security() -> None:
    """Glass petals close over the data. What does not belong bounces off."""
    cylinder((0, 0, 0), 2.25, .18, INK, bevel=.05)
    ring((0, 0, .2), 2.06, .07, "#7fe0ff", front=False, glow=1.2)
    with part("store", (0, 0, .18)):
        store((0, 0, 0), 2, .95, WHITE, TEAL)
    for i in range(PETALS):
        turn = 360 / PETALS * i
        a = radians(turn)
        with group((2 * sin(a), -2 * cos(a), .2), turn=turn), part(f"petal{i}"):
            petal(2 * pi / PETALS * .96, 2)
    with part("shield", (0, -2.35, .95)):
        prism(scaled(SHIELD, 1.3), (0, .1, 0), .22, WHITE, bevel=.06)
        prism(scaled(SHIELD, 1), (0, -.12, 0), .07, TEAL, bevel=.02)
        prism(scaled(CHECK, .7), (0, -.19, -.03), .07, WHITE, bevel=.02)
    for i in range(4):
        with part(f"stray{i}", (0, 0, 1.4), loose=True):
            ball((0, 0, 0), .2, RED, glow=.4)
            for a in range(6):
                with group(turn=a * 60, tilt=90 if a % 2 else 40):
                    cylinder((0, 0, .14), .06, .2, RED, top=.01, bevel=0)


def recovery() -> None:
    """Requests run to one server. It fails, and they run to the next one."""
    for i, x in enumerate(RACKS):
        rack((x, 1, 0), i)
        with part(f"state{i}", (x, .3, 5.15)):
            ball((0, 0, 0), .2, GLOW, glow=1.6)
    with part("alarm", (RACKS[1], .3, 5.15)):
        ball((0, 0, 0), .26, "#ff4d3d", glow=2.2)
    cylinder((-.6, -2.1, 0), .95, .3, INK, sides=6, bevel=.06)
    with part("switch", (-.6, -2.1, .3)):
        cylinder((0, 0, 0), .5, .2, WHITE, bevel=.05)
        prism([(-.1, 0), (.1, 0), (.1, .7), (.24, .7), (0, 1.02), (-.24, .7), (-.1, .7)], (0, 0, .2), .12, YELLOW, flat=True, bevel=.02)
    for x, colour in zip(RACKS, (BLUE, RED, GREEN)):
        tube([(-.6, -2.1, .1), (-.6 + (x + .6) * .7, -1.5, .1), (x, -.2, .12)], .09, colour)
    for i in range(12):
        with part(f"request{i}", (-.6, -2.1, .34), loose=True):
            ball((0, 0, 0), .13, "#fff3c4", glow=1.6)


def backups() -> None:
    """A copy for every night."""
    for i in range(4):
        with part(f"copy{i}", (0, 0, i * .42)):
            box((0, 0, 0), (1.8, 1.2, .36), ("#c3c7dc", WHITE)[i % 2], bevel=.07)
            disc((.6, -.6, .18), .06, .03, GLOW, glow=2)
            slab((-.25, -.6, .18), .85, .08, .03, SLATE, r=.03, bevel=0)


def scene() -> None:
    plate(TEAL, "#6fc0c9")
    with part("recovery", (-.6, 3.5, TOP)):
        recovery()
    with part("security", (-3.05, -1.35, TOP)):
        security()
    with part("release", (0, -4.4, TOP)):
        release_line()
    with part("backups", (3.4, -1.7, TOP)):
        backups()
