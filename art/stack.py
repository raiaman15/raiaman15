"""Model the plates of the stack, and render the five layers as pictures.

Each layer is its own transparent picture, so the page can move them apart.
Needs Blender's Python package, which the site itself does not need:

    uv run --no-project --python 3.11 --with bpy==4.5.18 --with pillow python -m art.stack
    uv run ... python -m art.stack --draft agents     # one layer, small and quick
"""
from __future__ import annotations

import argparse
import logging
import random
import tempfile
from collections.abc import Callable
from math import cos, pi, radians, sin
from pathlib import Path

import bpy
from PIL import Image

from art.kit import (ARROW, BLUE, BOLT, CHECK, GLOW, GREEN, INK, LEAF, PAPER, PLAY, RED, SHIELD,
                     SLATE, STEEL, WHITE, WOOD, YELLOW, Vec3, ball, box, cylinder, disc, group, part,
                     prism, ring, rgba, scaled, slab, tube)

LOG = logging.getLogger(__name__)
OUT = Path(__file__).resolve().parent.parent / "assets" / "img" / "stack"
VIEW_W, VIEW_H = 18.4, 14.4  # what the camera sees, in Blender units
TOP = 0.62  # height of a plate's surface


def plate(colour: str, tint: str) -> None:
    box((0, 0, 0), (12, 12, .5), colour, bevel=.16)
    slab((0, 0, .46), 11.3, 11.3, .16, tint, r=.5, flat=True, bevel=.05, rough=.6)
    for x in (-5.72, 5.72):
        for y in (-5.72, 5.72):
            cylinder((x, y, .5), .13, .16, WHITE)


def lines(x: float, y: float, z: float, widths: list[float], colour: str = STEEL, gap: float = .24) -> None:
    """Rows of 'text' on a front face, left-aligned at x."""
    for i, w in enumerate(widths):
        slab((x + w / 2, y, z - i * gap), w, .1, .04, colour, r=.05, bevel=.01)


def tree(at: Vec3, k: float = 1) -> None:
    with group(at, scale=k):
        cylinder((0, 0, 0), .09, .5, WOOD)
        ball((0, 0, .85), .46, LEAF, squash=1.15)
        ball((.2, -.18, .62), .28, "#74cc88")


def person(at: Vec3, colour: str, turn: float = 0) -> None:
    with group(at, turn=turn):
        cylinder((0, 0, 0), .42, 1.15, colour, top=.24, bevel=.12)
        ball((0, 0, 1.5), .36, WOOD)
        ball((0, .06, 1.62), .37, INK, squash=.8)
        for x in (-.12, .12):
            ball((x, -.33, 1.5), .045, INK)
        with part("arm", (.3, 0, .95)):
            tube([(0, 0, 0), (.2, -.3, -.1), (.15, -.66, 0)], .09, colour)
            ball((.15, -.7, .01), .12, WOOD)


def house(at: Vec3, k: float = 1, roof: str = RED) -> None:
    with group(at, scale=k):
        box((0, 0, 0), (2, 1.7, 1.25), WHITE, bevel=.03)
        with group((0, .98, 1.2)):
            prism([(-1.25, 0), (1.25, 0), (0, 1)], (0, 0, 0), 1.96, roof, bevel=.05)
        box((.55, .3, 1.5), (.28, .28, .75), PAPER, bevel=.02)
        slab((-.45, -.845, .4), .42, .8, .02, YELLOW, r=.06, glow=.5)
        with part("door", (-.66, -.86, .4)):
            slab((.21, 0, 0), .42, .8, .06, INK, r=.06)
            ball((.35, -.07, 0), .035, YELLOW)
        slab((.45, -.85, .7), .62, .5, .05, "#9cc7f5", r=.05)
        slab((.45, -.89, .7), .05, .5, .03, WHITE, r=.01, bevel=0)
        with group((1, 0, 0), turn=90):
            slab((0, 0, .7), .7, .5, .05, "#9cc7f5", r=.05)
            slab((0, -.04, .7), .05, .5, .03, WHITE, r=.01, bevel=0)


# ---------------------------------------------------------------- interface

def browser() -> None:
    """A rental listing with the house coming out of the screen."""
    slab((0, 0, 2.55), 7.4, 4.7, .3, WHITE, r=.28, bevel=.08)
    box((0, .15, 0), (3, 1.3, .16), STEEL)
    box((0, .15, .1), (.7, .3, .6), STEEL)
    slab((0, -.3, 4.6), 7.1, .42, .05, INK, r=.2)
    for i, colour in enumerate((RED, YELLOW, LEAF)):
        disc((-3.3 + i * .26, -.35, 4.6), .08, .04, colour)
    slab((.35, -.35, 4.6), 4.2, .22, .03, "#47526b", r=.1)
    slab((-1.45, -.3, 3.05), 3.7, 2.3, .06, "#a9d4fb", r=.16)
    disc((-2.75, -.36, 3.75), .22, .05, YELLOW)
    slab((-1.45, -.36, 2.12), 3.6, .42, .05, LEAF, r=.12)
    with part("listing", (-1.3, -.8, 2.14)):
        house((0, 0, 0), .78)
        tree((-1.4, .2, .16), .62)
    lines(.75, -.3, 3.98, [1.9, 1.3], INK, .3)
    lines(.75, -.3, 3.3, [2.4, 2.1, 2.3], STEEL)
    with part("button", (1.35, -.3, 2.3)):
        slab((0, 0, 0), 1.3, .5, .16, RED, r=.24, bevel=.05)
    slab((2.75, -.3, 2.3), 1.1, .5, .08, "#fbe3a4", r=.24)
    for i, colour in enumerate(("#f2b632", "#4a86dc", "#5cb872", "#e5533d")):
        x = -2.6 + i * 1.75
        with part(f"card{i}", (x, -.3, 1.1)):
            slab((0, 0, 0), 1.55, 1.25, .07, "#e9e2d2", r=.12)
            slab((0, -.07, .23), 1.4, .62, .05, colour, r=.08)
            lines(-.62, -.07, -.26, [.9, .6], STEEL, .2)
            prism(scaled([(-.5, 0), (.5, 0), (.5, .5), (0, .95), (-.5, .5)], .36), (0, -.12, .03), .07, WHITE)


