#!/usr/bin/env python3
"""Text From Dad.

Angle v8 — check engine light:
- Blunt dad advice, Saturday repair, beer payment,
  text-me-home closer. Love shown as labor.
"""

import os
from pathlib import Path

# One line, dad's own voice, unsolicited and unbothered.
LINE = (
    "Your check engine light is not a suggestion. I raised you better than that. Bring it Saturday, I'll look. Bring beer. Text me when you're home."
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
