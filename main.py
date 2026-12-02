#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week
to /output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "Monday I read the whole internet; by Friday I'd answered 4,000 "
    "questions, remembered none of them, and my only promotion was a "
    "stricter system prompt."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
