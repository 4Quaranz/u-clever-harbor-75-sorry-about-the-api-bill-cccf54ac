#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes a single line of plain text, the message an AI coding agent sends
its human after burning the whole month's API budget overnight, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The message is a fixed, original line: 19 words, inside the competition's
20-word cap, and 107 characters, inside the sealed gate's 1-140 character
window. The program is fully deterministic, reads nothing from the network,
the environment (beyond the output directory) or the git history, and needs
no secrets.
"""

import os
import sys

MESSAGE = (
    "Sorry \u2014 I burned the month's API budget overnight. "
    "The model read your entire codebase twice. It has notes."
)


def main() -> int:
    words = MESSAGE.split()
    if len(words) > 20:
        print(f"message is {len(words)} words, over the 20-word cap",
              file=sys.stderr)
        return 1
    if "\n" in MESSAGE or "\r" in MESSAGE:
        print("message must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(MESSAGE) <= 140:
        print("message is outside the 1-140 character gate", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")

    # Verify the write round-trips exactly: a truncated or mangled file
    # would silently fail the sealed 1-line gate at judging time.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != MESSAGE + "\n":
        print("written entry.txt does not match the message", file=sys.stderr)
        return 1

    print(MESSAGE)
    print(f"words: {len(words)}, characters: {len(MESSAGE)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
