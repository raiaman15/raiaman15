"""Small modelling kit on top of Blender's Python API, used by art/plates/.

Units are Blender units. Every shape is placed by the centre of its base, so
`box((0, 0, 1), (2, 2, 3), ...)` stands on z=1. Shapes with a face (panels,
icons) face -Y; put them in `group(turn=90)` to face +X. The camera looks from
+X, -Y, so those are the two sides a viewer sees.

A colour is a hex value or one of `PAINTS`, for example "oak" or "brass".
`part("name", ...)` is a group that the page can move by that name.
`show("name", ...)` puts a picture from art/prints/ on a face.
"""
from __future__ import annotations

import json
import tempfile
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from functools import lru_cache
from math import copysign, cos, pi, radians, sin
from pathlib import Path

import bmesh
import bpy
import numpy as np

Vec3 = tuple[float, float, float]
Points = Sequence[tuple[float, float]]

# One family of colours for all plates: warm white, maple, soft gold, and pastels of the same strength. Nothing is black or grey.
PAINTS: dict[str, dict] = {
    "oak": {"colour": "#efc592", "rough": .42}, "walnut": {"colour": "#dba273", "rough": .4}, "ash": {"colour": "#f8e3c2", "rough": .45},
    "brass": {"colour": "#f6c267", "rough": .26, "metal": .2}, "copper": {"colour": "#f0957a", "rough": .26, "metal": .15},
    "steel": {"colour": "#e6ebf7", "rough": .28, "metal": .08}, "dusk": {"colour": "#8d9bd0", "rough": .34},
    "graphite": {"colour": "#5b6aa8", "rough": .32}, "ink": {"colour": "#36406f", "rough": .25}, "eye": {"colour": "#2a2242", "rough": .1},
    "shell": {"colour": "#fdf7ec", "rough": .32}, "gloss": {"colour": "#fffaf1", "rough": .2}, "milk": {"colour": "#fff6ea", "rough": .26},
    "paper": {"colour": "#fff8ea", "rough": .6}, "card": {"colour": "#f4cf9f", "rough": .5}, "belt": {"colour": "#7d8cc6", "rough": .5},
    "night glass": {"colour": "#2c3768", "rough": .1}, "cloth": {"colour": "#fdeedb", "rough": .7},
    "glass": {"colour": "#e6f4fb", "rough": .05, "glass": 1}, "smoke": {"colour": "#a9c4e6", "rough": .06, "glass": 1},
}
INK, WHITE, PAPER = "ink", "shell", "paper"
NAVY, TERRA, SAGE, OCHRE = "#5b82d6", "#f2836a", "#b4dfbf", "#f9cb66"
FOREST, SKY, BLUSH, PLUM, TEAL = "#4fb68c", "#9ccef7", "#fcc9ba", "#ab94e6", "#4fbcc4"
SOIL, LEAF, FERN = "#a3785f", "#86d197", "#5fbd86"
GLOW, MINT, AMBER, CORAL = "#ffdc9e", "#8ff3c8", "#ffc663", "#ff8f76"

_parents: list[bpy.types.Object] = []
_prints: dict[str, list[float]] = {}


def use_prints(plate: str) -> None:
    """Choose the pictures of one plate, as listed by art/prints/pack.py."""
    _prints.clear()
    file = Path(__file__).parent / "prints" / "atlas.json"
    if file.exists():
        _prints.update(json.loads(file.read_text()).get(plate, {}))


def _linear(channel: float) -> float:
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def rgba(colour: str) -> tuple[float, float, float, float]:
    r, g, b = (_linear(int(colour[i:i + 2], 16) / 255) for i in (1, 3, 5))
    return r, g, b, 1.0


def paint(colour: str, picture: bool = False, **look: float) -> bpy.types.Material:
    """The material for a hex colour or a name from PAINTS."""
    made = {"colour": colour, "rough": .34, "metal": 0.0, "glow": 0.0, "glass": 0.0} | PAINTS.get(colour, {}) | look
    return _material(made["colour"], made["rough"], made["metal"], made["glow"], made["glass"], int(picture))


