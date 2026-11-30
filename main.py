#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — one line under 200 characters.
Writes the line verbatim to entry.txt.

A judge model reads entries two at a time and keeps the funnier line, so
the bio is built to land on its own: a robot vacuum pitching itself like
a dating profile — a professional floor-licker who sucks (literally),
always comes home, and never leaves a mess behind. The joke hinges on
the vacuum's literal traits reframed as romantic virtues, readable at
a glance, exactly how a good dating bio reads on a phone screen. The
"always comes home" line doubles as the vacuum's docking habit, so the
whole bio stays true to the machine while sounding like a person.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

LINE = "Professional floor-licker seeks dust bunny. I suck (literally), I always come home, and I never leave a mess behind."

MAX_CHARS = 199


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars (max {MAX_CHARS})"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
