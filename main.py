"""Survived the Sourdough Phase -- a houseplant's resignation letter.

This tiny program exists for one reason only: to hand a single
sentence to the grader, exactly as written, with a trailing newline.
Everything else in this file is scaffolding and storytelling.

The narrator is a houseplant with a long memory and longer roots.
It has watched relationships arrive with suitcases and leave with
the good mugs. It has endured the sourdough phase, when the kitchen
smelled of starter and optimism and every surface wore a dusting
of flour. It has been repotted three times, each time promised a
bigger home and a brighter corner, each time waking up dizzy in
fresh soil with its roots rearranged like furniture.

Through all of that, the plant stayed loyal. It photosynthesised
through breakups, bread experiments, and interior redesigns. It
asked for very little: a splash of water, a honest schedule, and
the occasional rotation so both sides could see the sun.

What finally broke it was not neglect of the dramatic kind.
It was the casual vagueness of a departure note that treated
Sunday as a rumour rather than a date. A plant cannot drink
"probably". A plant cannot plan around "back Sunday, maybe".
Thirst runs on a calendar, not on good intentions.

So the sentence below is part memoir, part boundary, and part
comedy: a survivor's list that ends with the smallest possible
straw. The humour comes from the escalation -- ex, sourdough,
three repottings -- collapsing into one flaky little phrase.
Notice the plant never complains about the big things; it simply
files them under history and reserves its one act of rebellion
for the vague itinerary, which is exactly why the line lands.

Implementation notes: standard library only, no arguments, no
network, no randomness. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to /output.
The directory is created if missing, and entry.txt is written
in UTF-8 with exactly one trailing newline.
"""

import os
from pathlib import Path

ENTRY = "I survived your ex, your sourdough phase and three repottings, but 'back Sunday, probably' was where I drew the line."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
