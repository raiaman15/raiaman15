"""One file for each plate of the stack, from the ground up, and the maker's own plate."""
from __future__ import annotations

import importlib
from collections.abc import Callable

NAMES = ("maker", "foundations", "workshop", "intelligence", "data", "interface", "live", "products")


def scene_of(name: str) -> Callable[[], None]:
    return importlib.import_module(f"art.plates.{name}").scene
