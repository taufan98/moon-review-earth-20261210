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


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
