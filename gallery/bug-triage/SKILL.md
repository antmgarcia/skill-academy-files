---
name: bug-triage
description: >
  Triages incoming bug reports: checks they can be reproduced, rates severity
  with our scale and suggests an owner area. Use when the user pastes a bug
  report or issue and asks to triage, rate, label or route it.
---

# Bug triage

1. Save the report to a new file in a temporary folder, never over an existing file, and run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_report.py <that file>`. It lists the information the report is missing.
2. If anything is missing, draft a short reply asking for exactly those items, and stop.
3. Otherwise read references/severity.md and rate the bug S1–S4. Quote the line of the scale you used.
4. Suggest the owner area from the part of the product the report names.
