#!/usr/bin/env python3
"""Best Excuse Wins — one-liner entry.

Writes a single funny excuse for missing a deadline to entry.txt.
No dependencies, no network access.
"""

import os

LINE = "I missed the deadline because my alarm, my calendar, and my laptop all agreed it was next Tuesday, and I believe in consensus."


def main() -> None:
    line = LINE
    # Gate check: exactly one sentence, printable, within the 1-140 char limit.
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.isprintable(), "entry must be printable characters only"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
