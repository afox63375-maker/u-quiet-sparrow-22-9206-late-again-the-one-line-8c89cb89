#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest entry.

The joke: everybody blames late transport, so this excuse flips it —
the one morning the bus actually shows up on time, the speaker is the
unreliable part of the system, literally sprinting after it. "For once"
and "naturally" do the heavy lifting, and "running behind it" works
twice: chasing the bus, and being behind schedule. It is the sort of
line you could say to a real boss and get a laugh instead of a warning.

Writes the single excuse line to entry.txt inside MAKEFUN_OUTPUT_DIR
when that variable is set, otherwise /output. Standard library only.
"""

import os
import sys

EXCUSE = (
    "The bus was on time for once, so naturally "
    "I was the one running behind it."
)


def check_gate(text):
    """Mirror the competition gate before anything hits disk."""
    if not text.strip():
        raise ValueError("excuse must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"excuse is {len(text)} chars; gate allows 1-160")


def main():
    check_gate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {len(EXCUSE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
