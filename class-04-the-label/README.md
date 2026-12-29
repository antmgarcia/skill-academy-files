# Class 4 · The label

**Get the files:** [download this class (zip)](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/class-04-the-label.zip), or [every class](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/skill-academy-files.zip). A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** A description that triggers reliably.

## Checklist

- [ ] **Do this:** Rewrite your description in four parts (what, when, indirect phrasings, not for), then run the trigger test: 5 should-load requests and 5 near misses, each in a fresh session, until you get at least 4/5 on both sides.
- [ ] **Go further:** Run `claude plugin validate` on your skills folder. If the skill has side effects, set `disable-model-invocation: true`.

**When it still won't trigger, check in order:** `---` on line 1 and the validator is clean · listed in `/skills` · not user-only by design · description not dropped from a crowded listing · matches real requests · the task needs the skill. If a skill only applies to some files, Claude Code's `paths` field limits when it auto-activates.

## Builder notes

### Name rules

1–64 characters; `a-z`, `0-9` and single hyphens; no hyphen at the start or end; must match the folder name. In Claude Code `name` is optional and defaults to the folder name. **[standard]** / **[Claude Code]**

### Validate after every frontmatter change

`claude plugin validate ~/.claude/skills` (or `.claude/skills`), Claude Code 2.1.233 or later. It catches frontmatter that doesn't parse. Misspelled field names are ignored silently: copy them from the docs. **[Claude Code]**

### The listing cut

In Claude Code, `description` and `when_to_use` together are cut at 1,536 characters in the skill listing. Lead with the main use case. **[Claude Code]**

## Gallery

- [`commit-messages`](../gallery/commit-messages/)
- [`brand-voice`](../gallery/brand-voice/)
