#!/usr/bin/env python3
"""Clean a CSV export. Usage: python3 scripts/clean.py input.csv output.csv

Headers become lowercase_with_underscores, cells are trimmed, exact duplicate rows are dropped.
Reads the input, writes only the output file. No network. Never overwrites a file, including the input.
Exit codes: 0 done (one summary line), 2 couldn't run (with a message saying why).
"""
import csv
import os
import re
import sys


def header(h):
    return re.sub(r"[^a-z0-9]+", "_", h.strip().lower()).strip("_")


def main():
    if len(sys.argv) != 3:
        print("usage: python3 scripts/clean.py input.csv output.csv")
        return 2
    src, dst = sys.argv[1], sys.argv[2]
    if os.path.exists(dst):
        print(f"{dst} already exists. Choose a new output file name; nothing was written.")
        return 2
    try:
        with open(src, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
    except (OSError, UnicodeDecodeError) as e:
        print(f"cannot read {src}: {e}")
        return 2
    if not rows:
        print(f"{src} is empty; nothing to clean")
        return 2
    head, seen, out = [header(h) for h in rows[0]], set(), []
    for row in rows[1:]:
        clean = tuple(c.strip() for c in row)
        if clean not in seen:
            seen.add(clean)
            out.append(clean)
    try:
        with open(dst, "x", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows([head, *out])
    except OSError as e:
        print(f"cannot write {dst}: {e.strerror}")
        return 2
    print(f"{len(rows) - 1} rows in, {len(out)} rows out, {len(rows) - 1 - len(out)} duplicates removed -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
