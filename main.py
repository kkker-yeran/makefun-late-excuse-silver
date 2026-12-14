#!/usr/bin/env python3
"""Write a single-line late excuse entry to a text file."""

import argparse
import os
import sys
from pathlib import Path

ENTRY = "Sorry I'm late — I helped an old lady carry her groceries up three flights, and she paid me back with her entire life story."


def validate(entry: str) -> str:
    """Validate that the entry is a single non-empty line."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write the late excuse entry.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="output file path (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    try:
        entry = validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)

    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
