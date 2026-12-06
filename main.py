"""One Line, 2027 — a single bold prediction for make.fun.

Writes the competition entry to ``entry.txt`` inside the output
directory given by ``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``).
The line is a fixed, pre-written sentence: a specific, dated Bitcoin
prediction for 2027, built around the 5 December 2026 crash low of
$40,833 and a hard reversal in its final clause.
"""

import os
from pathlib import Path

# The entry: one sentence, no hedging, exact prices and dates.
ENTRY_LINE = (
    "Bitcoin bottomed at $40,833 on 5 December 2026; "
    "on 5 December 2027 it closes above $250,000, "
    "and the obituaries get recycled as confetti."
)


def resolve_output_dir() -> Path:
    """Return the directory the entry file belongs in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen)


def main() -> None:
    # Self-check: the competition gate requires 1 to 200 characters.
    if not 1 <= len(ENTRY_LINE) <= 200:
        raise ValueError(
            f"Entry line is {len(ENTRY_LINE)} characters; "
            "the competition requires 1 to 200."
        )
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(f"Wrote {entry_path} ({len(ENTRY_LINE)} characters)")


if __name__ == "__main__":
    main()
