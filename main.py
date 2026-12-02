#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire -- a make.fun bounty entry.

One line of copy, written to /output/entry.txt (or $ENTRY_OUTPUT).
The line is checked against the bounty gate before it is written:
UTF-8, 1-199 characters, a single line, not only whitespace.
"""

import os
import sys

CHAR_LIMIT = 199

LINE = (
    # The pitch: four centuries of perfect skin is the vampire's
    # proudest streak -- one sunny Tuesday ends it. The sunscreen
    # is what buys the streak back, and brunch with it.
    "SPF 100: you've survived 400 years without a single sunburn "
    "-- don't let one sunny Tuesday turn you to dust. "
    "Brunch is back on the menu."
)


def check(line):
    """Raise if the line would fail the gate; return it otherwise."""
    if not line.strip():
        raise SystemExit("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > CHAR_LIMIT:
        raise SystemExit(f"entry is {len(line)} chars, over the {CHAR_LIMIT} cap")
    line.encode("utf-8")
    return line


def main():
    line = check(LINE)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(line)
    print(f"wrote {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
