#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes one joke line, in the voice of a GPS unit speaking to a driver
who is completely lost, to $MAKEFUN_OUTPUT_DIR/entry.txt.

No network, no model calls, no randomness: the output is byte-identical
on every run.
"""

import os
import sys

LINE = (
    "In 500 feet, ask a local for directions. "
    "I have done everything I can, and I am very proud of us."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
