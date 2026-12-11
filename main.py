#!/usr/bin/env python3
"""Write the one-line honest restart-required popup to entry.txt.

The popup speaks as the updater itself: a 15-minute countdown, then it
closes the reader's 40 unsaved tabs, the report due at 9, and the draft
rewritten three times. The sting lands in the last clause — the update
can't wait, but the deadline can.
"""

import os
from pathlib import Path

# Popup voice, countdown, concrete stakes, twist at the end: the update
# can't wait — the deadline can.
LINE = (
    "Restart required to install updates. In 15 minutes we'll close "
    "your 40 unsaved tabs, the report due at 9 a.m., and the draft "
    "you've rewritten three times. The update can't wait \u2014 your "
    "deadline can."
)


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-199 UTF-8 characters, no padding,
    so the entry the judge reads is exactly the line written here."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "Restart required" not in line:
        raise ValueError("line must read as a restart-required popup")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
