#!/usr/bin/env python3
"""Bitcoin price call for 00:00 UTC on 8 December 2026.

Writes the entry text to /output/entry.txt (UTF-8, 1-280 chars).
No dependencies, deterministic.
"""

import os

ENTRY_TEXT = (
    "$41,900 at 00:00 UTC on 8 December 2026. After a 28% seven-day slide "
    "and a flush to $42,000 on 4 December, thin weekend books let the next "
    "liquidation wave push BTC under that low, and Monday's dip-buyers only "
    "slow the slide instead of reversing it."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
