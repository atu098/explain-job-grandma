#!/usr/bin/env python3
# Explain Your Job to Grandma in One Line
#
# Draft notes for this line:
# - I picked influencer because it is the modern job grandmas
#   most often hear about without ever seeing explained plainly.
# - Soup and a spoon are kitchen-table objects she already
#   trusts, so the strange part is the audience, not the props.
# - "Strangers watch me eat" states the job's real product,
#   attention, in words with no platform jargon at all.
# - The spoon does the selling: she knows nobody needs a new
#   spoon, which is exactly why buying one is the funny part.
# - "Because I smiled while holding it" names the whole
#   endorsement trick without saying brand, sponsored or ad.
# - I cut a version about filming breakfast, since soup reads
#   warmer and more grandma than toast or coffee ever could.
# - One sentence, twenty-two words, and the laugh lands on
#   the last clause instead of needing a second read.
import os
import sys

ENTRY = (
    "Grandma, I'm an influencer: strangers watch me eat soup on "
    "camera, then buy the same spoon because I smiled while "
    "holding it.\n"
)


def main() -> int:
    # Gate self-check: UTF-8 text, 1 to 200 characters, not blank,
    # plus the brief itself: one sentence of at most 25 words.
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert len(text.split()) <= 25, f"entry is {len(text.split())} words, cap is 25"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    assert "\n" not in text, "entry must stay on one line"
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars, {len(text.split())} words to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
