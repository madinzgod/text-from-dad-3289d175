#!/usr/bin/env python3
"""Text From Dad.

Angle v7 — call your mother, I don't worry:
- Dad outsources the worrying to mom while listing every
  worried thing he already did: oil, tank, jumper cables.
  The denial is the joke and the love letter at once.
- Ends with the classic demand: text me when you're home.
"""

import os
from pathlib import Path

# One line, dad's own voice, unsolicited and unbothered.
LINE = (
    "Call your mother, she worries. I don't worry. I just checked your "
    "oil, filled your tank, and put jumper cables in your trunk. Text me home."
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
