"""three-ingredient-recipe-tastes-expensive.

A make.fun program/v1 entry: writes one 3-ingredient home recipe line
to /output/entry.txt. Python 3 stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    "Sear cabbage wedges cut-side down in miso butter, don't move them, "
    "until blackened and sweet — smoky, caramelized, buttery, like a "
    "steakhouse side."
)


def check_entry(entry):
    """Validate the entry the way the sealed scorer will.

    Raises ValueError if the entry is empty/whitespace-only, contains a
    newline or carriage return, or is over 160 characters.
    """
    if not entry or not entry.strip():
        raise ValueError("entry is empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline or CR)")
    if len(entry) > 160:
        raise ValueError("entry is over 160 characters")
    return True


def main():
    check_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
