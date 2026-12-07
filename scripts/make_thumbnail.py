#!/usr/bin/env python3
"""Render a 1200x630 typographic thumbnail card (featured.png) for a content
bundle. Used when no real artwork/photo exists.

Usage: python3 scripts/make_thumbnail.py <content-dir> "<kicker>" "<title>"
"""
import os
import random
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
FONT_BOLD = "/System/Library/Fonts/HelveticaNeue.ttc"
FONT_REG = "/System/Library/Fonts/Helvetica.ttc"

PALETTES = [
    ((30, 27, 75), (99, 102, 241)),   # indigo
    ((6, 42, 60), (14, 165, 164)),    # teal
    ((44, 26, 71), (217, 70, 158)),   # purple-pink
    ((20, 46, 32), (34, 197, 94)),    # green
    ((51, 33, 12), (245, 158, 11)),   # amber
    ((10, 32, 64), (59, 130, 246)),   # blue
]


def gradient(size, c1, c2):
    base = Image.new("RGB", size, c1)
    top = Image.new("RGB", size, c2)
    mask = Image.new("L", size)
    md = ImageDraw.Draw(mask)
    for y in range(size[1]):
        md.line([(0, y), (size[0], y)], fill=int(255 * y / size[1]))
    return Image.composite(top, base, mask.rotate(180))


def main():
    dest, kicker, title = sys.argv[1], sys.argv[2], sys.argv[3]
    random.seed(title)
    c1, c2 = random.choice(PALETTES)
    img = gradient((W, H), c1, c2)
    d = ImageDraw.Draw(img, "RGBA")

    # subtle dot grid
    for x in range(0, W, 60):
        for y in range(0, H, 60):
            d.ellipse([x, y, x + 3, y + 3], fill=(255, 255, 255, 18))

    f_kick = ImageFont.truetype(FONT_BOLD, 34, index=1)
    f_title = ImageFont.truetype(FONT_BOLD, 64, index=2)

    d.text((80, 90), kicker.upper(), font=f_kick, fill=(255, 255, 255, 200))
    d.line([(80, 150), (230, 150)], fill=(255, 255, 255, 160), width=4)

    lines = textwrap.wrap(title, width=34)
    y = 200
    for ln in lines[:4]:
        d.text((80, y), ln, font=f_title, fill=(255, 255, 255, 245))
        y += 78

    out = os.path.join(dest, "featured.png")
    img.save(out)
    print(out)


if __name__ == "__main__":
    main()
