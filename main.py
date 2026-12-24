#!/usr/bin/env python3
"""Write the Late Again one-liner to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm 11 minutes late: my 3-year-old hid my left shoe, "
    "then charged me two crackers and a juice box to help find it."
)


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path("output"))
    # The grader dir can overlap a fallback; write each place once.
    seen = set()
    unique = []
    for directory in dirs:
        key = str(directory)
        if key not in seen:
            seen.add(key)
            unique.append(directory)
    return unique


def main():
    written = 0
    for directory in output_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(LINE, encoding="utf-8")
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
