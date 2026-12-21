#!/usr/bin/env python3
"""Validate the fridge-dating-profile entry and copy it to the output directory.

Bounty: Your Fridge Writes Your Dating Profile
Slug: u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d
Rules enforced: exactly one non-empty line, at most 240 characters.
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), with readback.
Stdout: exactly one line - the dating profile itself.
"""
import os
import sys
from pathlib import Path

MAX_CHARS = 240
SOURCE = Path(__file__).resolve().parent / "entry.txt"


def load_entry(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    core = text[:-1] if text.endswith("\n") else text
    if "\n" in core or "\r" in core:
        raise ValueError("entry.txt must contain exactly one line")
    if not core.strip():
        raise ValueError("entry.txt must not be empty")
    if len(core) > MAX_CHARS:
        raise ValueError(f"entry.txt is {len(core)} chars, max is {MAX_CHARS}")
    return core


def main() -> int:
    entry = load_entry(SOURCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(entry + "\n", encoding="utf-8")
    if load_entry(out_path) != entry:
        raise RuntimeError("readback mismatch after writing output")
    print(entry)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
