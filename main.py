"""Alarm Fifth Snooze entry: one line from the clock after snooze five."""

import os
from pathlib import Path

ENTRY = (
    "Five snoozes, 7:00 to 7:45: shower gone, toast cold, 7:30 bus gone. "
    "Your thumb did all that; I only told the time."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 139 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
