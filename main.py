#!/usr/bin/env python3
"""One-Line Memecoin Pitch — entry for make.fun.

Writes the final pitch (one sentence, max 160 chars) to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness, no clock.
"""

import os

ENTRY = (
    "Bagholder ($BAG): the memecoin that never moons, never rugs, and "
    "never leaves — it just sits in your wallet, judging you, forever."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    # One sentence: exactly one sentence-terminating full stop, at the end.
    assert text.endswith(".") and text.count(".") == 1, "entry must be exactly one sentence"
    assert "$BAG" in text and "Bagholder" in text, "name and pitch must belong together"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
