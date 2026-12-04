#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

Writes a single fixed plan (one line, 1-240 UTF-8 characters) to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``), the file the
judge reads. The output is fully deterministic: the same bytes on
every run, with no input, no network and no clock involved.
"""

import os
import sys

# The plan, exactly as judged. The $25 split adds up ($12 + $5 + $3 + $5),
# the service and price are named, the week target is checkable
# (2 cars a day x 7 days x $15 = $210), the first step starts Monday
# morning, and the fallback is stated if nobody books by noon.
LINE = (
    "Buy a $12 squeegee, $5 bucket, $3 soap and $5 cloths with the $25; "
    "from Monday morning wash neighbours' cars at $15 each \u2014 two a day "
    "is $210 by Sunday; if no one books by noon, drop to $10 and knock "
    "on the next street."
)

MAX_CHARS = 240


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text.strip() != text or "\n" in text:
        print("entry must be exactly one line with no surrounding space",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
