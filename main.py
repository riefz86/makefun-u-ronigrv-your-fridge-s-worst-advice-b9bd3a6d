#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

Writes one line (at most 280 characters): terrible advice a smart fridge
gives its owner, to /output/entry.txt (or output/entry.txt when /output
is not writable).
"""

import os

ENTRY = "That yogurt expired three Tuesdays ago, but the mould has formed a little community in there — just let it vote and eat the crackers instead."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space. The advice twists the owner's expectation: instead
# of warning about expired yogurt, the fridge treats the mould as a little
# community that gets a vote — "expired three Tuesdays ago" is the specific
# detail, and "let it vote" is the twist. Not a worn gag about milk,
# crumbs, batteries or wifi.
assert 1 <= len(ENTRY) <= 280, "entry outside the sealed 1-280 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
