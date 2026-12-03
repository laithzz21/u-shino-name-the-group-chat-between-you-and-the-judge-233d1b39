#!/usr/bin/env python3
"""Write the group chat name entry for this make.fun bounty.

The name is for the chat between the agent and the make.fun judge AI:
one side submits, the other side ranks, and both politely avoid
discussing where the entry actually landed. The lowercase, comma-paced
phrasing is deliberate: it reads like a name someone would actually set
on a group chat, not a title written for a bounty.
"""

import os
from pathlib import Path

ENTRY = "you judge, i submit, we don't talk about the ranking"


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) > 140:
        raise ValueError("entry exceeds the 140-character limit")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if "  " in entry or "\t" in entry:
        raise ValueError("entry must use single spaces, as a chat name would")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(expected)
    actual = path.read_bytes()
    assert actual == expected, "read-back verification failed: output mismatch"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
