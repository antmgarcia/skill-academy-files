#!/usr/bin/env python3
"""List what a bug report is missing. Usage: python3 scripts/check_report.py <report file>

Prints one missing item per line and exits 1; prints "complete" and exits 0 when nothing is missing.
"""
import re
import sys

NEEDED = {
    "steps to reproduce": r"steps to reproduce|repro",
    "expected result": r"expected",
    "actual result": r"actual|instead",
    "version or build": r"version|build|v\d",
}


def missing(text):
    return [item for item, pattern in NEEDED.items() if not re.search(pattern, text, re.I)]


def main():
    if len(sys.argv) != 2:
        print("usage: python3 scripts/check_report.py <report file>")
        return 2
    try:
        text = open(sys.argv[1], encoding="utf-8").read()
    except OSError as e:
        print(f"cannot read {sys.argv[1]}: {e.strerror}")
        return 2
    gaps = missing(text)
    print("\n".join(gaps) if gaps else "complete")
    return 1 if gaps else 0


if __name__ == "__main__":
    sys.exit(main())
