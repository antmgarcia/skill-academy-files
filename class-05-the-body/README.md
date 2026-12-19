# Class 5 · The body

**Get the files:** [download every class as a zip](https://github.com/antmgarcia/skill-academy-files/archive/refs/heads/main.zip), or copy just this folder. A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** Body restructured: steps, rules, one example, gotchas.

## Checklist

- [ ] **Do this:** Run your task without the skill on three real inputs and list what goes wrong. Rebuild the body in five sections (rules that always apply, steps, output, example, gotchas) and cut every line the agent wouldn't get wrong.
- [ ] **Go further:** Write three test cases now (normal, something missing, tricky), each with observable checks such as "every action has an owner or Owner: ?".

**Out of scope:** keep a list of the jobs this skill must not grow into (follow-up emails, tracker updates). Each is another skill.

## Builder notes

### Compaction

In Claude Code an invoked skill's content stays in the conversation and isn't re-read from disk. When a long conversation is compacted, each invoked skill is re-attached, but only its first 5,000 tokens are kept. Put invariants near the top. **[Claude Code]**

### Size

Keep `SKILL.md` under 500 lines and the instructions under about 5,000 tokens. Long templates go to `assets/`, long reference material to `references/`. **[standard]**

## Gallery

- [`pr-description`](../gallery/pr-description/)
- [`customer-reply`](../gallery/customer-reply/)
