"""Write the entry picture: an innocent cat beside a toppled mug.

The artwork ships in this repository as artwork.png. The joke is the
evidence: the cat sits bolt upright with huge blameless eyes while a red
mug lies on its side, coffee pooled across the counter, one front paw
soaked and a trail of wet paw prints leading straight back to the cat.

Running this program validates the picture (PNG, 1024x1024, at most
1 MiB) and writes it to /output/entry.png for the grader.
"""

import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "artwork.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(OUTPUT_DIR, "entry.png")
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_picture(data):
    """Refuse anything the gate would refuse: not PNG, wrong size."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("artwork.png is over 1 MiB")
    # IHDR is the first chunk: width and height are big-endian uint32
    # at byte offsets 16 and 20.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"artwork.png is {width}x{height}, not 1024x1024")


def main():
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    check_picture(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write fresh bytes (never copy the repo file's read-only mode),
    # then make the result readable by the grader's user.
    with open(TARGET, "wb") as handle:
        handle.write(data)
    os.chmod(TARGET, 0o644)


if __name__ == "__main__":
    main()
