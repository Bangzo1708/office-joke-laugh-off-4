#!/usr/bin/env python3
"""One-line office joke entry for the make.fun Laugh-Off bounty.

Writes exactly one line -- the joke -- to /output/entry.txt with no
trailing newline. Deterministic: every run writes the same bytes.
"""

import os
import sys

JOKE = "I asked for a standing desk and got a performance improvement plan \u2014 apparently I wasn't standing out enough."

OUTPUT_PATH = "/output/entry.txt"


def validate(joke: str) -> None:
    """Fail loudly if the joke breaks any bounty rule."""
    if not isinstance(joke, str):
        raise ValueError("joke must be a string")
    if not joke.strip():
        raise ValueError("joke must not be blank or only whitespace")
    if len(joke) < 1 or len(joke) > 200:
        raise ValueError(f"joke must be 1-200 characters, got {len(joke)}")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if joke != joke.strip():
        raise ValueError("joke must not start or end with whitespace")


def main() -> int:
    validate(JOKE)
    data = JOKE.encode("utf-8")
    # Round-trip check: the bytes we write must decode back cleanly.
    data.decode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Verify what landed on disk is exactly the validated joke, no more.
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != data:
            raise ValueError("written bytes do not match the joke")
    return 0


if __name__ == "__main__":
    sys.exit(main())
