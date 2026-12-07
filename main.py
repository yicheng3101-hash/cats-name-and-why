#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Cat's Name and Why It's Called That: One Line.

Writes exactly one line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os
import sys

LINE = "Pickles \u2014 she stole a pickle off my plate the first night home, and has been stealing food ever since."


def main() -> int:
    # The bounty requires exactly one line of plain text.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
