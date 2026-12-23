#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave — make.fun entry.

Writes a single plain-text line, at most 160 characters, in the
elevator's own first-person voice, excusing why it stopped between
floors. No URLs, no hashtags.

The joke works by denial plus blame-shifting: the elevator refuses
the word "stopped", rebrands the failure as theatre ("paused for
dramatic effect"), then pins the delay on the passengers' small
talk — so the machine sounds vain, passive-aggressive, and faintly
proud of the inconvenience. The cables needing "a moment to
process" gives the excuse a physical image instead of a generic
apology, which is what makes it land as an excuse rather than a
status message. Revised after a read-through: the semicolon keeps
the denial and the rebrand in one breath, exactly how a cornered
elevator would deliver it.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=/tmp/elevator-out python3 main.py

The entry line is printed to stdout, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: /output/entry.txt), and the
character count is reported on stderr so stdout stays clean.
Rebuilt in a fresh session so the transcripts bundle covers the
full authorship of every file in this entry.
"""

import os
import re
import sys
from pathlib import Path

ENTRY_LINE = (
    "I didn't stop between floors; I paused for dramatic effect "
    "because even my cables needed a moment to process your small talk."
)

MAX_LENGTH = 160


def validate(line: str) -> None:
    """Validate the entry against the bounty brief.

    Rules: exactly one plain-text line, at most 160 characters,
    no URLs, and no hashtags. Raises ValueError on any violation
    so a bad edit fails loudly instead of shipping a bad entry.
    The check runs before any file is written, so an invalid
    line can never overwrite a previously good entry.txt.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_LENGTH} characters, got {len(line)}"
        )
    if re.search(r"https?://|www\.", line, flags=re.IGNORECASE):
        raise ValueError("entry must not contain URLs")
    if "#" in line:
        raise ValueError("entry must not contain hashtags")


def main() -> int:
    validate(ENTRY_LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")

    print(ENTRY_LINE)
    print(f"characters: {len(ENTRY_LINE)}", file=sys.stderr)
    print(f"written: {output_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
