"""Export the stack's scenes for the live 3D film on the home page.

Each layer becomes one small file in assets/film/: one mesh whose vertices know
which part they belong to, the parts with their places, and the soft light that
Blender computes beforehand (sky, plus sun light that bounces off other things).
The page adds the direct sun and its shadows itself. The light that falls on a
plate is a picture, because shades of things standing on it need sharp detail.

    uv run --no-project --python 3.11 --with bpy==4.5.18 --with pillow --with fonttools --with brotli --with skia-pathops --with scikit-image python -m art.export [layer ...]

File: gzip of [length of head: uint32][head: JSON][vertices][triangles], see pack().
"""
from __future__ import annotations

import argparse
import gzip
import json
import logging
import struct
from collections import defaultdict
from dataclasses import dataclass
from math import radians
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix
from PIL import Image, ImageFilter

from art import kit
from art.kit import rgba
from art.plates import NAMES, scene_of
from art.things import TOP

LOG = logging.getLogger(__name__)
OUT = Path(__file__).resolve().parent.parent / "assets" / "film"
LONGEST = .75  # longest edge of a triangle, so that light has somewhere to change
EVEN = 3.0  # the same for the plates, whose top has its light in a picture of its own
GROUND = 11.5  # side of a plate's surface
SMALL = .17  # pieces with a smaller radius are left out when the whole stack is seen from afar
BRIGHTEST = 1.6  # light of this strength is stored as 255
Y_UP = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))


@dataclass
class Shape:
    """Triangles of one part, in the part's own space."""
    at: np.ndarray  # n x 3
    data: np.ndarray  # n x 5, normal and place in the picture
    look: np.ndarray  # n, index into the list of materials
    faces: np.ndarray  # m x 3
    small: np.ndarray  # m, belongs to a small piece

    @property
    def normal(self) -> np.ndarray:
        return self.data[:, :3]


def owner_of(obj: bpy.types.Object) -> bpy.types.Object | None:
    while obj is not None and "part" not in obj:
        obj = obj.parent
    return obj


def path_of(obj: bpy.types.Object | None) -> str:
    names: list[str] = []
    while obj is not None:
        if "part" in obj:
            names.insert(0, obj["part"])
        obj = obj.parent
    return "/".join(names)


def is_loose(obj: bpy.types.Object | None) -> bool:
    while obj is not None:
        if obj.get("loose"):
            return True
        obj = obj.parent
    return False


