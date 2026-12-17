#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Voice assistant orders another bag of dog food every morning "
    "from a recording of me ordering dog food that I set as my alarm"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
