"""Emit the three-ingredient recipe as a single scored line.

The dish is cabbage wedges seared cut-side down in miso butter and left
alone until blackened and sweet. This script writes exactly that one
line to entry.txt and nothing else. Before writing it checks the line
against the same gate the scorer applies, so a bad line fails here
instead of silently reaching the judge.
"""

import os
from pathlib import Path

RECIPE_LINE = "Sear cabbage wedges cut-side down in miso butter, don't move them, until blackened and sweet — smoky, caramelized, buttery, like a steakhouse side."

CHAR_LIMIT = 160


def guard_recipe(line):
    """Raise ValueError when line cannot pass the scorer's gate."""
    if not line.strip():
        raise ValueError("recipe line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("recipe line must not contain a line break")
    if len(line) > CHAR_LIMIT:
        raise ValueError("recipe line exceeds 160 characters")
    return line


def serve_recipe():
    """Check the recipe line, then write it with a trailing newline."""
    guard_recipe(RECIPE_LINE)
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(RECIPE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    serve_recipe()
