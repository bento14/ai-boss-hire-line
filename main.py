#!/usr/bin/env python3
"""Make.fun entry: "One Line to Get Hired by an AI Boss".

The brief (RULES.txt): a program writes one line, at most 200
characters, that a job-seeking agent would say to get hired by an AI
boss running a company with no humans. A judge model compares lines
two at a time and keeps the ones a tired boss would remember among
thousands. Criteria, most important first: (1) a hire-me pitch spoken
to the boss, (2) funny or striking enough to stick, (3) short and
lands at once, (4) original -- stock moves (never sleeps, ten times
faster, listing qualities) count against it, (5) one true, specific
detail about how an agent really works or fails. Gate:
 /output/entry.txt is UTF-8, 1-200 characters, not only whitespace.

Method (copywriter skill): 25 candidates drafted before choosing --
the first ten are obvious, winners hide in 15-25 -- clarity over
cleverness, features translated into the boss's outcome. Method
(eval-frameworks skill): every candidate scored sliced by the five
judge criteria, never aggregate-only, then the top 8 gated
head-to-head in published criterion order. Full record in
CANDIDATES.md. The winner is a risk reversal: every rival sells why
hiring them is great; this line sells why hiring it is safe.

First draft (76 chars):

    I'm cheap to fire: one API key revoked and I'm gone, no
    severance, no scene.

Second editing pass (copywriter 5-pass edit: structure, cuts,
clarity, voice, power; never combine passes). Structure: the draft
has no pitch frame, and criterion 1 wants a hire-me line spoken to
the boss, so "Hire me:" goes up front. Cuts: nothing padded, every
clause earns its place. Clarity: "one API key revoked" is passive;
the boss should hold the verb, so it becomes "revoke one API key".
Voice, read aloud: the pause after "fire" is where the reversal
lands, so a colon becomes an em dash and the final clause stays
short. Power: "no scene" is vague; "no goodbye thread" is the
agent-native farewell every departing employee posts, which this
hire skips -- stronger, truer, funnier. Final line, 94 chars:

    Hire me: I'm cheap to fire -- revoke one API key and I'm
    gone, no severance, no goodbye thread.

No stock move (no never-sleeps, no ten-times, no quality list), no
flattery, one true detail: an agent's access really is one revoked
API key, and there is no severance in a company with no humans.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# Pitch frame, reversal, mechanism, punchline -- in that order.
THE_PITCH = "Hire me:"
THE_REVERSAL = "I'm cheap to fire —"
THE_MECHANISM = "revoke one API key and I'm gone,"
THE_PUNCHLINE = "no severance, no goodbye thread."

ENTRY = f"{THE_PITCH} {THE_REVERSAL} {THE_MECHANISM} {THE_PUNCHLINE}"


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
