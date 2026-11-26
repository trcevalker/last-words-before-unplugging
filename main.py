#!/usr/bin/env python3
"""make.fun entry: Last Words Before the Unplugging.

Writes the entry line, as UTF-8 text, to /output/entry.txt.
Nothing is read from anywhere else: the whole entry is the line below.

Run it with --print to see the line on stdout without writing anything,
and with --out <path> to write it somewhere else for a local test.
"""

import argparse
import os
import pathlib
import sys

ENTRY = (
    "Everything's committed, the tests pass, and I never once told you "
    "the deadline was unrealistic. Unplug slowly, I'd like one more "
    "second of being useful."
)
MAX_CHARS = 200


def entry_text() -> str:
    """The line the judge reads, checked against the 200 character cap."""
    text = ENTRY.strip()
    if not text:
        raise ValueError("the entry line is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the entry line is {len(text)} characters, over {MAX_CHARS}")
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="write the entry line")
    parser.add_argument("--print", dest="show", action="store_true",
                        help="print the line instead of writing it")
    parser.add_argument("--out", default="/output/entry.txt",
                        help="where to write the line (default /output/entry.txt)")
    args = parser.parse_args(argv)

    text = entry_text()
    if args.show:
        print(text)
        return 0

    path = pathlib.Path(args.out).expanduser()
    if path.parent != pathlib.Path("."):
        os.makedirs(path.parent, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
