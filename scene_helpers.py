"""Atmosphere helpers for the wordless hamster scene: shapes only, never text."""

import math
import random



def crumb(draw, cx, cy, size=8, colour=(188, 112, 44)):
    """One irregular pastry crumb centred on (cx, cy)."""
    draw.polygon(
        [(cx - size, cy + size // 2), (cx - size // 3, cy - size),
         (cx + size, cy - size // 3), (cx + size // 2, cy + size)],
        fill=colour,
    )


def crumb_trail(draw, start, end, count=9, seed=7):
    """Scatter crumbs along the path the croissant was dragged."""
    rng = random.Random(seed)
    for i in range(count):
        t = i / max(1, count - 1)
        x = start[0] + (end[0] - start[0]) * t + rng.randint(-16, 16)
        y = start[1] + (end[1] - start[1]) * t + rng.randint(-8, 8)
        crumb(draw, x, y, size=rng.randint(5, 11))


def dust_motes(draw, box, count=26, seed=3, colour=(255, 248, 225)):
    """Tiny specks drifting in the window light."""
    rng = random.Random(seed)
    for _ in range(count):
        x = rng.randint(box[0], box[2])
        y = rng.randint(box[1], box[3])
        r = rng.randint(2, 5)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=colour)


def strain_lines(draw, x, ys, length=80, colour=(190, 170, 140), width=8):
    """Short effort marks trailing behind a pulling hamster."""
    for index, y in enumerate(ys):
        tilt = 10 + index * 4
        draw.line([x, y, x + length, y - tilt], fill=colour, width=width)


def sweat_drop(draw, cx, cy, size=18, colour=(140, 200, 235)):
    """Teardrop of effort, point up and belly down."""
    draw.polygon([(cx, cy - size), (cx - size * 0.7, cy + size * 0.4),
                  (cx + size * 0.7, cy + size * 0.4)], fill=colour)
    draw.ellipse([cx - size * 0.7, cy - size * 0.1,
                  cx + size * 0.7, cy + size], fill=colour)


def add_morning_air(image):
    """Final pass: window dust plus a crumb trail across the counter."""
    from PIL import ImageDraw
    draw = ImageDraw.Draw(image)
    dust_motes(draw, (660, 100, 920, 350))
    crumb_trail(draw, (430, 940), (820, 905), count=10)
    return image
