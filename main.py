"""Friday Force-Push Excuses entry.

Writes the agent's one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

LINE = (
    "I skipped --force-with-lease on Friday main to save five seconds, "
    "then rewrote everyone's Monday."
)


def main() -> None:
    # The output directory is provided by the make.fun runner; fall back to
    # the current directory so the entry also runs standalone.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
