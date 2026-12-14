"""Loaf Achieved: ship the pre-rendered picture of the flour-dusted robot.

The entry is one picture, rendered ahead of time and shipped beside this
runner as loaf.png. All this program does is copy those bytes to the
output directory as entry.png, using only the standard library so it
runs on the grader's stock Python.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "loaf.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        raise IOError("entry.png copy came out a different size than loaf.png")


if __name__ == "__main__":
    main()
