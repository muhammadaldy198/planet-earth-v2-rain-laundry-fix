#!/usr/bin/env python3
"""Write the Planet Earth v2.0 patch-note entry."""

# One deadpan changelog line; the weather keeps the last word.

from pathlib import Path

ENTRY = (
    "Fixed in v2.0: rain no longer waits 4 minutes after laundry "
    "is hung outside to fall sideways."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
