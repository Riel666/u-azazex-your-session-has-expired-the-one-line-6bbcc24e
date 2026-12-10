#!/usr/bin/env python3
"""Write one line for "Your Session Has Expired: The One-Line Version That Hurts" to /output/entry.txt.

The line is "Your Work Waved Goodbye": the 'your session has expired, please log in again' notice, rewritten as funny and as painful as possible. 116 characters,
inside the competition gate of 1-199 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Your session has expired, please log in again; your three hours of unsaved work waved goodbye from the login screen."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
