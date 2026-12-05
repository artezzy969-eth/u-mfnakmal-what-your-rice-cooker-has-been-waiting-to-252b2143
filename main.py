"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Writes one line, spoken by a rice cooker that has spent years on the
counter watching its person lift the lid mid-cook to peek, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

Python 3 standard library only. Fully deterministic: the line is a fixed
string, so every run writes the same bytes — no randomness, no clock, no
network, and nothing read from anywhere outside this file.
"""

import os
import sys

# The entry, 86 characters. One small habit only the cooker sees — the
# lid lifted to check on rice that has never once lied — with the turn
# saved for the last three words.
LINE = (
    "I have watched you lift my lid to check on me, "
    "as if I have ever once lied about rice."
)

MIN_CHARS = 1
MAX_CHARS = 140


def check_line(line: str) -> None:
    """Refuse to write anything the sealed gate would reject."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # The tie-break favours the smaller text, so keep the bytes small too:
    # for this ASCII line bytes and characters are the same count.
    if len(line.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry must be at most 140 bytes")


def destination() -> str:
    """Where the harness expects the entry: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> int:
    check_line(LINE)
    path = destination()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
