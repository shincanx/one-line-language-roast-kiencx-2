#!/usr/bin/env python3
"""One-Line Language Roast — entry 2 (COBOL).

Writes a single roast line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is deterministic: the same text on every run.
"""

import os

LINE = "COBOL still runs your bank because nobody alive wants to be the one to tell a 65-year-old program it's fired."


def main():
    # Self-check the bounty gate before writing: 1-160 chars, one line.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
