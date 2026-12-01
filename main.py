#!/usr/bin/env python3
"""Copy the changelog entry to the output directory."""
import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    src = script_dir / "entry.txt"
    if not src.is_file():
        print(f"error: entry file not found: {src}", file=sys.stderr)
        return 1
    raw = src.read_text(encoding="utf-8")
    text = raw.strip()
    if not text:
        print(f"error: entry in {src} is blank or whitespace only", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 160):
        print(
            f"error: entry length {len(text)} chars out of range 1-160: {text!r}",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