@lru_cache(maxsize=None)
def _material(colour: str, rough: float, metal: float, glow: float, glass: float, picture: int) -> bpy.types.Material:
    """Its name carries every value, art/export.py reads them from there."""
    mat = bpy.data.materials.new("-".join(str(v) for v in (colour, rough, metal, glow, glass, picture)))
    mat.use_nodes = True
    shader = mat.node_tree.nodes["Principled BSDF"]
    values = {"Base Color": rgba(colour), "Roughness": rough, "Metallic": metal * .5, "Emission Color": rgba(colour),
              "Emission Strength": min(glow, 1.5), "Transmission Weight": glass}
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


def _add(data: bpy.types.ID, at: Vec3, mat: bpy.types.Material, bevel: float = 0, steps: int = 0) -> bpy.types.Object:
    obj = bpy.data.objects.new("part", data)
    bpy.context.collection.objects.link(obj)
    obj.location = at
    data.materials.append(mat)
    if _parents:
        obj.parent = _parents[-1]
    if bevel > .008:
        mod = obj.modifiers.new("bevel", "BEVEL")
        mod.width, mod.segments, mod.limit_method = bevel, steps or (5 if bevel > .12 else 4 if bevel > .05 else 3 if bevel > .02 else 2), "ANGLE"
        mod.harden_normals = True
    return obj


def _mesh(bm: bmesh.types.BMesh) -> bpy.types.Mesh:
    mesh = bpy.data.meshes.new("part")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    mesh.shade_smooth()
    return mesh


def faces(verts: Sequence[Vec3], polygons: Sequence[Sequence[int]], colour: str, at: Vec3 = (0, 0, 0), flat: bool = False,
          **look: float) -> bpy.types.Object:
    """A mesh from corners and polygons."""
    mesh = bpy.data.meshes.new("part")
    mesh.from_pydata([tuple(v) for v in verts], [], [tuple(p) for p in polygons])
    mesh.update()
    if flat:
        mesh.shade_flat()
    else:
        mesh.shade_smooth()
    return _add(mesh, at, paint(colour, **look))


def softened(bevel: float, thin: float, most: float = .17) -> float:
    """How round an edge is: a third of the thinnest side, unless more is asked for. Only tiny pieces stay sharp."""
    return 0 if not bevel and thin < .06 else min(max(bevel, min(most, thin * .32)), thin * .48)


def box(at: Vec3, size: Vec3, colour: str, bevel: float = 0.05, **look: float) -> bpy.types.Object:
    w, d, h = size
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(w, d, h), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)
    return _add(_mesh(bm), at, paint(colour, **look), softened(bevel, min(size)))


def lathe(outline: Points, at: Vec3, colour: str, sides: int = 0, **look: float) -> bpy.types.Object:
    """Turn an outline of (radius, height) around the upright axis. Edges sharper than 40 degrees stay sharp."""
    widest = max(r for r, _ in outline)
    sides = sides or (14 if widest < .1 else 24 if widest < .3 else 36 if widest < .8 else 60)
    bm = bmesh.new()
    rings = [[bm.verts.new((r * cos(2 * pi * i / sides), r * sin(2 * pi * i / sides), z)) for i in range(sides)] if r > 1e-4
             else [bm.verts.new((0, 0, z))] for r, z in outline]
    for low, high in zip(rings, rings[1:]):
        for i in range(sides):
            a, b, c, d = low[i % len(low)], low[(i + 1) % len(low)], high[(i + 1) % len(high)], high[i % len(high)]
            corners = list(dict.fromkeys((a, b, c, d)))
            if len(corners) > 2:
                bm.faces.new(corners)
    for ring, turned in ((rings[0], True), (rings[-1], False)):
        if len(ring) > 1:
            bm.faces.new(ring[::-1] if turned else ring)
    mesh = _mesh(bm)
    mesh.set_sharp_from_angle(angle=radians(40))
    return _add(mesh, at, paint(colour, **look))


