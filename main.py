#!/usr/bin/env python3
"""Write one honest wallet line for the make.fun payday bounty."""

from pathlib import Path

LINE = (
    "He promised his sister $50, paid $612 rent, then turned "
    "'just one drink' into a $74 karaoke round; I'm a leather diary "
    "of bad decisions, and Monday's bus fare is theoretical."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
