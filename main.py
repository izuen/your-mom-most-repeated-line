#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — entry program.

Writes one line to /output/entry.txt: the sentence the entrant's mom
has repeated ten thousand times, in her own words, tied to the exact
recurring moment at the dinner table.
"""

import os

LINE = "Makan dulu, jangan main HP terus \u2014 nasinya sudah dingin dari tadi!"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
