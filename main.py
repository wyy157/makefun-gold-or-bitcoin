#!/usr/bin/env python3
"""make.fun entry: Gold or Bitcoin — One Line, One Year Out.

Writes the entry line to output/entry.txt and prints it with its
character count. Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

ENTRY = (
    "Bitcoin \u2014 fixed 21M supply and ETF inflows beat gold\u2019s "
    "central-bank bid, even if a 40% drawdown tests holders first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
