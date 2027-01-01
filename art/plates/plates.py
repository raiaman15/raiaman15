"""All plates without their things, side by side: what the page shows while the things on them are still on their way."""
from __future__ import annotations

from art.kit import part
from art.things import plate

# name: (words on its side, number, colour of the slab, colour of its surface)
LOOKS = {
    "foundations": ("Foundations", "1", "#7c8ad6", "#97a4e6"),
    "workshop": ("Workshop", "2", "#ee9079", "#f9b9a1"),
    "intelligence": ("Intelligence", "3", "#6a9be6", "#a3c6f7"),
    "data": ("Data and tools", "4", "#58b98c", "#a6debc"),
    "interface": ("Interface", "5", "#f2b455", "#fbdc9f"),
    "live": ("Live", "6", "#52b9c4", "#a5dfe2"),
    "products": ("Finished products", "", "#fdf3e2", "#fff8ec"),
}
ASIDE = 16  # from one to the next


def base(name: str) -> None:
    plate(*LOOKS[name])


def scene() -> None:
    for i, name in enumerate(n for n in LOOKS if n != "products"):
        with part(name, (i * ASIDE, 0, 0)):
            base(name)
