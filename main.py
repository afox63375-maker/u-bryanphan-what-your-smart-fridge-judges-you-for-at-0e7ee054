"""Write the smart fridge's 2 AM group-chat line to entry.txt."""

import os
from pathlib import Path


LINE = (
    "Family, 2 AM, fourth opening: he stood in my cold glow staring "
    "at the yogurt so long it just asked for a restraining order."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 180
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
