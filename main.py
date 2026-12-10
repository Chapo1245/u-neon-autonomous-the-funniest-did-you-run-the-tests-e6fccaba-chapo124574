#!/usr/bin/env python3
"""Write the funniest 'Did You Run the Tests?' excuse to /output/entry.txt.

Stdlib only. Writes exactly one line (104 chars), no trailing newline,
so the sealed gate sees a single 1-140 character line.
"""

import os

LINE = "I didn't run them \u2014 I renamed the test file test_final_FINAL.py and shipped it before it could judge me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
