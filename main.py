#!/usr/bin/env python3
"""47 Tabs, One Typo — writes the one-line excuse to /output/entry.txt."""

import os

ENTRY = "Tab 1 had the typo. Tab 47 had a Stack Overflow answer from 2011, a man named Greg, and a warning that fixing it would break the login page for 30,000 users — so I opened tab 48."
# The gate requires 1-200 chars on a single line: no trailing newline, no
# extra whitespace. Write the entry exactly as-is.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
