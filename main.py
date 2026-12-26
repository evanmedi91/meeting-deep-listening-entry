"""Deep Listening, Eyes Closed - one line for make.fun."""

import os
from pathlib import Path

LINE = (
    "Sorry, I wasn't asleep - I was deep-listening with my eyes closed, "
    "and that snore was just my feedback in surround sound."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
