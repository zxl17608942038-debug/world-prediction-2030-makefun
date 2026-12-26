#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030 - one-liner for the make.fun bounty.

2030 prediction: toilets grade you, calendars ghost meetings, socks unionize against dryers.
"""
import os
from pathlib import Path

LINE = '2030 forecast: toilets will grade you, calendars will ghost meetings, and socks will finally unionize against dryers.'
LIMIT = 180


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
