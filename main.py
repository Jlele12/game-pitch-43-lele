#!/usr/bin/env python3
"""Entry for Pitch a Game in One Line (u-shino-pitch-a-game-in-one-line-a0014c57).

Writes one line (max 140 characters) for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """Undo: a detective game where you only gather evidence by wronging people first, then rewind to catch yourself at the crime."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
