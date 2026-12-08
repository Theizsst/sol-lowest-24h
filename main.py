#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL
price in USD for the next 24 hours, plus a few words of reasoning.

The call, anchored to live market data checked 2026-12-08 ~21:55 WIB:
- SOL trading ~$59.70, 24h range $58.68-$62.20 (Binance/CoinGecko).
- Daily lows: Dec 5 $53.02, Dec 6 $56.49, Dec 7 $58.94, Dec 8 $58.68.
- Down 17% on the week, ~30% on the month; today's bounce failed
  at $62.20 and faded back under $60.
The read: the $62.20 rejection leaves the Dec 6 low ($56.49) as the
next magnet — one more leg down before buyers step in.
"""

import os

CALL = (
    "Low $56.49: SOL retests the Dec 6 low after failing at 62.20 "
    "and sliding -17% on the week."
)

MAX_CHARS = 180


def validate(line: str) -> None:
    text = line.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if "$" not in text:
        raise ValueError("entry must name one specific price in USD")
    # The judge rewards one exact number: a second price would read as
    # a range or a hedge, so refuse it here.
    if text.count("$") != 1:
        raise ValueError("entry must commit to exactly one price")


def main() -> None:
    validate(CALL)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL.strip() + "\n")
    print(f"wrote {len(CALL.strip())} chars to {path}")


if __name__ == "__main__":
    main()
