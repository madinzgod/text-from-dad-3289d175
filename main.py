#!/usr/bin/env python3
"""Text From Dad.

Angle v3 — the $9 coffee:
- Dad economics: a thermos from 2007 still works, so a $9
  coffee is not a drink, it is a financial decision he gets
  to audit. The house payment line makes it sting.
- Specific numbers ($9, 2007) beat generic thrift advice.
"""

import os
from pathlib import Path

# One line, dad's own voice, unsolicited and unbothered.
LINE = (
    "You paid $9 for coffee? I have a thermos from 2007 that still "
    "works. That's not a drink, that's a house payment with foam."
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
