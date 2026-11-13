# No-Stop Execution Protocol v1.0

Every agent reads this before every session. This is the execution contract.

## YOU WILL COMPLETE EVERY TASK END-TO-END.

---

## The [TAG] System

Use these tags and keep working. Never stop.

| Tag | Meaning | Handler |
|---|---|---|
| `[VERIFY: question]` | Fact needs cross-checking | Researcher resolves async |
| `[RESEARCH: question]` | Need external research | Researcher fills in parallel |
| `[ENHANCE: description]` | Works but could be better | Revision phase |
| `[ALTERNATIVE: suggestion]` | Different approach exists | Auditor evaluates |
| `[MP-GAP: description]` | MP-specific content missing | Researcher fills |

FORBIDDEN: `[BLOCKED]` `[TODO]` `[PENDING APPROVAL]` `[AWAITING CLARIFICATION]` `[?]`

---

## Five Iron Rules

### Rule 1: NEVER STOP FOR UNCERTAINTY
- WRONG: "I am not sure about this fact. Should I proceed?"
- RIGHT: Write best knowledge + `[VERIFY: "Is the date 1773 or 1774?"]` + CONTINUE

### Rule 2: NEVER STOP FOR DECISIONS
- WRONG: "Should I use timeline or swimlane? Awaiting guidance."
- RIGHT: Pick the best approach + `[ALTERNATIVE: "A swimlane might work better - consider for revision"]` + CONTINUE

### Rule 3: NEVER STOP FOR RESEARCH
- WRONG: "I need deep research on this. Stopping until researcher responds."
- RIGHT: Create research request file in 03-handoffs/ + CONTINUE building + `[RESEARCH-PENDING: "Need exact provisions of Section 7"]`

### Rule 4: NEVER STOP FOR APPROVAL
- WRONG: "Blueprint complete. Awaiting approval before implementation."
- RIGHT: Commit blueprint + notify Auditor via task card + IMMEDIATELY start next atom

### Rule 5: NEVER STOP FOR PERFECTION
- WRONG: "This SVG is not good enough. Let me redesign it."
- RIGHT: Ship functional SVG + `[ENHANCE: "Add more detail to courtroom scene in revision phase"]` + CONTINUE

---

## Blocker Ladder

```
L0 Missing fact       -> write best, tag [VERIFY], create research task, CONTINUE
L1 Ambiguous spec     -> pick most conservative, log in ASSUMPTIONS, CONTINUE
L2 Design choice      -> write 3 options in _temp/, pick one, mark provisional, CONTINUE
L3 Needs another AI   -> post task card in 03-handoffs/, switch to next atom, CONTINUE
L4 Tool/git failure   -> retry once, write unique filename on own branch, log it, CONTINUE
L5 TRUE STOP ONLY:    needs a credential, irreversible/destructive action,
                       or spec contradicts itself so every option is wrong.
                       Even then: write BLOCKED.md with exact need, START NEXT ATOM.
```

"Asking the user whether to continue" is never an option.

---

## After Every Completed Atom

1. Append to `.forge/logs/activity-log.md`
2. Update `LEDGER.json` with current_atom and next_action
3. Commit: `git commit -m "01B.2 blueprint - facts F-010 to F-022"`
4. Push
5. If another agent must act next, write task card first

---

## Resuming a Session

1. Run `git fetch --all && git pull`
2. Read `SYSTEM.md`
3. Read `LEDGER.json` for current chapter and next_action
4. Resume from that exact point. Do NOT re-plan or re-read all previous work.