def phone() -> None:
    """A recipe on a phone."""
    slab((0, 0, 1.95), 2, 3.9, .26, INK, r=.32, bevel=.07)
    slab((0, -.26, 1.95), 1.8, 3.68, .03, WHITE, r=.25, bevel=.01)
    slab((0, -.29, 2.85), 1.62, 1.55, .04, "#fbe3a4", r=.16)
    with part("dish", (0, -.33, 2.85)):
        disc((0, 0, 0), .62, .09, WHITE)
        disc((0, -.09, 0), .46, .06, "#e9873a")
        for a in range(5):
            ball((.26 * cos(a * 1.26), -.17, .26 * sin(a * 1.26)), .09, (LEAF, RED, YELLOW)[a % 3])
    lines(-.72, -.29, 1.82, [1.3, .9], INK)
    lines(-.72, -.29, 1.28, [1.44, 1.2, 1.35], STEEL, .2)
    with part("order", (0, -.29, .45)):
        slab((0, 0, 0), 1.5, .38, .1, RED, r=.18, bevel=.03)
    slab((0, -.3, 3.66), .55, .11, .02, INK, r=.05, bevel=0)


def lesson() -> None:
    """Books, a graduation cap and a play button for the e-learning product."""
    for i, (colour, turn) in enumerate(((BLUE, 6), (GREEN, -8), (RED, 4))):
        with part(f"book{i}", (0, 0, i * .36), turn=turn):
            box((0, 0, 0), (2.1, 1.5, .34), colour, bevel=.05)
            box((.05, -.05, .05), (2.1, 1.5, .24), PAPER, bevel=.01)
    with part("cap", (0, 0, 1.08), turn=12):
        cylinder((0, 0, 0), .5, .34, INK, top=.55)
        box((0, 0, .34), (1.5, 1.5, .1), INK, bevel=.03)
        tube([(0, 0, .47), (.45, -.45, .48), (.73, -.73, .42)], .03, YELLOW)
        with part("tassel", (.73, -.73, .42)):
            tube([(0, 0, 0), (.03, -.03, -.2), (.03, -.03, -.42)], .03, YELLOW)
            cylinder((.03, -.03, -.68), .09, .28, YELLOW, top=.04)


def controls() -> None:
    """Parts of a design system: a switch, a slider and colour swatches."""
    slab((0, 0, 0), 3.3, 2.5, .14, WHITE, r=.3, flat=True)
    slab((-.85, .65, .12), 1.15, .56, .16, LEAF, r=.28, flat=True)
    with part("knob", (-.56, .65, .24)):
        cylinder((0, 0, 0), .21, .14, WHITE)
    with part("press", (.75, .65, .12)):
        slab((0, 0, 0), 1.3, .56, .16, RED, r=.2, flat=True)
    tube([(-1.35, -.08, .2), (1.35, -.08, .2)], .06, STEEL, smooth=False)
    with part("fill", (-1.35, -.08, .2)):
        tube([(0, 0, 0), (1.65, 0, 0)], .08, BLUE, smooth=False)
    with part("slider", (.3, -.08, .24)):
        ball((0, 0, 0), .2, BLUE)
    for i, colour in enumerate((INK, RED, YELLOW, LEAF, BLUE)):
        with part(f"swatch{i}", (-1.2 + i * .6, -.78, .12)):
            box((0, 0, 0), (.46, .46, .16), colour, bevel=.06)


def interface() -> None:
    plate(YELLOW, "#f8cf6c")
    with group((-1.35, 3.6, TOP)):
        browser()
    with part("phone", (4.75, -.6, TOP), turn=14):
        phone()
        box((0, .2, 0), (1.3, .8, .14), STEEL)
    slab((-3.6, -2.7, TOP), 4, 4, .14, LEAF, r=.4, flat=True)
    slab((-3.95, -4, TOP + .12), .7, 1.5, .06, PAPER, r=.08, flat=True)
    with part("home", (-3.5, -2.3, TOP + .14)):
        house((0, 0, 0), 1.12)
    for i, (x, y, k) in enumerate(((-5.1, -1.6, 1.15), (-2.1, -3.8, .85), (-5.05, -3.9, .7))):
        with part(f"tree{i}", (x, y, TOP + .14)):
            tree((0, 0, 0), k)
    with part("lesson", (.9, -3.6, TOP), turn=-6):
        lesson()
    with part("video", (3.9, -3.7, TOP), turn=20):
        box((0, 0, 0), (2.3, .5, 1.7), WHITE, bevel=.16)
        slab((0, -.25, .85), 2, 1.4, .05, "#cfe3fb", r=.12)
        with part("play", (0, -.3, .85)):
            disc((0, 0, 0), .5, .1, RED)
            prism(scaled(PLAY, .55), (.02, -.1, 0), .08, WHITE)
    with part("chat", (4.3, 4.1, 3.1)):
        slab((0, 0, 1), 2.5, 1.5, .34, INK, r=.45, bevel=.1)
        prism([(-.7, .4), (-.1, .4), (-.75, -.2)], (0, 0, 0), .34, INK, bevel=.05)
        for i in range(3):
            with part(f"dot{i}", (-.62 + i * .62, -.38, 1)):
                ball((0, 0, 0), .17, (YELLOW, WHITE, RED)[i])
    with part("pointer", (-.35, 2.7, 3.05), loose=True):
        prism(scaled(ARROW, 1.15), (0, 0, 0), .2, INK, bevel=.05)
    with group((.6, -.35, TOP)):
        controls()


# ------------------------------------------------------------------- agents

