#!/usr/bin/env python3
"""Emit the line a robot would put on its dating profile.

The bounty is a single sentence, so this program's only real job is to hand
the grader exactly that sentence at /output/entry.txt: UTF-8, no framing and
well inside the gate's 180-character cap. A --stdout switch makes the same
artifact printable for a local check without writing outside the repository.
"""

import sys
from pathlib import Path

# The entry. One clean sentence, comfortably under the gate's 180 characters.
LINE = "I come with plenty of storage and absolutely no closure."

OUTPUT = Path("/output/entry.txt")
LIMIT = 180


def render() -> str:
    """Return the artifact, refusing anything the gate would reject."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} characters, got {len(line)}")
    return line


def main(argv: list[str]) -> None:
    text = render()
    if "--stdout" in argv:
        sys.stdout.write(text)
        return

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
