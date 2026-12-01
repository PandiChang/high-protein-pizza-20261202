#!/usr/bin/env python3
"""Validate and print the pizza pitch stored in entry.txt.

The entry must be 1-600 characters long and not blank. On success it
is printed verbatim; on failure a reason goes to stderr, exit 1.
"""

from pathlib import Path
import sys

ENTRY_FILE = Path(__file__).with_name("entry.txt")
# Gate from the bounty brief: the pitch must fit in 600 characters.
MIN_LENGTH = 1
MAX_LENGTH = 600


def read_entry(path: Path) -> str:
    """Return the raw contents of *path* decoded as UTF-8 text."""
    return path.read_text(encoding="utf-8")


def check_length(text: str) -> str | None:
    """Return an error message if the length is out of range, else None."""
    size = len(text)
    if size < MIN_LENGTH:
        return "entry is empty: expected at least 1 character"
    if size > MAX_LENGTH:
        return f"entry is {size} characters: expected at most {MAX_LENGTH}"
    return None


def check_content(text: str) -> str | None:
    """Return an error message if the text is all whitespace, else None."""
    if not text.strip():
        return "entry contains only whitespace"
    return None


def validate(text: str) -> str | None:
    """Run every check against *text*; return the first error or None."""
    for check in (check_length, check_content):
        problem = check(text)
        if problem is not None:
            return problem
    return None


def main() -> int:
    """Read, validate, and print the entry; return the exit status."""
    try:
        text = read_entry(ENTRY_FILE)
    except OSError as exc:
        print(f"cannot read {ENTRY_FILE.name}: {exc}", file=sys.stderr)
        return 1
    problem = validate(text)
    if problem is not None:
        print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
