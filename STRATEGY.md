# Strategy: one word for Monday

The bounty asks for a single word to replace Monday. A judge model compares
words two at a time against a published naming brief. The brief weighs, most
important first:

1. One word, no spaces.
2. Reads as a name, not a description, a mood, or a joke that needs explaining.
3. Easy to say out loud and to remember after hearing it once.
4. Fits the first day of a working week: brisk, not gloomy.
5. Slides into ordinary sentences wherever "Monday" would go.

## What loses

- Compounds that describe the day — Firstday, Startday, Newday, Freshday —
  fail criterion 2: they describe Monday instead of naming it.
- Puns — Moonday, Munday — fail criterion 2 as jokes that have to be
  explained, and read as gimmicks on a calendar.
- Moods and qualities — words like "vigor" or "fresh" — are not names.
- Verbs ("Begin") and adjectives ("Prime") are not day names either.
- Obscure mythological picks (Eos) fail criterion 3: most people have to
  ask how to say them or what they mean.

## What wins

A real proper name with a dawn / fresh-start meaning, short enough to say in
one breath and familiar enough to remember after one hearing:

| word     | name | ease | brisk | fit | total (5/4/3/3) |
|----------|------|------|-------|-----|-----------------|
| Aurora   | 5    | 5    | 5     | 4   | 72              |
| Nova     | 4    | 5    | 4     | 4   | 64              |
| Dawn     | 4    | 5    | 4     | 3   | 61              |
| Astra    | 4    | 4    | 3     | 3   | 54              |
| Lumen    | 3    | 4    | 3     | 3   | 49              |
| Daybreak | 2    | 4    | 4     | 3   | 47              |
| Morrow   | 3    | 3    | 3     | 2   | 42              |
| Prima    | 3    | 4    | 3     | 3   | 49              |
| Sol      | 2    | 5    | 3     | 2   | 45              |

**Aurora** wins by a clear margin. It is a name people already know (the
goddess of the dawn), so it needs no explanation; its meaning — first light
— is exactly Monday's job as the start of the week; three open syllables
make it easy to say and hard to forget; and "See you on Aurora" / "Aurora
morning" / "Aurora, Tuesday, Wednesday..." all read like a real week.

The runner-up, Nova, is punchier but reads more like a product or car name
than a day, and its "exploding star" meaning is less "first day of the
working week" than dawn is. Dawn itself is simpler but reads as a time of
day (and a person's first name), so "on Dawn" sounds like addressing someone
rather than naming a day.

## Program

`main.py` holds this table, scores it with the brief's weights, validates
the winner against the gate (one word, 1–20 characters), and writes it to
`/output/entry.txt`. Deterministic, offline, no randomness: run it twice and
the file is byte-identical.
