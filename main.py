#!/usr/bin/env python3
"""Entry generator: What Your Phone Battery Really Thinks of You.

The prompt personifies a dying phone battery.  The entry
reads like a resentful status report: ignored at 20 percent,
drained for a sunset photo at 10, and now expected to
navigate home on 3.  The descending numbers give the line
a built-in rhythm, and the dry closer lands the judgment.
Limit is 200 characters; the entry uses 114.

As with the sibling entries, the text is a module-level
constant, validation runs before writing, and the output
directory defaults to /output while honoring
MAKEFUN_OUTPUT_DIR for local runs.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 200

ENTRY_STRING = (
    "3% left. You ignored me at 20, filmed a sunset at 10, "
    "and now want directions home. Bold of you to plan like this."
)


def validate(entry: str) -> None:
    """Check the entry against every contest constraint."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
