#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (139 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt.
"""

import os

LINE = (
    "Four billion years I've watched your lights blink on one city at a time "
    "\u2014 and the species that finally looked back still hasn't said hello."
)


def validate(line: str) -> None:
    """Fail loudly unless the line passes the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 140
    characters, not only white space, and a single line. Checking here
    means a bad line can never be written out silently.
    """
    if not line or not line.strip():
        raise SystemExit("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if len(line) > 140:
        raise SystemExit(
            f"entry is {len(line)} characters, over the 140-character limit"
        )
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> None:
    validate(LINE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