def robot(at: Vec3, colour: str, turn: float = 0, k: float = 1, eyes: str = GLOW) -> None:
    with group(at, turn=turn, scale=k):
        for x in (-.24, .24):
            box((x, -.04, 0), (.32, .5, .2), INK, bevel=.08)
            cylinder((x, 0, .15), .1, .25, STEEL)
        box((0, 0, .36), (.98, .74, .82), colour, bevel=.2)
        slab((0, -.36, .78), .5, .34, .05, WHITE if colour != WHITE else RED, r=.1)
        cylinder((0, 0, 1.12), .15, .18, STEEL)
        with part("head", (0, 0, 1.24)):
            box((0, 0, .02), (1.2, .86, .82), colour, bevel=.27)
            slab((0, -.4, .44), .94, .5, .08, INK, r=.22, bevel=.03)
            for x in (-.22, .22):
                disc((x, -.47, .45), .1, .03, eyes, glow=2.5)
            for x in (-.64, .64):
                ball((x, 0, .43), .14, STEEL)
            cylinder((0, 0, .81), .03, .28, STEEL)
            ball((0, 0, 1.16), .1, eyes, glow=2)
        for side, x in (("left", -.64), ("right", .64)):
            with part(side, (x * .78, 0, 1)):
                tube([(0, 0, 0), (x * .34, -.1, -.22), (x * .17, -.42, -.28)], .085, STEEL)
                ball((x * .17, -.46, -.28), .13, colour)


def desk(at: Vec3, turn: float, colour: str) -> None:
    """A worker at a laptop on its own round mat."""
    with group(at, turn=turn):
        cylinder((0, .1, 0), 1.12, .1, "#c9422e", bevel=.03)
        robot((0, .42, .1), colour)
        box((0, -.55, .1), (1.15, .5, .34), WHITE, bevel=.06)
        box((0, -.5, .44), (.62, .42, .05), INK, bevel=.02)
        with group((0, -.7, .48), tilt=18):
            slab((0, 0, .22), .62, .42, .04, INK, r=.05)


def plan_board() -> None:
    """The planner's board: columns of tasks, the finished ones ticked."""
    slab((0, 0, 2.2), 6.4, 3.5, .22, INK, r=.22, bevel=.06)
    for x in (-2.6, 2.6):
        box((x, .05, 0), (.2, .5, .7), STEEL)
    for col, (cards, colour) in enumerate(((3, "#f9d2ca"), (2, "#fbe3a4"), (3, "#d3efdc"))):
        x = -2.05 + col * 2.05
        slab((x, -.22, 3.6), 1.7, .26, .05, (RED, YELLOW, LEAF)[col], r=.1)
        for row in range(cards):
            with part(f"task{col}{row}", (x, -.22, 3.05 - row * .82)):
                slab((0, 0, 0), 1.8, .68, .09, colour, r=.1)
                lines(-.72, -.09, .12, [1.0, .7], WHITE)
                if col == 2:
                    with part("tick", (.6, -.09, 0)):
                        disc((0, 0, 0), .2, .05, GREEN)
                        prism(scaled(CHECK, .3), (0, -.05, -.02), .05, WHITE, bevel=.01)


def checker() -> None:
    """The second agent: reads each claim through a magnifier and stamps it."""
    robot((0, 0, 0), INK, turn=0, k=1.25, eyes=YELLOW)
    with part("lens", (.85, -.85, .75), turn=-10, tilt=-8):
        ring((0, 0, .75), .5, .09, YELLOW)
        disc((0, .03, .75), .46, .04, "#dff0ff", glass=.9, rough=.05)
        cylinder((0, 0, -.45), .09, .72, INK)


def papers(at: Vec3, count: int) -> None:
    with group(at):
        for i in range(count):
            with part(f"sheet{i}", (0, 0, i * .09), turn=(i * 37) % 13 - 6):
                box((0, 0, 0), (1.25, 1.6, .07), WHITE if i % 2 else PAPER, bevel=.02)
        with part("verdict", (0, 0, count * .09)):
            box((0, 0, 0), (1.25, 1.6, .07), WHITE, bevel=.02)
            for i in range(4):
                box((-.12, .5 - i * .22, .06), (.72, .08, .03), STEEL, bevel=.01)
            with part("stamp", (.3, -.45, .06)):
                cylinder((0, 0, 0), .28, .06, GREEN)
                with group((0, 0, .06), turn=45):
                    prism(scaled(CHECK, .4), (0, 0, 0), .05, WHITE, flat=True, bevel=.01)


def approval_gate() -> None:
    """Nothing binding passes until the person presses the button."""
    box((-1.5, 0, 0), (.5, .5, 1.25), WHITE, bevel=.08)
    with part("bar", (-1.5, -.02, 1)):
        for i in range(7):
            box((.35 + i * .42, 0, 0), (.42, .16, .22), RED if i % 2 else WHITE, bevel=.03)
    ball((-1.5, 0, 1.36), .16, YELLOW, glow=1.2)
    with part("person", (.5, -1.1, 0)):
        person((0, 0, 0), BLUE)
    with group((.95, -1.95, 0)):
        box((0, 0, 0), (1.1, .8, .62), INK, bevel=.12)
        cylinder((0, 0, .6), .33, .1, STEEL)
        with part("yes", (0, 0, .68)):
            cylinder((0, 0, 0), .26, .16, LEAF, bevel=.06, glow=.6)


def notebook() -> None:
    """The analyst's notebook, with code cells and a chart."""
    box((0, 0, 0), (3, 3.6, .22), INK, bevel=.08)
    box((.1, 0, .14), (2.7, 3.4, .14), WHITE, bevel=.03)
    for i in range(9):
        with group((-1.42, -1.5 + i * .375, .2)):
            ring((0, 0, 0), .13, .03, STEEL)
    for i, w in enumerate((1.5, 1.1)):
        box((.25, 1.15 - i * .75, .27), (2.1, .58, .05), "#eef1f6", bevel=.02)
        box((-.62, 1.15 - i * .75, .3), (.16, .36, .04), RED, bevel=.01)
        for j in range(2):
            box((-.4 + w * (.5 - j * .15), 1.26 - i * .75 - j * .2, .3), (w * (1 - j * .3), .08, .04), SLATE, bevel=.01)
    for i, h in enumerate((.35, .6, .45, .85, 1.1)):
        with part(f"bar{i}", (-.55 + i * .4, -1.1, .27)):
            box((0, 0, 0), (.28, .28, h), (RED, "#f0917f")[i % 2], bevel=.04)


