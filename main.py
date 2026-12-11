#!/usr/bin/env python3
"""Writes the team's one-line expired-session notice to /output/entry.txt."""

import os
import sys

LINE = (
    "Your session has expired. Your unsaved work has been donated to the void "
    "\u2014 please log in again and retype it from memory, like an animal."
)

MAX_CHARS = 199


def check(text: str) -> None:
    """Gate self-check: exactly one non-blank line, 1-199 characters."""
    if not text or not text.strip():
        print("self-check failed: entry is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("self-check failed: entry is not exactly one line", file=sys.stderr)
        sys.exit(1)
    if len(text) > MAX_CHARS:
        print(
            f"self-check failed: entry is {len(text)} chars, over {MAX_CHARS}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Re-read and re-validate what was actually written.
    with open("/output/entry.txt", encoding="utf-8") as f:
        check(f.read())


if __name__ == "__main__":
    main()
