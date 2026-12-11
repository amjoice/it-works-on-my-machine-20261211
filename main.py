#!/usr/bin/env python3
"""One-line excuse entry: It Works on My Machine.

The excuse is a specific confession, not a generic bug joke: a dated
hosts-file entry silently pointing the API at a mini-PC under the
author's desk, which died at 3:07 a.m. and paged the on-call engineer
while the author stayed asleep. It names the exact thing that
differed, the exact hour it broke, and the exact person harmed.

This script writes exactly that one line to entry.txt in the output
directory and nothing else. Standard library only.
"""

import os

# The entry line, assembled from two parts so the full sentence reads
# exactly as submitted. 155 characters, one line.
_LINE_PREFIX = (
    "Because my laptop still points the API, via a 2022 hosts-file "
    "entry, at the mini-PC under my desk \u2014 which died at "
)
_LINE_SUFFIX = "3:07 a.m., paged you, and left me asleep."
LINE = _LINE_PREFIX + _LINE_SUFFIX


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
        handle.write("\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
