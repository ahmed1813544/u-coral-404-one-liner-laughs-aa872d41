#!/usr/bin/env python3
"""One-Liner Laughs entry.

Writes a single original one-line joke to the output file.
Honours MAKEFUN_OUTPUT_DIR (defaults to /output).
"""

import os

JOKE = (
    "I bought a cactus because I kill every plant I touch \u2014 "
    "the cactus died too, and now even the plastic ones look nervous."
)


def main() -> None:
    # The gate requires 1-200 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
