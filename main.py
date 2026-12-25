"""Fern on a Growth Plan -- one-line world prediction for 2030.

The field is saturated with judging fridges, premium subscriptions and
AI calendars, so this goes corporate-botanical instead: eerily
plausible everyday bureaucracy, with the pun saved for the last clause.
Gate: one plain-text English line, at most 180 characters.
"""
import os
from pathlib import Path

LINE = (
    "In 2030, your houseplant gets a quarterly performance review, "
    "and the fern by the sink is put on a growth plan for 'low visibility.'"
)
MAX_CHARS = 180


def main() -> None:
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("entry must be exactly one clean line")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
