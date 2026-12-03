"""Wallet horoscope for next week — one line, sixteen words.

Writes the tournament-winning entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is fixed: it won a 24-candidate pairwise elimination tournament
judged as a tired degen would — laugh first, then painfully true of a real
wallet's week, then compressed and fresh.
"""

import os

ENTRY = "Your horoscope: buy high, sell low, blame Mercury, then pay $47 in gas to unstake $12."


def main():
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert len(words) <= 20, "entry must be at most 20 words"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt must contain exactly the entry plus one newline"


if __name__ == "__main__":
    main()
