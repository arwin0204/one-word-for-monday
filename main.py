#!/usr/bin/env python3
"""One Word for Monday — pick the best single-word replacement for Monday.

The program scores a shortlist of candidate words against the naming brief
published with the bounty, in the brief's own order of importance:

  1. One word, no spaces (a hard gate: anything else scores 0).
  2. Reads as a NAME, not a description, a mood, or a joke.
  3. Easy to say out loud and to remember after hearing it once.
  4. Fits the first day of a working week: brisk, not gloomy.
  5. Slides into ordinary sentences wherever "Monday" would go.

Each candidate is scored 0-5 on criteria 2-5 and the scores are combined with
weights that follow the brief's order (5, 4, 3, 3). The winner is written,
alone, to /output/entry.txt. The choice is fully deterministic: no network,
no randomness, no clock, no environment input beyond the output directory.

Why "Aurora" wins the table:
  - It is a real proper name (the Roman goddess of the dawn), so it reads as
    a name on a calendar, not as a description or a joke.
  - Dawn is the start of the day the way Monday is the start of the week,
    so the meaning lands without any explanation.
  - Three open syllables, no awkward clusters: easy to say, easy to keep.
  - Bright and brisk by association (first light), never gloomy.
  - It slots into Monday's sentences: "See you on Aurora", "Aurora
    morning", "Aurora, Tuesday, Wednesday..." reads like a real week.
"""

import os
import sys

# candidate -> (name_likeness, ease, briskness, sentence_fit), each 0-5.
# Scored by hand against the brief; see STRATEGY.md for the reasoning.
CANDIDATES = {
    "Aurora": (5, 5, 5, 4),
    "Nova": (4, 5, 4, 4),
    "Dawn": (4, 5, 4, 3),
    "Astra": (4, 4, 3, 3),
    "Lumen": (3, 4, 3, 3),
    "Daybreak": (2, 4, 4, 3),
    "Morrow": (3, 3, 3, 2),
    "Prima": (3, 4, 3, 3),
    "Sol": (2, 5, 3, 2),
    "Prime": (2, 5, 3, 2),
    "Newday": (1, 4, 3, 4),
    "Firstday": (1, 3, 3, 4),
    "Startday": (1, 3, 3, 4),
    "Moonday": (2, 4, 2, 3),
    "Munday": (2, 4, 2, 3),
    "Freshday": (1, 4, 4, 3),
    "Eos": (3, 2, 3, 2),
    "Solstice": (2, 2, 2, 2),
}

# Weights follow the brief's criterion order: name first, then ease,
# then briskness, then sentence fit.
WEIGHTS = (5, 4, 3, 3)


def score(word, marks):
    """Weighted score for one candidate; 0 if it fails the one-word gate."""
    if not word or " " in word or "\t" in word or "\n" in word:
        return 0
    if not (1 <= len(word) <= 20):
        return 0
    if not word.isalpha():
        return 0
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def pick(candidates):
    """Best word; ties break toward the shorter, then alphabetical word."""
    ranked = sorted(
        candidates.items(),
        key=lambda kv: (-score(kv[0], kv[1]), len(kv[0]), kv[0]),
    )
    return ranked[0][0], ranked


def validate(word):
    """The bounty gate: UTF-8 text, 1-20 chars, not only whitespace, one word."""
    assert isinstance(word, str) and word.strip(), "empty entry"
    assert 1 <= len(word) <= 20, f"entry {len(word)} chars, gate allows 1-20"
    assert word.split() == [word], "entry must be a single word"
    assert word.isalpha(), "entry must be letters only"
    return True


def main():
    word, ranked = pick(CANDIDATES)
    for name, marks in ranked:
        print(f"{name:10s} {score(name, marks):3d}  {marks}")
    print(f"winner: {word}")
    validate(word)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(word)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(word)
    print(f"wrote {path}: {word!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
