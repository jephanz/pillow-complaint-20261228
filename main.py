#!/usr/bin/env python3
"""Write the pillow's one-line complaint to /output/entry.txt."""

import os

COMPLAINT = "You flip me for the cold side, then drool on it as if marking territory."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(COMPLAINT + "\n")


if __name__ == "__main__":
    main()
