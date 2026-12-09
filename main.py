#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices, in the cat's own voice -- to /output/entry.txt.

The competition gate: /output/entry.txt must be UTF-8 text of 1 to 199
characters, not only whitespace. The program validates the line against
that gate before writing, then reads the file back and verifies it
matches exactly, with no stray newline or trailing whitespace.
Exits non-zero on any failure.

Standard library only. Deterministic: the same line every run.
"""

import os
import sys

ENTRY = (
    "One star: he traded his best sunbeam years for a career, "
    "a mortgage, and a 6 a.m. alarm \u2014 then wonders why I look "
    "at him like he's the stray."
)

MAX_CHARS = 199


def main() -> int:
    # Gate checks, mirroring the competition's sealed scorer.
    if not ENTRY or not ENTRY.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not valid UTF-8 text: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read it back at the byte level and verify it is exactly the line.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print("error: written file does not match the entry", file=sys.stderr)
        return 1

    print(f"Wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
