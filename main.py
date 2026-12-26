#!/usr/bin/env python3
# Deep Listening, Eyes Closed: a meeting excuse, delivered wide awake.
# Rebuilt entry program; it emits exactly one line of excuse.
import os
from pathlib import Path

EXCUSE = (
    "Sorry, I wasn't asleep - I was deep-listening with my eyes closed, "
    "and that snore was just my feedback in surround sound."
)


def present_the_excuse() -> Path:
    room = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    room.mkdir(parents=True, exist_ok=True)
    minutes = room / "entry.txt"
    minutes.write_text(EXCUSE + chr(10), encoding="utf-8")
    return minutes


if __name__ == "__main__":
    present_the_excuse()
