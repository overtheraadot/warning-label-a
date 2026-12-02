#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry, account A.

A deterministic, stdlib-only program. It writes the warning label that
should be printed on the box a human being comes in to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The label lists three faults every owner recognises at once: the human
ignores instructions, loses the charger, and is always "five minutes
away" for forty minutes. Witty by understatement, honest without cruelty,
and formatted the way a real warning label reads.
"""

import os
import sys
from pathlib import Path

# Sealed gate, RULES.txt: 1-180 characters, at most 25 words, one line.
CHAR_LIMIT = 180
WORD_LIMIT = 25

LABEL_HEADER = "WARNING: Contains one (1) human."
LABEL_FAULTS = (
    "Will ignore instructions,",
    "lose the charger,",
    "and say 'I'm five minutes away' for forty minutes.",
)

ENTRY = " ".join([LABEL_HEADER, *LABEL_FAULTS])


def validate_entry(text: str) -> None:
    """Fail loudly unless the label passes every rule in RULES.txt."""
    if not text.strip():
        raise ValueError("label is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("label must fit on a single line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            f"label is {len(text)} characters, over the {CHAR_LIMIT} limit"
        )
    word_count = len(text.split())
    if word_count > WORD_LIMIT:
        raise ValueError(
            f"label is {word_count} words, over the {WORD_LIMIT} limit"
        )


def emit(text: str) -> Path:
    """Write the validated label to entry.txt and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="\n")
    return target


def main() -> int:
    validate_entry(ENTRY)
    target = emit(ENTRY)
    print(
        f"wrote {target}: {len(ENTRY)} chars, "
        f"{len(ENTRY.split())} words"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
