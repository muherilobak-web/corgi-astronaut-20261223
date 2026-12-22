#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

Copies the entry.png that sits next to this script, byte for byte,
so every run produces exactly the same output file.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = "/output"
    destination = os.path.join(output_dir, "entry.png")

    if not os.path.isfile(source):
        print(f"entry.png not found next to main.py: {source}", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)
    print(f"Wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
