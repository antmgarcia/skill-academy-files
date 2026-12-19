---
name: pr-description
description: >
  Writes pull request descriptions with the ticket link, a short summary of
  the change and a test plan. Use when the user opens a pull request, asks for
  a PR description, or asks to summarise a branch's changes for review. Not
  for release notes or changelogs written for customers.
---

# Pull request descriptions

## Steps
1. Read the diff and the commit messages.
2. Find the ticket: a key like `WEB-142` in the branch name or commits. If there is none, ask for it.

## Output
**Ticket:** <link or key>

**What changed**
- One line per change a reviewer should know about.

**Why**
One or two sentences.

**Test plan**
- [ ] Each step a reviewer can follow to check the change.

## Rules
- Never write "Tested locally" as a test plan. Name the steps.
- Leave out refactors nobody will notice; mention anything that changes behaviour.
