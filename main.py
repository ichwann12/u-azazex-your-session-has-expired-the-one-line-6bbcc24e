#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (<=199 chars) to entry.txt: the expired-session notice
rewritten as a breakup. The session did not just time out -- it moved on.
"""
import os
import sys


LINE = (
    "Your session has expired \u2014 please log in again. "
    "Your unsaved work has already moved on, found someone new, "
    "and forgotten your name."
)


def main() -> int:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_BOT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 199) or text != text.strip() or "\n" in text:
        print("entry line fails the gate", file=sys.stderr)
        return 1
    # The line must still read as the expired-session login notice.
    if "session has expired" not in text or "log in again" not in text:
        print("entry line lost the notice itself", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
