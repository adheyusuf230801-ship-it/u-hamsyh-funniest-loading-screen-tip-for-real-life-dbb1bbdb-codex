"""Validate a fixed real-life loading tip and write identical UTF-8 entry bytes."""

import os
from pathlib import Path


TIP = (
    "Floss before your dentist appointment to unlock the dialogue option "
    "where you both pretend this happens daily."
)


def validate_tip(tip: str) -> None:
    """Assert the entry's length, word, sentence, and newline constraints."""
    assert 1 <= len(tip) <= 160, "Tip must contain 1–160 characters."
    assert len(tip.split()) <= 25, "Tip must contain at most 25 words."
    assert not tip.endswith(("\n", "\r")), "Tip must have no trailing newline."
    assert tip[-1] in ".!?" and sum(tip.count(mark) for mark in ".!?") == 1, (
        "Tip must have exactly one sentence with a single terminal punctuation mark."
    )


def write_entry() -> Path:
    """Validate the tip, write it without a newline, and return its output path."""
    validate_tip(TIP)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(TIP.encode("utf-8"))
    return entry_path


if __name__ == "__main__":
    write_entry()
