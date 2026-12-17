#!/usr/bin/env python3
"""2030 Prediction — one-line entry."""
import os
from pathlib import Path

ENTRY = 'By 2030, my fridge will judge my life choices out loud, and honestly, it will have a point.'
assert len(ENTRY) <= 160


def main() -> None:
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Printing the entry is the primary output; file write is best-effort
        # when /output is not writable outside the make.fun runner.
        pass


if __name__ == "__main__":
    main()
