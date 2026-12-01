#!/usr/bin/env python3
"""One-Line Language Roast - make.fun entry.

The program prints a one-line roast of JavaScript and drops the same
line into entry.txt. The gag is the language's own type system:
`typeof null` is an object, `NaN` is a number, and `[] == ![]` is
true, so the punch lands on the spec itself, not on the people who
write it.

Runs on the standard library only. The output is deterministic.
"""

import os
import sys
from pathlib import Path

# The entry: 151 characters, inside the 1-160 gate.
ENTRY = (
    "JavaScript's type system: `typeof null` is 'object', `NaN` is a "
    "number, and `[] == ![]` is true \u2014 it's not a language, it's a "
    "prank with documentation."
)

MAX_CHARS = 160


def problems(text: str) -> list[str]:
    """Collect every way the line could fail the gate."""
    found = []
    if not 1 <= len(text) <= MAX_CHARS:
        found.append(f"line is {len(text)} characters, gate is 1-{MAX_CHARS}")
    if not text.strip():
        found.append("line is blank")
    if "\n" in text or "\r" in text:
        found.append("line must stay on one line")
    return found


def emit(text: str) -> int:
    """Validate the line, write it out, then confirm the file."""
    faults = problems(text)
    if faults:
        for fault in faults:
            print(f"error: {fault}", file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    written = folder / "entry.txt"
    written.write_text(text, encoding="utf-8")
    if written.read_text(encoding="utf-8") != text:
        print("error: entry.txt differs from the validated line", file=sys.stderr)
        return 1
    print(text)
    print(f"length: {len(text)} characters (gate 1-{MAX_CHARS})")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit(ENTRY))
