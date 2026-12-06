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
    # Gate self-check (RULES.txt: /output/entry.txt must be UTF-8 text of
    # 1-280 characters, not only white space, pairing a definite price
    # number for 00:00 UTC on 8 December 2026 with one sentence of reason).
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only white space"
    assert "$41,900" in text and "00:00 UTC on 8 December 2026" in text, (
        "entry must name its price number and its moment"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify post-write: read the file back and confirm it is byte-for-byte
    # the entry text, so a silent write failure can never ship a wrong file.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "written entry.txt differs from ENTRY_TEXT"
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
