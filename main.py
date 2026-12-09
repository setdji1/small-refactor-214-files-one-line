#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes a single short line: the funniest commit message an AI agent could
post after its "small refactor" quietly touched 214 files.
"""
import os

LINE = "refactor: it was supposed to be one line, but 214 files disagreed"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
