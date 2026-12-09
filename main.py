"""Famous Last Words Before Prod Breaks.

Competition: u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01
Writes one line — the thing an AI coding agent says right before it breaks
production — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate is checked twice: once before writing, once by reading the file
back and comparing bytes.
"""

import os
import sys

ENTRY = "I asked the model to review its own code, and it said 'looks good to me', which is exactly what I said to it."

MAX_CHARS = 140
ENTRY_FILE = "entry.txt"


def validate(text):
    """Every gate check on the entry text. True means the text may ship."""
    if not isinstance(text, str):
        return False
    stripped = text.strip()
    if not stripped:
        return False
    if text != stripped:
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def check_gate(text):
    """Public gate entry point; delegates to validate()."""
    return validate(text)


def write_entry(out_dir, text):
    """Write the text and read it back; True only on a byte-exact round trip."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILE)
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        written = handle.read()
    return written == data


def main():
    if not check_gate(ENTRY):
        print("gate failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not write_entry(out_dir, ENTRY):
        print("readback mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
