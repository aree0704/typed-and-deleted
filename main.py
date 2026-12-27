"""Write one late-reply excuse to entry.txt."""

import os
import sys
from pathlib import Path

LIMIT = 160
# A quick text had a price last time. Nothing may stand after the last two words.
LINE = "Sorry for the late reply. Last time I texted right back, you called."


def problem(line):
    """Say what is wrong with the line, or return None."""
    if not line.strip():
        return "the line is blank"
    if len(line.splitlines()) != 1 or line != line.strip():
        return "the text must be one line without spaces around it"
    if len(line) > LIMIT:
        return f"the line has {len(line)} characters, the limit is {LIMIT}"
    if not line.isprintable():
        return "the line holds a control character"
    if not line.endswith("."):
        return "the line must end with a full stop"
    lowered = line.lower()
    if "@" in line or any(mark in lowered for mark in ("://", "www.", ".com")):
        return "the line holds a link or a handle"
    return None


def main():
    wrong = problem(LINE)
    if wrong:
        sys.exit(f"error: {wrong}")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
