#!/usr/bin/env python3
"""Write the one-line honest restart-required popup to entry.txt.

The popup speaks as the updater itself, and it keeps receipts: every
"Remind me tomorrow" click bought the reader one more tomorrow, and
the account is now empty — there is no 48th. So the debt comes due in
10 minutes, against the unsaved deck, the 2 a.m. draft, and the
train-ticket tab. The sting lands in the last three words: tomorrow
is now.
"""

import os
from pathlib import Path

# Popup voice, snooze-debt receipts, concrete stakes, twist at the
# end: 47 tomorrows bought, no 48th — tomorrow is now.
LINE = (
    "Restart required. 'Remind me tomorrow' bought you 47 "
    "tomorrows; there isn't a 48th. In 10 minutes I close your "
    "unsaved deck, your 2 a.m. draft, and your train-ticket tab. "
    "Tomorrow is now."
)


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-199 UTF-8 characters, no padding
    and no doubled spaces, so the entry the judge reads is exactly the
    line written here, character for character."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("line must not contain doubled spaces")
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
