#!/usr/bin/env python3
"""Entrypoint for the Daily Compass, 26 November 2026 edition.

Copies the front page this repository ships (entry.png) into the
output directory the grader provides. Standard library only, no
network, no timestamps: the same input bytes always produce the
same output bytes. The output directory itself is never removed,
only the single file inside it is written.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    print("wrote", target, os.path.getsize(target), "bytes")


if __name__ == "__main__":
    sys.exit(main())
