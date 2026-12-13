#!/usr/bin/env python3
"""Bathroom Mirror Note entry for make.fun.

Writes one funny one-line note to /output/entry.txt as UTF-8,
with no trailing newline. Standard library only.
"""

import os
from pathlib import Path

NOTE = (
    "You hit snooze three times, so last-night you is now in charge: "
    "shower, teeth, go. Compliments after coffee."
)


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(NOTE.encode("utf-8"))


if __name__ == "__main__":
    main()

# Angle: last-night self takes command after three snoozes; compliments wait until coffee.
