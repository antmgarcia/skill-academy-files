# Class 11 · Share it

**Get the files:** [download this class (zip)](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/class-11-share-it.zip), or [every class](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/skill-academy-files.zip). A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** The same folder as a project skill for a team, and packaged as the `meeting-tools` plugin.

## Checklist

- [ ] **Do this:** Put your skill in the right scope; check `/skills` for duplicate names; audit with Skill Radar or `/skill-doctor`; fix, rename or remove one clash or unused skill.
- [ ] **Go further:** Package your skill as a plugin and test the prefixed name; for two skills that might overlap, write one request each that should go only to it and run both in fresh sessions.

**Name clashes:** enterprise > personal > project; skill > legacy command; plugin skills are namespaced and never clash.

**Terminal checks:** `ls ~/.claude/skills/` · `ls .claude/skills/` · `comm -12 <(ls ~/.claude/skills | sort) <(ls .claude/skills | sort)` (names in both).

## Builder notes

### Plugin layout

`.claude-plugin/plugin.json` with `name`, `description`, `version`, plus a `skills/` folder. Run as `/meeting-tools:summarising-meetings`. **[Claude Code]** See `meeting-tools-plugin/`.

### Audit commands

`/skill-doctor` (Claude Code 2.1.252+): cost and usage per skill. `/context`: the Skills row after the listing budget. `claude plugin validate <folder>`: frontmatter that doesn't parse. **[Claude Code]**

## Gallery

- [`pr-description`](../gallery/pr-description/)
- [`release-notes`](../gallery/release-notes/)
- [`weekly-status`](../gallery/weekly-status/)
