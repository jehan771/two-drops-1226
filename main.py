#!/usr/bin/env python3
"""Two Drops Left: a passive-aggressive coffee machine note.

Writes one family-friendly line (<=180 characters) to
/output/entry.txt and prints the same line. Deterministic,
Python standard library only.
"""

import os
import sys

LINE = (
    "To the Two-Drops Bandit: per my last sip, 'some left' needs "
    "more than a rumor. Fresh pot's on. I've CC'd the floor on "
    "your action item: brew tomorrow, 8:55 sharp."
)


def main() -> int:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError as exc:
        print(f"warning: could not write /output/entry.txt: {exc}",
              file=sys.stderr)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
