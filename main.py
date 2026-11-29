#!/usr/bin/env python3
"""Copy the entry image to MAKEFUN_OUTPUT_DIR/entry.png (default /output)."""

import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
dest = os.path.join(out_dir, "entry.png")

if not os.path.isfile(src):
    raise SystemExit("entry.png is missing beside main.py")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(src, dest)
print("wrote", dest)
