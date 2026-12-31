"""Draw the materials of the film (wood, linen, marble, ...) as one picture: assets/film/surfaces.webp.

Eight square layers from top to bottom, 512 pixels each, in the order of `kit.SURFACES`.
Each repeats in both directions, and wood grain runs upwards. The film multiplies a flat
colour by the picture times two, so a layer's mean is one half.

    uv run --no-project --with numpy --with pillow python -m art.surfaces
"""
from __future__ import annotations

import logging
from pathlib import Path

import numpy as np
from PIL import Image

LOG = logging.getLogger(__name__)
OUT = Path(__file__).resolve().parent.parent / "assets" / "film" / "surfaces.webp"
N = 512


def noise(wide: float, high: float, seed: int, rough: float = 0) -> np.ndarray:
    """Soft noise that repeats. `wide` and `high`: size of its spots as a share of the tile."""
    spectrum = np.fft.fft2(np.random.default_rng(seed).standard_normal((N, N)))
    freq = np.fft.fftfreq(N) * N
    kx, ky = np.meshgrid(freq * wide, freq * high)
    r2 = kx ** 2 + ky ** 2
    keep = np.exp(-r2 * 2.2) if not rough else (1 + r2 * 4) ** (-1 / rough)
    keep[0, 0] = 0
    out = np.fft.ifft2(spectrum * keep).real
    return out / out.std()


def grid() -> tuple[np.ndarray, np.ndarray]:
    at = (np.arange(N) + .5) / N
    return np.meshgrid(at, at)


def bend(field: np.ndarray, dx: np.ndarray, dy: np.ndarray) -> np.ndarray:
    """Read a repeating field at places moved by dx, dy (shares of the tile)."""
    x, y = grid()
    return field[((y + dy) * N).astype(int) % N, ((x + dx) * N).astype(int) % N]


def tint(grey: np.ndarray, power: tuple[float, float, float] = (1, 1, 1)) -> np.ndarray:
    """Give a channel more contrast than another, so that darks turn warm or cool."""
    return np.stack([np.clip(grey, .02, None) ** p for p in power], -1)


def wood() -> np.ndarray:
    x, _ = grid()
    wave = .035 * noise(.25, .8, 1) + .012 * noise(.08, .5, 2)
    rings = ((x + wave) * 9) % 1
    ring = rings ** 2.4 * (1 - np.clip((rings - .86) / .14, 0, 1))
    fibre = noise(.004, .12, 4)
    grey = 1 - .3 * (ring - .27) + .045 * fibre + .03 * noise(.02, .5, 5) - .07 * np.clip(noise(.003, .03, 6) - 1.6, 0, 1.4)
    return tint(grey, (.8, 1, 1.25))


def linen() -> np.ndarray:
    x, y = grid()
    count = 64
    weft = np.sin(2 * np.pi * count * (y + .0012 * noise(.05, .01, 11)))
    warp = np.sin(2 * np.pi * count * (x + .0012 * noise(.01, .05, 12)))
    over = np.sign(np.sin(np.pi * count * x * 2) * np.sin(np.pi * count * y * 2))
    thread = np.where(over > 0, weft, warp)
    return tint(1 + .1 * thread + .035 * noise(.01, .15, 13) + .035 * noise(.15, .01, 14), (.96, 1, 1.05))


def marble() -> np.ndarray:
    x, y = grid()
    dx, small = .13 * noise(.3, .3, 21), noise(.05, .05, 22, .9)
    grey = 1 + .03 * noise(.2, .2, 23)
    for a, b, seed, depth, wide in ((1, 1, 24, .30, .010), (2, 1, 25, .20, .008), (1, 2, 26, .16, .007), (2, 3, 27, .10, .006)):
        far = np.abs((a * x + b * y + dx * (1 + .2 * seed % 1) + .02 * small + seed * .137 + .5) % 1 - .5)
        strong = np.clip(.5 + .5 * noise(.14, .14, seed + 10), .05, 1.4)
        grey -= depth * strong * (np.exp(-(far / wide) ** 1.2) + .3 * np.exp(-(far / (wide * 9)) ** 1.4))
    return tint(grey)


def slate() -> np.ndarray:
    layers = noise(.3, .07, 31, .8)
    split = np.clip(np.gradient(layers, axis=0) * 9, -1, 1)
    broad = noise(.35, .2, 34, .9)
    return tint(1 + .035 * split + .05 * layers + .05 * broad + .022 * noise(.005, .005, 33), (1.05, 1, .95))


def terrazzo() -> np.ndarray:
    rng = np.random.default_rng(41)
    out = np.ones((N, N, 3)) * 1.04 + .02 * noise(.003, .003, 42)[..., None]
    tones = np.array([[1.12, 1.1, 1.06], [.92, .74, .62], [.7, .74, .72], [1.0, .86, .62], [.6, .58, .56]])
    x, y = grid()
    for size, count in ((.022, 90), (.013, 220), (.007, 420)):
        for cx, cy in rng.random((count, 2)):
            dx, dy = (x - cx + .5) % 1 - .5, (y - cy + .5) % 1 - .5
            near = (np.abs(dx) < size * 1.5) & (np.abs(dy) < size * 1.5)
            angle = np.arctan2(dy[near], dx[near])
            edge = size * (.85 + .1 * np.cos(2 * angle + rng.uniform(0, 6)) + .07 * np.cos(3 * angle + rng.uniform(0, 6)))
            spot = np.zeros((N, N), bool)
            spot[near] = np.hypot(dx[near], dy[near]) < edge
            out[spot] = tones[rng.integers(5)] * rng.uniform(.95, 1.04)
    return out


def brushed() -> np.ndarray:
    return tint(1 + .055 * noise(.002, .5, 51) + .03 * noise(.006, .9, 52))


def grain() -> np.ndarray:
    return tint(1 + .035 * noise(.004, .004, 61) + .02 * noise(.02, .02, 62) + .015 * noise(.3, .3, 63))


def leather() -> np.ndarray:
    cells = noise(.014, .014, 71)
    fold = np.exp(-np.abs(cells) * 3.5)
    return tint(1.05 - .22 * fold + .03 * noise(.2, .2, 72), (.92, 1, 1.08))


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    layers = [make() for make in (wood, linen, marble, slate, terrazzo, brushed, grain, leather)]
    even = [layer / layer.mean((0, 1)) for layer in layers]
    picture = np.clip(np.vstack(even) / 2, 0, 1)
    Image.fromarray(np.round(picture * 255).astype(np.uint8)).save(OUT, quality=88, method=6)
    LOG.info("%s: %d kB", OUT.name, OUT.stat().st_size // 1024)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
