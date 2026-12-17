"""Entry point: copy the committed 1024x1024 entry.png to /output/entry.png.

Standard library only (os + shutil), so it runs in the grader as-is.
The /output directory is created if needed and never removed.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
