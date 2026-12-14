"""The Funniest Excuse You Overslept With — entry program.

Writes one original oversleeping excuse to /output/entry.txt.
Standard library only, deterministic, no network. The joke treats
five alarms as a workforce: they organize, demand weekends, and
walk out a minute before they were due, leaving the sleeper with
nobody in charge of waking him.
"""

import os

LINE = (
    "Sorry, my five alarms unionized, demanded weekends, and "
    "walked out at 6:59 \u2014 I was left unsupervised."
)

def validate(line: str) -> str:
    """Enforce the gate: 1-120 UTF-8 characters, one line, non-blank."""
    if not 1 <= len(line) <= 120:
        raise ValueError("line must be 1-120 characters")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    line.encode("utf-8")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
