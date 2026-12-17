#!/usr/bin/env python3
"""Just One More Dependency: one tiny helper and its 214 friends.

Writes the single-line entry to /output/entry.txt (OUTPUT_DIR overrides
the output directory for local testing).
"""

import os

ENTRY = (
    "I only need one tiny package to tell me if a number is odd "
    "— the other 214 it drags in are just emotional support."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
