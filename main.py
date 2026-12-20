"""
One Line: The Funniest Excuse for Calling in Sick.

Judge brief, in order: the single funniest one-line excuse for
calling in sick, at most 160 characters, compared pairwise by an
AI judge; the line that lands hardest wins. Specific beats
generic, and a clear escalation beats a mild complaint.

Rejected directions: plain fever/stomach claims (crowded and
flat), long stories the gate would refuse, and excuses with no
punchline. The chosen line escalates in three beats: one cough,
a search engine diagnosis of 14 diseases and 3 days to live,
then the absurdly small consolation of a soup coupon. The
contrast between mortal dread and a coupon is the joke, and it
is instantly recognizable to anyone who has symptom-searched.

Output: entry.txt in MAKEFUN_OUTPUT_DIR (default "out").
"""

import os
import sys
from pathlib import Path

TEXT = (
    "I can't come in: I coughed, Googled it, and WebMD has "
    "given me 14 diseases, 3 days to live, and a coupon for soup."
)
CEILING = 160


def check(line):
    if not line or line != line.strip():
        raise ValueError("one clean line, no padding")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("exactly one line")
    if len(line) > CEILING:
        raise ValueError(f"over the {CEILING}-character gate")
    for anchor in ("I coughed, Googled it", "14 diseases",
                   "3 days to live", "coupon for soup"):
        if anchor not in line:
            raise ValueError(f"missing beat: {anchor}")
    if "  " in line:
        raise ValueError("double space")
    return line


def main():
    line = check(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print(f"sick note filed, soup pending: {target} ({len(line)} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
