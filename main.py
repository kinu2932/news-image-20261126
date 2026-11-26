#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Thursday 26 November 2026.

Entry program (stdlib only). Copies the pre-composed front page
entry.png (built locally with compose.py: PIL layout + Flux hero art)
to /output/entry.png. Deterministic: same bytes every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT, "entry.png")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, DST)
print("copied", SRC, "->", DST, os.path.getsize(DST), "bytes")
