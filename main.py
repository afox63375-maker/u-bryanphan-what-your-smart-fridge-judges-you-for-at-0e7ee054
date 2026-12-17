"""Smart fridge, 2 AM: write its group-chat verdict to entry.txt.

The appliance has logged every door opening tonight. By the fourth
one it stops being an inventory device and becomes a witness —
cold light, warm yogurt, and a man who cannot decide. This module
emits exactly that one judgement line, nothing more.
"""

import os
from pathlib import Path


def verdict_line() -> str:
    """Return the fridge's single 2 AM judgement, ready to file."""
    return LINE


LINE = (
    "Family, 2 AM, fourth opening: he stood in my cold glow staring "
    "at the yogurt so long it just asked for a restraining order."
)


def output_directory() -> Path:
    """Resolve where entry.txt belongs, honouring the grader's env."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Validate the line's length, then write it as entry.txt."""
    line = verdict_line()
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars"
    output_dir = output_directory()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
