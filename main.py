#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes a single invented memecoin name plus its one-sentence,
straight-faced pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.

The pitch sells MAYBE by leaning into the one thing every other coin
pretends it never does: uncertainty. Three "may or may not" beats, then
a deadpan claim — the most honest coin in crypto.
"""

import os

LINE = (
    "MAYBE: the memecoin that may or may not exist, may or may not moon, "
    "and may or may not be a rug \u2014 the most honest coin in crypto."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
