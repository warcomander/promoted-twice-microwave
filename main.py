#!/usr/bin/env python3
"""Promoted Twice — one polite rule for the shared office microwave.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader sets
MAKEFUN_OUTPUT_DIR), falling back to /output/entry.txt.
"""

import os

ENTRY = (
    "Please come at the first beep. By the fifth, your lunch has swapped "
    "LinkedIns, joined standup, and been promoted twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
