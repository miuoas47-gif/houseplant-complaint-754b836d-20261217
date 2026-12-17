#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to entry.txt.

The competition gate accepts UTF-8 text of 1 to 160 characters in
/output/entry.txt. When MAKEFUN_OUTPUT_DIR is set (local runs and
graders that provide it), the file goes there instead; otherwise we
try /output and fall back to a local output/ directory so the script
still runs on a plain checkout.
"""

import os
import sys

# Revised line: the draft ("decorative crisp") described the neglect
# but had no turn. This version escalates instead -- even the plant
# that never needs water is worried -- repeats the absurd part the way
# a real text would, and closes on a water pun that lands twice.
LINE = (
    "day 7 without water and the cactus just checked on me. "
    "the cactus. let that sink in, since nothing else will."
)


def output_dir() -> str:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} characters"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
