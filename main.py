#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to the output directory.

The entry text lives in entry.txt beside this file. This program copies
those exact bytes to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
after checking the competition rules: a single line of 1 to 200
characters that is not only white space.
"""

import os
import sys

MAX_CHARS = 200


def load_entry(source_path):
    """Read and validate the bundled entry, returning its raw bytes."""
    with open(source_path, "rb") as handle:
        data = handle.read()
    text = data.decode("utf-8")
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry.txt is empty or only white space")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry.txt must be a single line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; the limit is %d" % (len(stripped), MAX_CHARS)
        )
    lowered = stripped.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry.txt must not contain a link")
    return data


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    data = load_entry(source)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "wb") as handle:
        handle.write(data)

    with open(destination, "rb") as handle:
        written = handle.read()
    if written != data:
        raise IOError("output bytes do not match entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
