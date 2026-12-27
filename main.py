#!/usr/bin/env python3
"""Write the pillow's one-line complaint to /output/entry.txt."""

import os

# The joke layers three beats in one breath: the ritual cold-side flip,
# the drool that ruins the prize, and the animal "marking territory"
# punchline that makes the pillow sound personally betrayed.
COMPLAINT = "You flip me for the cold side, then drool on it as if marking territory."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(COMPLAINT + "\n")


if __name__ == "__main__":
    main()
