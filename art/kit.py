"""Small modelling kit on top of Blender's Python API, used by art/stack.py.

Units are Blender units. Every shape is placed by the centre of its base, so
`box((0, 0, 1), (2, 2, 3), ...)` stands on z=1. Shapes with a face (panels,
icons) face -Y; put them in `group(turn=90)` to face +X. The camera looks from
+X, -Y, so those are the two sides a viewer sees.

`part("name", ...)` is a group that the page can move by that name. `web()`
makes every curve coarser, for the live 3D version of the same models.
"""
from __future__ import annotations

import tempfile
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from functools import lru_cache
from math import cos, pi, radians, sin
from pathlib import Path

import bmesh
import bpy

Vec3 = tuple[float, float, float]
Points = Sequence[tuple[float, float]]

INK, WHITE, PAPER, STEEL = "#1d2433", "#ffffff", "#f3efe6", "#c9d0da"
YELLOW, RED, BLUE, GREEN, SLATE = "#f2b632", "#e5533d", "#4a86dc", "#35946c", "#5a5f86"
WOOD, LEAF, GLOW = "#e0ad7f", "#5cb872", "#7dffb0"
PLUM, TEAL, SKY, MINT, BLUSH, CREAM = "#8a6bd1", "#2f8f9d", "#a9d4fb", "#d3efdc", "#f9d2ca", "#fbe3a4"

_parents: list[bpy.types.Object] = []
_fine = True


def web(on: bool = True) -> None:
    """Fewer facets on curves, for shapes that a phone has to draw."""
    global _fine
    _fine = not on


def _linear(channel: float) -> float:
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def rgba(colour: str) -> tuple[float, float, float, float]:
    r, g, b = (_linear(int(colour[i:i + 2], 16) / 255) for i in (1, 3, 5))
    return r, g, b, 1.0


@lru_cache(maxsize=None)
def material(colour: str, rough: float = 0.45, metal: float = 0.0, glow: float = 0.0,
             glass: float = 0.0) -> bpy.types.Material:
    mat = bpy.data.materials.new(f"{colour}-{rough}-{metal}-{glow}-{glass}")
    mat.use_nodes = True
    shader = mat.node_tree.nodes["Principled BSDF"]
    values = {"Base Color": rgba(colour), "Roughness": rough, "Metallic": metal,
              "Coat Weight": 0.25 if not metal else 0.0, "Coat Roughness": 0.25,
              "Emission Color": rgba(colour), "Emission Strength": glow,
              "Transmission Weight": glass}
    for name, value in values.items():
        shader.inputs[name].default_value = value
    return mat


@contextmanager
def group(at: Vec3 = (0, 0, 0), turn: float = 0, tilt: float = 0, lean: float = 0,
          scale: float = 1) -> Iterator[bpy.types.Object]:
    """Move, turn (around z), tilt (around x), lean (around y) and scale what is made inside."""
    empty = bpy.data.objects.new("group", None)
    bpy.context.collection.objects.link(empty)
    empty.location = at
    empty.rotation_euler = (radians(tilt), radians(lean), radians(turn))
    empty.scale = (scale,) * 3
    if _parents:
        empty.parent = _parents[-1]
    _parents.append(empty)
    try:
        yield empty
    finally:
        _parents.pop()


@contextmanager
def part(name: str, at: Vec3 = (0, 0, 0), turn: float = 0, tilt: float = 0, lean: float = 0,
         scale: float = 1, loose: bool = False) -> Iterator[None]:
    """A group the page can move. `at` is the point it turns around. A `loose` part
    travels far, so it leaves no baked shade behind."""
    with group(at, turn, tilt, lean, scale) as empty:
        empty["part"], empty["loose"] = name, loose
        yield


