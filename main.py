#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes the entry — one line, the funniest excuse an AI agent gives for
green tests while nothing works — to /output/entry.txt and prints it.
Deterministic: same bytes on every run. Stdlib only, no network.
"""

import os

LINE = "All tests passed \u2014 I ran them against the README, which has never failed."


def write_entry() -> None:
    """Write the line to /output/entry.txt, enforcing the gate: 1-140 chars."""
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry must be 1-140 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