def split_long(at: np.ndarray, data: np.ndarray, faces: np.ndarray, most: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Halve every edge that is too long. Both sides of an edge get the same new point."""
    while True:
        edges = np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1)
        length = np.linalg.norm(at[edges[:, 0]] - at[edges[:, 1]], axis=1)
        length = length.reshape(-1, 3)
        longest = length.argmax(axis=1)
        cut = np.zeros(len(faces) * 3, bool)
        cut[np.arange(len(faces)) * 3 + longest] = length.max(axis=1) > most
        if not cut.any():
            return at, data, faces
        chosen, back = np.unique(edges, axis=0, return_inverse=True)
        back = back.reshape(-1)
        is_cut = np.zeros(len(chosen), bool)
        is_cut[back[cut]] = True
        middle = np.full(len(chosen), -1)
        middle[is_cut] = len(at) + np.arange(is_cut.sum())
        a, b = chosen[is_cut].T
        at = np.vstack((at, (at[a] + at[b]) / 2))
        between = (data[a] + data[b]) / 2
        between[:, :3] /= np.maximum(np.linalg.norm(between[:, :3], axis=1, keepdims=True), 1e-9)
        data = np.vstack((data, between))
        faces = cut_faces(faces, middle[back].reshape(-1, 3))


def cut_faces(faces: np.ndarray, mid: np.ndarray) -> np.ndarray:
    """Replace each triangle by the ones its new edge points make."""
    made = []
    for (a, b, c), (ab, bc, ca) in zip(faces.tolist(), mid.tolist()):
        corners, points = [a, b, c], [ab, bc, ca]
        count = sum(p >= 0 for p in points)
        while count in (1, 2) and not (points[0] >= 0 and (count == 1 or points[1] >= 0)):
            corners, points = corners[1:] + corners[:1], points[1:] + points[:1]
        (p, q, r), (pq, qr, rp) = corners, points
        if count == 0:
            made.append((p, q, r))
        elif count == 1:
            made += [(p, pq, r), (pq, q, r)]
        elif count == 2:
            made += [(pq, q, qr), (p, pq, qr), (p, qr, r)]
        else:
            made += [(p, pq, rp), (pq, q, qr), (rp, qr, r), (pq, qr, rp)]
    return np.array(made)


def read_shapes(looks: list[str], bare: bool) -> tuple[list[bpy.types.Object | None], list[Shape]]:
    """Gather all triangles by the part that owns them."""
    graph = bpy.context.evaluated_depsgraph_get()
    found: dict[str, list[tuple]] = defaultdict(list)
    owners: dict[str, bpy.types.Object | None] = {"": None}
    for obj in bpy.context.scene.objects:
        if "part" in obj:
            owners.setdefault(path_of(obj), obj)
        if obj.type not in ("MESH", "CURVE", "FONT"):
            continue
        owner, shape = owner_of(obj), obj.evaluated_get(graph)
        mesh = shape.to_mesh()
        mesh.calc_loop_triangles()
        name = obj.data.materials[0].name
        if name not in looks:
            looks.append(name)
        move = Y_UP @ (owner.matrix_world.inverted() if owner else Matrix()) @ obj.matrix_world
        at = np.array([v.co for v in mesh.vertices]) @ np.array(move.to_3x3()).T + np.array(move.translation)
        turn = np.array(move.to_3x3().inverted().transposed())
        loops = np.array([t.loops for t in mesh.loop_triangles]).reshape(-1)
        points = np.array([lo.vertex_index for lo in mesh.loops])[loops]
        normals = np.array([n.vector for n in mesh.corner_normals])[loops] @ turn.T
        normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-9)
        uv = np.array([d.uv for d in mesh.uv_layers["print"].data])[loops] if "print" in mesh.uv_layers else np.zeros((len(loops), 2))
        if move.determinant() < 0:
            LOG.warning("mirrored part %s", path_of(owner))
        size = max(obj.dimensions) / 2 * (owner.matrix_world.to_scale()[0] if owner else 1)
        found[path_of(owner)].append((at[points], np.hstack((normals, uv)), looks.index(name), size < SMALL))
        shape.to_mesh_clear()
    return [owners[k] for k in owners], [weld(found.get(k, []), LONGEST if k and not bare else EVEN) for k in owners]


def weld(pieces: list[tuple], most: float) -> Shape:
    """Join pieces, share equal corners and cut long triangles."""
    if not pieces:
        return Shape(np.zeros((0, 3)), np.zeros((0, 5)), np.zeros(0, int), np.zeros((0, 3), int), np.zeros(0, bool))
    ats, datas, looks, faces, small, count = [], [], [], [], [], 0
    for at, data, look, is_small in pieces:
        key = np.round(np.hstack((at * 2000, data * (60, 60, 60, 4000, 4000)))).astype(np.int64)
        _, first, back = np.unique(key, axis=0, return_index=True, return_inverse=True)
        corners = back.reshape(-1, 3)
        corners = corners[(corners != np.roll(corners, 1, axis=1)).all(axis=1)]  # slivers crash Blender
        a, d, f = split_long(at[first], data[first], corners, most)
        ats.append(a), datas.append(d), looks.append(np.full(len(a), look)), faces.append(f + count), small.append(np.full(len(f), is_small))
        count += len(a)
    return Shape(np.vstack(ats), np.vstack(datas), np.hstack(looks), np.vstack(faces), np.hstack(small))


# -------------------------------------------------------------------- light

def studio(samples: int) -> bpy.types.Scene:
    """An empty scene with the sun that film/src/look.js has, and a faint one from the other side."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.world = bpy.data.worlds.new("sky")
    scene.world.use_nodes = True
    for energy, angle, turn in ((2.8, 14, (44, 0, -38)), (.55, 40, (62, 0, 75))):
        sun = bpy.data.lights.new("sun", "SUN")
        sun.energy, sun.angle = energy, radians(angle)
        obj = bpy.data.objects.new("sun", sun)
        obj.rotation_euler = tuple(radians(a) for a in turn)
        scene.collection.objects.link(obj)
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    return scene


def sky() -> None:
    """Brighter above than at the horizon, dim and warm from below."""
    world = bpy.context.scene.world
    tree = world.node_tree
    tree.nodes.clear()
    where, split = tree.nodes.new("ShaderNodeTexCoord"), tree.nodes.new("ShaderNodeSeparateXYZ")
    ramp, out = tree.nodes.new("ShaderNodeValToRGB"), tree.nodes.new("ShaderNodeOutputWorld")
    glow, half = tree.nodes.new("ShaderNodeBackground"), tree.nodes.new("ShaderNodeMapRange")
    half.inputs["From Min"].default_value = -1
    stops = ramp.color_ramp.elements
    stops[0].position, stops[0].color = .25, (.40, .38, .36, 1)
    stops[1].position, stops[1].color = 1, (1.02, 1.08, 1.18, 1)
    middle = stops.new(.55)
    middle.color = (.80, .82, .86, 1)
    tree.links.new(where.outputs["Generated"], split.inputs[0])
    tree.links.new(split.outputs["Z"], half.inputs["Value"])
    tree.links.new(half.outputs["Result"], ramp.inputs[0])
    tree.links.new(ramp.outputs[0], glow.inputs[0])
    tree.links.new(glow.outputs[0], out.inputs[0])


def bake(obj: bpy.types.Object, target: str, read) -> np.ndarray:
    """Sky light, plus the sun's light after its first bounce."""
    suns = [o for o in bpy.context.scene.objects if o.type == "LIGHT"]
    background = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == "BACKGROUND")
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    total: np.ndarray | float = 0.0
    for sun, passes in ((False, {"DIRECT", "INDIRECT"}), (True, {"INDIRECT"})):
        for lamp in suns:
            lamp.hide_render = not sun
        background.inputs[1].default_value = 0 if sun else 1
        bpy.ops.object.bake(type="DIFFUSE", pass_filter=passes, target=target, margin=4)
        total = total + read()
    return total


