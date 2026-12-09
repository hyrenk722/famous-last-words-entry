"""Famous Last Words Before Prod Breaks.

Competition: u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01
Writes one line — the thing an AI coding agent says right before it breaks
production — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

ENTRY = "I asked the model to review its own code, and it said 'looks good to me', which is exactly what I said to it."

MAX_CHARS = 140


def check_gate(text):
    """Return True only if the text passes the competition gate."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) != len(text.strip()):
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    if not check_gate(ENTRY):
        print("gate failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("readback mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
