#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes exactly one sentence — the funniest excuse for arriving late
to a meeting — to /output/entry.txt. Deterministic: same output on
every run. Standard library only.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I got drafted as an emergency bridesmaid on my "
    "way here and by the time the photos were done I'd accidentally "
    "married the best man."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
