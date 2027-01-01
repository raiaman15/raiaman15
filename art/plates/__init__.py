"""One file for each plate of the stack, from the ground up, the desk beside it, and the bare plates."""
from __future__ import annotations

import importlib
from collections.abc import Callable

NAMES = ("plates", "maker", "foundations", "workshop", "intelligence", "data", "interface", "live", "products")


def scene_of(name: str) -> Callable[[], None]:
    return importlib.import_module(f"art.plates.{name}").scene
