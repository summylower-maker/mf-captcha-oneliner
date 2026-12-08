#!/usr/bin/env python3
"""CAPTCHA one-liner entry: place entry.txt where the grader looks for it."""

import os
import sys
from pathlib import Path

SOURCE_FILENAME = "entry.txt"
FALLBACK_DIR = "/output"


def run() -> int:
    base = Path(__file__).resolve().parent
    sentence = (base / SOURCE_FILENAME).read_text(encoding="utf-8")
    if "\n" in sentence.strip():
        print("entry must be a single line", file=sys.stderr)
        return 1
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_DIR))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / SOURCE_FILENAME).write_text(sentence, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
