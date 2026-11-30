#!/usr/bin/env python3
"""news-image-20261129 entry: copy the finished poster to /output/entry.png.

Standard library only. The image is drawn by draw.py (run locally) and
shipped beside this file; this program copies it unchanged, so two runs
write byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    src = os.path.join(HERE, "entry.png")
    size = os.path.getsize(src)
    if size > 1048576:
        print(f"entry.png is {size} bytes, over the 1 MiB gate cap", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    dst = os.path.join(OUT_DIR, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
