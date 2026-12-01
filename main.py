#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes the single defending line to /output/entry.txt (the competition
gate reads that path). Deterministic: the line is a fixed string literal,
so every run writes the exact same bytes. No network, no secrets, no
input files, no randomness, no clock.
"""

import os

LINE = (
    "Hot sauce on vanilla ice cream: the cold numbs, the heat arrives "
    "late like a punchline \u2014 my cousin laughed, took a spoonful, "
    "and whispered, \"Again,\" at 1:13 a.m."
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
