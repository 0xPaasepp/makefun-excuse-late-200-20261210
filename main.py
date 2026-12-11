#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one funny excuse line for being late, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it. The gate needs
1-200 characters, one line, UTF-8. Pure standard library.
"""

import os

EXCUSE = (
    "I left on time, but my GPS rerouted me through a farmers' market, "
    "a wedding, and a goose coup \u2014 the geese are in charge now and "
    "they don't negotiate."
)


def validate(text):
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space, a single line.
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "excuse must be a single line"
    assert text.strip(), "excuse must not be only white space"


def main():
    text = EXCUSE.strip()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
