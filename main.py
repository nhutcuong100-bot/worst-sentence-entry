#!/usr/bin/env python3
"""make.fun entry: The Worst Sentence in a Code Review.

Writes the single worst sentence you could hear in a code review to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).
"""

import os

TEXT = (
    "The failing test is called test_does_not_break_like_last_time, Nina, "
    "and it broke at 9:03 this morning exactly like last time."
)


def main():
    if not 1 <= len(TEXT) <= 280 or not TEXT.strip():
        raise SystemExit("entry text fails the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
