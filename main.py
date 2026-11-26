#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — a one-line make.fun entry."""
from pathlib import Path

ENTRY = "I'm out until Monday. I will read your email, sigh, and answer it on Tuesday like it just arrived."

def main() -> None:
    Path("output").mkdir(exist_ok=True)
    Path("output/entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
