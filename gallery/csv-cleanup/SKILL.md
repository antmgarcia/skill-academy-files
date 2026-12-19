---
name: csv-cleanup
description: >
  Cleans messy CSV exports: tidies headers, trims spaces and removes duplicate
  rows, exactly and repeatably. Use when the user shares a CSV or spreadsheet
  export and asks to clean, tidy, deduplicate or prepare it for import.
---

# CSV cleanup

Never clean the file by rewriting it yourself: run the script, so the result is exact.

1. Run: `python3 ${CLAUDE_SKILL_DIR}/scripts/clean.py <input.csv> <output.csv>`, writing to a new file next to the input. Never name an existing file as the output.
2. Show the user the summary line the script prints.
3. If the script prints an error, tell the user what it says and stop.

The script changes headers to lowercase_with_underscores, trims spaces in every cell and drops rows that are exact duplicates. It never changes the original file, refuses to overwrite an existing one, and never touches the network.
