#!/usr/bin/env python3
"""Resize an icon to fit appimagetool's fixed metadata sidecar slot (<=256px)."""
import sys

from PIL import Image


def main() -> int:
    if len(sys.argv) != 3:
        print(f"usage: {sys.argv[0]} <input> <output>", file=sys.stderr)
        return 2

    src, dst = sys.argv[1], sys.argv[2]
    im = Image.open(src).convert("RGBA")
    if max(im.size) <= 256:
        # Already small enough; nothing to do.
        return 1
    im.thumbnail((256, 256), Image.LANCZOS)
    im.save(dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())