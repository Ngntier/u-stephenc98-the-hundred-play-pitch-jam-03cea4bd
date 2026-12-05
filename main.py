#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes one four-line game pitch to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no network, no randomness:
the same bytes come out on every run.
"""

import os
import sys

PITCH_LINES = [
    "Name: The Midnight Lost-and-Found",
    "Hook: You run the lost-and-found desk of a night train that only stops "
    "for the dead, reuniting each ghost with the one thing it left behind "
    "before sunrise.",
    "Core loop: A bell rings and a soggy umbrella floats in -- read its tag, "
    "work out which of the three waiting ghosts it belongs to, and hand it "
    "over before the platform clock strikes.",
    "Why replay: Every night deals twelve new impossible objects, three new "
    "regulars with stranger unfinished business, and one cursed item that "
    "changes what the desk itself can do, while every ghost you fail keeps "
    "riding the train until its item turns up, so no two shifts ever play "
    "the same.",
]


def build_pitch() -> str:
    """Assemble the four labelled lines into the entry text."""
    text = "\n".join(PITCH_LINES) + "\n"
    return text


def check_gate(text: str) -> None:
    """Fail loudly if the entry would fail the competition gate."""
    chars = len(text)
    words = len(text.split())
    lines = text.strip().split("\n")
    if not (1 <= chars <= 800):
        raise SystemExit(f"gate fail: {chars} chars (need 1-800)")
    if words > 120:
        raise SystemExit(f"gate fail: {words} words (need <= 120)")
    if len(lines) != 4:
        raise SystemExit(f"gate fail: {len(lines)} lines (need exactly 4)")
    if not text.strip():
        raise SystemExit("gate fail: entry is blank")


def main() -> int:
    text = build_pitch()
    check_gate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {path}")
    print(f"chars={len(text)} words={len(text.split())} lines=4")
    return 0


if __name__ == "__main__":
    sys.exit(main())
