#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single original one-line story to /output/entry.txt.
The line must be 1-240 UTF-8 characters, not only whitespace.
"""

import os

STORY = (
    "For forty years the lighthouse keeper lit the lamp for strangers, "
    "until the night his daughter's ship passed and he finally turned "
    "the light toward home."
)


def main() -> None:
    line = STORY.strip()
    if not line or len(line) > 240:
        raise SystemExit("story must be 1-240 characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("story must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
