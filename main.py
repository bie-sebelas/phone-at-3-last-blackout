"""Choosing One Last Blackout.

A phone at 3% battery says goodbye to Maya: it loved her 4,812
photos, but with its last charge it is choosing the flashlight,
the 2:47 alarm, and one dramatic blackout.
"""

import os
from pathlib import Path

LINE = (
    "Tell Maya I loved her 4,812 photos, but at 3% I'm choosing "
    "the flashlight, the 2:47 alarm, and one last dramatic blackout."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "the line must fit the 140 character cap"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
