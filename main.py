"""Write one late-reply excuse to entry.txt."""

import os
import sys
from pathlib import Path

LIMIT = 160
# The wait has a reason, and the reason is the answer: the last two words give it away.
LINE = "Sorry for the late reply, you asked if I liked your haircut, so I waited for it to grow back."


def problem(line):
    """Say what is wrong with the line, or return None."""
    if not line.strip():
        return "the line is blank"
    if len(line.splitlines()) != 1 or line != line.strip():
        return "the text must be one line without spaces around it"
    if len(line) > LIMIT:
        return f"the line has {len(line)} characters, the limit is {LIMIT}"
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
