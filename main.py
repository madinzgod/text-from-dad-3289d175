#!/usr/bin/env python3
"""Text From Dad.

Angle v6 — love you, drive safe, flashlight from 1998:
- The full dad arc in one text: he says the words, then
  proves them with gas, tire air, and a trunk flashlight
  older than the kid. "It works" is pure dad pride.
- Warmest and most specific version; the cap attempt.
"""

import os
from pathlib import Path

# One line, dad's own voice, unsolicited and unbothered.
LINE = (
    "Love you. Drive safe. I put gas in your car, air in your tires, "
    "and a flashlight in your trunk. The flashlight is from 1998. It works."
)


def write_entry() -> Path:
    """Write the single line to entry.txt under the output directory."""
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
