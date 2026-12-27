"""Write one late-reply excuse to entry.txt."""

import os
from pathlib import Path

LINE = "Sorry for the late reply, I saw your name and thought you wanted your ladder back."


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
