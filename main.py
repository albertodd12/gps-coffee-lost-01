#!/usr/bin/env python3
"""Emit the beginner one-liner as entry.txt."""

import os
from pathlib import Path

LINE = (
    "My GPS kept saying \"recalculating,\" so I pulled over for coffee "
    "— if we're both lost, one of us should be caffeinated."
)


MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) + 1 <= MAX_CHARS
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    for child in directory.iterdir():
        if child.is_file():
            child.unlink()
    target = directory / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
