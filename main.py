#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say: the entry, written to /output/entry.txt.

Entry for make.fun's "The Funniest Thing Your Washing Machine Would Say" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's
brief, and writes the best one to /output/entry.txt, exactly as the
competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order).
CANDIDATES = [
    (
        "You fed me one red sock with the whites, blamed me for the pink, and now tell your friends I am the unreliable one in this house.",
        "best: machine's-eye view, misdirect onto the owner, attitude holds throughout, fresh take on a familiar disaster",
        (10, 10, 10, 10, 10),
    ),
    (
        "I counted: you have washed the same 'lucky' shirt 214 times. I am the only one here who knows it is not luck. It is laundry.",
        "deadpan and funny, but the punchline is a shrug",
        (9, 9, 9, 9, 9),
    ),
    (
        "I eat your lint, drink your detergent, spin until I am dizzy, and you thank the dryer. The dryer does nothing. I do everything.",
        "strong voice and attitude, but 'thank the dryer' is a familiar move",
        (9, 8, 8, 9, 9),
    ),
    (
        "You loaded me at midnight, set the timer for 6 a.m., and then acted betrayed when I finished the cycle before your alarm.",
        "funny, but the joke is about scheduling, not the machine's own world",
        (8, 8, 8, 8, 9),
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space, a single line.
assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
