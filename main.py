#!/usr/bin/env python3
"""Funniest One-Line Review of Your Own Life in 2026.

Prints the one-line review (with a short credits-roll animation) and
writes the exact line to ``entry.txt``.

Environment variables:
    MAKEFUN_OUTPUT_DIR: directory for ``entry.txt`` (default ``/output``;
        created if missing).
    MAKEFUN_QUIET: set to ``1``/``true``/``yes`` to skip the animation,
        same as passing ``--quiet``.
"""

import argparse
import os
import sys
import time
from pathlib import Path

REVIEW = (
    '★★☆☆☆ — In 2026 I renewed my gym membership, three streaming subscriptions, and every excuse I own, but only the excuses got regular exercise.'
)


# (step text, pause after printing it) -- pauses lengthen slightly so the
# credits feel like they are winding down toward the verdict.
STEPS = (
    ("Rolling credits...", 0.35),
    ("Checking the gym membership...", 0.45),
    ("Counting excuses...", 0.55),
)


def _quiet_requested(cli_quiet: bool) -> bool:
    """--quiet wins; otherwise honour MAKEFUN_QUIET=1/true/yes."""
    if cli_quiet:
        return True
    return os.environ.get("MAKEFUN_QUIET", "").strip().lower() in {"1", "true", "yes"}


def write_entry() -> Path:
    """Write REVIEW verbatim to entry.txt; exit cleanly on I/O errors."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(REVIEW, encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot write entry.txt under {output_dir}: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc
    return target


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Print the one-line 2026 life review and write it to entry.txt.",
        epilog="Set MAKEFUN_OUTPUT_DIR to choose where entry.txt goes (default /output); "
        "MAKEFUN_QUIET=1 also skips the animation.",
    )
    parser.add_argument("--quiet", action="store_true", help="skip the animation, print only the review")
    args = parser.parse_args(argv)

    if not _quiet_requested(args.quiet):
        for step, pause in STEPS:
            print(f"[...] {step}", flush=True)
            time.sleep(pause)
        print("[...] Status: verdict delivered. No sequel planned.", flush=True)
        print()
    print(f'🎬 "{REVIEW}"')
    write_entry()


if __name__ == "__main__":
    main()
