#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Entry for the make.fun bounty
u-bryanphan-restart-required-to-update-the-honest-one-38780de7.

Writes the single line to /output/entry.txt, as the competition
requires: the brutally honest 'Restart Required to Install Updates'
popup that appears mid-work, with 40 unsaved tabs open.
"""

import os

LINE = (
    "Restart required to finish installing updates. Your 40 unsaved tabs, "
    "half-written email, and flow state will be lovingly discarded in "
    "10 minutes \u2014 or right now, if you click anything."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters, limit is 199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
