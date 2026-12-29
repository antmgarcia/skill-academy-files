# Class 9 · `assets/`

**Get the files:** [download this class (zip)](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/class-09-assets.zip), or [every class](https://github.com/antmgarcia/skill-academy-files/releases/latest/download/skill-academy-files.zip). A skill folder here can also be installed with Skill Radar: paste its GitHub link in Install skills.

**The specimen in this class:** `assets/summary-template.md`, which the body tells the agent to fill in.

## Checklist

- [ ] **Do this:** Turn your best real output into a template in `assets/` with `{{…}}` placeholders and guidance inside each gap; replace the body's output section with one line pointing to it; run three inputs and compare headings and order.
- [ ] **Go further:** Make your checker fail when a `{{` is left in the output, or add a second template for a second kind of output and tell the body when to use which.

**Never in assets:** secrets, passwords, real customer data. Everything in the folder ships with the skill.

## Builder notes

### Placeholders

Use one marker for every gap, for example `{{…}}`. Then one line in your checker (`if "{{" in text`) can fail any output with a gap left in it.

### Cost

Files in `assets/` load only when used, like references: a long template costs nothing on runs that don't produce that output. **[standard]**

## Gallery

- [`release-notes`](../gallery/release-notes/)
- [`weekly-status`](../gallery/weekly-status/)
