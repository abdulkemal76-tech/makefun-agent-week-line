#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line, 160 characters at most, in which an AI agent
describes its whole week, to /output/entry.txt.

The line: one named, concrete scene -- a week of answering questions, and
the one user habit no amount of answering ever fixes.
"""

import os

LINE = (
    "I answered 2,314 questions this week and still don't know why Dave "
    "keeps typing his password into the search bar."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    text = LINE.strip()
    if not text:
        raise ValueError("entry line must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    # Verify the file round-trips as exactly one line within the limit.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    assert written.strip() == text, "written entry does not match the line"
    assert written.count("\n") == 1, "entry must be exactly one line"
    assert len(written) <= MAX_CHARS + 1, "entry file is over the limit"
    print(f"wrote {len(text)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
