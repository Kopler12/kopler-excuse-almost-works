#!/usr/bin/env python3
"""The Excuse That Almost Works — make.fun entry.

Writes the single-line excuse a gamer texts the boss to skip work
during GTA 6 launch week to ``OUTPUT_DIR/entry.txt`` (default ``/output``).

The line itself is the whole entry: one line of plain text, at most
20 words, written to sound like a hurried text from someone who went
to pick up the game and got swallowed by retail bureaucracy instead.
"""

import os
import sys

# The entry line: 18 words, 91 characters, one line, no trailing newline.
LINE = "Stuck at the shop, they gave me the wrong GTA 6 edition and the returns queue hasn't moved."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line: str) -> None:
    """Check the line against the competition's gate and brief."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry line is {len(words)} words, over the {MAX_WORDS} limit"
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # newline="" plus no trailing "\n": the gate counts every byte,
    # so the file must be exactly the line and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read it back: the graded file must be byte-for-byte the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("entry.txt does not match the entry line byte-for-byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
