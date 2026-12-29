---
name: commit-messages
description: >
  Writes git commit messages in our format: a short imperative subject line, a
  blank line, then why the change was made. Use when the user asks for a
  commit message, is about to commit, or asks to describe staged changes.
---

# Commit messages

## Format
```
<type>: <what changed, imperative, at most 50 characters>

<Why the change was made, wrapped at 72 characters.>
```
`<type>` is one of: feat, fix, docs, refactor, test, chore.

## Rules
- After `<type>: `, start with an imperative verb: "feat: add export", not "feat: added export" or "feat: adds export".
- No full stop at the end of the subject.
- The body explains why. The diff already shows what.
