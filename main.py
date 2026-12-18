"""Explain Your Job to Grandma in One Line -- entry program.

The modern job being explained is the unboxing influencer: someone
companies pay to film themselves opening parcels on camera and
reacting as if the contents were a surprise worth gasping at.

Design notes for the line itself:
- Every noun is something grandma already has a picture for (the
  internet is the only modern word, and she has heard of it).
- The job is recognisable by the end: paid, filming, opening boxes,
  companies paying extra for the reaction.
- The joke is the gasp: the pay scales with how astonished the
  opener pretends to be, up to baby-in-the-box levels.
- One sentence, comfortably under the 25-word cap, so the phrasing
  stays tight instead of padding to the limit.
"""

import os
import sys

MAX_WORDS = 25
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Grandma, the internet pays me to film myself opening boxes, "
    "and companies pay extra if I gasp like a baby might be inside."
)

# Words that would make grandma reach for a dictionary. The line must
# stay free of industry jargon, so the program refuses to ship one.
JARGON = {"influencer", "content", "creator", "sponsored", "unboxing",
          "engagement", "algorithm", "brand", "viral", "monetize"}


def check(line: str) -> list[str]:
    """Return every rule the line breaks; an empty list means it ships."""
    problems = []
    words = line.split()
    if not line.strip():
        problems.append("line is empty")
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words, over the {MAX_WORDS}-word cap")
    if len(line) > MAX_CHARS:
        problems.append(f"{len(line)} characters, over the {MAX_CHARS} cap")
    if line.count(".") != 1 or not line.endswith("."):
        problems.append("line is not exactly one sentence")
    lowered = {word.strip(",.").lower() for word in words}
    found = sorted(lowered & JARGON)
    if found:
        problems.append(f"jargon grandma would not use: {', '.join(found)}")
    if "grandma" not in lowered:
        problems.append("line never addresses grandma")
    return problems


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the single line where the grader reads it."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main() -> int:
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"refusing to ship: {problem}", file=sys.stderr)
        return 1
    write_entry(LINE)
    print(LINE)
    print(f"words={len(LINE.split())}/{MAX_WORDS} "
          f"chars={len(LINE)}/{MAX_CHARS} sentences=1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
