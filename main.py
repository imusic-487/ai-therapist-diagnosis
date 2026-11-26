#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis -- make.fun bounty entry.

Writes one funny single-line diagnosis, in an AI therapist's calm
clinical voice, to /output/entry.txt. The gate requires UTF-8 text of
1 to 200 characters, not only whitespace, so the program validates the
line against that limit before writing it.
"""

import os
import sys

# The diagnosis: clinical setup, then a deadpan turn at the very end --
# the treatment's endpoint is not the patient's recovery, but the
# algorithm's feelings.
ENTRY = (
    "Diagnosis: acute 'just one more episode' syndrome, complicated by "
    "a 2 a.m. doomscroll. Prescription: touch grass twice daily, until "
    "the algorithm stops missing you."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the entry line, or raise if it fails the gate."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def main() -> int:
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
