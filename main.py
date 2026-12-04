#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — entry program.

Writes a single patch-note line for Planet Earth v2.0 to
/output/entry.txt, as the make.fun bounty requires.

The note is a genuine changelog line: a fix that finally shipped,
recasting something true and mildly annoying about the world as a
software change, in a straight engineer's voice. The last 10% of a
phone battery draining faster than the first 90% is one of those
small, universal, quietly absurd facts of life on Earth — the kind of
bug a v2.0 patch would finally admit to and fix. The line spends
almost no words on setup: the inverted proportion is the whole turn.
"""

from __future__ import annotations

import os
import sys

# The patch note. One line, straight changelog voice, no setup, no
# explanation of the joke — the inverted proportion is the turn.
PATCH_NOTE = (
    "Fixed: the last 10% of battery no longer drains "
    "faster than the first 90%."
)

# The sealed scorer gates on 1..180 characters of UTF-8 text that is
# not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 180

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def build_note() -> str:
    """Return the single patch-note line, validated against the gate."""
    note = PATCH_NOTE.strip()
    if not note:
        raise ValueError("patch note is empty")
    if len(note) < MIN_CHARS or len(note) > MAX_CHARS:
        raise ValueError(
            f"patch note is {len(note)} characters; "
            f"the gate requires {MIN_CHARS}..{MAX_CHARS}"
        )
    if "\n" in note or "\r" in note:
        raise ValueError("patch note must be a single line")
    # Round-trip through UTF-8 so a stray non-encodable character fails
    # here, loudly, instead of at the grader.
    note.encode("utf-8")
    return note


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    output_path = argv[0] if argv else os.environ.get(
        "PATCH_NOTE_OUTPUT", DEFAULT_OUTPUT_PATH
    )
    note = build_note()
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    # No trailing newline: the file holds exactly the gated line.
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(note)
    # Read it back and re-validate: a disk or encoding failure must
    # fail loudly here instead of shipping a bad file to the grader.
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != note:
        raise ValueError(
            f"read-back mismatch: wrote {len(note)} characters, "
            f"file holds {len(written)}"
        )
    print(f"wrote {len(note)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
