# Class 1 · Your first skill in 10 minutes

**Get the files:** [download this class (zip)](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/class-01-your-first-skill.zip), or [every class](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/skill-academy-files.zip). A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** `summarising-meetings` v0: `SKILL.md` with frontmatter and a short body.

Copy `summarising-meetings/` into `~/.claude/skills/`.

## Checklist

- [ ] **Do this:** Create your folder and `SKILL.md`; run it by name on a real input; in a new session ask for the task without naming it and note whether it loaded.
- [ ] **Go further:** Copy the skill into a project's `.claude/skills/` as well and check in `/skills` which copy you're using. Same name: personal wins over project. **[Claude Code]**

## Builder notes

### What loads when

At startup only each skill's `name` and `description` load (~100 tokens per skill). The body loads when the skill is activated. Keep `SKILL.md` under 500 lines and the instructions under ~5,000 tokens. **[standard]** agentskills.io/specification

## Gallery

- [`pr-description`](../gallery/pr-description/)
- [`customer-reply`](../gallery/customer-reply/)
