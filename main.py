#!/usr/bin/env python3
"""Entry for make.fun news-image-20261206.

Sunday 6 December 2026 in one image: 38 date-checked stories, 6 regions,
12 drawn. The image was drawn locally with a standard-library-only
generator and ships in this repository as entry.png. This program verifies
that file (SHA-256) and copies it to /output/entry.png.

Standard library only: hashlib, os, pathlib, struct. No network, no
randomness, no timestamps: running it twice writes byte-identical output.
"""

import hashlib
import os
import struct
from pathlib import Path

IMAGE_NAME = "entry.png"

# SHA-256 of entry.png as committed in this repository.
EXPECTED_SHA256 = (
    "380e5bfb722389d8e54466f76b3f8cbf729b946d7745cceebf5326f57c08ec0b"
)

# PNG container limits: a valid 8-byte signature, an IHDR chunk carrying
# width/height, and a hard cap on size and dimensions so a corrupt or
# oversized file is rejected before it is copied anywhere.
MAX_IMAGE_BYTES = 1048576
MAX_IMAGE_WIDTH = 1024
MAX_IMAGE_HEIGHT = 1024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(data):
    """Refuse anything that is not a small, well-formed PNG.

    Checks the 8-byte PNG signature, then parses the IHDR chunk
    (length, type, width, height) with struct and rejects files that
    are too large, too wide, or too tall. Raises SystemExit with a
    clear message on the first failure.
    """
    if len(data) > MAX_IMAGE_BYTES:
        raise SystemExit(
            "entry.png too large: %d bytes, max %d"
            % (len(data), MAX_IMAGE_BYTES)
        )
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a valid PNG file")
    length, chunk_type = struct.unpack(">I4s", data[8:16])
    if chunk_type != b"IHDR" or length != 13:
        raise SystemExit("entry.png is not a valid PNG file: bad IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0:
        raise SystemExit("entry.png has zero width or height")
    if width > MAX_IMAGE_WIDTH or height > MAX_IMAGE_HEIGHT:
        raise SystemExit(
            "entry.png too large: %dx%d, max %dx%d"
            % (width, height, MAX_IMAGE_WIDTH, MAX_IMAGE_HEIGHT)
        )


def main():
    here = Path(__file__).resolve().parent
    src = here / IMAGE_NAME
    data = src.read_bytes()
    validate_png(data)
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            "entry.png sha256 mismatch: got %s, expected %s"
            % (digest, EXPECTED_SHA256)
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / (IMAGE_NAME + ".tmp")
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o644)
    os.replace(tmp, out_dir / IMAGE_NAME)


if __name__ == "__main__":
    main()
