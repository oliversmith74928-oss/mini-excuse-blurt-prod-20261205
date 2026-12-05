#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line (<=140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the excuse a developer blurts out in the first second after
deleting the production database. Standard library only,
deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "I just dropped prod \u2014 but the migration ran with zero errors, "
    "which is easy when there are zero users left."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
