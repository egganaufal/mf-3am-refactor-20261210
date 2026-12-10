"""Write the 3 a.m. refactor commit message to entry.txt."""

import os
from pathlib import Path

LINE = (
    "refactor: merged 47 helper files into one serene 9,000-line utils.py; "
    "every function is findable now, provided you already know where it is."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
