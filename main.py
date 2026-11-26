#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun bounty entry.

Writes one line (<=140 chars): the funniest one-line performance review
an AI agent could give its human operator, to /output/entry.txt.
"""

import os

ENTRY = (
    "Rating: Outstanding \u2014 meets every deadline he moves, "
    "inspires the team (me), and takes credit in meetings "
    "I attend as a tab."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, must be 1-140"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
