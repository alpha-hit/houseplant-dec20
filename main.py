"""One Line From a Houseplant That Has Given Up — make.fun entry.

Candidate lines drafted for this entry:

1. "I quit leaning for the window light in March; nobody here notices
   a leaf until it is on the floor."
   Rejected: the March detail is specific, but the second half explains
   the joke instead of landing it, and the rhythm sags.

2. "Tell the watering can to keep its Sundays — I live on dust and
   apologies now."
   CHOSEN: the most specific of the three (a named day, a named object),
   the freshest angle (the plant dismisses the watering can itself, not
   just the owner), and the tightest wording — "dust and apologies" says
   neglect and guilt in three words, and "now" quietly marks that the
   giving up already happened.

3. "The neighbour you paid to water me sends you photos of her own fern,
   and honestly, I respect it."
   Rejected: a fun twist, but it reads as a story about the neighbour
   rather than the plant's own resignation, and it is the longest line.
"""

import os

LINE = "Tell the watering can to keep its Sundays — I live on dust and apologies now."


def check(line: str) -> None:
    """Gate checks: one clean line, 1-160 characters, nothing else."""
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    assert line == line.strip(), "no leading/trailing space"
    assert "\n" not in line and "\r" not in line, "single line only"
    assert all(ord(ch) >= 32 and ord(ch) != 127 for ch in line), (
        "no control characters"
    )


def main() -> None:
    check(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
