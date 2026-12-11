#!/usr/bin/env python3
"""Entry for make.fun bounty "It Works on My Machine: One Line Excuse".

Writes a single-line excuse (at most 200 characters) to /output/entry.txt.
The line is the excuse that comes right after "it works on my machine"
when the thing very clearly does not work anywhere else.
"""

import os

LINE = (
    "It only works on my machine because that's the only machine with the "
    "undocumented env var, a clock set to demo day, and a cache that "
    "hasn't been cleared since 2023."
)


def main():
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    # Scorer validity: not only white space; brief bans lists/threads.
    assert LINE.strip(), "entry must not be only white space"
    assert not LINE.lstrip().startswith(("-", "*", "1.")), "no lists allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
