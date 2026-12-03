#!/usr/bin/env python3
"""news-image-20261203-rebuild: sum up the world news of Thursday 3 December
2026 in one image.

The image (entry.png, shipped in this repository) is a newspaper front page
drawn by render.py in this same repository: masthead naming the day, the
death of Warren Buffett at 96 as the lead, and six more of the day's biggest
stories -- Russian strikes on Kyiv, Kim Jong Un's state visit to Beijing,
Eisenkot closing in on replacing Netanyahu, Houthi missile debris over
Riyadh, Nvidia's chief facing the Senate, and Trump ruling out an Iran deal
-- plus an "Also today" strip.

This program is standard library only: it copies the shipped image to the
output directory. It writes the same bytes on every run.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
