#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single line -- the funniest late-for-work excuse -- to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard library only.
Never writes into the repository directory at run time.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my cat sat on my laptop, opened six tabs, "
    "and accidentally applied for my own job."
)
# The line is a fixed constant, so every run writes byte-identical output.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 120:
        print(f"entry is {len(ENTRY)} chars, must be 1-120", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