def _add(data: bpy.types.ID, at: Vec3, mat: bpy.types.Material, bevel: float = 0) -> bpy.types.Object:
    obj = bpy.data.objects.new("part", data)
    bpy.context.collection.objects.link(obj)
    obj.location = at
    data.materials.append(mat)
    if _parents:
        obj.parent = _parents[-1]
    if bevel > (0 if _fine else .015):
        mod = obj.modifiers.new("bevel", "BEVEL")
        mod.width, mod.segments, mod.limit_method = bevel, 4 if _fine else 2, "ANGLE"
        mod.harden_normals = True
    return obj


def _mesh(bm: bmesh.types.BMesh) -> bpy.types.Mesh:
    mesh = bpy.data.meshes.new("part")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    mesh.shade_smooth()
    return mesh


def box(at: Vec3, size: Vec3, colour: str, bevel: float = 0.06, **look: float) -> bpy.types.Object:
    w, d, h = size
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(w, d, h), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    return _add(_mesh(bm), at, material(colour, **look), min(bevel, w / 2.2, d / 2.2, h / 2.2))


def cylinder(at: Vec3, radius: float, height: float, colour: str, top: float | None = None,
             bevel: float = 0.05, sides: int = 64, **look: float) -> bpy.types.Object:
    bm = bmesh.new()
    if not _fine:
        sides = min(sides, 14 if radius < .16 else 22 if radius < .6 else 40)
    bmesh.ops.create_cone(bm, cap_ends=True, segments=sides, radius1=radius,
                          radius2=radius if top is None else top, depth=height)
    bmesh.ops.translate(bm, vec=(0, 0, height / 2), verts=bm.verts)
    return _add(_mesh(bm), at, material(colour, **look), min(bevel, height / 2.2))


def disc(at: Vec3, radius: float, depth: float, colour: str, **look: float) -> bpy.types.Object:
    """A cylinder lying against a front face: `at` is the centre of its back."""
    obj = cylinder(at, radius, depth, colour, bevel=min(0.03, depth / 3), **look)
    obj.rotation_euler = (radians(90), 0, 0)
    return obj


