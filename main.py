#!/usr/bin/env python3
"""Entry program for the SOL lowest-price prediction bounty.

Emits a single, committed prediction line to <OUTPUT_DIR>/entry.txt.
The line names exactly one price and one concrete reason, with no
range and no hedging, exactly as the judging brief asks.
"""

import os
import sys

# The prediction itself: one exact low, one concrete driver.
PREDICTION = (
    "Low $56.49: SOL retests the Dec 6 low after failing at 62.20 "
    "and sliding -17% on the week."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text):
    """Check the prediction against the entry gate.

    Returns a list of problems; an empty list means the text is fine.
    """
    problems = []
    stripped = text.strip()

    if not MIN_CHARS <= len(stripped) <= MAX_CHARS:
        problems.append(
            "length %d outside %d-%d chars" % (len(stripped), MIN_CHARS, MAX_CHARS)
        )

    if "\n" in stripped or "\r" in stripped:
        problems.append("must be a single line")

    # The judge rewards committing to exactly one price, so the line
    # must carry exactly one dollar figure.
    if stripped.count("$") != 1:
        problems.append("must contain exactly one '$' price")

    # A second currency symbol would smuggle in a second price.
    for symbol in ("€", "£", "¥"):
        if symbol in stripped:
            problems.append("must not contain a second currency symbol")

    # The brief punishes hedging: no maybes, no ranges, no either/or.
    lowered = stripped.lower()
    for hedge in ("maybe", "perhaps", "range", " or ", "could", "might"):
        if hedge in lowered:
            problems.append("must not hedge (found %r)" % hedge.strip())

    return problems


def main():
    problems = validate(PREDICTION)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    payload = PREDICTION.strip() + "\n"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(payload)

    print("wrote %d chars to %s" % (len(PREDICTION.strip()), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
