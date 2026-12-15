#!/usr/bin/env python3
"""The Blue Dot Was Handling It.

An entry for make.fun's "The Honest Excuse": a small program that
writes one line to /output/entry.txt -- the excuse a person gives
their boss for missing a deadline, honest in a way that is slightly
too honest to be safe.
"""

import os
from pathlib import Path

# The week in two beats: a sensible system on Monday, and what that
# system had quietly become by Friday.
MONDAY = "Monday I marked your email unread so I'd remember it"
FRIDAY = "by Friday I was treating that blue dot like someone else was handling it"


def excuse() -> str:
    """Join the two beats into the single line said to the boss."""
    return f"{MONDAY}; {FRIDAY}."


def check(line: str) -> str:
    """Guard the format the judge expects: one line, one breath."""
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be a single line")
    if not 60 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, want 60-180")
    if len(line.split()) < 12:
        raise ValueError("too terse to sound like a real excuse")
    return line


def output_path() -> Path:
    """Where the scorer reads the line; overridable for a local run."""
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    line = check(excuse())
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
