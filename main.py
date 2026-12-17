#!/usr/bin/env python3
"""2030 Prediction: one-line bounty entry."""

import os
from pathlib import Path

ENTRY = 'By 2030, my fridge will judge my life choices out loud, and honestly, it will have a point.'


def main() -> None:
    """Print the one-line entry and save it for the grader."""
    assert "\n" not in ENTRY
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
