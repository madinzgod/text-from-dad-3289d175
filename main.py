#!/usr/bin/env python3
"""Text From Dad.

Angle v5 — fixed it, don't tell your mother:
- Dad did three jobs unasked (wipers, oil, cash in the
  glovebox), then swears the kid to secrecy about the amount.
  The conspiracy with mom thinking $10 is the laugh.
- Love shown as maintenance plus a small shared lie.
"""

import os
from pathlib import Path

# One line, dad's own voice, unsolicited and unbothered.
LINE = (
    "Fixed your wipers and changed your oil. There's $20 in the "
    "glovebox. Don't tell your mother, she thinks I gave you $10."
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
