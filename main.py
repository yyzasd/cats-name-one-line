#!/usr/bin/env python3
"""Entry for make.fun: Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text (the cat's name and why it is called that)
to /output/entry.txt. The gate requires UTF-8 text of 1-280 characters.
"""

import os

LINE = (
    "Her name is Tuesday \u2014 she walked into the laundromat on a rainy "
    "Tuesday, shook herself dry all over my clean shirts, and has slept "
    "on the warm dryers ever since."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
