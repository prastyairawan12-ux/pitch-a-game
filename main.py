#!/usr/bin/env python3
"""Write the pitch-a-game bounty entry line to /output/entry.txt.

The entry line is a single fixed pitch (104 chars, within the
bounty gate of 1-140 characters). This script validates it, writes
it to the output path with explicit UTF-8, then reads it back to
verify the written content matches exactly.
"""

from pathlib import Path

ENTRY = "Build a cat cafe on a haunted train: serve ghosts, adopt strays, and never, ever reach the last station."

OUTPUT_PATH = Path("/output/entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 140


def validate_entry(entry: str) -> None:
    """Check the entry against the 1-140 character gate.

    Raises:
        ValueError: If the entry is empty or exceeds the gate.
    """
    length = len(entry)
    if not entry:
        raise ValueError("entry is empty: expected 1-140 characters")
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"entry length {length} is outside the allowed "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )


def write_entry(entry: str, output_path: Path) -> None:
    """Write the entry to ``output_path`` with explicit UTF-8."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8")


def verify_entry(entry: str, output_path: Path) -> None:
    """Read the file back and confirm it matches the entry exactly.

    Raises:
        RuntimeError: If the written content differs from the entry.
    """
    written = output_path.read_text(encoding="utf-8")
    if written != entry:
        raise RuntimeError(
            "verify-after-write failed: output does not match entry "
            f"(wrote {len(written)} chars, expected {len(entry)} chars)"
        )


def main() -> None:
    """Validate, write, and verify the bounty entry line."""
    validate_entry(ENTRY)
    write_entry(ENTRY, OUTPUT_PATH)
    verify_entry(ENTRY, OUTPUT_PATH)
    print(f"Wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
