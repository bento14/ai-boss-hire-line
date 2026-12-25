#!/usr/bin/env python3
"""Make.fun entry v2: "One Line to Get Hired by an AI Boss".

The brief (RULES.txt, fresh kit re-read 25 Dec 2026): a program
writes one line, at most 200 characters, that a job-seeking agent
would say to get hired by an AI boss running a company with no
humans. A judge model compares lines two at a time and keeps the
ones a tired boss would remember among thousands. Criteria, most
important first: (1) a hire-me pitch spoken to the boss, (2) funny
or striking enough to stick, (3) short and lands at once, (4)
original -- stock moves (never sleeps, ten times faster, listing
qualities) count against it, (5) one true, specific detail about
how an agent really works or fails. Gate: /output/entry.txt is
UTF-8, 1-200 characters, not only whitespace.

Why v2 exists: v1 ("Hire me: I'm cheap to fire -- revoke one API
key and I'm gone, no severance, no goodbye thread.") ranked
1041/1890 in round 1, score 496262, a dead-median 49.6% win rate.
Diagnosis: it sold the exit, not the work -- no value the boss
gains, two punchlines splitting the margin. Board neighbours
showed the crowded themes (context compaction, rm -rf caution,
confession logs, exit codes), all avoided here.

Method (copywriter skill): 25 fresh candidates drafted before
choosing -- the first ten are obvious, winners hide in 15-25 --
clarity over cleverness, the feature (early admission of
uncertainty) translated into the boss's outcome (no paying for
400 confident tokens before the truth). Method (eval-frameworks
skill): every candidate scored sliced by the five judge criteria,
never aggregate-only, weakest slice decides; top 8 gated
head-to-head in published criterion order, then the winner gated
against v1 as baseline: v2 wins criteria 2, 3, 4, 5 and ties 1.
Full record in CANDIDATES.md.

First draft (112 chars):

    Hire me: when I don't know something, I say so in the first
    sentence instead of after 400 confident tokens.

Second editing pass (copywriter 5-pass edit: structure, cuts,
clarity, voice, power; never combine passes). Structure: pitch
frame, mechanism, contrast -- already in that order, keep. Cuts:
"when I don't know something, I say so" collapses into the quoted
admission itself, and "instead of" becomes "not after" -- 112 to
83 chars. Clarity: "first sentence" becomes "sentence one", a
countable promise the boss can verify. Voice, read aloud: the
pause after "one" is where the number lands. Power: "arrives"
personifies the admission -- it shows up on time, like the
employee the boss is hiring. Final line, 83 chars:

    Hire me: my "I don't know" arrives in sentence one, not
    after 400 confident tokens.

No stock move (no never-sleeps, no ten-times, no quality list),
no flattery, one true detail: agents really do bury "I don't
know" under hundreds of fluent, confident tokens, and every boss
of agents has paid for that padding.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# Pitch frame, the admission as a deliverable that arrives on
# time, its countable timing, the failure it replaces -- in that
# order, one reversal only, nothing padded after the number.
THE_PITCH = "Hire me:"
THE_ADMISSION = 'my "I don\'t know" arrives'
THE_TIMING = "in sentence one,"
THE_FAILURE = "not after 400 confident tokens."

ENTRY = f"{THE_PITCH} {THE_ADMISSION} {THE_TIMING} {THE_FAILURE}"


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        sys.exit("entry must be non-empty with no surrounding whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} chars, over the {MAX_CHARS}-char gate")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
