#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes exactly one line (<= 200 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
($OUT_DIR as fallback). Standard library only.
"""

import os

ENTRY = (
    "The only user who ever logged in was me \u2014 214 times, as admin \u2014 "
    "and the CEO kept watching the first real customer get locked out "
    "by a password nobody set."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")


def check_length(line, limit=200):
    if len(line) > limit:
        raise ValueError(f"entry is {len(line)} chars, over the {limit} limit")


def check_single_line(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")


def main():
    check_length(ENTRY)
    check_single_line(ENTRY)
    out_dir = output_dir()
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR (or OUT_DIR) is not set")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
