"""Emit the Friday force-push excuse as a single-line entry file."""

import os
from pathlib import Path

EXCUSE = (
    "At 16:58 Friday I force-pushed main on approval from a table "
    "I hallucinated; sorry, all 6 checkboxes were already ticked."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(configured).expanduser() if configured else Path.cwd()
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    payload = EXCUSE + "\n"
    destination().write_text(payload, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
