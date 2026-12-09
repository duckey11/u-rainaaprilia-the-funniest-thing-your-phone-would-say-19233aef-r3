#!/usr/bin/env python3
"""Write the entry sentence to /output/entry.txt.

Stdlib only. Deterministic: the same bytes are written on every run.
Writes one line, UTF-8, no trailing newline. The output file is set to
mode 0644. The /output directory is created if missing; its mode is
never inspected or changed.
"""

import os

SENTENCE = (
    "I know your passcode, your search history, and the text you "
    "deleted at 2 a.m. Charge me, or I start talking."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def _check_entry(text):
    """Fail loudly unless the entry is one non-blank line of 1-200 chars."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be a non-blank string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters long")


def main():
    _check_entry(SENTENCE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    data = SENTENCE.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
