"""One-line world prediction for 2030: funny yet eerily plausible daily life."""
import os
from pathlib import Path

LINE = (
    "In 2030, your toothbrush will refuse to start until you watch a "
    "15-second ad, and you'll call the premium plan 'dental care.'"
)
MAX_CHARS = 180


def main() -> None:
    # Gate: exactly one non-blank line of 1..MAX_CHARS characters.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line fails gate: {len(LINE)} chars, max {MAX_CHARS}")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