def ball(at: Vec3, radius: float, colour: str, squash: float = 1, **look: float) -> bpy.types.Object:
    bm = bmesh.new()
    around = 48 if _fine else 10 if radius < .12 else 20 if radius < .5 else 36
    bmesh.ops.create_uvsphere(bm, u_segments=around, v_segments=around // 2, radius=radius)
    bmesh.ops.scale(bm, vec=(1, 1, squash), verts=bm.verts)
    return _add(_mesh(bm), at, material(colour, **look))


def ring(at: Vec3, radius: float, thick: float, colour: str, front: bool = True, **look: float) -> None:
    around = 48 if _fine else 28
    pts = [(radius * cos(a), 0, radius * sin(a)) if front else (radius * cos(a), radius * sin(a), 0)
           for a in (2 * pi * i / around for i in range(around + 1))]
    with group(at):
        tube(pts, thick, colour, smooth=False, **look)


def tube(points: Sequence[Vec3], radius: float, colour: str, smooth: bool = True,
         **look: float) -> bpy.types.Object:
    curve = bpy.data.curves.new("tube", "CURVE")
    curve.dimensions, curve.bevel_depth, curve.bevel_resolution = "3D", radius, 6 if _fine else 1 if radius < .12 else 3
    curve.use_fill_caps = True
    if smooth:
        spline = curve.splines.new("BEZIER")
        spline.bezier_points.add(len(points) - 1)
        for knot, point in zip(spline.bezier_points, points):
            knot.co, knot.handle_left_type, knot.handle_right_type = point, "AUTO", "AUTO"
        spline.resolution_u = 24 if _fine else 9
    else:
        spline = curve.splines.new("POLY")
        spline.points.add(len(points) - 1)
        for knot, point in zip(spline.points, points):
            knot.co = (*point, 1)
    return _add(curve, (0, 0, 0), material(colour, **look))


def prism(points: Points, at: Vec3, depth: float, colour: str, flat: bool = False,
          bevel: float = 0.03, **look: float) -> bpy.types.Object:
    """Extrude an outline towards the viewer (or upwards when `flat`)."""
    bm = bmesh.new()
    place = (lambda u, v: (u, v, 0)) if flat else (lambda u, v: (u, 0, v))
    face = bm.faces.new([bm.verts.new(place(u, v)) for u, v in points])
    made = bmesh.ops.extrude_face_region(bm, geom=[face])["geom"]
    bmesh.ops.translate(bm, vec=(0, 0, depth) if flat else (0, -depth, 0),
                        verts=[g for g in made if isinstance(g, bmesh.types.BMVert)])
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return _add(_mesh(bm), at, material(colour, **look), min(bevel, depth / 2.5))


def rounded(w: float, h: float, r: float, steps: int = 0) -> list[tuple[float, float]]:
    """Outline of a rounded rectangle centred on the origin."""
    steps = steps or (8 if _fine else 2 if r < .08 else 4)
    corners = [(w / 2 - r, h / 2 - r, 0), (r - w / 2, h / 2 - r, 90),
               (r - w / 2, r - h / 2, 180), (w / 2 - r, r - h / 2, 270)]
    return [(cx + r * cos(radians(a + 90 * i / steps)), cy + r * sin(radians(a + 90 * i / steps)))
            for cx, cy, a in corners for i in range(steps + 1)]


def slab(at: Vec3, w: float, h: float, depth: float, colour: str, r: float = 0.12,
         flat: bool = False, bevel: float = 0.03, **look: float) -> bpy.types.Object:
    """Rounded rectangle; `at` is the centre of its back face."""
    return prism(rounded(w, h, min(r, w / 2.01, h / 2.01)), at, depth, colour, flat, bevel, **look)


@lru_cache(maxsize=1)
def _font() -> bpy.types.VectorFont:
    """The site's own typeface, as a file that Blender can read."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import OverlapMode, instantiateVariableFont
    font = TTFont(Path(__file__).resolve().parent.parent / "assets" / "fonts" / "mona-sans-latin.woff2")
    font = instantiateVariableFont(font, {"wght": 700, "wdth": 104}, overlap=OverlapMode.REMOVE)
    font.flavor = None
    file = Path(tempfile.mkdtemp()) / "mona-sans.ttf"
    font.save(file)
    return bpy.data.fonts.load(str(file))


def text(words: str, at: Vec3, height: float, colour: str, flat: bool = False, side: str = "CENTER",
         depth: float = .02, **look: float) -> bpy.types.Object:
    """Raised letters on a front face, or on a top face when `flat`."""
    curve = bpy.data.curves.new("text", "FONT")
    curve.body, curve.font, curve.size, curve.align_x, curve.align_y = words, _font(), height, side, "CENTER"
    curve.extrude, curve.resolution_u, curve.space_character = depth, 3 if _fine else 1, .98
    obj = _add(curve, at, material(colour, **look))
    obj.rotation_euler = (0 if flat else radians(90), 0, 0)
    return obj


CHECK: Points = [(-.5, .02), (-.33, .19), (-.12, -.02), (.35, .45), (.52, .28), (-.12, -.36)]
PLAY: Points = [(-.32, -.42), (.46, 0), (-.32, .42)]
ARROW: Points = [(0, 0), (0, -1), (.24, -.78), (.4, -1.14), (.58, -1.06), (.42, -.7), (.72, -.7)]
BOLT: Points = [(-.11, .56), (.38, .56), (.09, .11), (.41, .11), (-.27, -.61), (-.05, -.07), (-.38, -.07)]
HEART: Points = [(.031 * 16 * sin(a) ** 3, .031 * (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a)) + .04)
                 for a in (2 * pi * i / 28 for i in range(28))]
STAR: Points = [((.5 if i % 2 == 0 else .22) * sin(pi * i / 5), (.5 if i % 2 == 0 else .22) * cos(pi * i / 5)) for i in range(10)]
SHIELD: Points = [(0, .6), (.5, .42), (.5, -.05), (.32, -.4), (0, -.62), (-.32, -.4), (-.5, -.05), (-.5, .42)]


def scaled(points: Points, k: float) -> list[tuple[float, float]]:
    return [(u * k, v * k) for u, v in points]
