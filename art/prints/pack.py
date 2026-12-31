"""Put the pictures of each plate on one sheet: assets/film/<plate>-prints.webp, and note their places in atlas.json."""
from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

from PIL import Image

LOG = logging.getLogger(__name__)
HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "assets" / "film"
WIDE, GAP = 1024, 6


def place(pictures: dict[str, Image.Image], wide: int) -> tuple[dict[str, tuple[int, int]], int]:
    """Rows of pictures, the tallest first."""
    places, x, y, row = {}, 0, 0, 0
    for name, im in sorted(pictures.items(), key=lambda item: (-item[1].height, item[0])):
        w, h = im.width + 2 * GAP, im.height + 2 * GAP
        if x + w > wide:
            x, y, row = 0, y + row, 0
        places[name] = (x + GAP, y + GAP)
        x, row = x + w, max(row, h)
    return places, y + row


def sheet(folder: Path) -> dict[str, list[float]]:
    pictures = {f.stem: Image.open(f).convert("RGB") for f in folder.glob("*.png")}
    wide = max(WIDE, max(im.width for im in pictures.values()) + 2 * GAP)
    places, high = place(pictures, wide)
    high = -(-high // 4) * 4
    out = Image.new("RGB", (wide, high), "#808080")
    for name, im in pictures.items():
        x, y = places[name]
        out.paste(im.resize((im.width + 2 * GAP, im.height + 2 * GAP)), (x - GAP, y - GAP))  # the edge goes on, so that nothing bleeds in
        out.paste(im, (x, y))
    file = OUT / f"{folder.name}-prints.webp"
    out.save(file, quality=84, method=6)
    LOG.info("%s: %d x %d, %d kB", file.name, wide, high, file.stat().st_size // 1024)
    return {name: [round(v, 5) for v in (x / wide, y / high, (x + pictures[name].width) / wide, (y + pictures[name].height) / high)]
            + [pictures[name].width, pictures[name].height] for name, (x, y) in sorted(places.items())}


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    atlas = HERE / "atlas.json"
    found = json.loads(atlas.read_text()) if atlas.exists() else {}
    found |= {folder.name: sheet(folder) for folder in sorted(Path(sys.argv[1]).iterdir())}
    rows = [f' "{plate}": {{\n' + ",\n".join(f'  "{name}": {json.dumps(at)}' for name, at in found[plate].items()) + "\n }" for plate in sorted(found)]
    atlas.write_text("{\n" + ",\n".join(rows) + "\n}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
