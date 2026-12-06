#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single line — the warning I wish I could send back to myself
moments before that one trade — to /output/entry.txt.
"""

import os
import sys

LINE = (
    "Past me, listen: that 100x long on the coin a stranger shilled "
    "at 2 a.m. gets liquidated before your alarm goes off — close the "
    "tab and keep the rent money."
)


def main() -> int:
    text = LINE.strip()
    if not text or len(text) > 280:
        print(f"entry must be 1-280 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("entry must be valid UTF-8 text", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