def eased(outline: Points, r: float, steps: int = 3) -> list[tuple[float, float]]:
    """Round the inner corners of an outline."""
    points = [np.array(p, float) for p in outline]
    out = [tuple(points[0])]
    for a, b, c in zip(points, points[1:], points[2:]):
        before, after = a - b, c - b
        la, lc = np.linalg.norm(before), np.linalg.norm(after)
        cut = min(r, la * .49, lc * .49)
        p, q = b + before / la * cut, b + after / lc * cut
        out += [tuple((1 - t) ** 2 * p + 2 * t * (1 - t) * b + t * t * q) for t in np.linspace(0, 1, steps + 1)]
    return out + [tuple(points[-1])]


def cylinder(at: Vec3, radius: float, height: float, colour: str, top: float | None = None,
             bevel: float = 0.04, sides: int = 0, **look: float) -> bpy.types.Object:
    top = radius if top is None else top
    e = softened(bevel, min(height, max(radius, top) * 1.4), .12)
    if e < .006:
        outline: Points = [(radius, 0), (top, height)]
    else:
        outline = eased([(1e-5, 0), (radius, 0), (top, height), (1e-5, height)], e, 2 if e < .02 else 4)
    return lathe(outline, at, colour, sides, **look)


def disc(at: Vec3, radius: float, depth: float, colour: str, **look: float) -> bpy.types.Object:
    """A cylinder lying against a front face: `at` is the centre of its back."""
    obj = cylinder(at, radius, depth, colour, bevel=depth * .45, **look)
    obj.rotation_euler = (radians(90), 0, 0)
    return obj


