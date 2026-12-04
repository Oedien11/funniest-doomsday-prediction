#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one doomsday prediction line (max 200 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, stdlib only.
"""

import os

LINE = "December 31, 2026: the world ends when every printer on Earth jams at once and humanity agrees to just stop."

# Line is 108 chars, inside the 1-200 gate.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
