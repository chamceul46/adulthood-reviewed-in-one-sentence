#!/usr/bin/env python3
"""Entry for the make.fun bounty "Adulthood, Reviewed in One
Sentence" (u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0).

The entry is a single sentence, at most 25 words and at most 160
characters, written as an online store review of being an adult:

    Would not recommend: the free trial ended at eighteen,
    billing is forever, and the weekend update takes two days
    to install and changes nothing.

The program validates the sentence against the bounty's gate
(UTF-8 text, 1 to 160 characters, not only whitespace) and
writes it to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR locally, /output in the grader).
"""

import os

ENTRY = ("Would not recommend: the free trial ended at eighteen, "
         "billing is forever, and the weekend update takes two "
         "days to install and changes nothing.")
MAX_CHARS = 160
MAX_WORDS = 25


def validate(text: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 160 characters,
    and not only whitespace. The brief also caps the review at 25
    words in a single sentence, so both are checked here too: the
    word count directly, and the sentence count by refusing any
    full stop before the final character, since a second sentence
    would break the store-review voice the judge scores first."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, outside 1..{MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, over {MAX_WORDS}")
    if "." in text[:-1]:
        raise ValueError("entry must be a single sentence")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry contains a control character")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("entry.txt on disk differs from the entry line")
    print(f"wrote {path} ({len(ENTRY)} characters)")
    print(f"entry: {ENTRY}")


if __name__ == "__main__":
    main()