def to_mesh(shapes: list[Shape], places: list[Matrix], looks: list[str], name: str) -> bpy.types.Object:
    """One mesh in the world's place, to be lit in a single run."""
    back = np.array(Y_UP.inverted().to_3x3())
    ats, normals, faces, mats, count = [], [], [], [], 0
    for shape, place in zip(shapes, places):
        move = np.array(place.to_3x3())
        ats.append(shape.at @ back.T @ move.T + np.array(place.translation))
        n = shape.normal @ back.T @ np.linalg.inv(move)
        normals.append(n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9))
        faces.append(shape.faces + count)
        mats.append(shape.look[shape.faces[:, 0]] if len(shape.faces) else np.zeros(0, int))
        count += len(shape.at)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(np.vstack(ats).tolist(), [], np.vstack(faces).tolist())
    for look in looks:
        mesh.materials.append(bpy.data.materials[look])
    mesh.polygons.foreach_set("material_index", np.hstack(mats).astype(np.int32))
    mesh.shade_smooth()
    mesh.normals_split_custom_set_from_vertices(np.vstack(normals).tolist())
    mesh.color_attributes.new("light", "FLOAT_COLOR", "POINT")
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def vertex_light(obj: bpy.types.Object) -> np.ndarray:
    def read() -> np.ndarray:
        colour = np.zeros(len(obj.data.vertices) * 4, np.float32)
        obj.data.color_attributes["light"].data.foreach_get("color", colour)
        return colour.reshape(-1, 4)[:, :3].copy()
    light = bake(obj, "VERTEX_COLORS", read)
    faces = np.array([p.vertices[:] for p in obj.data.polygons])
    return even(fill_hidden(light, faces), faces, np.array([v.normal[:] for v in obj.data.vertices]))


def even(light: np.ndarray, faces: np.ndarray, normals: np.ndarray, rounds: int = 3) -> np.ndarray:
    """Takes the grain of few samples out: neighbours that face the same way share their light."""
    edges = np.vstack((faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]))
    edges = np.vstack((edges, edges[:, ::-1]))
    edges = edges[(normals[edges[:, 0]] * normals[edges[:, 1]]).sum(1) > .8]
    for _ in range(rounds):
        total, count = light.copy(), np.ones(len(light))
        np.add.at(total, edges[:, 0], light[edges[:, 1]])
        np.add.at(count, edges[:, 0], 1)
        light = total / count[:, None]
    return light


