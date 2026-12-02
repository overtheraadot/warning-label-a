"""The Most Honest Warning Label for Humans (make.fun).

Competition: u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6
("The Most Honest Warning Label for Humans", closes 2026-12-03T14:20Z).

The entry is a single warning label for the box of a human being:
a plain one-line sentence, at most 25 words, funny and painfully
accurate. It reads like a real printed warning, names a truth almost
everyone recognises in themselves (saying "I'm five minutes away"
long before leaving), and lands through understatement rather than
shock — quotable enough to repeat to a friend.

Running this program writes exactly that one line to /output/entry.txt.
"""

LINE = 'WARNING: This human will say "I\'m five minutes away" while still in bed.'


def check() -> None:
    """Assert the line is a single non-blank line of 1-140 UTF-8 chars."""
    assert LINE, "line must not be empty"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    LINE.encode("utf-8")


def main() -> None:
    check()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
