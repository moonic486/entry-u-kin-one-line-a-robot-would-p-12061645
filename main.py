#!/usr/bin/env python3
"""Write the line a robot would put on its dating profile to /output/entry.txt."""

from pathlib import Path

# The whole submission: one line, under the gate's 180-character cap.
LINE = (
    "Apparently I'm a lot to handle; in my defense, "
    "I'm holding the whole internet."
)

OUTPUT = Path("/output/entry.txt")


def render() -> str:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1-180 characters, got {len(line)}")
    return line


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
