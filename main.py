#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

A tiny program: it writes a single line to /output/entry.txt, which the
judge reads two at a time. The line is the entry; nothing else is judged.
"""

import os
from pathlib import Path

LINE = "My cat walked across my keyboard and submitted my resignation, so I spent the meeting talking HR out of it."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
