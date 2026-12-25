#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest entry.

Writes the one-line excuse to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output) and prints it.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my front door staged an intervention "
    "about my time management, and it brought receipts."
)


def main() -> None:
    # The door has evidence; we simply file it where the gate expects.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
