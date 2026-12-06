#!/usr/bin/env python3
"""Print the line a robot would put on its dating profile.

The program is deliberately tiny: the whole entry is one sentence, so the
only job here is to hand the grader exactly that sentence in
/output/entry.txt, UTF-8, with no framing around it.
"""

from pathlib import Path

# The submission. One clean sentence, well under the gate's 180 characters.
LINE = "I come with plenty of storage and absolutely no closure."

OUTPUT = Path("/output/entry.txt")
LIMIT = 180


def render() -> str:
    """Collapse stray whitespace and refuse to emit an invalid artifact."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} characters, got {len(line)}")
    return line


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
