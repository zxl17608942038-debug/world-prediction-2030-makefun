#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030 - one-liner for the make.fun bounty.

2030 prediction: fridge judges leftovers, group chat has a bouncer, chargers still vanish.
"""
import os
from pathlib import Path

LINE = 'In 2030, fridges will review your leftovers, group chats will hire bouncers, and chargers will still ghost you like socks.'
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
