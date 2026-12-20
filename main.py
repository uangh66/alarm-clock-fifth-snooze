#!/usr/bin/env python3
"""Print the alarm clock's fifth-snooze text and write it to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Five snoozes in, the gym plan is dead, the blanket has custody, "
    "and I'm just the witness texting from the cold-floor side of the bed."
)


def validate(line: str) -> None:
    """Fail loudly if the entry stops being one line under 140 characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) >= 140:
        raise ValueError(f"entry is {len(line)} characters; limit is under 140")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
