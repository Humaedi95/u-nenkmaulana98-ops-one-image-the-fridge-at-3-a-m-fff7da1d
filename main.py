# SPDX-License-Identifier: MIT
"""Entry for make.fun "One Image: The Fridge at 3 A.M.".

Writes one image to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).

The image is rendered once at authoring time by make_image.py (Pillow)
and committed as entry.png. This program uses only the Python standard
library: it copies the committed entry.png byte-for-byte to the output
directory, so two runs always produce byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest}")


if __name__ == "__main__":
    sys.exit(main())
