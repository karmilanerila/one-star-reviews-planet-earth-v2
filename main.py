#!/usr/bin/env python3
"""One-star review of Planet Earth, V2.

The entry is a single plain-text line (1-159 chars) written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Angle: the ocean paradox. Earth is
mostly water and none of it is drinkable -- a concrete object (the
ocean), one hard number (71%), one surprising twist (undrinkable),
framed as a review ("False advertising").

V1 ("The planet spins at 1,000 mph and I still have to walk
everywhere") scored 496285, rank 979/1857 in R1 -- a mild irony that
landed mid-field. V2 attacks the same judge criteria (specific and
surprising complaint, tightly written, reads as a review) with a
sharper, fact-anchored paradox instead of a generic observation.
"""

import os
import stat
import sys

REVIEW = (
    "One star. The planet is 71% ocean and not a single drop is "
    "drinkable. False advertising."
)

MIN_CHARS = 1
MAX_CHARS = 159


def check_review(text):
    """The sealed scorer accepts 1-159 chars of non-blank UTF-8 text."""
    if not isinstance(text, str):
        raise TypeError("review must be text")
    if not text.strip():
        raise ValueError("review must not be blank")
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError("review must be 1-159 chars, got %d" % size)
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    text.encode("utf-8")
    return text


def output_path():
    """Resolve the grader output dir; default matches the kit."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    text = check_review(REVIEW)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    sys.stdout.write("wrote %s (%d chars)\n" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
