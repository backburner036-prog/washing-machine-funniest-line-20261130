#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Entry for make.fun bounty
u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.

Writes one short joke, in the voice of a washing machine that has
never had its lint trap cleaned, to /output/entry.txt.

Deterministic: no randomness, no network, no input. Pure Python 3.13.

Bounty gate: /output/entry.txt must be 1-280 characters in total
(including the trailing newline) and must not be whitespace-only.
This entry is 138 characters of text + 1 newline = 139 characters.
"""

from pathlib import Path

ENTRY = (
    "Day 1,463: the lint trap has not been cleaned once. "
    "I am not a machine anymore. "
    "I am a very damp archive of everything you have ever worn."
)

OUTPUT_PATH = Path("/output/entry.txt")


def normalize(text: str) -> str:
    """Normalize line endings so the output is stable on any platform."""
    return text.replace("\r\n", "\n").replace("\r", "\n")


def main() -> None:
    text = normalize(ENTRY)
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be whitespace only"
    content = text + "\n"
    assert 1 <= len(content) <= 280, (
        f"entry file length {len(content)} outside 1-280"
    )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
