#!/usr/bin/env python3
"""Print one houseplant excuse to the entry file the grader reads."""

import os
from pathlib import Path


EXCUSE = (
    "Your holiday house-sitter watered the plastic fern daily, "
    "praised its resilience, and ignored me completely, so I "
    "died of spite with what dignity I had left."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    destination = output_path()
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    destination.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
