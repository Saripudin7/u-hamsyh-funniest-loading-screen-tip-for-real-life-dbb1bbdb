"""Write one loading screen tip for surviving everyday adult life."""

import os
from pathlib import Path

ENTRY = (
    "Tip: Fold your laundry before the chair adopts it, "
    "or it will start charging your shirts rent."
)


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the tip fits the one-sentence limits."""
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if len(entry.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")


def write_entry() -> Path:
    """Validate the tip, then write it with one trailing newline."""
    validate_entry(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
