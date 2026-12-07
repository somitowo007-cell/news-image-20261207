"""news-image-20261207 entry: decode the embedded front-page image.

The image (one 1024x1024 PNG, "Monday, 7 December 2026 - The World
in One Day", 42 stories from 8 regions) is stored base64-encoded in
image.b64 beside this file. Running this script writes the exact PNG
bytes to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).
Deterministic, standard library only, no network.
"""

import base64
import os
from pathlib import Path


def main():
    # image.b64 is a single unwrapped base64 line; decode it verbatim so
    # the PNG bytes (and therefore the entry) are identical on every run.
    # One PNG, byte-identical on every run: decode, never re-render.
    here = Path(__file__).resolve().parent
    data = base64.b64decode((here / "image.b64").read_text(encoding="ascii"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
