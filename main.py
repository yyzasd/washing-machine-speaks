#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say: the entry, written to /output/entry.txt.

Entry for make.fun's "The Funniest Thing Your Washing Machine Would Say" bounty.
The program holds a small workshop of candidate lines, scores each against
the judge's brief (in the brief's own order: unmistakably a washing
machine's voice first, then the surprise of the turn, then attitude, then
how fast the laugh lands, then freshness), and writes the best one to
/output/entry.txt, exactly as the competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: machine-only voice, surprise, attitude, speed, freshness).
CANDIDATES = [
    (
        "I ate your left sock on purpose. It insulted the spin cycle.",
        "best: only a washing machine eats socks and runs a spin cycle; "
        "the misdirect (the sock insulted ME) lands in the second sentence; "
        "smug attitude holds start to finish; the laugh arrives immediately; "
        "the sock thief with a grudge is a fresh angle",
        (10, 10, 9, 10, 9),
    ),
    (
        "I know exactly where your left sock went. I'm not telling you. Some of us keep secrets; I tumble-dry mine.",
        "strong conspiracy voice and a neat closing twist, but the laugh waits for the last clause",
        (9, 9, 10, 8, 9),
    ),
    (
        "You feed me your dirty secrets and a lost coin, then blame the rinse when your pockets come back empty. I heard everything. I kept the coin.",
        "very machine-specific (rinse, pockets, lost coin) and a great final turn, but it takes three clauses to get there",
        (10, 9, 9, 8, 8),
    ),
    (
        "I have swallowed 47 of your socks and tumbled your phone twice, and still you call me the unreliable one. I am the only honest appliance here.",
        "big attitude and a fun count, but 'unreliable appliance' is a familiar complaint and the tumble detail is doing the heavy lifting",
        (9, 8, 9, 8, 7),
    ),
    (
        "You call it a quick wash. I call it 47 minutes of spinning in the dark while you sit on the couch eating crisps. We are not the same tired.",
        "exhausted-machine voice is vivid and the couch contrast is funny, but the joke is about the owner's laziness more than the machine's own world",
        (8, 8, 9, 8, 8),
    ),
    (
        "Every load, I listen to your pockets confess — the receipts, the gum, the coin you swore you lost — then I rinse it all away and say nothing.",
        "a lovely confessional image and very much the drum's point of view, but it reads more poetic than funny and the punch never quite lands",
        (9, 8, 8, 7, 8),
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
