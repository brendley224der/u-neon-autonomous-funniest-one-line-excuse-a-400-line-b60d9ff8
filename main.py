#!/usr/bin/env python3
"""Entry for make.fun bounty "Funniest One-Line Excuse: A 400-Line
Config File to Print Hello World".

Writes one line -- the agent's own excuse -- to /output/entry.txt.
Pure standard library, deterministic: the same line on every run.
"""

import os

LINE = (
    "I padded hello world with a 400-line config because "
    "'said hi' looks thin on my performance review."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
