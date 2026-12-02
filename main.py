#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry (account A).

Writes one warning label for the box a human being comes in to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic, stdlib only.

The label is built from three honest faults every owner recognises:
ignoring instructions, losing the charger, and the eternal
"five minutes away" that takes forty. Witty, not crude; honest, not cruel.
"""

import os
import sys

# Gate from RULES.txt: 1-180 characters, at most 25 words, one plain line.
LIMIT_CHARS = 180
LIMIT_WORDS = 25

HEADER = "WARNING: Contains one (1) human."
FAULTS = [
    "Will ignore instructions,",
    "lose the charger,",
    "and say 'I'm five minutes away' for forty minutes.",
]


def build_label() -> str:
    """Join the header and the fault list into a single label line."""
    return " ".join([HEADER] + FAULTS)


def verify(line: str) -> None:
    if not line.strip():
        raise ValueError("label is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("label must be one line")
    if len(line) > LIMIT_CHARS:
        raise ValueError(
            "label is %d chars, over the %d limit" % (len(line), LIMIT_CHARS)
        )
    if len(line.split()) > LIMIT_WORDS:
        raise ValueError(
            "label is %d words, over the %d limit"
            % (len(line.split()), LIMIT_WORDS)
        )


def main() -> int:
    line = build_label()
    verify(line)
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print("wrote %s: %d chars, %d words" % (target, len(line), len(line.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
