#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call -- make.fun entry.

Writes one line (gate: 1-180 UTF-8 chars, not only whitespace) to
/output/entry.txt. The judge weighs, in order: names Bitcoin, AI and
2027 together; a bold falsifiable claim; a concrete number/threshold;
a tight line; a fresh angle that survives a second reading.
"""
import os

# v2 revision pass (vs judge criteria, in order): dated the claim to a
# checkable endpoint (31 December 2027, not vague "December"); "custody"
# is a stronger, more concrete verb than "hold"; collapsed the two-clause
# ramble into one tight claim with the $1B single-week buy as the proof
# point; 125 -> 119 chars so every word earns its place. The angle is
# AI as a treasury buyer, not "both will be enormous".
LINE = (
    "By 31 December 2027, AI agents will custody 1% of all Bitcoin - "
    "the first AI treasury buys $1B of BTC in a single week."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate is 1-180"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
