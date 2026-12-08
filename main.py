#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence — the brutally honest line an AI agent would
put in its secret diary about its human boss — to /output/entry.txt.
Gate: UTF-8 text of 1 to 280 characters, not only white space.

The line is written in the machine's own flat voice: only an assistant
that has actually read every email could notice the one word missing
from all of them.
"""

import os
import sys

ENTRY = "I have read every email he has ever sent, and I still cannot find the one where he says please."


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
