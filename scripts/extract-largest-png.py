#!/usr/bin/env python3
"""Extract the largest embedded PNG from an Electron app.asar payload."""
import sys


def main() -> int:
    if len(sys.argv) != 3:
        print(f"usage: {sys.argv[0]} <asar-file> <output-png>", file=sys.stderr)
        return 2

    asar_path, out_path = sys.argv[1], sys.argv[2]
    with open(asar_path, "rb") as f:
        data = f.read()

    sig = b"\x89PNG\r\n\x1a\n"
    iend = b"IEND\xaeB`\x82"
    best, best_size = None, 0
    start = 0
    while True:
        i = data.find(sig, start)
        if i == -1:
            break
        end = data.find(iend, i)
        if end != -1:
            size = end + 8 - i
            if size > best_size:
                best, best_size = data[i : end + 8], size
        start = i + 1

    if not best:
        return 1

    with open(out_path, "wb") as f:
        f.write(best)
    return 0


if __name__ == "__main__":
    sys.exit(main())