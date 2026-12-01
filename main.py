#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes the single defending line to /output/entry.txt (the competition
gate reads that path). Deterministic: the line is a fixed string literal,
so every run writes the exact same bytes. No network, no secrets, no
input files, no randomness, no clock.
"""

import os

LINE = (
    "My roommate dropped ice cream in instant noodles at 1am and said, "
    "\"Too loud; cream turns it down\"; I tried it: the salt went soft, "
    "noodles stayed hot \u2014 now the freezer holds a tub labelled NOODLES."
)


def main() -> None:
    path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
