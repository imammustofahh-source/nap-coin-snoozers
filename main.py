"""Write the $NAP one-line memecoin pitch entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "$NAP — the first coin that only pumps while you sleep, because our "
    "entire roadmap is a community of extremely committed snoozers."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
