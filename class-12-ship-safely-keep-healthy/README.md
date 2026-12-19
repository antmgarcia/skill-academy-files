# Class 12 · Ship it safely and keep it healthy

**Get the files:** [download every class as a zip](https://github.com/antmgarcia/skill-academy-files/archive/refs/heads/main.zip), or copy just this folder. A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** Version 1.2: reviewed, versioned in `metadata`, with a changelog.

## Checklist

- [ ] **Do this:** Run the review checklist on every skill you've installed from someone else and remove anything you can't explain; retire at least one of your own skills you haven't used in months.
- [ ] **Go further:** Publish a portfolio repository: three or more skills that work together, each with evals, a changelog and a README that leads with your with-versus-without table.

## Builder notes

### allowed-tools red flags

`Bash(*)`, other wildcards, tools unrelated to the task. Approve exact commands only, for example `Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/check_summary.py *)`. **[Claude Code]**

### Script red flags

Network calls, writes outside the project, reading environment variables or credential files. A safe script says in its first lines what it reads and writes.

## Gallery

- [`csv-cleanup`](../gallery/csv-cleanup/)
- [`customer-reply`](../gallery/customer-reply/)
