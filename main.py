#!/usr/bin/env python3
"""One excuse, delivered exactly as a sheepish employee would say it.

The comedy is in the false competence of the opening: waking and
getting ready both happen on time, so the listener expects a traffic
story. Instead the culprit is the bed, and the fatal decision is the
most ordinary one in any morning — sitting down for a single minute.
The closing detail, shoes still on, turns the nap into a picture and
quietly admits how completely the plan collapsed.

Running this file writes that line to entry.txt in the directory named
by MAKEFUN_OUTPUT_DIR, or to /output when the variable is unset.
Only the Python standard library is used.
"""

import os
import sys

LINE = (
    "Sorry, I woke up on time, got ready on time, then sat on the bed "
    "for 'one minute' and woke up again fully dressed, shoes on."
)


def assert_gate_legal(text):
    """Refuse to ship anything the sealed gate would reject."""
    problems = []
    if not text.strip():
        problems.append("line is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("line contains a line break")
    if len(text) < 1 or len(text) > 160:
        problems.append(f"line is {len(text)} characters, outside 1-160")
    if problems:
        raise SystemExit("gate check failed: " + "; ".join(problems))


def output_path():
    """Where the grader expects to find the finished line."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    assert_gate_legal(LINE)
    destination = output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"entry.txt written: {len(LINE)} characters -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
