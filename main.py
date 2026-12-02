#!/usr/bin/env python3
"""The Dinner Table Argument Line - make.fun bounty entry.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt (the gate: UTF-8 text, 1-180 characters).
"""

import os

LINE = (
    "Anyone who salts their food before tasting it "
    "is confessing they never trusted the cook."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not only white space, and a single sentence. Check it here so a bad
# line can never be written by accident.
assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, gate allows 1-180"
assert LINE.strip(), "line must not be only white space"
assert "\n" not in LINE, "entry must be a single line"


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
