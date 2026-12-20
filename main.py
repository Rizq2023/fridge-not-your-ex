#!/usr/bin/env python3
"""Write the fridge's 2 AM grumble to entry.txt in the output directory."""

import os
import sys

LINE = (
    "At 2 AM you opened me six times, took nothing, and whispered sorry. "
    "I'm a fridge, Daniel, not the ex who blocked you."
)
MAX_CHARS = 139


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("ENTRY_OUT") or os.getcwd()


def validate(line):
    """Refuse anything the one-line gate would reject, before writing."""
    if line != line.strip():
        sys.exit("entry has leading or trailing whitespace")
    if any(ord(char) < 32 for char in line):
        sys.exit("entry contains a control character")
    if not 1 <= len(line) <= MAX_CHARS:
        sys.exit(f"entry is {len(line)} characters, gate is 1-{MAX_CHARS}")
    return line


def main():
    line = validate(LINE)
    target = output_dir()
    try:
        os.makedirs(target, exist_ok=True)
    except OSError:
        target = os.getcwd()
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != line + "\n":
            sys.exit("read-back does not match the entry line")
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
