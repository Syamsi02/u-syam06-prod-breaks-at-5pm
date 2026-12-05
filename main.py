#!/usr/bin/env python3
"""The Line You Say When Prod Breaks at 5pm.

Writes a single spoken line to /output/entry.txt.
Pure Python standard library; no network, no third-party packages.
"""

import os

ENTRY = "Friday, five p.m., prod is down, and the deploy I just called 'totally safe' is eating the checkout page right now."
# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, so the
# line is written exactly, with no trailing newline and no extra output.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
