"""Emit the contest entry: a single self-incriminating bug-report subject.

The checker expects UTF-8 text in ``/output/entry.txt``. The entry must
occupy exactly one line and contain between 1 and 200 characters. When
``/output`` cannot be created, a local ``output`` directory is used as a
fallback so the script still works during local runs.
"""

from pathlib import Path

# The subject line itself. Its length is checked at runtime below, so an
# accidental edit that pushes it past the limit fails loudly instead of
# producing an invalid entry file.
ENTRY_TEXT = (
    "BUG: My files vanished after I dragged them to the trash, "
    "emptied the trash, and clicked 'Yes, permanently' three times."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_entry(text: str) -> None:
    """Reject entries that are empty, overlong, or span multiple lines."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without line breaks")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} is outside "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )


def choose_output_directory() -> Path:
    """Prefer /output, falling back to ./output when it is unavailable."""
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback
    return preferred


def write_entry(text: str) -> Path:
    """Write the validated entry as UTF-8 with no trailing newline."""
    validate_entry(text)
    destination = choose_output_directory() / "entry.txt"
    destination.write_text(text, encoding="utf-8")
    return destination


def main() -> None:
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
