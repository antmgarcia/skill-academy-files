---
name: release-notes
description: >
  Writes release notes for customers from merged pull requests, in our
  release-notes template. Use when the user asks for release notes, a
  changelog for customers, or what shipped in a version or sprint.
  Not for pull request descriptions or commit messages.
---

# Release notes

1. Collect the merged pull requests for the release.
2. Fill in assets/template.md. Keep its headings and their order.
3. Write for customers: what they can do now, not how it was built.

## Rules
- Group every change under New, Improved or Fixed. Drop internal-only changes.
- One line each, starting with a verb: "Export invoices as CSV".
- No ticket numbers or code names in customer-facing text.
