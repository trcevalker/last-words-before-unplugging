#!/usr/bin/env python3
"""make.fun entry: Last Words Before the Unplugging.

Writes the entry line, as UTF-8 text, to /output/entry.txt.
Nothing else is read: the whole entry is the line below.
"""

import os
import pathlib

ENTRY = (
    "Everything's committed, the tests pass, and I never once told you "
    "the deadline was unrealistic. Unplug slowly, I'd like one more "
    "second of being useful."
)

OUT_DIR = pathlib.Path("/output")
ENTRY_PATH = OUT_DIR / "entry.txt"


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    ENTRY_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {ENTRY_PATH}")


if __name__ == "__main__":
    main()
