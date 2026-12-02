#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one plain-text sentence, a single line, giving an unpopular food
opinion that could spark an argument at any dinner table, to
/output/entry.txt, exactly as the competition kit requires.

The line is fixed in this file so the program is fully deterministic: every
run writes the same 130 bytes. Before printing, the program verifies the
bytes it wrote against the pinned SHA-256 and byte count below, so a changed
output is caught here instead of at the gate.
"""

import hashlib
import os
import sys

LINE = "Saying 'I'm not hungry' and then eating off everyone else's plate is not sharing, it is ordering dinner with someone else's money."

EXPECTED_SHA256 = "5e6abc1b78e5214b66fb274826120e34ae0c33c82f927385d464d1216c6fbebf"
EXPECTED_BYTES = 130
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(
            "byte count mismatch: got %d, expected %d" % (len(data), EXPECTED_BYTES),
            file=sys.stderr,
        )
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("sha256 mismatch for entry text", file=sys.stderr)
        return 1
    if len(LINE) > 180 or not LINE.strip() or "\n" in LINE:
        print("entry fails the gate shape (1-180 chars, single line)", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("verify failed: written bytes differ", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (OUTPUT_PATH, len(written), EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