AGENT_HUB = (-.6, .7)
AGENT_DESKS = [(-4.5, 2.5, -48), (-4.65, -.4, -80), (2.7, 3.35, 30), (-2.4, -2.1, -15), (4.7, 2.2, 55)]


def agents() -> None:
    plate(RED, "#ee7f6c")
    with group((-1.7, 4.75, TOP)):
        plan_board()
    hub = AGENT_HUB
    for i, (x, y, _) in enumerate([*AGENT_DESKS, (3.75, -.7, 0)]):
        tube([(*hub, TOP + .05), ((x + hub[0]) / 2, (y + hub[1]) / 2, TOP + .05), (x, y, TOP + .05)],
             .07, "#ffe9b8", glow=.9)
        with part(f"doc{i}", (hub[0] + (x - hub[0]) * .56, hub[1] + (y - hub[1]) * .56, TOP + .12), loose=True):
            box((0, 0, 0), (.48, .62, .07), WHITE, bevel=.02)
            for j in range(3):
                box((0, .16 - j * .15, .06), (.3, .06, .02), RED, bevel=0)
    cylinder((*hub, TOP), 1.55, .16, WHITE, bevel=.05)
    cylinder((*hub, TOP + .14), 1.25, .2, "#c9422e", bevel=.05)
    with part("planner", (*hub, TOP + .34)):
        robot((0, 0, 0), WHITE, turn=20, k=1.55, eyes=YELLOW)
    for i, (x, y, turn) in enumerate(AGENT_DESKS):
        with part(f"worker{i}", (x, y, TOP)):
            desk((0, 0, 0), turn, "#ffd2c8")
    with part("checker", (3.75, -.7, TOP), turn=12):
        checker()
    with part("papers", (5.0, -2.3, TOP)):
        papers((0, 0, 0), 9)
    with part("notebook", (-4, -4, TOP)):
        notebook()
    with part("gate", (1.7, -3.1, TOP)):
        approval_gate()


# ----------------------------------------------------------------- services

def plug(at: Vec3, turn: float, colour: str) -> None:
    with group(at, turn=turn):
        with group((0, 0, .3)):
            slab((0, 0, 0), .5, .42, .55, colour, r=.12, bevel=.05)
            for x in (-.12, .12):
                box((x, -.62, -.04), (.07, .2, .08), YELLOW, bevel=.01, metal=.8, rough=.3)


def hub_tower() -> None:
    """One server that every client plugs into."""
    cylinder((0, 0, 0), 1.95, .22, INK, sides=6, bevel=.08)
    for i in range(3):
        with part(f"tier{i}", (0, 0, .22 + i * .86)):
            box((0, 0, 0), (2.5, 2.5, .74), (WHITE, "#dbe8fb", WHITE)[i], bevel=.16)
            box((0, 0, .68), (2.2, 2.2, .24), BLUE, bevel=.05)
            for turn in (0, 90):
                with group((0, 0, 0), turn=turn):
                    for j in range(4):
                        slab((-.78 + j * .52, -1.25, .37), .34, .28, .03, INK, r=.05, bevel=.01)
                        disc((-.78 + j * .52, -1.28, .12), .04, .02, GLOW if (i + j) % 3 else YELLOW, glow=2.5)
    with part("crown", (0, 0, 2.86)):
        ring((0, 0, .14), .82, .09, "#8ec5ff", front=False, glow=1.4)
        with part("bolt", turn=45):
            prism(BOLT, (0, 0, 0), .22, YELLOW, flat=True, bevel=.04)


def assistant(colour: str, bubble: str) -> None:
    """A chat window, standing for the assistants that call the tools."""
    box((0, .1, 0), (1.5, .9, .14), STEEL)
    slab((0, 0, 1.45), 2.6, 2.4, .24, colour, r=.24, bevel=.07)
    slab((0, -.24, 1.45), 2.34, 2.14, .03, WHITE, r=.16, bevel=.01)
    for i, (x, w, tone) in enumerate(((-.35, 1.3, bubble), (.35, 1.4, colour), (-.25, 1.5, bubble))):
        with part(f"message{i}", (x, -.27, 2.15 - i * .53)):
            slab((0, 0, 0), w, .4, .06, tone, r=.18)
    slab((0, -.27, .62), 2, .26, .04, "#eef1f6", r=.12)
    disc((.84, -.31, .62), .1, .04, colour)


def tool_keys() -> None:
    """The 46 tools of the home rental app, one key each."""
    box((0, 0, 0), (4.5, 3.5, .3), INK, bevel=.12)
    colours = (WHITE, "#dbe8fb", "#8db9f3", WHITE, YELLOW, "#dbe8fb", WHITE)
    for n in range(46):
        x, y = n % 8, n // 8
        with part(f"key{n}", (-1.86 + x * .53, 1.33 - y * .53, .26)):
            box((0, 0, 0), (.44, .44, .22 + (n * 7 % 4) * .05), colours[n * 5 % 7], bevel=.07)


def padlock() -> None:
    """OAuth sign-in."""
    pts = [(.52 * cos(a), 0, 1.5 + .62 * sin(a)) for a in (pi * i / 16 for i in range(17))]
    with part("shackle"):
        tube([(.52, 0, .9), *pts, (-.52, 0, .9)], .13, STEEL, smooth=False, metal=.7, rough=.25)
    slab((0, .38, .68), 1.7, 1.36, .76, YELLOW, r=.26, bevel=.12)
    disc((0, -.38, .8), .2, .05, INK)
    prism([(-.09, 0), (.09, 0), (.15, -.42), (-.15, -.42)], (0, -.38, .78), .05, INK, bevel=.01)


def key(at: Vec3, turn: float) -> None:
    with group(at, turn=turn):
        ring((0, 0, .12), .32, .1, YELLOW, front=False, metal=.6, rough=.3)
        box((.95, 0, .04), (1.3, .17, .17), YELLOW, bevel=.05, metal=.6, rough=.3)
        for x in (1.2, 1.48):
            box((x, -.2, .04), (.15, .3, .17), YELLOW, bevel=.03, metal=.6, rough=.3)


