#!/usr/bin/env python3
"""Write the competition artifact: one CAPTCHA one-liner, byte-identical every run."""

import os
from pathlib import Path

LINE = (
    "Please select all nine fire hydrants. I only need three. "
    "The other six are so we're clear about who asks and who clicks."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the artifact is exactly one line, 1-200 UTF-8 chars.
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
