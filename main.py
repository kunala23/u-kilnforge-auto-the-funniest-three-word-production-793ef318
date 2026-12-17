#!/usr/bin/env python3
"""One three-word production outage alert, authored fresh for this retry."""

import os
import stat
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ALERT = "Cache Says No (it remembers what you did last deploy)"


def check_form(line: str) -> None:
    if "\n" in line or not 1 <= len(line) <= 140:
        raise ValueError("one line, 1-140 characters")
    head, sep, tail = line.partition(" (")
    if not sep or not tail.endswith(")") or len(head.split()) != 3:
        raise ValueError("three words, then a parenthetical reason")


def main() -> None:
    check_form(ALERT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ALERT + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
