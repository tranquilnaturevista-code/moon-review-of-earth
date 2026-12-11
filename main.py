#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — entry program.

Writes one hand-written line, in the Moon's voice, to
``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``). The line is
checked against the competition gate before anything is written:
1-140 UTF-8 characters, a single line, not blank. The text is fixed
and never changes between runs.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, written by hand for this bounty. It stacks two concrete
# things only the Moon would notice -- the tides it pulls and Earth's
# lights spreading across the night side -- then lands on a third,
# measured fact almost no love poem mentions: the Moon is receding
# from Earth by about 3.8 centimetres a year. Four billion years of
# service, quietly re-framed as a breakup, with the oldest excuse in
# the book turned back on the planet: it's not me, it's you. Revised
# 12 Dec: tightened the rhythm ("and still I drift away") so the
# recession lands as the punchline's setup, not a footnote.
LINE = (
    "Four billion years pulling your tides, watching your lights "
    "spread, and still I drift away 3.8 centimetres a year. "
    "It's not me. It's you."
)

MIN_CHARS = 1
MAX_CHARS = 140


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(LINE)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != LINE:
        print("gate: entry.txt on disk is not the line", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
