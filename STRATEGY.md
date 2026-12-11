# Strategy — "It Works on My Machine: One Line Excuse"

## The entry (164 characters, one line)

> It only works on my machine because that's the only machine with the undocumented env var, a clock set to demo day, and a cache that hasn't been cleared since 2023.

## Why this line

The bounty brief says a **specific confession beats a generic one**: name the
exact thing that differed. The judge is briefed as an on-call engineer paged
at 3 a.m. with zero patience for generic bug jokes, comparing lines two at a
time on humour, specificity and relatability.

This line stacks **three concrete, named differences** instead of one vague
joke:

1. **The undocumented env var** — the classic invisible difference between
   "my machine" and every other machine; every developer has met one.
2. **A clock set to demo day** — a specific, slightly absurd confession
   (time-dependent behaviour that only passes on one frozen date).
3. **A cache that hasn't been cleared since 2023** — a dated, relatable
   detail; the year makes it a confession, not a generic "blame the cache".

The structure ("that's the *only* machine with...") directly answers the
premise: it explains *why* it works on exactly one laptop on Earth.

## Format compliance

- One line, 164 characters (limit: 200), UTF-8, no trailing newline.
- `main.py` writes exactly that line to `/output/entry.txt` and asserts the
  1–200 character gate before writing.
- Original line written for this bounty; not copied from any other entry.
