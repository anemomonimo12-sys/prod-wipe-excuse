#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one fixed original line to /output/entry.txt, exactly as-is,
with no trailing newline. No network, no secrets, no external input.
"""

import os

# The excuse itself: a good-news/bad-news blurt in the first second
# after the migration lands on the wrong database.
EXCUSE_LINE = "Good news: the migration worked perfectly. Bad news: it worked on prod."

MAX_LINE_CHARS = 140


def validate_line(line: str) -> str:
    """Enforce the gate: 1-140 chars of non-whitespace UTF-8 text,
    a single line with no surrounding whitespace."""
    if not line or not line.strip():
        raise ValueError("excuse line must not be empty")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"excuse line is {len(line)} chars, over the {MAX_LINE_CHARS}-char limit"
        )
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("excuse line must be a single line with no surrounding whitespace")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("excuse line must not contain control characters")
    line.encode("utf-8")  # raises if the text is not valid UTF-8-encodable text
    return line


def main() -> None:
    line = validate_line(EXCUSE_LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
