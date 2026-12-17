#!/usr/bin/env python3
"""Write one excuse for being late to work, dream commute included."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I got here at 8 in my dream, took a bow, "
    "and forgot the real me still had a commute."
)


def main() -> None:
    chosen = os.environ.get("ENTRY_OUTPUT") or os.environ.get("OUTPUT_DIR")
    if chosen:
        candidate = Path(chosen)
        target = candidate if candidate.suffix else candidate / "entry.txt"
    else:
        target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(EXCUSE) <= 140
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"{len(EXCUSE)} chars written to {target}")


if __name__ == "__main__":
    main()
