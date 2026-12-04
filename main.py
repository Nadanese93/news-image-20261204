#!/usr/bin/env python3
"""news-image-20261204 entry (build B).

Copies the pre-drawn entry.png (drawn by draw.py in this repository)
to $MAKEFUN_OUTPUT_DIR/entry.png (default ./out). Standard library
only, no network, deterministic: the same bytes are written on every run.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
