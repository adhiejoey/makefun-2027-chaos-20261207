#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

Writes one line (<=140 chars) forecasting how chaotic the 2027
economic crisis will be, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python standard library only.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. Only a valid entry goes before
the judge.
"""

import os
import sys

ENTRY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 140


def main() -> int:
    with open(ENTRY_FILE, "rb") as fh:
        raw = fh.read()

    # Gate: must be valid UTF-8.
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    # Gate: 1-140 characters, not only white space.
    # The file ships with a trailing newline; the entry itself is the
    # single line, so measure the line without its line terminator.
    line = text.rstrip("\r\n")
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if line.strip() == "":
        print("error: entry is only white space", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    # Gate: no control characters — the entry must be plain readable
    # text, so reject C0 controls (e.g. tab, NUL), DEL, and C1 controls
    # smuggled into the line. Newlines are already rejected above.
    bad = [ch for ch in line if ord(ch) < 0x20 or 0x7F <= ord(ch) < 0xA0]
    if bad:
        print(
            "error: entry contains control character(s): "
            + ", ".join(f"U+{ord(ch):04X}" for ch in sorted(set(bad))),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Copy byte-for-byte, then verify the copy is identical.
    with open(out_path, "wb") as fh:
        fh.write(raw)
    with open(out_path, "rb") as fh:
        copied = fh.read()
    if copied != raw:
        print("error: output copy differs from entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