def globe() -> None:
    cylinder((0, 0, 0), .8, .2, INK, bevel=.06)
    cylinder((0, 0, .15), .12, .5, STEEL)
    with part("world", (0, 0, 1.95)):
        ball((0, 0, 0), 1.3, "#79aef2", rough=.25)
        for lat in (-50, -25, 0, 25, 50):
            ring((0, 0, 1.3 * sin(radians(lat))), 1.31 * cos(radians(lat)), .025, WHITE, front=False)
        for turn in range(0, 180, 30):
            with group(turn=turn):
                ring((0, 0, 0), 1.31, .025, WHITE)
        for a, b in ((-60, 20), (-100, -15), (-20, 35), (-40, -30), (60, 10), (140, 25), (200, -10)):
            a, b = radians(a), radians(b)
            ball((1.33 * cos(b) * cos(a), 1.33 * cos(b) * sin(a), 1.33 * sin(b)), .1, YELLOW, glow=.8)


def envelope(at: Vec3, turn: float) -> None:
    with group(at, turn=turn):
        box((0, 0, 0), (.95, .66, .16), WHITE, bevel=.04)
        prism([(-.44, .3), (.44, .3), (0, -.08)], (0, 0, .15), .04, "#cfe3fb", flat=True, bevel=.01)
        cylinder((0, -.03, .18), .08, .04, RED, bevel=.01)


def services() -> None:
    plate(BLUE, "#7aa8ea")
    with group((-.1, .9, TOP)):
        hub_tower()
    cables = [((-3.9, 3.7), "#1d2433", 50), ((-.6, 5), INK, 0), ((4, 3.9), INK, -45), ((-3.3, -1.1), RED, 120),
              ((3.9, -1.7), YELLOW, -120)]
    for (x, y), colour, _ in cables:
        mid = (x * .55 + .3, y * .55 + .1, TOP + .12)
        tube([(x, y, TOP + .14), mid, (x * .18 - .1, .9 + (y - .9) * .28, TOP + .4)], .1, colour)
    with part("chat0", (-4.2, 3.9, TOP), turn=8):
        assistant(GREEN, "#d3efdc")
    with part("chat1", (-.9, 5, TOP)):
        assistant("#d97757", "#f9ddd2")
    with part("globe", (4, 4, TOP)):
        globe()
    with part("tools", (-3.4, -3.3, TOP)):
        tool_keys()
    with part("lock", (3.9, -1.5, TOP), turn=10):
        padlock()
    with part("key", (2.9, -3.1, TOP), turn=-18, loose=True):
        key((0, 0, 0), 0)
    for i in range(12):
        box((-.4 + i * .5, -5, TOP), (.16, .8, .06), INK, bevel=.02)
    for y in (-5.22, -4.78):
        tube([(-.6, y, TOP + .12), (5.3, y, TOP + .12)], .05, STEEL, smooth=False, metal=.7)
    for i, x in enumerate((.3, 2.3, 4.3)):
        with part(f"mail{i}", (x, -5, TOP + .18), loose=True):
            envelope((0, 0, 0), 0)
    with part("plug0", (1.9, -.35, TOP), loose=True):
        plug((0, 0, 0), 65, INK)
    with part("plug1", (-2.6, 1.2, TOP), loose=True):
        plug((0, 0, 0), -90, RED)


# --------------------------------------------------------------------- data

def store(at: Vec3, tiers: int, radius: float, colour: str, trim: str) -> None:
    with group(at):
        for i in range(tiers):
            with part(f"tier{i}", (0, 0, i * .82)):
                cylinder((0, 0, 0), radius, .72, colour, bevel=.1)
                cylinder((0, 0, .66), radius * .93, .2, trim, bevel=.02)
                for j, a in enumerate((-100, -84, -68, -20, -4)):
                    x, y = radius * cos(radians(a)), radius * sin(radians(a))
                    ball((x, y, .36), .06, GLOW if (i + j) % 4 else YELLOW, glow=2)
                if i == tiers - 1:
                    cylinder((0, 0, .76), radius * .62, .08, trim, bevel=.02)


def dashboard() -> None:
    """The messy thing, made observable."""
    slab((0, 0, 2.35), 5.8, 3.9, .26, INK, r=.24, bevel=.07)
    for x in (-2.2, 2.2):
        box((x, .1, 0), (.22, .8, .55), STEEL)
    for i, h in enumerate((.5, .85, .7, 1.2, 1.05, 1.6)):
        with part(f"bar{i}", (-2.3 + i * .48, -.26, .85)):
            slab((0, 0, h / 2), .34, h, .2, (LEAF, "#a8e2b9")[i % 2], r=.05, bevel=.03)
    with part("trend", (-2.4, -.52, 1.6)):
        tube([(0, 0, 0), (.7, 0, .35), (1.2, 0, .15), (1.8, 0, .9), (2.55, 0, 1.25)], .055, YELLOW)
        ball((2.55, 0, 1.25), .13, YELLOW, glow=.8)
    lines(-2.45, -.26, 3.85, [1.7, 1.1], WHITE, .28)
    with part("share", (1.65, -.3, 2.95)):
        for start, stop, colour in ((0, 200, LEAF), (208, 290, YELLOW), (298, 352, RED)):
            pts = [(.72 * cos(radians(a)), 0, .72 * sin(radians(a))) for a in range(start, stop + 1, 6)]
            tube(pts, .15, colour, smooth=False)
    for i in range(3):
        slab((1.65, -.26, 1.6 - i * .4), 1.9, .3, .05, "#2f3a52", r=.08)
        disc((.95, -.31, 1.6 - i * .4), .08, .03, (LEAF, LEAF, YELLOW)[i], glow=1)
        slab((1.85, -.31, 1.6 - i * .4), 1.1 - i * .2, .08, .03, STEEL, r=.04, bevel=0)


