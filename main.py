#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun program/v1 entry.

Writes the one line a GPS says out loud at the moment it finally gives
up on you, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set).
"""

import os
from pathlib import Path

LINE = "Your destination is on the left. Mine is anywhere but here."


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1-200 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
