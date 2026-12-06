#!/usr/bin/env python3
"""ni32-b-atlas entrypoint: copy the pre-rendered entry.png to /output.

The image was drawn locally at build time (see build_image.py)
and committed as a static asset. This program uses only the standard
library, performs no network access, and writes the exact same bytes
on every run. The output directory is created if missing; nothing is
ever deleted or replaced in place outside /output.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        print("entry.png is %d bytes (max 1048576)" % size, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, deterministic copy)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