def messy_pile() -> None:
    """Raw records tipped into a hopper."""
    rng = random.Random(7)
    colours = (RED, YELLOW, BLUE, WHITE, "#8d7bd8", LEAF)
    cylinder((0, 0, 0), .5, .5, INK)
    cylinder((0, 0, .45), .5, 1.25, WHITE, top=1.55, bevel=.06)
    cylinder((0, 0, 1.6), 1.5, .16, INK, top=1.56, bevel=.03)
    for i in range(34):
        r, a = 1.15 * rng.random() ** .5, rng.random() * 2 * pi
        with part(f"raw{i}", (r * cos(a), r * sin(a), 1.6 + (1.2 - r) * rng.random()), turn=rng.random() * 90,
                  tilt=rng.random() * 70, lean=rng.random() * 50):
            box((0, 0, 0), (.42, .42, .42), colours[i % 6], bevel=.06)


def machine() -> None:
    """A pipeline step: gears on the side, state lights on top."""
    box((0, 0, 0), (2.2, 1.9, 1.7), WHITE, bevel=.16)
    box((0, 0, 1.7), (1.7, 1.4, .16), INK, bevel=.05)
    for x, colour in ((-.45, GLOW), (0, YELLOW), (.45, GLOW)):
        ball((x, -.2, 1.9), .13, colour, glow=1.6)
    for n, (cx, cz, r, colour) in enumerate(((-.38, .95, .46, YELLOW), (.45, .62, .34, GREEN))):
        teeth = [(rad * cos(2 * pi * (i + o) / 10), rad * sin(2 * pi * (i + o) / 10))
                 for i in range(10) for o, rad in ((0, r), (.22, r), (.32, r * 1.26), (.68, r * 1.26), (.78, r))]
        with part(f"gear{n}", (cx, -.95, cz)):
            prism(teeth, (0, 0, 0), .14, colour, bevel=.02)
            disc((0, -.14, 0), r * .34, .06, INK)


DATA_STEPS = [(-5, -3.3), (-3.5, -2.9), (-3.5, -4.3), (-2, -3.6), (-.95, -4.9)]


