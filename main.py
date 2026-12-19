"""Write the self-incriminating bug-report subject line to /output/entry.txt.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
"""

from pathlib import Path

ENTRY = "BUG: My files vanished after I dragged them to the trash, emptied the trash, and clicked 'Yes, permanently' three times."


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1-200 characters")
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
