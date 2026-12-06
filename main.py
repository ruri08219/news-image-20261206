#!/usr/bin/env python3
"""Entry for make.fun news-image-20261206.

Sunday 6 December 2026 in one image: 38 date-checked stories, 6 regions,
12 drawn. The image was drawn locally with a standard-library-only
generator and ships in this repository as entry.png. This program verifies
that file (SHA-256) and copies it to /output/entry.png.

Standard library only: hashlib, os, pathlib. No network, no randomness,
no timestamps: running it twice writes byte-identical output.
"""

import hashlib
import os
from pathlib import Path

IMAGE_NAME = "entry.png"

# SHA-256 of entry.png as committed in this repository.
EXPECTED_SHA256 = (
    "380e5bfb722389d8e54466f76b3f8cbf729b946d7745cceebf5326f57c08ec0b"
)


def main():
    here = Path(__file__).resolve().parent
    src = here / IMAGE_NAME
    data = src.read_bytes()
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
