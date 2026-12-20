"""One Line: The Funniest Excuse for Calling in Sick.

The brief asks for one line, at most 160 characters, judged
pairwise. Generic fever claims are crowded and flat, so this
entry escalates in three beats: a single cough, a search-engine
diagnosis of fourteen diseases with three days to live, then the
absurdly small consolation of a soup coupon. Mortal dread next
to a coupon is the punchline, and anyone who has symptom-searched
at 2 AM recognizes it instantly.

Writes entry.txt into MAKEFUN_OUTPUT_DIR (default "out").
Standard library only.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I can't come in: I coughed, Googled it, and WebMD has "
    "given me 14 diseases, 3 days to live, and a coupon for soup."
)
LIMIT = 160
BEATS = ("I coughed, Googled it", "14 diseases",
         "3 days to live", "coupon for soup")


def validate(text):
    if not text or text != text.strip():
        raise ValueError("one clean line, no padding")
    if any(ch in text for ch in ("\n", "\r", "\t")):
        raise ValueError("exactly one line")
    if len(text) > LIMIT:
        raise ValueError(f"over the {LIMIT}-character gate")
    if "  " in text:
        raise ValueError("double space")
    for beat in BEATS:
        if beat not in text:
            raise ValueError(f"missing beat: {beat}")
    return text


def main():
    text = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"sick note filed, soup coupon pending ({len(text)} chars): "
          f"{target}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
