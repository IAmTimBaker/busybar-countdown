"""Draws every scene into src/animations: FIRMWARE=<copy of busy-app/busybar-firmware> python3 art/make.py [theme ...]"""
import sys

from kit import FPS, save
from scenes import SCENES, STILL, fireworks

ALL = {**SCENES, "fireworks": (fireworks, 6)}
for name in sys.argv[1:] or ALL:
    scene, seconds = ALL[name]
    count = seconds * FPS
    save(name, [scene(i / count) for i in range(count)], round(STILL.get(name, 0.12) * count))
