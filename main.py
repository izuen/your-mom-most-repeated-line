#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line to /output/entry.txt: the sentence my mom has
repeated ten thousand times, word for word the way she says it.
"""

import os
import sys

LINE = "Jangan keluar rumah rambut masih basah, nanti masuk angin \u2014 sudah ibu bilang seribu kali!"


def main():
    line = LINE.strip()
    if not line:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"entry is {len(line)} chars, over the 200 cap", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Gate: /output/entry.txt must hold 1-200 UTF-8 chars, so the file
    # carries exactly the line, with no trailing newline added.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
