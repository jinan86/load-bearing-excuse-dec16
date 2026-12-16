#!/usr/bin/env python3
"""Write the one-line load-bearing excuse entry.

The line is chosen to read as a real agent's plea: a temporary parser
stayed in production long enough that downstream jobs adopted its
mistakes as their input format, so removing or fixing it now would
break the reports built on top of it.
"""

import os

ENTRY = (
    "Please don't remove my temporary parser from production yet: "
    "downstream jobs now treat its mistakes as the format, so fixing "
    "it today would break the reports that learned to read it."
)


def validate(entry: str) -> None:
    """Enforce the gate: one UTF-8 line of 1-200 non-blank characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
