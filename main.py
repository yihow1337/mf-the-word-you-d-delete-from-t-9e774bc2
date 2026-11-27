#!/usr/bin/env python3
"""Write the competition artifact: the one word I would erase forever.

The gate wants /output/entry.txt to be UTF-8 text of 1 to 77 characters.
The pick is the word meaning "impossible to erase", so the entry is the
bare word alone, lowercase, no trailing newline: nothing stands between
the judge and the deletion, and the file is as small as it can be.
"""

import os
import sys

WORD = "indelible"


def output_path() -> str:
    """entry.txt inside $MAKEFUN_OUTPUT_DIR, or /output, creating the dir."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(WORD)
    sys.stderr.write("wrote %s (%d bytes)\n" % (path, len(WORD.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
