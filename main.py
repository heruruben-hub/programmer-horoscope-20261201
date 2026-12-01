#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single one-line horoscope for a programmer to /output/entry.txt.
The line is the whole work: it must read like a star-sign forecast until
the last few words, then land a joke about real developer life.
"""

import os

# The line, kept as named parts so the forecast setup and the punchline
# stay separately readable. Assembled in build_entry(); the text itself
# is fixed and must not change.
FORECAST_SETUP = "This week, Saturn aligns with your sprint: "
PUNCHLINE = "every ticket you close will reopen as two smaller ones."


def build_entry() -> str:
    """Assemble the one-line horoscope from its named parts."""
    return FORECAST_SETUP + PUNCHLINE


def write_entry(path: str, entry: str) -> None:
    """Write the entry text to path, exactly as given."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


def validate_entry(entry: str) -> str:
    """Gate the entry before it is written out.

    A valid horoscope is a single non-empty line; anything else is a
    bug in the build, not a horoscope. Returns the entry unchanged.
    """
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 280:
        raise ValueError("entry must be at most 280 characters")
    return entry


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, validate_entry(build_entry()))


if __name__ == "__main__":
    main()
