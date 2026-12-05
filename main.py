#!/usr/bin/env python3
"""Entry program for the 5 December 2026 news-image competition.

The repository ships the finished front page as entry.png (painted ahead
of time by draw.py). The grader's sandbox has no network and only the
standard library, so this program's whole job is to carry those exact
bytes into the output directory, unchanged, on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return out_dir, os.path.join(out_dir, "entry.png")


def main():
    out_dir, target = output_path()
    os.makedirs(out_dir, exist_ok=True)
    with open(SOURCE, "rb") as fh:
        payload = fh.read()
    with open(target, "wb") as fh:
        fh.write(payload)
    written = os.path.getsize(target)
    if written != len(payload):
        raise IOError(f"short write: {written} of {len(payload)} bytes")
    print(f"entry.png: {written} bytes -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
