#!/usr/bin/env python3
"""Fortune in One Breath — write one fortune-cookie line to /output/entry.txt.

The competition's sealed scorer checks that /output/entry.txt is UTF-8 text
of 1 to 80 characters, not only white space. This program writes exactly one
single-sentence fortune for a person living in 2026.
"""

import os

FORTUNE = "The future arrives one unremarkable Tuesday at a time, so make this one count."


def main() -> None:
    text = FORTUNE.strip()
    assert 1 <= len(text) <= 80, f"fortune must be 1-80 chars, got {len(text)}"
    assert text.count(".") + text.count(";") >= 1, "must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    # Write with no trailing newline: the gate counts /output/entry.txt
    # as 1-80 characters, so the file holds exactly the sentence.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
