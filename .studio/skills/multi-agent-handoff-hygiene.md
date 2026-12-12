name: multi-agent-handoff-hygiene
description: Clean handoff between parallel agents - disjoint file slices, staging rules, no cross-agent clobbering

---

## Purpose
Keep parallel agents from stepping on each other: assign disjoint slices, never touch another agent's uncommitted work, and leave a clean handoff summary.

## When to Use
- Spawning parallel subagents
- Picking up work another agent started
- Ending a task another agent will continue

## Checklist
- [ ] Define disjoint file slices before spawning; no two agents share a file
- [ ] Give each agent explicit "work only in these paths" scope
- [ ] Check git status for others' uncommitted files; leave them alone
- [ ] Never `git add -A`; stage only your own slice by name
- [ ] Never commit `secrets.env` or another agent's changes
- [ ] On handoff, record: what is done, what is left, files touched, open questions
- [ ] If you must touch shared config, coordinate first
- [ ] Remove temp artifacts you created

## Anti-Patterns
- Two agents editing the same file
- `git add .` sweeping up a teammate's work
- Leaving half-written files with no handoff note
- Reverting or "cleaning" another agent's in-progress changes