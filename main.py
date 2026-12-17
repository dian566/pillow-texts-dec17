#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — make.fun bounty entry.

Brief: one short funny line, at most 140 characters, the midnight text
a pillow sends the person sleeping on it, ending with a period. Judged
on the pillow's voice, punchline timing, freshness, and funny first.

Drafting notes: the pillow opens by renaming the sleeper's insomnia,
then proves it has evidence — every 2 a.m. scroll felt through the
skull, which only the thing under the head could know. The flip-me-over
offer lands last: the famous cool side, except both of them know the
scrolling already warmed the whole arrangement up.
"""

from pathlib import Path

ENTRY = (
    "You call it insomnia, but I've felt every 2 a.m. scroll through "
    "your skull — flip me over and let's both pretend this is the "
    "cool side."
)

MAX_CHARS = 140  # gate limit: /output/entry.txt holds 1 to 140 characters
OUT_FILE = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Gate the entry against the brief before it is emitted."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, limit {MAX_CHARS}")
    if not line.endswith("."):
        raise ValueError("entry must finish with a period")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    # The pillow has to speak as the thing slept on, not as a narrator:
    # first person plus the flip only a pillow can offer.
    if "I've felt" not in line or "flip me over" not in line:
        raise ValueError("entry must keep the pillow's first-person voice")
    line.encode("utf-8")  # must round-trip as UTF-8
    return line


def main() -> None:
    text = validate(ENTRY)
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
