"""The Office One-Liner Open — entry program.

Writes one short joke about office life to /output/entry.txt
($MAKEFUN_OUTPUT_DIR when set, else /output), then validates the
gate on read-back: UTF-8 text, a single line, 1-280 characters.

Deterministic and offline: no network, no secrets, no randomness.
"""

import os
import sys

# Competition gate: /output/entry.txt must be UTF-8 text of 1-280 chars.
MAX_CHARS = 280

JOKE = (
    "I expensed a $4 coffee and Finance asked for a receipt, "
    "a justification, and \u2014 I suspect \u2014 a character witness."
)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text: str) -> None:
    """Enforce the competition gate on the written text."""
    if not text or text.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    if text.startswith("\ufeff"):
        raise ValueError("entry must not start with a BOM")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")


def main() -> int:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)

    with open(path, "r", encoding="utf-8") as f:
        written = f.read()

    if written != JOKE:
        raise ValueError("read-back mismatch: entry.txt differs from JOKE")
    validate(written)

    print(written)
    print(f"chars: {len(written)}  bytes: {len(written.encode('utf-8'))}",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
