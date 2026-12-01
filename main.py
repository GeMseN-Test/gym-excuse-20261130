#!/usr/bin/env python3
"""Gym excuse entry for make.fun's 'The Funniest Gym Excuse' bounty.

Writes one line — the funniest excuse for skipping the gym today —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no time, no randomness, no network, stdlib only.
Two runs produce byte-identical output.
Gate: the line is 115 characters, inside the 1-200 character gate,
written with no trailing newline so the file holds exactly the line.
"""

import os
from pathlib import Path

LINE = (
    "My watch cheered when I climbed the stairs to my flat, "
    "so as far as my wrist is concerned, I already trained today."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = Path(out_dir) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
