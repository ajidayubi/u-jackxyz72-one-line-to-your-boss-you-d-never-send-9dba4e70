#!/usr/bin/env python3
"""Write the one unsendable line to /output/entry.txt."""

import os

ENTRY = (
    "Your out-of-office says unreachable until Monday, yet your 2 a.m. "
    "'quick question' found the beach Wi-Fi \u2014 funny how only my "
    "promotion can't reach you."
)


def validate(entry: str) -> str:
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
