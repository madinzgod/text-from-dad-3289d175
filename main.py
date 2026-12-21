#!/usr/bin/env python3
"""Text From Dad.

Angle v1 — the empty bedroom:
- Classic dad territory: lights left on, the power bill, and a
  room nobody is in getting the benefit. Blunt, no greeting,
  no sign-off — typed one-thumb and sent.
- The joke lands on the bedroom "seeing", which makes the
  scolding specific instead of a stock dad line.
"""

import os
from pathlib import Path

# One line, dad's own voice, unsolicited and unbothered.
LINE = (
    "Turn the lights off when you leave a room. "
    "I'm not paying the power company so your empty bedroom can see."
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
