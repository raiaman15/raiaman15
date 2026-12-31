"""Render the plates of the stack as pictures while modelling, and list them for the film.

The plates themselves are in art/plates/, one file each. The pictures on the
site come from the film, see film/pictures.cjs.
Needs Blender's Python package, which the site itself does not need:

    uv run --no-project --python 3.11 --with bpy==4.5.18 --with pillow --with fonttools --with brotli --with skia-pathops python -m art.stack
    uv run ... python -m art.stack --draft data     # one plate, small and quick
"""
from __future__ import annotations

import argparse
import importlib
import logging
import tempfile
from collections.abc import Callable
from math import cos, pi, radians, sin
from pathlib import Path

import bpy
from PIL import Image

from art import kit
from art.kit import rgba
from art.things import TOP  # noqa: F401  (art/export.py takes it from here)

LOG = logging.getLogger(__name__)
OUT = Path(tempfile.gettempdir()) / "plates"
VIEW_W, VIEW_H = 18.4, 14.4  # what the camera sees, in Blender units
NAMES = ("maker", "foundations", "workshop", "intelligence", "data", "interface", "live", "products")


def scene_of(name: str) -> Callable[[], None]:
    return importlib.import_module(f"art.plates.{name}").scene


LAYERS: dict[str, Callable[[], None]] = {name: lambda name=name: scene_of(name)() for name in NAMES}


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
    kit.material.cache_clear()
    kit._font.cache_clear()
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
    parser.add_argument("--samples", type=int)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    unknown = set(args.layers) - set(LAYERS)
    if unknown:
        parser.error(f"unknown layer: {', '.join(sorted(unknown))}")
    for name in args.layers or NAMES:
        render_layer(name, 900 if args.draft else 1280, args.samples or (24 if args.draft else 128), args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
