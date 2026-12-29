# Class 10 · Prove it works

**Get the files:** [download this class (zip)](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/class-10-prove-it-works.zip), or [every class](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/skill-academy-files.zip). A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** `evals/evals.json`: three test cases, including one that must not trigger the skill.

## Checklist

- [ ] **Do this:** Run three test cases with and without your skill, three times each, in fresh sessions; fill in the comparison table; write 3–5 observable checks per case and grade every run.
- [ ] **Go further:** Expand to about 20 trigger requests (60/40 split), run three times each, tune the description on the larger share only (aim ≥80% should-trigger, ≤20% false triggers), then let skill-creator run the loop.

The specimen's `evals/evals.json` uses skill-creator's format: three cases, one of them a request that must not use the skill.

## Builder notes

### Cost

Our skill added about 800 tokens per run. Tokens are context even on a flat plan: more skill text leaves less room for the conversation. Record tokens and time for every run.

### Plugin eval

For skills shipped in a plugin, `claude plugin eval` with a `tool_used: Skill` grader measures trigger rates across prompts. **[Claude Code]**

## Gallery

- [`weekly-status`](../gallery/weekly-status/)
- [`commit-messages`](../gallery/commit-messages/)