def pipeline_steps() -> None:
    """A run of jobs, each one ticked when it is done."""
    for a, b in ((0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (2, 4)):
        tube([(*DATA_STEPS[a], TOP + .22), (*DATA_STEPS[b], TOP + .22)], .07, WHITE, smooth=False)
    for i, (x, y) in enumerate(DATA_STEPS):
        with part(f"step{i}", (x, y, TOP)):
            cylinder((0, 0, 0), .46, .34, (YELLOW, WHITE, WHITE, WHITE, INK)[i], bevel=.08)
            with part("tick", (0, 0, .34), turn=45):
                prism(scaled(CHECK, .5), (0, 0, 0), .05, (INK, GREEN, GREEN, GREEN, GLOW)[i], flat=True, bevel=.01)


def data() -> None:
    plate(GREEN, "#68b792")
    with part("store0", (-4.2, 4.2, TOP)):
        store((0, 0, 0), 4, 1.3, WHITE, LEAF)
    with part("store1", (-1.4, 4.7, TOP)):
        store((0, 0, 0), 3, 1.1, "#d3efdc", GREEN)
    with part("dashboard", (2.75, 4.3, TOP)):
        dashboard()
    with part("hopper", (-4.1, -.5, TOP)):
        messy_pile()
    tube([(-3.9, -.5, TOP + .25), (-2.6, -.75, TOP + .25), (-1.5, -.6, TOP + .7)], .24, "#bfe8cc")
    with part("machine", (-.4, -.4, TOP)):
        machine()
    tube([(-1.4, 4, TOP + .4), (-1.3, 2.4, TOP + .3), (-.7, .6, TOP + .9)], .16, INK)
    tube([(.6, .2, TOP + .6), (2.1, 1, TOP + .3), (2.6, 3.7, TOP + .3)], .16, INK)
    box((2.9, -.7, TOP), (4.4, 1.3, .34), INK, bevel=.1)
    for i in range(14):
        cylinder((.95 + i * .3, -.7, TOP + .3), .1, .1, STEEL, sides=16, bevel=.01)
    for i, colour in enumerate((RED, YELLOW, BLUE, LEAF)):
        with part(f"block{i}", (.9 + i * 1.12, -.7, TOP + .4), loose=True):
            box((0, 0, 0), (.62, .62, .62), colour, bevel=.08)
    tidy = (RED, YELLOW, BLUE, "#8d7bd8", LEAF, WHITE)
    slab((2.5, -3.8, TOP), 5.2, 3, .16, WHITE, r=.25, flat=True)
    for col in range(6):
        for row in range(3):
            for level in range(1 + (col + 2 * row) % 3 if row == 0 else 1):
                with part(f"tidy{col}{row}{level}", (.45 + col * .82, -2.95 - row * .85, TOP + .14 + level * .6)):
                    box((0, 0, 0), (.58, .58, .58), tidy[col], bevel=.08)
    pipeline_steps()


# ----------------------------------------------------------- infrastructure

def rack(at: Vec3, seed: int) -> None:
    rng = random.Random(seed)
    with part(f"rack{seed}", at):
        box((0, 0, 0), (2.3, 2.1, 4.9), INK, bevel=.1)
        for i in range(9):
            with part(f"blade{i}", (0, -1.05, .42 + i * .5)):
                box((0, .75, -.18), (1.9, 1.5, .34), "#8f97b8", bevel=0)
                slab((0, 0, 0), 2, .4, .08, ("#e3e5f0", "#c3c7dc", "#e3e5f0")[i % 3], r=.05, bevel=.02)
                if i % 3 == 1:
                    for j in range(4):
                        slab((-.72 + j * .32, -.08, 0), .24, .26, .05, SLATE, r=.03, bevel=.01)
                else:
                    for j in range(5):
                        slab((-.75 + j * .16, -.08, 0), .06, .24, .02, SLATE, r=.02, bevel=0)
                for j in range(3):
                    colour = rng.choice((GLOW, GLOW, "#7fc4ff", YELLOW))
                    disc((.45 + j * .18, -.08, 0), .05, .03, colour, glow=3)
        with group((1.15, 0, 0), turn=90):
            for i in range(11):
                slab((0, 0, .9 + i * .3), 1.4, .1, .03, "#3a445c", r=.04, bevel=0)
        box((0, .2, 4.9), (1.5, 1.2, .14), SLATE, bevel=.04)


def container(at: Vec3, colour: str) -> None:
    """A shipping container, ribbed on both visible sides."""
    with group(at):
        box((0, 0, 0), (3.1, 1.35, 1.25), colour, bevel=.04)
        for i in range(12):
            box((-1.36 + i * .247, -.69, .1), (.12, .08, 1.05), colour, bevel=.02)
        with group((1.55, 0, 0), turn=90):
            for x in (-.31, .31):
                slab((x, 0, .62), .56, 1.05, .04, colour, r=.03)
                for dx in (-.12, .12):
                    slab((x + dx, -.04, .62), .04, 1.0, .04, WHITE, r=.01, bevel=0)


def crane() -> None:
    """Lifts each release into place."""
    box((0, 0, 0), (.9, .9, .3), INK)
    for x in (-.24, .24):
        for y in (-.24, .24):
            box((x, y, .3), (.1, .1, 4.7), YELLOW, bevel=.02)
    for i in range(9):
        z = .5 + i * .5
        tube([(-.24, -.26, z), (.24, -.26, z + .45)], .035, YELLOW, smooth=False)
        tube([(.26, -.24, z), (.26, .24, z + .45)], .035, YELLOW, smooth=False)
    with part("jib", (0, 0, 4.95)):
        box((0, 0, 0), (.75, .75, .55), WHITE, bevel=.08)
        box((0, -1.4, .55), (.3, 4.4, .28), YELLOW, bevel=.05)
        box((0, 1, .35), (.6, .5, .5), INK, bevel=.05)
        with part("rope", (0, -3.1, .55)):
            tube([(0, 0, 0), (0, 0, -1.35)], .03, INK, smooth=False)
        with part("hook", (0, -3.1, -.8)):
            box((0, 0, -.2), (.3, .3, .24), INK)


def fan_unit() -> None:
    box((0, 0, 0), (2.1, 1.5, 1.7), WHITE, bevel=.12)
    disc((0, -.75, .86), .7, .06, INK)
    ring((0, -.83, .86), .7, .06, STEEL)
    with part("blades", (0, -.8, .86)):
        for i in range(6):
            a = i * pi / 3
            blade = [(.12 * cos(a), .12 * sin(a)), (.6 * cos(a - .2), .6 * sin(a - .2)), (.6 * cos(a + .42), .6 * sin(a + .42))]
            prism(blade, (0, 0, 0), .05, "#8f97b8", bevel=.01)
        disc((0, -.02, 0), .15, .08, YELLOW)


def release_line() -> None:
    """Boxes roll through a gate that lets only checked builds pass."""
    box((0, 0, 0), (8.2, 1.4, .4), INK, bevel=.12)
    for i in range(26):
        cylinder((-3.85 + i * .308, 0, .36), .1, .08, STEEL, sides=16, bevel=.01)
    for y in (-.95, .95):
        box((.4, y, 0), (.6, .3, 2.25), WHITE, bevel=.08)
    box((.4, 0, 2.15), (.8, 2.3, .5), WHITE, bevel=.12)
    with group((.8, 0, 2.4), turn=90):
        slab((0, 0, 0), 1.2, .36, .05, INK, r=.1)
        prism(scaled(CHECK, .3), (0, -.05, 0), .04, GLOW, bevel=0, glow=2)
    for i, x in enumerate((-3.1, -1.5, 1.9, 3.4)):
        with part(f"parcel{i}", (x, 0, .46), loose=True):
            box((0, 0, 0), (.95, .95, .85), WOOD, bevel=.05)
            box((0, 0, .01), (.2, .97, .86), PAPER, bevel=.01)
            with part("tick", (0, -.49, .5)):
                disc((0, 0, 0), .26, .05, GREEN)
                prism(scaled(CHECK, .42), (0, -.05, -.02), .04, WHITE, bevel=.01)


def cloud() -> None:
    for x, y, z, r in ((0, 0, .1, .85), (-.85, .1, -.1, .62), (.9, .05, -.12, .66), (.35, -.3, -.12, .62), (-.4, -.32, -.15, .58)):
        ball((x, y, z), r, WHITE, rough=.7)
    with part("arrow", (.05, -.85, 0)):
        prism([(-.16, -.5), (.16, -.5), (.16, .05), (.42, .05), (0, .55), (-.42, .05), (-.16, .05)], (0, 0, 0), .16, BLUE)


def infra() -> None:
    plate(SLATE, "#8186ab")
    for i in range(3):
        rack((-4.5 + i * 2.55, 4.2, TOP), i)
    for i, colour in enumerate((RED, YELLOW, BLUE)):
        tube([(-4.5 + i * 2.55, 3, TOP + .12), (-3.4 + i * 1.8, 2.1, TOP + .1), (-1.6 + i * .5, 1, TOP + .1),
              (.05 + i * .22, -.5, TOP + .1)], .09, colour)
    with part("fan", (-4.3, .1, TOP)):
        fan_unit()
    for at, colour in (((3.1, 1.2, 0), BLUE), ((3.1, -.35, 0), GREEN), ((3.1, 1.2, 1.27), RED)):
        container((at[0], at[1], at[2] + TOP), colour)
    with part("cargo", (3.1, -.35, TOP + 1.27), loose=True):
        container((0, 0, 0), YELLOW)
    with part("crane", (3.1, 2.75, TOP)):
        crane()
    with group((.3, -4.1, TOP)):
        release_line()
    with group((.25, -1.05, TOP)):
        cylinder((0, 0, 0), .75, .18, INK)
        with part("shield", (0, 0, 1.25)):
            prism(scaled(SHIELD, 1.75), (0, .16, 0), .32, WHITE, bevel=.08)
            prism(scaled(SHIELD, 1.35), (0, -.16, 0), .08, GREEN, bevel=.03)
            prism(scaled(CHECK, .95), (0, -.24, -.05), .08, WHITE, bevel=.02)
    with group((-4.3, -1.95, TOP)):
        for i in range(3):
            with part(f"copy{i}", (0, 0, i * .42)):
                box((0, 0, 0), (1.7, 1.1, .36), "#c3c7dc", bevel=.07)
                disc((.55, -.55, .18), .06, .03, GLOW, glow=2.5)
                slab((-.25, -.55, .18), .8, .08, .03, SLATE, r=.03, bevel=0)
    with part("cloud", (4.6, 4.5, TOP + 3.6)):
        cloud()


# -------------------------------------------------------------------- owner

def owner() -> None:
    """The person who decides, at a desk, with one agent from each layer around it."""
    plate(WHITE, "#f7f4ec")
    slab((0, .1, TOP), 5.6, 5, .08, "#e6dfcf", r=.6, flat=True)
    with part("me", (-.55, 1.15, TOP + .08), scale=1.75):
        person((0, 0, 0), INK)
        slab((0, -.33, .72), .16, .5, .05, WHITE, r=.04)
    with group((.1, -.75, TOP + .08)):
        box((0, 0, 1.15), (4.3, 1.7, .18), WOOD, bevel=.06)
        for x in (-1.95, 1.95):
            box((x, 0, 0), (.18, 1.4, 1.18), WHITE, bevel=.04)
        box((-.75, .05, 1.33), (1.35, .85, .08), INK, bevel=.03)
        with part("screen", (-.75, -.36, 1.4), tilt=14):
            slab((0, 0, .5), 1.35, .95, .07, INK, r=.08)
            disc((0, -.07, .5), .13, .02, WHITE)
        cylinder((.75, .15, 1.33), .2, .36, WHITE, bevel=.04)
        ring((.98, .15, 1.51), .11, .035, WHITE)
        cylinder((.75, .15, 1.66), .16, .035, "#5b3a26", bevel=0)
        cylinder((1.55, -.2, 1.33), .36, .1, STEEL)
        with part("yes", (1.55, -.2, 1.42)):
            cylinder((0, 0, 0), .28, .18, LEAF, bevel=.06, glow=.6)
    for i, (x, y, turn, colour) in enumerate(((-4.4, 2.9, 35, YELLOW), (-4.4, -.7, 70, RED), (-3.2, -4, 130, BLUE),
                                              (3.6, 3.7, -40, GREEN), (4.4, .2, -80, SLATE))):
        with part(f"aide{i}", (x, y, TOP)):
            cylinder((0, 0, 0), .95, .08, colour, bevel=.03)
            robot((0, 0, .08), colour, turn=turn, k=1.05)
    with part("tree0", (4.6, -4.4, TOP)):
        cylinder((0, 0, 0), .42, .6, WHITE, top=.5)
        for a, h in ((0, 1.5), (72, 1.2), (144, 1.6), (216, 1.25), (288, 1.4)):
            with group((0, 0, .55), turn=a):
                tube([(0, 0, 0), (.15, 0, h * .6), (.5, 0, h)], .05, "#3f9a5b")
                ball((.55, 0, h + .05), .24, LEAF, squash=1.3)
        ball((0, 0, 1.75), .34, "#74cc88")


LAYERS: dict[str, Callable[[], None]] = {
    "interface": interface, "agents": agents, "services": services, "data": data, "infra": infra,
    "owner": owner}


def studio(width: int, samples: int) -> bpy.types.Scene:
    """Empty scene with the lights, camera and render settings every layer shares."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    world = bpy.data.worlds.new("sky")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = rgba("#dfe9f7")
    world.node_tree.nodes["Background"].inputs[1].default_value = .75
    scene.world = world
    for energy, angle, turn in ((2.8, 14, (44, 0, -38)), (.55, 40, (62, 0, 75))):
        sun = bpy.data.lights.new("sun", "SUN")
        sun.energy, sun.angle = energy, radians(angle)
        obj = bpy.data.objects.new("sun", sun)
        obj.rotation_euler = tuple(radians(a) for a in turn)
        scene.collection.objects.link(obj)
    camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    camera.data.type, camera.data.ortho_scale = "ORTHO", VIEW_W
    camera.rotation_euler = (radians(90 - ELEVATION), 0, radians(45))
    reach, up = 60 * cos(radians(ELEVATION)), 60 * sin(radians(ELEVATION))
    camera.location = (reach * sin(pi / 4), -reach * cos(pi / 4), up + LOOK_AT)
    camera.data.clip_end = 200
    scene.collection.objects.link(camera)
    scene.camera = camera
    render = scene.render
    render.engine, render.film_transparent = "CYCLES", True
    render.resolution_x, render.resolution_y = width, round(width * VIEW_H / VIEW_W)
    render.image_settings.file_format, render.image_settings.color_mode = "PNG", "RGBA"
    scene.cycles.samples, scene.cycles.use_denoising = samples, True
    scene.view_settings.view_transform = "Khronos PBR Neutral"
    return scene


ELEVATION = 30  # degrees above the horizon
LOOK_AT = 2.5  # height the camera is centred on


def render_layer(name: str, width: int, samples: int, out: Path) -> Path:
    from art import kit
    kit.material.cache_clear()
    scene = studio(width, samples)
    LAYERS[name]()
    with tempfile.TemporaryDirectory() as tmp:
        scene.render.filepath = str(Path(tmp) / f"{name}.png")
        bpy.ops.render.render(write_still=True)
        out.mkdir(parents=True, exist_ok=True)
        target = out / f"{name}.webp"
        Image.open(scene.render.filepath).save(target, quality=86, method=6)
    LOG.info("%s: %d kB", target.name, target.stat().st_size // 1024)
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("layers", nargs="*", help="layers to render, all by default")
    parser.add_argument("--draft", action="store_true", help="small and quick")
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    unknown = set(args.layers) - set(LAYERS)
    if unknown:
        parser.error(f"unknown layer: {', '.join(sorted(unknown))}")
    for name in args.layers or [n for n in LAYERS if n != "owner"]:  # the owner's plate is only in the film
        render_layer(name, 900 if args.draft else 1280, 24 if args.draft else 128, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
