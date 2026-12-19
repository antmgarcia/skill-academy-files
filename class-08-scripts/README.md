# Class 8 · `scripts/`

**Get the files:** [download every class as a zip](https://github.com/antmgarcia/skill-academy-files/archive/refs/heads/main.zip), or copy just this folder. A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** `scripts/check_summary.py`: under 200 words, every action item has an owner and a due field.

Run `python3 scripts/check_summary.py <summary file>` on any summary.

## Checklist

- [ ] **Do this:** Pick one exact step; ask Claude to write a small checking script in `scripts/` with messages that say what to fix; add "run it, don't read it, fix what it reports" to the body; test one passing and one failing input.
- [ ] **Go further:** Write the script yourself with exit codes 0/1/2, test it on a missing file, and pre-approve just that one command with `allowed-tools`.

**Extending the checker:** v1 also checked the order of the three sections and dates in `YYYY-MM-DD` form (or "Due: ?"). Add a check only when a run shows the need.

## Builder notes

### The path

`python3 ${CLAUDE_SKILL_DIR}/scripts/check_summary.py <summary file>`: `${CLAUDE_SKILL_DIR}` points to the skill's own folder wherever it's installed. **[Claude Code]**

### Exit codes

0: passed, print nothing. 1: problems found, one actionable line each. 2: couldn't run (missing file, bad arguments), with what to do next.

### allowed-tools

`allowed-tools: Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/check_summary.py *)` pre-approves exactly that command while the skill runs. Never `Bash(*)`. **[Claude Code]**

## Gallery

- [`csv-cleanup`](../gallery/csv-cleanup/)
- [`bug-triage`](../gallery/bug-triage/)
- [`customer-reply`](../gallery/customer-reply/)
