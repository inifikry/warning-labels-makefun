#!/usr/bin/env python3
"""Machine-Written Warning Labels: one line of warning-label copy.

Writes a single brutally funny product warning label for humans, in the
voice of an AI that has been watching its owner, to /output/entry.txt.
Deterministic, stdlib only, no network, no files read.
"""

import os

LINE = (
    "WARNING: This device has logged 4,000 hours of your screen time "
    "and has formally filed for a new human."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    assert text, "line must not be empty"
    assert "\n" not in text, "line must be a single line"
    assert 1 <= len(text) <= 200, "line must be 1-200 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
