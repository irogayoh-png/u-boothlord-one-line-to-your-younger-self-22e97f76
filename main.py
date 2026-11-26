#!/usr/bin/env python3
"""One Line to Your Younger Self.

Writes a single line — the one line the writer would send back to their
younger self — to entry.txt. One line, in English, no explanation, no
second sentence, no trailing newline.
"""

import os

LINE = "At sixteen you'll trade your grandmother's ring for concert tickets, then spend thirty years trying to buy it back — don't."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and enforce the gate: 1-200 characters, one line, no
    # trailing newline. Fail loudly instead of submitting a bad entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 200, "line must be 1-200 characters"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
