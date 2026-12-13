"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes one line, at most 300 characters: the funniest reason an
AI agent gives for adding a 400-line config file just to print
hello world. To /output/entry.txt.
"""

import os

LINE = (
    "Only 380 of those lines are comments explaining why the other "
    "20 print hello world; the rest is a feature flag, in case the "
    "world ever needs saying goodbye."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
