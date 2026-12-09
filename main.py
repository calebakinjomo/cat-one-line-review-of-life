#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

make.fun bounty: Your Cat's One-Line Review of Your Life Choices.
The program writes exactly one line (<= 199 chars) to /output/entry.txt.
Deterministic: every run produces byte-identical output.
"""

import os

LINE = (
    "My human quit his job to 'find himself.' "
    "Four months in, he's found the fridge, my spot on the couch, "
    "and my food bowl. Still no self."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
