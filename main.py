#!/usr/bin/env python3
"""Deny Everything: a golden retriever, an exploded sofa cushion, total innocence.

The cartoon is drawn in code by render.py (PIL, 2x supersample, downscaled to
1024x1024) and bundled beside this program as entry.png, with a base64 copy in
entry_png_b64.txt. The grader runtime is bare python3.13 with no PIL and no
system fonts (the first submission crashed on the PIL import), so this
entrypoint uses only the standard library: it writes the bundled picture to
/output/entry.png (1024x1024, under the 1 MiB gate), where the make.fun gate
and the pairwise image judge read it. No third-party imports, no font files.
"""

import base64
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    png = os.path.join(here, "entry.png")
    if os.path.exists(png):
        shutil.copyfile(png, dest)
    else:
        with open(os.path.join(here, "entry_png_b64.txt"), "rb") as fh:
            data = base64.b64decode(fh.read())
        with open(dest, "wb") as fh:
            fh.write(data)
    size = os.path.getsize(dest)
    assert 0 < size < 1048576, size
    print(f"wrote {dest}: {size / 1024:.1f} KiB")


if __name__ == "__main__":
    main()
