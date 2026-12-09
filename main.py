#!/usr/bin/env python3
"""Write the single best instant-noodle upgrade sentence to /output/entry.txt.

Pure standard library only. The entry is one mouth-watering sentence
(max 180 characters) naming a single real-world upgrade: blooming chili
crisp in the hot broth, so its crackling garlic and smoky oil turn plain
noodles into a glossy, fiery, restaurant-worthy bowl.
"""

import os
import stat
import sys

ENTRY = (
    "Bloom a spoonful of chili crisp in the steaming broth so its "
    "crackling garlic, smoky chili oil, and slow-building heat turn "
    "noodles into a glossy, fiery, restaurant-worthy bowl."
)

UPGRADE = "chili crisp"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def collect_errors(text):
    """Collect every gate failure instead of stopping at the first one."""
    errors = []
    if not text.strip():
        errors.append("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        errors.append(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text.encode("utf-8", errors="strict")) > MAX_CHARS:
        errors.append("entry exceeds %d bytes" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.endswith("."):
        errors.append("entry must be exactly one sentence ending in a period")
    if UPGRADE not in text.lower():
        errors.append("entry must name its single upgrade (%r)" % UPGRADE)
    if len(text.split()) < 5:
        errors.append("entry is too short to describe an upgrade")
    return errors


def validate(text):
    """Raise with every failure found, or confirm the entry passes."""
    errors = collect_errors(text)
    if errors:
        raise ValueError("entry failed validation: " + "; ".join(errors))
    return True


def write_entry(text, path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def verify_written(text, path):
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: file differs from entry")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise ValueError("output mode is %o, expected 644" % mode)
    return len(written)


def main():
    validate(ENTRY)
    write_entry(ENTRY, OUTPUT_PATH)
    chars = verify_written(ENTRY, OUTPUT_PATH)
    print("OK: %d chars, %d words, single sentence, mode 0644 -> %s"
          % (chars, len(ENTRY.split()), OUTPUT_PATH))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
