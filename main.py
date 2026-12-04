#!/usr/bin/env python3
"""Write the day's news image to /output/entry.png.

Deterministic by construction: entry.png is copied byte-for-byte from
the repository into /output/entry.png. No network, stdlib only.
"""

import os
import shutil

IMAGE_DATE = "2026-12-03"

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copy size mismatch")
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
