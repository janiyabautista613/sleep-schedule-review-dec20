# SPDX-License-Identifier: MIT
"""Write one funny one-line review of my own sleep schedule.

The line is built as a tiny three-act schedule: a respectable 10 p.m.
bedtime, revenge freedom that runs until 3 a.m., and a 7 a.m. alarm
that takes the freedom back.  Keeping it in one sentence and well
under the 140-character gate is part of the joke's timing.
"""

from pathlib import Path

LINE = (
    "My sleep schedule gets one star: bedtime is 10, freedom runs "
    "till 3, and my 7 a.m. alarm repossesses it with interest."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return ``line`` if it satisfies the one-line gate, else raise."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over {MAX_CHARS}")
    return line


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
