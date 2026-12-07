#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original one-line joke about office life to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

The joke (111 characters, exactly one sentence):

    My manager told me to think outside the box, so I started
    working from home, where the box can't see my screen.

Design: the setup borrows the most tired management cliche in the
office ("think outside the box") and the punchline takes it
literally — the "box" becomes the office itself, and working from
home is the escape hatch. One read, one turn, no padding.
"""

import os

JOKE = (
    "My manager told me to think outside the box, so I started "
    "working from home, where the box can't see my screen."
)


def _validate(joke: str) -> None:
    """Guard the entry before writing: one sentence, 1-199 chars, no
    control characters other than the sentence-final full stop."""
    if not 1 <= len(joke) <= 199:
        raise ValueError(f"joke must be 1-199 chars, got {len(joke)}")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in joke):
        raise ValueError("joke must not contain control characters")
    if joke.count(".") != 1 or not joke.endswith("."):
        raise ValueError("joke must be exactly one sentence ending in '.'")


def main() -> None:
    _validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
