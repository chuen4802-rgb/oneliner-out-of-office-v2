#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to /output/entry.txt.

The line was chosen from twelve candidates scored against the judge's
brief (real auto-reply, warm on first read, a laugh without meanness,
a voice specific enough to belong to someone, readable at a glance).
The winner: a bookish, self-deprecating person returning a library book
three years overdue. The joke lands on the author, never on the reader,
and no crowded motif from the field (plants, cats, fishing, hammocks,
seagulls, weak Wi-Fi, beach Mondays) appears in it.

Deterministic: the same fixed string is written on every run.
Standard library only. No network, no randomness, no input files.
"""

import os
from pathlib import Path

ENTRY = (
    "Out of office until Monday \u2014 returning a library book "
    "three years overdue. Your email can wait; the librarian cannot."
)

# The gate requires 1-120 characters, not only white space, and the file
# is written with no trailing newline so the counted text is exactly this.
assert 1 <= len(ENTRY) <= 120, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
