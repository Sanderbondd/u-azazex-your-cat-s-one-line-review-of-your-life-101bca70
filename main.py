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


def check_gate(line: str) -> int:
    """Validate the line against the competition gate.

    Returns 0 when the line passes, 1 (after printing an error) when
    it does not.
    """
    if not line or not line.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not valid UTF-8 text: {exc}", file=sys.stderr)
        return 1
    return 0


def verify_written(path: str, expected: str) -> int:
    """Post-write verification: read entry.txt back and assert it is
    byte-for-byte identical to the intended line.

    Fails loudly (non-zero exit, diagnostic on stderr) on any
    mismatch -- wrong bytes, wrong length, or a read-back that no
    longer passes the gate. Returns 0 only when the file on disk is
    exactly the intended line.
    """
    expected_bytes = expected.encode("utf-8")
    try:
        with open(path, "rb") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: could not read back {path}: {exc}", file=sys.stderr)
        return 1

    if len(written) != len(expected_bytes):
        print(
            f"error: verification failed: {path} is {len(written)} bytes, "
            f"expected {len(expected_bytes)} bytes",
            file=sys.stderr,
        )
        return 1
    if written != expected_bytes:
        first_diff = next(
            i for i, (a, b) in enumerate(zip(written, expected_bytes)) if a != b
        )
        print(
            f"error: verification failed: {path} differs from the intended "
            f"line at byte {first_diff} "
            f"(got {written[first_diff]!r}, expected "
            f"{expected_bytes[first_diff]!r}); read back: "
            f"{written.decode('utf-8', errors='replace')!r}",
            file=sys.stderr,
        )
        return 1

    # Decode check: the bytes on disk must decode to exactly the
    # intended line, character for character -- not merely the same
    # byte length.
    if written.decode("utf-8") != expected:
        print(
            f"error: verification failed: {path} decoded does not equal "
            f"the intended line: {written.decode('utf-8')!r}",
            file=sys.stderr,
        )
        return 1

    # The bytes on disk must also decode back to a line that still
    # passes the gate -- no stray newline or trailing whitespace
    # introduced by the write.
    if check_gate(written.decode("utf-8")) != 0:
        print(
            f"error: verification failed: content read back from {path} "
            "does not pass the gate",
            file=sys.stderr,
        )
        return 1

    print(
        f"Verified {path}: {len(expected)} characters, "
        f"{len(expected_bytes)} bytes, byte-for-byte identical."
    )
    return 0


def main() -> int:
    if check_gate(ENTRY) != 0:
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    if verify_written(out_path, ENTRY) != 0:
        return 1

    print(f"Wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
