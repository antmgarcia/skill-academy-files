#!/usr/bin/env python3
"""Check a meeting summary before it is sent.

Usage: python3 scripts/check_summary.py <summary file>
Prints one line per problem and exits 1; prints nothing and exits 0 when the summary passes.
Reads one file. Writes nothing. No network.
"""
import re
import sys

MAX_WORDS = 200  # the team format's limit


def check(text):
    problems = []
    words = len(re.findall(r"[A-Za-z0-9'’]+", text))
    if words > MAX_WORDS:
        problems.append(f"over {MAX_WORDS} words ({words}). Shorten Decisions first.")
    in_actions = False
    for line in text.splitlines():
        if line.startswith("#"):
            in_actions = "action items" in line.lower()
            continue
        if in_actions and line.strip().startswith("- ["):
            fields = [f.strip() for f in line.split("—")]
            if len(fields) < 3 or not fields[1] or not fields[2]:
                problems.append(f"action item without an owner or due date: {line.strip()}. Use 'Owner: ?' or 'Due: ?' when the notes don't say.")
    return problems


def main():
    if len(sys.argv) != 2:
        print("usage: python3 scripts/check_summary.py <summary file>")
        return 2
    try:
        text = open(sys.argv[1], encoding="utf-8").read()
    except OSError as e:
        print(f"cannot read {sys.argv[1]}: {e.strerror}")
        return 2
    problems = check(text)
    for p in problems:
        print(p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
