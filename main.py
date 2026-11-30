#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Entry for make.fun bounty u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.
Writes one short joke, in the voice of a washing machine, to /output/entry.txt.
Deterministic: no randomness, no network, no input.
"""
import os

ENTRY_TEXT = (
    "Day 1,463: the lint trap has not been cleaned once. "
    "I am not a machine anymore. "
    "I am a very damp archive of everything you have ever worn."
)

# Bounty gate: /output/entry.txt must be 1-280 characters total, including
# the trailing newline, and not whitespace-only.
MAX_ENTRY_CHARS = 280


def build_entry() -> str:
    """Return the entry text with exactly one trailing newline.

    Normalises any stray carriage returns so the file is always LF-only
    and its length is stable across runs.
    """
    text = ENTRY_TEXT.replace("\r\n", "\n").replace("\r", "\n").strip()
    assert text, "entry text must not be empty"
    entry = text + "\n"
    assert 1 <= len(entry) <= MAX_ENTRY_CHARS, (
        f"entry file must be 1-{MAX_ENTRY_CHARS} chars, got {len(entry)}"
    )
    return entry


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
