#!/usr/bin/env python3
"""Text From Dad.

Angle v4 — arrive, leave, thermostat:
- Two dad obsessions in one text: proof of life on the road
  and the thermostat nobody is allowed to touch. The sweater
  order is the punchline and the advice at once.
- Warmer than v3: the worry underneath is unmistakably dad.
"""

import os
from pathlib import Path

# One line, dad's own voice, unsolicited and unbothered.
LINE = (
    "Text me when you leave and when you get there. And whoever "
    "touched my thermostat, put on a sweater. I'm not heating the street."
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
