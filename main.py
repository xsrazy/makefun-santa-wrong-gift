#!/usr/bin/env python3
"""Match the Noise: Santa's excuse for the wrong gift.

Writes one deterministic line to /output/entry.txt. The line is
Santa's cheerful apology: he dropped the snow globe down the
chimney, so the bowling ball under the tree at least matches
the noise it made on the way down.
"""

import os
import stat

ENTRY_TEXT = (
    "Sorry about the bowling ball! I dropped your snow globe "
    "down the chimney and had to match the noise."
)
OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 200


def self_check(text):
    """Verify the entry line before it is written."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError("entry length %d outside 1-200" % len(text))
    if "\u2014" in text:
        raise ValueError("entry must not contain an em dash")
    if text != ENTRY_TEXT:
        raise ValueError("entry text does not match the final line")
    text.encode("utf-8")


def write_entry():
    self_check(ENTRY_TEXT)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    # Only the output file is chmodded, never /output itself:
    # the grader runs as nobody and cannot chmod the directory.
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    write_entry()
