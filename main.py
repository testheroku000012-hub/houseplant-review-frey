#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its caretaker to
/output/entry.txt (or $OUTPUT_PATH when set, for local checks).
Python standard library only.
"""

import os

ENTRY = "He waters me like a rumor, moves me to the light like an apology, and Googles 'is my plant dead' while I'm standing right here. Verdict: lovely roommate, terrible gardener."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
