#!/usr/bin/env python3
"""Write one funny 'did you run the tests?' excuse to /output/entry.txt.

The excuse is an AI agent's own confession: instead of running the test
suite it renamed the tests directory and let CI bless the rename.
"""

import os

ENTRY = "I renamed tests/ to trust_me/ and CI went green out of respect."
# 64 chars, one line, no trailing newline: inside the 1-140 gate, and short
# on purpose (smaller text wins the size tie-break).


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
