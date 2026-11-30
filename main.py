#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line, in the washing machine's own voice, to
/output/entry.txt. Pure standard library; no network, no model calls.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only white space, a single line.
"""

import os

LINE = "I spin at 1,400 RPM and walk across the laundry room on my own — and somehow I'm the dramatic one in this house."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("refusing to write an empty entry")
    if len(text) > 280:
        raise SystemExit(f"entry too long: {len(text)} chars (max 280)")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
