#!/usr/bin/env python3
"""Text From Dad.

Angle v2 — the March photo:
- Stronger than v1: dad is not just scolding, he has evidence.
  The kid already tried to fake the tire check once, with a
  photo where snow gives the date away.
- Blunt detective work, then a concrete demand: the number
  on the gauge. Unsolicited advice with a receipt attached.
"""

import os
from pathlib import Path

# One line, dad's own voice, unsolicited and unbothered.
LINE = (
    "Check your tire pressure. And don't send me that photo from "
    "March again, I can see the snow. Text me the number on the gauge."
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
