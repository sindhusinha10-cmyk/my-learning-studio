name: owner-work-inbox-execution
description: Read and execute Owner notes from the work inbox with clear status tracking

---

## Purpose
Process Owner requests: read the inbox, pick up notes, do the work, and report back with status, without guessing at ambiguous instructions.

## When to Use
- Starting a session (check for open Owner notes)
- Owner has left a note or task in the inbox
- Reporting completion of an Owner request

## Checklist
- [ ] Check the inbox for open notes (`/api/v2/work-inbox` when server is up)
- [ ] Read each note fully; restate the request in one line before acting
- [ ] If ambiguous, ask the Owner - do not invent scope
- [ ] Mark a note in-progress so others do not duplicate it
- [ ] Do the requested work within the stated file scope
- [ ] Reply with: what was done, files touched, anything blocked
- [ ] Mark the note done only when the Owner's request is fully satisfied

## Anti-Patterns
- Silently expanding scope beyond the note
- Doing work on a note another agent already claimed
- Closing a note without a reply to the Owner
- Treating an Owner note as approval for unrelated gates