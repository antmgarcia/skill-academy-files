---
name: summarising-meetings
description: >
  Turns raw meeting notes or transcripts into a short summary with decisions,
  action items (owner and due date) and open questions, in our team format.
  Use when the user shares meeting notes or a transcript, or asks what was
  agreed, who owns what or what happens next, even if they don't say
  "summary". Not for writing agendas or meeting invites.
---

# Summarising meetings

Turn meeting notes into a summary the team can act on.

## Rules that always apply
- Never invent an owner, a date or a decision. Write "Owner: ?" or "Due: ?" instead. People act on summaries, so an invented owner creates work nobody agreed to.
- A decision is something the group agreed. A proposal nobody agreed goes under Open questions.
- Keep every summary under 200 words.
- If nothing was decided, write "No decisions recorded." Never leave a section empty.
- Keep dates as the notes say them. Don't turn "Friday" into a calendar date.

## Steps
1. Read all the notes before writing anything.
2. List what the group agreed, checking each item against the rules above.
3. List the action items: task, owner, due date.
4. List the questions raised and not resolved.
5. Count the words of every summary before you send it.

## Output
### Decisions
- One line each.

### Action items
- [ ] Task — Owner — Due date

### Open questions
- One line each.

## Example
Notes: "pricing pg copy needs redo.. someone"
Action item: - [ ] Redo pricing page copy — Owner: ? — Due: ?

## Gotchas
- "AI:" in our notes means action item, not artificial intelligence.
- Stand-ups never produce decisions. Anything that looks like one is an open question.
- A name followed by a question ("Sam to check with legal?") is a proposed owner, not a confirmed one. Write "Owner: Sam?".

## Team format
When the user asks for the team format, a stakeholder version or a summary to post in a channel, read references/team-format.md first and follow it.

## Check before you answer
Save the summary to a new file in a temporary folder, never over an existing file, then run:

    python3 ${CLAUDE_SKILL_DIR}/scripts/check_summary.py <that file>

Run this script; don't read it. Fix every problem it prints and run it again, until it prints nothing.
