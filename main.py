#!/usr/bin/env python3
"""Write a one-line late-to-work excuse as an App Store listing."""

import os
from pathlib import Path

ENTRY = (
    "LateMate turns panic into polish: tap once for a boss-ready late excuse—"
    "'My GPS rerouted me through a parade'—pick a tone, send, download free!"
)

# The brief caps the excuse at 160 characters on a single line.
assert len(ENTRY) <= 160 and "\n" not in ENTRY


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
