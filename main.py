#!/usr/bin/env python3
"""Write one line: an excuse for wearing pajamas all day.

The excuse stacks absurd, concrete effort — ironed pajamas, buttons, a
matching top, done at 9 a.m. — in a defensive human voice, then flips the
status order in the final words: after all that, jeans would be the
downgrade. At 121 characters it sits inside the 1-200 gate.
Deterministic, stdlib only, no network.
"""
import os
import sys

LINE = (
    "I ironed my good pajamas \u2014 buttons, matching top \u2014 at 9 a.m., "
    "and after all that effort, jeans would just be a downgrade."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
