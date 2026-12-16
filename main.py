#!/usr/bin/env python3
"""Write the cat's 3 A.M. text to entry.txt.

The joke: the cat has not just spotted a moth, it has spent an hour
trying to handle the situation itself before resorting to texting its
human. The complaint at the end is not fear, it is wounded dignity --
the moth does not respect it. Lowercase, unhurried texting voice and
that small, specific humiliation are what make it feel like a real
cat rather than a generic meme.
"""

import os
from pathlib import Path

LINE = (
    "wake up, there's a moth in the bathroom. I've been negotiating "
    "for an hour and it does not respect me"
)


def check_gate(line: str) -> None:
    """Refuse to emit anything the sealed scorer would reject.

    Gate: UTF-8 text, 1 to 120 characters, exactly one line, not only
    whitespace. The trailing newline appended on write is not counted.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-120")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry must be one non-blank line")
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    check_gate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes(payload)
    try:
        entry.chmod(0o644)
    except OSError:
        pass
    if entry.read_bytes() != payload:
        raise OSError("entry.txt read-back does not match the line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
