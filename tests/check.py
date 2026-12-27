"""Run main.py twice into fresh folders and check what it writes."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"


def run(name):
    folder = WORK / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        env=env, check=True, timeout=10,
    )
    return (folder / "entry.txt").read_bytes()


def main():
    first, second = run("first"), run("second")
    assert first == second, "two runs wrote different bytes"
    text = first.decode("utf-8")
    assert text.strip(), "the line is blank"
    assert text == text.strip(), "space at an end of the line"
    assert len(text.splitlines()) == 1 and "\n" not in text, "more than one line"
    assert 1 <= len(text) <= 160, f"length is {len(text)}"
    assert text.isprintable(), "a control character in the line"
    assert text.endswith("."), "no full stop at the end"
    assert "@" not in text and "://" not in text, "a link or a handle in the line"
    print(f"ok: {len(text)} characters, {len(first)} bytes")
    print(text)


if __name__ == "__main__":
    main()
