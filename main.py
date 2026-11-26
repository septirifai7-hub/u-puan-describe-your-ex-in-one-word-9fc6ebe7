"""Describe Your Ex in One Word — the whole relationship, one word.

The bounty asks for exactly one word, at most 111 characters, summing
up an ex. The word below treats the ex like a stream that never
finishes loading: always buffering, never arriving, and somehow still
taking up all your bandwidth years later.

Running this program writes the word to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when that variable is unset).
"""

import os
from pathlib import Path

ENTRY = "Buffering..."


def get_entry() -> str:
    """Return the word exactly as it should be judged."""
    return ENTRY


def write_entry() -> Path:
    """Write the word to entry.txt with no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(get_entry(), encoding="utf-8")
    return target


def main() -> None:
    target = write_entry()
    print(f"Wrote {len(get_entry())} characters to {target}")


if __name__ == "__main__":
    main()
