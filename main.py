#!/usr/bin/env python3
"""Wallet horoscope for next week — one-line entry writer.

Builds the winning one-liner from four semantic beats (hook, self-own,
astrology excuse, gas-fee sting) and writes it as a single line to
``$MAKEFUN_OUTPUT_DIR/entry.txt``.

Contract: exactly one line, 1-140 characters, at most 20 words, ending
with a single newline. Output is fully deterministic — no randomness,
no timestamps, no environment-dependent content.
"""

import os
import sys

MAX_WORDS = 20
MAX_CHARS = 140

# The four beats of the horoscope, kept separate so each can be tuned
# without touching the others. Joined with single spaces.
BEATS = (
    "Your horoscope:",
    "buy high, sell low,",
    "blame Mercury,",
    "then pay $47 in gas to unstake $12.",
)


def render() -> str:
    """Assemble the entry line and enforce the competition gates."""
    line = " ".join(BEATS)
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, limit is {MAX_WORDS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is 1-{MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    expected = render() + "\n"
    with open(entry_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(expected)
    with open(entry_path, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != expected:
            print("entry.txt read-back mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
