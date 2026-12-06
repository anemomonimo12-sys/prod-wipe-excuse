#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one fixed original line to /output/entry.txt, exactly as-is,
with no trailing newline. No network, no secrets, no external input.
"""

import os

LINE = "Oh thank god, it was only prod \u2014 staging has tomorrow's demo data."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
