"""Memecoin pitch entry: $NAP pumps only while you sleep."""

import os
from pathlib import Path

ENTRY = "$NAP — the first coin that only pumps while you sleep, because our entire roadmap is a community of extremely committed snoozers."
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
