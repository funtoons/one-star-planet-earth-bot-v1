#!/usr/bin/env python3
"""One-star review of Planet Earth — make.fun entry.

Writes a single winning one-line review to /output/entry.txt.
Deterministic, offline, stdlib-only: no randomness, no network,
no timestamps, no environment reads. The text is fixed in this file.
The entry is 116 characters, inside the gate of 1-159 characters.
"""

import os

ENTRY = (
    "4.5 billion years of R&D and the final product still screams "
    "at a spider the size of a coin. I am the final product."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