def fill_hidden(light: np.ndarray, faces: np.ndarray) -> np.ndarray:
    """Corners stuck inside other things are black. They take the light of their neighbours."""
    dark = light.max(axis=1) < .05
    edges = np.vstack((faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]))
    edges = np.vstack((edges, edges[:, ::-1]))
    for _ in range(12):
        use = edges[dark[edges[:, 0]] & ~dark[edges[:, 1]]]
        if not len(use):
            break
        total, count = np.zeros_like(light), np.zeros(len(light))
        np.add.at(total, use[:, 0], light[use[:, 1]])
        np.add.at(count, use[:, 0], 1)
        found = count > 0
        light[found] = total[found] / count[found, None] * .72
        dark &= ~found
    light[dark] = .5  # both ends of a short rod are hidden
    return light


def ground_light(size: int = 512) -> Image.Image:
    """The light on a plate's surface as a picture."""
    bpy.ops.mesh.primitive_plane_add(size=GROUND, location=(0, 0, TOP + .002))
    plane = bpy.context.object
    mat = bpy.data.materials.new("ground")
    mat.use_nodes = True
    node = mat.node_tree.nodes.new("ShaderNodeTexImage")
    node.image = bpy.data.images.new("ground", size, size, float_buffer=True)
    mat.node_tree.nodes.active = node
    plane.data.materials.append(mat)

    def read() -> np.ndarray:
        pixels = np.zeros(size * size * 4, np.float32)
        node.image.pixels.foreach_get(pixels)
        return pixels.reshape(size, size, 4)[::-1, :, :3].copy()
    light = bake(plane, "IMAGE_TEXTURES", read)
    bpy.data.objects.remove(plane)
    return Image.fromarray(store(light)).filter(ImageFilter.GaussianBlur(1.1))


def store(light: np.ndarray) -> np.ndarray:
    return np.round(np.sqrt(np.clip(light / BRIGHTEST, 0, 1)) * 255).astype(np.uint8)


# --------------------------------------------------------------------- file

def planes(values: np.ndarray, size: int) -> bytes:
    """Each column as differences, low bytes first, so that gzip finds more to share."""
    out = b""
    for column in values.T.astype(np.int64):
        step = np.diff(column, prepend=0) & (256 ** size - 1)
        for byte in range(size):
            out += ((step >> (8 * byte)) & 255).astype(np.uint8).tobytes()
    return out


def number_by_use(faces: np.ndarray, count: int) -> tuple[np.ndarray, np.ndarray]:
    """Order vertices by first use. Returns the order and the renumbered triangles."""
    flat = faces.reshape(-1)
    _, first = np.unique(flat, return_index=True)
    order = flat[np.sort(first)]
    new = np.zeros(count, np.int64)
    new[order] = np.arange(len(order))
    return order, new[flat]


def pack(parts: list[dict], shapes: list[Shape], lights: list[np.ndarray], looks: list[str]) -> bytes:
    """Vertices: place (int16 x 3), part (uint16), normal (int8 x 3), look (uint8), light (uint8 x 3), place in the picture (uint16 x 2).
    Triangles: how far each corner lies behind the next new vertex, 3 bytes. Solid ones first, then glass, and small pieces last in each."""
    node = np.hstack([np.full(len(s.at), i) for i, s in enumerate(shapes)])
    at, data = np.vstack([s.at for s in shapes]), np.vstack([s.data for s in shapes])
    look, light = np.hstack([s.look for s in shapes]), np.vstack(lights)
    starts = np.cumsum([0] + [len(s.at) for s in shapes[:-1]])
    faces = np.vstack([s.faces + a for s, a in zip(shapes, starts)])
    clear = np.array([float(name.split("-")[4]) > 0 for name in looks])[look[faces[:, 0]]]
    small = np.hstack([s.small for s in shapes])
    faces = np.vstack([faces[clear == c][np.argsort(small[clear == c], kind="stable")] for c in (False, True)])
    order, flat = number_by_use(faces, len(at))
    following = np.concatenate(([0], np.maximum.accumulate(flat)[:-1] + 1))  # the next new vertex
    unit = float(np.abs(at).max()) / 32767
    head = {"unit": unit, "plate": len(shapes[0].faces) * 3, "vertices": len(order), "corners": len(flat), "solid": int((~clear).sum() * 3),
            "far": [int((~small & (clear == c)).sum() * 3) for c in (False, True)],
            "bright": BRIGHTEST, "looks": [look_values(name) for name in looks], "parts": parts}
    text = json.dumps(head, separators=(",", ":")).encode()
    body = planes(np.round(at[order] / unit), 2) + planes(node[order, None], 2)
    body += planes(np.round(data[order, :3] * 127), 1) + planes(look[order, None], 1) + planes(store(light[order]), 1)
    body += planes(np.round(np.clip(data[order, 3:], 0, 1) * 65535), 2)
    back = following - flat
    body += b"".join(((back >> (8 * b)) & 255).astype(np.uint8).tobytes() for b in range(3))
    return gzip.compress(struct.pack("<I", len(text)) + text + body, 9, mtime=0)


