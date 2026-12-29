"""The drawing kit: a 72x16 picture as float RGB, with gradients, glows, soft shadows and pixel sprites."""
import json, math, os, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

W, H, FPS = 72, 16, 25
Y, X = np.mgrid[0:H, 0:W].astype(float)
OUT = Path(__file__).resolve().parent.parent / "src" / "animations"


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def ramp(t, *stops):
    """Colors along stops of (position, "#RRGGBB"), for an array of positions."""
    pos = [p for p, _ in stops]
    cols = np.array([rgb(c) for _, c in stops])
    return np.stack([np.interp(t, pos, cols[:, i]) for i in range(3)], -1)


def vertical(*stops):
    return ramp(Y / (H - 1), *stops)


def blend(img, color, alpha):
    """Paints a color over the picture where alpha (0 to 1, one number per pixel) says so."""
    a = np.clip(alpha, 0, 1)[..., None]
    c = rgb(color) if isinstance(color, str) else color
    img[:] = img * (1 - a) + c * a


def glow(img, x, y, r, color, power=1.0):
    """Adds light, brightest at x, y and gone at distance r."""
    d = np.hypot(X - x, Y - y)
    img += rgb(color) * (np.clip(1 - d / r, 0, 1) ** 2 * power)[..., None]


def disc(x, y, r):
    """The alpha of a disc with a soft edge."""
    return np.clip(r - np.hypot(X - x, Y - y) + 0.5, 0, 1)


def quiet(img, start=16, level=0.45, full=26):
    """Dims the picture under the words, so that they stand out."""
    t = np.clip((X - start) / (full - start), 0, 1)
    img *= (1 - t * (1 - level))[..., None]


def sprite(img, rows, colors, x=0, y=0, shadow=0.55, light=None):
    """Pixel art from text rows, with a drop shadow. `light`: (top, bottom) brightness over its height."""
    cells = [(x + i, y + j, ch, j) for j, row in enumerate(rows) for i, ch in enumerate(row) if ch != "."]
    solid = {(i, j) for i, j, _, _ in cells}
    for i, j, _, _ in cells:
        if (i + 1, j + 1) not in solid and 0 <= i + 1 < W and 0 <= j + 1 < H:
            img[j + 1, i + 1] *= 1 - shadow
    for i, j, ch, row in cells:
        if 0 <= i < W and 0 <= j < H:
            k = 1 if light is None else light[0] + (light[1] - light[0]) * row / max(1, len(rows) - 1)
            img[j, i] = rgb(colors[ch]) * k


def save(name, frames, still):
    """Packs the frames, and names one of them "still" for the Simple style, with the firmware's own encoder. FIRMWARE names a copy of busy-app/busybar-firmware."""
    sys.path.insert(0, str(Path(os.environ["FIRMWARE"]) / "scripts"))
    from seq2anim import BSBAnimConverter
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for i, f in enumerate(frames):
            Image.fromarray(np.clip(f, 0, 255).round().astype("uint8")).convert("RGBA").save(f"{tmp}/frame_{i}.png")
        (Path(tmp) / "meta.json").write_text(json.dumps({"fps": FPS, "color_mode": "rgb888", "sections": [{"name": "still", "start": still, "end": still}]}))
        BSBAnimConverter().convert_dir(Path(tmp), OUT / f"{name}.anim")
    print(f"{name}: {len(frames)} frames, {(OUT / f'{name}.anim').stat().st_size} bytes")
