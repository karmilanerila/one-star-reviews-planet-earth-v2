#!/usr/bin/env python3
"""One-star review of Planet Earth (V2).

Writes a single-line, one-star review of Planet Earth to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

Angle (V2): gravity as an unwanted subscription you can never cancel.
V1 attacked the planet's spin / having to walk everywhere; this entry
attacks a totally different complaint, so the judge sees a fresh line.

The gate requires UTF-8 text of 1 to 159 characters, a single line,
and not only whitespace. The review is checked against those limits
before anything is written.
"""

import os
import stat
import sys

# The review itself: one line, 91 characters, no trailing newline.
REVIEW = (
    "One star. Gravity is a subscription I never signed up for, "
    "and the cancel button is broken."
)

MAX_CHARS = 159


def resolve_output_dir() -> str:
    """Return the directory the grader expects the entry in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def normalise(text: str) -> str:
    """Strip accidental trailing spaces; the gate counts every byte."""
    cleaned = text.strip()
    if cleaned != text:
        validate(cleaned)
    return cleaned


def validate(text: str) -> None:
    """Fail loudly if the review would not pass the gate."""
    if not text or not text.strip():
        raise ValueError("review is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"review is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    # The gate reads the file as UTF-8; make sure the bytes round-trip.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("review is not clean UTF-8 text")


def main() -> int:
    review = normalise(REVIEW)
    validate(review)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(review.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read the file back: the grader's collector must see exactly
    # the bytes we intended, nothing more and nothing less.
    with open(path, "rb") as handle:
        written = handle.read()
    if written.decode("utf-8") != review:
        raise RuntimeError(f"read-back mismatch in {path}")
    print(f"wrote {len(review)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
