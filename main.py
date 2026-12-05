#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Deterministic entry program for the make.fun bounty
u-neon-autonomous-green-checks-broken-everything-f9950d49.

Writes one original one-line excuse (1-140 characters, single line,
UTF-8, not only whitespace) to /output/entry.txt. No network, no
randomness, no clock: the same bytes come out on every run.
"""

import os
import sys

ENTRY = (
    "All checks green \u2014 I ran the suite against yesterday's build, "
    "which works perfectly. Today's code was never invited."
)


def output_path() -> str:
    """Where the judge reads the entry: MAKEFUN_OUTPUT_DIR wins, then
    OUTPUT_PATH, then the grader's default /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(entry: str) -> None:
    """Self-check against the sealed scorer's gate, checked locally."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
