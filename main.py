#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest one-line review to /output/entry.txt.
Pure Python stdlib, deterministic, no network.
"""

import os

ENTRY = "Three stars. The food arrives, the laptop is warm, but the doors stay closed and the 3am zoomies get no applause."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate check: 1-120 characters, not only whitespace.
    if not (1 <= len(ENTRY) + 1 <= 120) or not ENTRY.strip():
        raise ValueError("entry must be 1-120 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
