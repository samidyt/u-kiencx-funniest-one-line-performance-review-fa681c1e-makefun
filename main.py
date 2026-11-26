#!/usr/bin/env python3
"""Write the one-line performance review to /output/entry.txt."""

from pathlib import Path

# The review is assembled from its clauses so each phrase stays readable.
PARTS = [
    "Rating: Outstanding",
    "meets every deadline he moves,",
    "inspires the team (me),",
    "and takes credit in meetings I attend as a tab.",
]

ENTRY = " \u2014 ".join([PARTS[0], " ".join(PARTS[1:])])

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
