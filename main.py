#!/usr/bin/env python3
"""The Dinner Table Argument Line — one sharp, funny sentence.

Competition: u-hamsyh-the-dinner-table-argument-line-7ea9b9b1
($2 pot, top 5 paid; gate: /output/entry.txt must be UTF-8 text of
1 to 180 characters, a single line, not only white space).

The program writes exactly one unpopular food opinion to
/output/entry.txt. The line is pinned below: its byte count and
SHA-256 are checked before anything is written, so the artifact the
judge reads is byte-for-byte the line this file was written to carry.

The line:
  Saying 'I'm not hungry' and then eating off everyone else's plate
  is not sharing, it is ordering dinner with someone else's money.
"""

import hashlib
import os

LINE = (
    "Saying 'I'm not hungry' and then eating off everyone else's "
    "plate is not sharing, it is ordering dinner with someone else's "
    "money."
)

EXPECTED_BYTES = 130
EXPECTED_SHA256 = (
    "5e6abc1b78e5214b66fb274826120e34ae0c33c82f927385d464d1216c6fbebf"
)


def main() -> None:
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(
            f"line is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"line sha256 mismatch: {digest}")
    if not 1 <= len(LINE) <= 180 or LINE.strip() == "" or "\n" in LINE:
        raise SystemExit("line fails the 1-180 character single-line gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    print(f"wrote {path}: {len(data)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
