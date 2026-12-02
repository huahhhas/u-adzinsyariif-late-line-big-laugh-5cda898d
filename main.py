#!/usr/bin/env python3
"""Late Line, Big Laugh — one funny excuse for being late to work.

Writes a single original line (1-140 chars) to /output/entry.txt.
Deterministic: no randomness, no network, no outside input.
The line is 67 characters: short, punchy, on-subject, and it lands in one read.
"""

import os

LINE = "I got stuck behind a hearse and it felt wrong to overtake the dead."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