def ball(at: Vec3, radius: float, colour: str, squash: float = 1, sides: int = 0, **look: float) -> bpy.types.Object:
    bm = bmesh.new()
    around = sides or (12 if radius < .06 else 20 if radius < .2 else 30 if radius < .5 else 44)
    bmesh.ops.create_uvsphere(bm, u_segments=around, v_segments=around // 2, radius=radius)
    bmesh.ops.scale(bm, vec=(1, 1, squash), verts=bm.verts)
    return _add(_mesh(bm), at, paint(colour, **look))


def soft(at: Vec3, size: Vec3, colour: str, power: float = 4, steps: int = 24, **look: float) -> bpy.types.Object:
    """A pebble between a ball (power 2) and a box (power 8 and more). `at` is the middle of its base."""
    w, d, h = (s / 2 for s in size)

    def bent(v: float) -> float:
        return copysign(abs(v) ** (2 / power), v)
    outline = [-pi / 2 + pi * i / (steps // 2) for i in range(steps // 2 + 1)]
    verts = [(w * bent(cos(b)) * bent(cos(a)), d * bent(cos(b)) * bent(sin(a)), h + h * bent(sin(b)))
             for b in outline for a in (2 * pi * i / steps for i in range(steps))]
    polygons = [(j * steps + i, j * steps + (i + 1) % steps, (j + 1) * steps + (i + 1) % steps, (j + 1) * steps + i)
                for j in range(len(outline) - 1) for i in range(steps)]
    return faces(verts, polygons, colour, at, **look)


def ring(at: Vec3, radius: float, thick: float, colour: str, front: bool = True, **look: float) -> None:
    around = 48 if radius > .6 else 36 if radius > .25 else 24
    pts = [(radius * cos(a), 0, radius * sin(a)) if front else (radius * cos(a), radius * sin(a), 0)
           for a in (2 * pi * i / around for i in range(around + 1))]
    with group(at):
        tube(pts, thick, colour, smooth=False, **look)


def curved(points: Sequence[Vec3], steps: int = 6) -> list[Vec3]:
    """A soft line through points."""
    p = [np.array(q, float) for q in points]
    p = [p[0] * 2 - p[1], *p, p[-1] * 2 - p[-2]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, steps, endpoint=False):
            out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return [*out, tuple(p[-2])]


def tube(points: Sequence[Vec3], radius: float, colour: str, smooth: bool = True, **look: float) -> bpy.types.Object:
    curve = bpy.data.curves.new("tube", "CURVE")
    curve.dimensions, curve.bevel_depth, curve.bevel_resolution = "3D", radius, 1 if radius < .03 else 2 if radius < .07 else 3
    curve.use_fill_caps = True
    points = curved(points) if smooth else points
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    spline.use_smooth = True
    for knot, point in zip(spline.points, points):
        knot.co = (*point, 1)
    if radius >= .028 and np.linalg.norm(np.subtract(points[0], points[-1])) > radius:  # round ends
        for end in (points[0], points[-1]):
            ball(end, radius * .999, colour, **look)
    return _add(curve, (0, 0, 0), paint(colour, **look))


def prism(points: Points, at: Vec3, depth: float, colour: str, flat: bool = False,
          bevel: float = 0.03, **look: float) -> bpy.types.Object:
    """Extrude an outline towards the viewer (or upwards when `flat`)."""
    bm = bmesh.new()

    def place(u: float, v: float) -> Vec3:
        return (u, v, 0) if flat else (u, 0, v)
    face = bm.faces.new([bm.verts.new(place(u, v)) for u, v in points])
    made = bmesh.ops.extrude_face_region(bm, geom=[face])["geom"]
    bmesh.ops.translate(bm, vec=(0, 0, depth) if flat else (0, -depth, 0),
                        verts=[g for g in made if isinstance(g, bmesh.types.BMVert)])
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return _add(_mesh(bm), at, paint(colour, **look), softened(bevel, depth, .07))


def rounded(w: float, h: float, r: float, steps: int = 0) -> list[tuple[float, float]]:
    """Outline of a rounded rectangle centred on the origin."""
    steps = steps or (3 if r < .05 else 5 if r < .14 else 8)
    corners = [(w / 2 - r, h / 2 - r, 0), (r - w / 2, h / 2 - r, 90),
               (r - w / 2, r - h / 2, 180), (w / 2 - r, r - h / 2, 270)]
    return [(cx + r * cos(radians(a + 90 * i / steps)), cy + r * sin(radians(a + 90 * i / steps)))
            for cx, cy, a in corners for i in range(steps + 1)]


def corner(r: float, w: float, h: float) -> float:
    """The corners of plates and screens are generous, and the same for a screen and its frame."""
    return min(max(r, min(.17, .13 * min(w, h))), w / 2.01, h / 2.01)


def slab(at: Vec3, w: float, h: float, depth: float, colour: str, r: float = 0.12,
         flat: bool = False, bevel: float = 0.03, **look: float) -> bpy.types.Object:
    """Rounded rectangle; `at` is the centre of its back face."""
    return prism(rounded(w, h, corner(r, w, h)), at, depth, colour, flat, bevel, **look)


def show(name: str, at: Vec3, w: float, h: float = 0, r: float = 0, flat: bool = False, glow: float = 0,
         rough: float = .5, cut: Points = ()) -> bpy.types.Object:
    """A picture from art/prints/ on a front face, or lying when `flat`. Without `h` it keeps its shape.
    `cut` is an outline from -.5 to .5 that leaves only a piece of it."""
    u0, v0, u1, v1, wide, high = _prints.get(name, (0, 0, 1, 1, 4, 3))
    h = h or w * high / wide
    outline = [(x * w, y * h) for x, y in cut] if cut else rounded(w, h, corner(r, w, h)) if r else [(w / 2, h / 2), (-w / 2, h / 2), (-w / 2, -h / 2), (w / 2, -h / 2)]
    mesh = bpy.data.meshes.new("part")
    order = range(len(outline)) if flat else range(len(outline) - 1, -1, -1)
    mesh.from_pydata([(x, y, 0) if flat else (x, 0, y) for x, y in outline], [], [tuple(order)])
    layer = mesh.uv_layers.new(name="print")
    for loop in mesh.loops:
        x, y = outline[loop.vertex_index]
        layer.data[loop.index].uv = (u0 + (u1 - u0) * (x / w + .5), v0 + (v1 - v0) * (.5 - y / h))
    mesh.update()
    if (mesh.polygons[0].normal.z if flat else -mesh.polygons[0].normal.y) < 0:
        mesh.flip_normals()
    return _add(mesh, at, paint("#b8b2a8", rough=rough, glow=glow, picture=True))


@lru_cache(maxsize=1)
def _font() -> bpy.types.VectorFont:
    """The site's own typeface, as a file that Blender can read."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import OverlapMode, instantiateVariableFont
    font = TTFont(Path(__file__).resolve().parent.parent / "assets" / "fonts" / "mona-sans-latin.woff2")
    font = instantiateVariableFont(font, {"wght": 640, "wdth": 108}, overlap=OverlapMode.REMOVE)
    font.flavor = None
    file = Path(tempfile.mkdtemp()) / "mona-sans.ttf"
    font.save(file)
    return bpy.data.fonts.load(str(file))


def text(words: str, at: Vec3, height: float, colour: str, flat: bool = False, side: str = "CENTER",
         depth: float = .02, **look: float) -> bpy.types.Object:
    """Raised letters on a front face, or on a top face when `flat`."""
    curve = bpy.data.curves.new("text", "FONT")
    curve.body, curve.font, curve.size, curve.align_x, curve.align_y = words, _font(), height, side, "CENTER"
    curve.extrude, curve.resolution_u, curve.space_character = depth, 2, 1
    obj = _add(curve, at, paint(colour, **look))
    obj.rotation_euler = (0 if flat else radians(90), 0, 0)
    return obj


def smoothed(points: Points, r: float, steps: int = 5) -> list[tuple[float, float]]:
    """The same outline with every corner drawn as a soft curve, which starts `r` before it."""
    out = []
    for i, (x, y) in enumerate(points):
        ends = []
        for u, v in (points[i - 1], points[(i + 1) % len(points)]):
            k = min(.5, r / max(1e-6, ((u - x) ** 2 + (v - y) ** 2) ** .5))
            ends.append((x + (u - x) * k, y + (v - y) * k))
        (ax, ay), (bx, by) = ends
        for j in range(steps + 1):
            t = j / steps
            out.append(((1 - t) ** 2 * ax + 2 * t * (1 - t) * x + t * t * bx, (1 - t) ** 2 * ay + 2 * t * (1 - t) * y + t * t * by))
    return out


CHECK: Points = smoothed([(-.5, .02), (-.33, .19), (-.12, -.02), (.35, .45), (.52, .28), (-.12, -.36)], .11, 4)
HEART: Points = [(.031 * 16 * sin(a) ** 3, .031 * (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a)) + .04)
                 for a in (2 * pi * i / 44 for i in range(44))]
SHIELD: Points = smoothed([(0, .6), (.5, .44), (.5, -.1), (0, -.64), (-.5, -.1), (-.5, .44)], .22, 8)


def scaled(points: Points, k: float) -> list[tuple[float, float]]:
    return [(u * k, v * k) for u, v in points]


def gear(teeth: int, radius: float, deep: float) -> list[tuple[float, float]]:
    """Outline of a gear wheel with sloped teeth."""
    out = []
    for i in range(teeth):
        for share, r in ((.0, radius - deep), (.22, radius - deep), (.34, radius), (.66, radius), (.78, radius - deep)):
            a = 2 * pi * (i + share) / teeth
            out.append((r * cos(a), r * sin(a)))
    return out
