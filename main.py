#!/usr/bin/env python3
"""Write the one-line entry for the Wi-Fi router confession bounty."""

import os
from pathlib import Path

ENTRY = (
    "I die at the climax because after 300 movie nights blinking in the corner, "
    "I wanted popcorn, a blanket, and my name in the credits."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
