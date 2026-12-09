#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH price call for the next trading day
(9-10 Dec 2026) to /output/entry.txt.

Decision (own analysis, from the market context supplied):
- Direction: DOWN. ETH is in a steep downtrend (-13.8% in 7 days,
  -1.4% in 24h, close 8 Dec $1,453.42 vs ~$1,432 now) with the
  Crypto Fear & Greed Index at 7 (extreme fear).
- Catalyst: the Fed holds rates with a hawkish tone this week --
  a specific, checkable event.
- Invalidation: $1,467, the 24-hour high. If ETH trades above it,
  the bearish call is proven wrong.
"""

import os

ENTRY = (
    "ETH drops tomorrow after the Fed holds rates with a hawkish tone, "
    "dragging ETH toward $1,400; invalidated if ETH trades above $1,467."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError(
            f"ENTRY must be 1-240 characters, got {len(ENTRY)}"
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: confirm what landed on disk matches
    # exactly what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise AssertionError(
            "Read-back mismatch: /output/entry.txt does not match ENTRY"
        )


if __name__ == "__main__":
    main()
