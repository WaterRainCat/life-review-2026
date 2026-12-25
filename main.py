#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026: print the line and write it to entry.txt."""

import os
import time
from pathlib import Path

REVIEW = (
    '★★☆☆☆ — In 2026 I renewed my gym membership, three streaming subscriptions, and every excuse I own, but only the excuses got regular exercise.'
)


def main() -> None:
    for step in ("Rolling credits...", "Checking the gym membership...", "Counting excuses..."):
        print(f"[...] {step}", flush=True)
        time.sleep(0.4)
    print("[...] Status: verdict delivered. No sequel planned.", flush=True)
    print()
    print(f'🎬 "{REVIEW}"')
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
