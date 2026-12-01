#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single one-line horoscope for a programmer to /output/entry.txt.
The line is the whole work: it must read like a star-sign forecast until
the last few words, then land a joke about real developer life.
"""

import os

LINE = (
    "This week, Saturn aligns with your sprint: "
    "every ticket you close will reopen as two smaller ones."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
