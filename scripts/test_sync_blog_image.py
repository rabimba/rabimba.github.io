#!/usr/bin/env python3
"""Regression test: fade-in GIFs must not become white featured images.

Network-dependent. Run: python3 scripts/test_sync_blog_image.py
"""
import os
import sys
import tempfile

sys.path.insert(0, "scripts")
from sync_blog import save_featured_image  # noqa: E402

GIF = ("https://raw.githubusercontent.com/rabimba/torchtpu-lens/main/"
       "docs/media/tab1_serving_recompiles.gif")


def main():
    with tempfile.TemporaryDirectory() as d:
        out = save_featured_image(GIF, d)
        assert out and os.path.isfile(out), "no image saved"
        from PIL import Image
        extrema = Image.open(out).convert("RGB").getextrema()
        darkest = min(lo for lo, _hi in extrema)
        assert darkest < 200, f"featured image is near-blank (min channel {darkest})"
        print(f"OK: {out} darkest channel {darkest} (not blank)")


if __name__ == "__main__":
    main()