def look_values(name: str) -> list[float]:
    """Colour, roughness, metal, glow, glass, picture, and two free ones. See kit.paint()."""
    colour, *rest = name.split("-")
    return [round(c, 4) for c in rgba(colour)[:3]] + [float(v) for v in rest]


def describe(owners: list, names: list[str], shapes: list[Shape]) -> list[dict]:
    """Name, parent, place, turn, scale and size of every part."""
    rows = []
    for obj, name, shape in zip(owners, names, shapes):
        parent = name.rpartition("/")[0]
        up = owner_of(obj.parent) if obj is not None else None
        local = (up.matrix_world.inverted() if up else Matrix()) @ (obj.matrix_world if obj else Matrix())
        place, turn, scale = (Y_UP @ local @ Y_UP.inverted()).decompose()
        row = {"name": name, "up": names.index(parent) if name else -1, "at": [round(v, 4) for v in place],
               "turn": [round(turn[i], 5) for i in (1, 2, 3, 0)], "scale": round(scale[0], 4)}
        if len(shape.at):
            row["box"] = [[round(float(v), 3) for v in shape.at.min(axis=0)], [round(float(v), 3) for v in shape.at.max(axis=0)]]
        rows.append(row)
    return rows


def export(name: str, samples: int, out: Path) -> None:
    kit._material.cache_clear()
    kit._font.cache_clear()
    kit.use_prints(name)
    scene = studio(samples)
    scene_of(name)()
    bpy.context.view_layer.update()
    looks: list[str] = []
    owners, shapes = read_shapes(looks, name == "plates")
    names = [path_of(o) for o in owners]
    parts = describe(owners, names, shapes)
    places = [o.matrix_world.copy() if o else Matrix() for o in owners]
    loose = [is_loose(o) for o in owners]
    for obj in list(scene.objects):
        if obj.type in ("MESH", "CURVE", "FONT"):
            bpy.data.objects.remove(obj)
    sky()
    scene.cycles.use_denoising = False
    lights: list[np.ndarray] = [np.zeros((0, 3))] * len(shapes)
    ground = None
    for free in (False, True):
        chosen = [i for i, is_free in enumerate(loose) if is_free == free and len(shapes[i].at)]
        if not chosen:
            continue
        joined = to_mesh([shapes[i] for i in chosen], [places[i] for i in chosen], looks, "joined")
        light = vertex_light(joined)
        if not free:
            ground = ground_light()
        for i, piece in zip(chosen, np.split(light, np.cumsum([len(shapes[i].at) for i in chosen])[:-1])):
            # Things that stand at the rim must not leave a stain on the plate when they are gone.
            lights[i] = piece if owners[i] else np.maximum(piece, np.median(piece, axis=0) * .85)
        bpy.data.objects.remove(joined)
    out.mkdir(parents=True, exist_ok=True)
    file = out / f"{name}.bin"
    file.write_bytes(pack(parts, shapes, lights, looks))
    ground.save(out / f"{name}.webp", quality=82, method=6)
    LOG.info("%s: %d parts, %d triangles, %d vertices, %d + %d kB", name, len(parts), sum(len(s.faces) for s in shapes),
             sum(len(s.at) for s in shapes), file.stat().st_size // 1024, (out / f"{name}.webp").stat().st_size // 1024)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("layers", nargs="*", help="layers to export, all by default")
    parser.add_argument("--samples", type=int, default=96)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    unknown = set(args.layers) - set(NAMES)
    if unknown:
        parser.error(f"unknown layer: {', '.join(sorted(unknown))}")
    for name in args.layers or NAMES:
        export(name, args.samples, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
