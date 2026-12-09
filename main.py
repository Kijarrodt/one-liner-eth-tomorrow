#!/usr/bin/env python3
"""One-liner: the sharpest ETH price call for tomorrow."""

import os

def entry_text() -> str:
    """Return the one-line ETH price call, exactly as submitted."""
    return "ETH closes tomorrow near $1,380. Three straight down closes, sellers defending $1,440, and negative funding keep the tape heavy, so the slide continues. Wrong if ETH reclaims $1,470."


OUTPUT = "/output/entry.txt"


def main() -> None:
    entry = entry_text()
    if len(entry) != 182:
        raise ValueError(f"entry must be 182 chars, got {len(entry)}")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
