"""Entry program for the 5 December 2026 news image.

Copies the front-page PNG held in this repository to the
output path the grader reads, /output/entry.png.
Python 3.13, standard library only, no network, deterministic:
the same input bytes are copied on every run.
"""
import os
import shutil
import struct
import sys

IMAGE = "news-2026-12-05.png"
MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 24:
        return None
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")
    size = png_size(source)
    if size is None:
        print("main.py: source is not a PNG", file=sys.stderr)
        return 1
    width, height = size
    n_bytes = os.path.getsize(source)
    if n_bytes > MAX_BYTES:
        print("main.py: image is %d bytes (max %d)" % (n_bytes, MAX_BYTES),
              file=sys.stderr)
        return 1
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        print("main.py: image is %dx%d (max %dx%d)"
              % (width, height, MAX_WIDTH, MAX_HEIGHT), file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)
    copied = os.path.getsize(target)
    if copied != n_bytes:
        print("main.py: copy is %d bytes, source is %d" % (copied, n_bytes),
              file=sys.stderr)
        return 1
    print("main.py: copied %s (%d bytes, %dx%d) to %s"
          % (IMAGE, n_bytes, width, height, target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
