#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

Deterministic, offline, stdlib-only: the review is a fixed string, chosen
from six drafted candidates for the judge's criteria (cat's own voice,
cat priorities colouring the career verdict, comic timing, originality,
economy). The joke is feline hunting logic applied to a career: the cat
caught its moth; the human still hasn't caught the promotion. Writes
exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "Two stars. You traded the warm bed, the sunny spot and me "
    "for a promotion you still haven't caught. "
    "I chased a moth once. I caught it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
