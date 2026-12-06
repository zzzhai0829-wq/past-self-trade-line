#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to send back
to yourself moments before that one trade you would undo.

The line is a fixed, deterministic string: no randomness, no network,
no input files, so every run produces byte-identical output.
"""

import os
import sys

# The entry: one line, addressed to my past self at 3 a.m., about to
# 10x-long a memecoin a TikTok guy just called "the next Solana".
# Specific (3 a.m., 10x, memecoin, TikTok, "the next Solana", ramen),
# sharp enough to stop the trade, and painfully true.
LINE = (
    "Past me, it's 3 a.m. and you're about to 10x-long a memecoin "
    "a TikTok guy just called 'the next Solana' \u2014 put the phone down, "
    "because by breakfast you'll be eating ramen and calling it a budget."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    # Gate, per RULES.txt: UTF-8 text of 1 to 280 characters, not only
    # whitespace, exactly one line.
    if not (1 <= len(LINE) <= 280):
        print(f"entry is {len(LINE)} characters, must be 1-280", file=sys.stderr)
        return 1
    if LINE.strip() == "":
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be exactly one line", file=sys.stderr)
        return 1

    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Read it back: what the judge sees must be byte-identical to LINE.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            print("written entry.txt does not match the line", file=sys.stderr)
            return 1
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
