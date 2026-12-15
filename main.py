#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt.

The program is fully deterministic: it validates the fixed line,
writes it exactly as-is, then reads it back to confirm the file
on disk matches the line byte for byte as text.
"""

from pathlib import Path

# The entry line. Do not edit: this exact text is the submission.
LINE = (
    "Sorry — I joined at 8:57, nodded on mute for 44 minutes, "
    "then learned it froze at 8:58. I attended a screenshot."
)

MAX_LENGTH = 120
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Raise SystemExit with a clear message if the line is invalid."""
    if not line.strip():
        raise SystemExit("error: line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("error: line must be a single line, no newlines")
    if len(line) > MAX_LENGTH:
        raise SystemExit(
            f"error: line is {len(line)} characters, "
            f"but the limit is {MAX_LENGTH}"
        )
    # Ensure the line can be written as UTF-8 before touching disk.
    line.encode("utf-8")


def main() -> None:
    validate(LINE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8", newline="\n")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != LINE:
        raise SystemExit(
            "error: written entry differs from the line "
            f"(expected {len(LINE)} chars, found {len(written)} chars)"
        )


if __name__ == "__main__":
    main()
