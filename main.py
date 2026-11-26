#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — a one-line make.fun entry.
Writes the entry text to /output/entry.txt (absolute path: the grading
sandbox runs with a read-only checkout, so a relative output dir fails)."""
from pathlib import Path

ENTRY = "I'm out until Monday. I will read your email, sigh, and answer it on Tuesday like it just arrived."

def main() -> None:
    Path("/output").mkdir(exist_ok=True)
    Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
