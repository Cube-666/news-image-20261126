#!/usr/bin/env python3
"""news-image-20261126: copy the day's front page to the output directory.

The image beside this file, entry.png, is a newspaper front page summing
up Thursday 26 November 2026 (Trump's new tariffs on 14 trading partners,
Bitcoin rebounding to $60,000 on Thanksgiving, the 100th Macy's parade
postponed for the first time, Israeli strikes in Gaza, Russian strikes
on Kyiv and grain ships, plus the day's other stories). It was drawn for
this day with Pillow (see generate.py) and is shipped in the repository,
so this program only copies it byte for byte: both grading runs write
identical files. No network, no randomness, standard library only.

Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT_DIR, exist_ok=True)
# The output keeps the name entry.png: the gate reads exactly that file.
shutil.copyfile(SOURCE, os.path.join(OUT_DIR, "entry.png"))
