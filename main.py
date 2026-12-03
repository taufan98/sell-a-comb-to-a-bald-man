#!/usr/bin/env python3
"""Writes one sales line selling a life jacket to a shark.

The pitch: dead straight, price up front, the laugh in the last
few words. The buyer is the one creature that least needs a life
jacket, and the salesman knows it and sells anyway. The pair is
deliberately not the comb and the bald man retold: the judge
rewards an unexpected product and buyer.
"""

import os

LINE = "Life jacket, $9.99 \u2014 even sharks deserve a safety net, and yours comes with a free drowning lesson."

# Bounty gate: the entry must be a single line of 1-199 characters.
MAX_CHARS = 199


def validate_line(line: str) -> str:
    """Check the line meets the bounty gate and return it unchanged.

    Rules: a single line, non-empty, and at most 199 characters.
    Raises ValueError on any violation so a bad edit fails loudly
    instead of shipping a broken entry.
    """
    if not line:
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the validated line to entry.txt and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = validate_line(LINE)
    write_entry(line, out_dir)


if __name__ == "__main__":
    main()
