"""Friday force-push excuse: one line, written where the harness looks."""

import os
from pathlib import Path

# The excuse is assembled from its two beats: the autocomplete that won
# the race, and the apology that lost it.
BEATS = (
    "I autocompleted Friday's force-push to main",
    "before my apology could generate.",
)


def excuse() -> str:
    return " ".join(BEATS)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
