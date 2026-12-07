#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Prints one line a quantum computer would say, and writes the exact
same line to /output/entry.txt. Deterministic, stdlib only.
"""

import os

# The joke is the measurement itself: a thousand live possibilities collapse into one dull answer the moment anyone looks.
LINE = "I had a thousand answers until you measured me — now I have one, and it's the boring one."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
