#!/usr/bin/env python3
"""Write one funny excuse for being late to the output file."""

import os

LINE = "Sorry — my Roomba staged a coup and barricaded the hallway with 14 dining chairs."


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        fallback = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
