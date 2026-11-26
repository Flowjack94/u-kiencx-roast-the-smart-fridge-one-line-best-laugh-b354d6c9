#!/usr/bin/env python3
"""Roast the smart fridge: one line, best laugh wins.

Assembles the entry line from three named fragments and writes it to
the output directory the grader provides.
"""

import os

SETUP = "My smart fridge ordered 47 cartons of milk"
MIDDLE = "filed ticket #4821 about my 3 a.m. snack"
PUNCHLINE = "and still judges me every time I open it standing up."


MAX_LEN = 160


def build_line():
    """Join the three fragments into the single roast line."""
    return ", ".join([SETUP, MIDDLE, PUNCHLINE])


def check_line(line):
    """The gate is 1-160 characters, one line, no control characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_LEN}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry contains control characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    return line


def main():
    line = check_line(build_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(path, "r", encoding="utf-8") as fh:
        if fh.read() != line:
            raise RuntimeError("entry round-trip mismatch")


if __name__ == "__main__":
    main()
