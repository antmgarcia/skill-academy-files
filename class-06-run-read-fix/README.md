# Class 6 · Run it, read it, fix it

**Get the files:** [download this class (zip)](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/class-06-run-read-fix.zip), or [every class](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/skill-academy-files.zip). A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** Version 1.1: fixes from a real run.

## Checklist

- [ ] **Do this:** Put the skill in the right scope; run it on three real inputs, each in a fresh session; answer loaded / read / diverged for every run; write a cause for each failure; make one fix and re-run.
- [ ] **Go further:** Run one long session (20+ requests) and check the rules still hold. Move any rule that must always hold into a hook in your settings.

**Scopes:** personal `~/.claude/skills/` (you, every project) · project `.claude/skills/` (everyone on the repository) · plugin `skills/` (whoever installs it) · managed (the organisation). Same name: personal hides project.

**What changed in 1.1:** the "Sam?" gotcha and "No decisions recorded." come from the run in the video. The file also has one rule the video doesn't cover: keep dates as the notes say them, so the agent never works out a calendar date by itself.

## Builder notes

### Skill hooks versus settings hooks

A skill can declare `hooks` in its frontmatter; they run only while that skill is active. A rule that must hold everywhere belongs in a hook in your settings. **[Claude Code]**

### Reading runs

A loaded skill appears in the transcript as a Skill tool call with its name. `claude --debug` also logs frontmatter parse errors and refused skill names. **[Claude Code]**

## Gallery

- [`weekly-status`](../gallery/weekly-status/)
- [`bug-triage`](../gallery/bug-triage/)
