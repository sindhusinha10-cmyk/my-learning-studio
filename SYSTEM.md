# StudyForge Sovereign Operating System

**Version:** 1.0 | **Branch:** arena/fee670f7-mp | **Repo:** F:/Code by Akshat/mppsc

Every agent reads this file first on every session. This is the only rulebook.

---

## 1. The One Rule

**No agent may write a critique memo. Every agent either BUILDS or EDITS the artifact directly.**

History built 28 chapters. Economy built 26 chapters. Polity built 50 memos and 0 chapters. The difference is one accountable author per subject working end-to-end, not a committee reviewing each other.

---

## 2. The 5-Gate Chapter Factory

```
GATE 1: MAP + BLUEPRINT (Implementor - Non-Stop)
  Multi-source key-map | Relational hierarchy | Atom blueprints
  3 visual options per sub-topic | Full model answers
        |
        [PAUSE 1 ONLY: Auditor + Chief improve IN-FILE, 1 round]
        v
GATE 2: CO-ELEVATION (Auditor + Chief - Direct Edits Only)
  Select best visual | Inject missing facts | Lock blueprint
        |
        [ASYNC: Research requests - work continues]
        v
GATE 3: DEEP RESEARCH (Researcher / Free Claude - structured tickets)
  Multi-part replies only | Never blocks main pipeline
        v
GATE 4: PRODUCTION HTML (Kilo / Cline / iCline)
  Builds from locked blueprint ONLY | Station fragments only
  Owner merges | nodash.py | localhost:8092 test
        |
        [PAUSE 2 ONLY: Triple sign-off]
        v
GATE 5: TRI-PARTY SIGN-OFF
  Auditor (pedagogy) + Chief (scope/MP) + Researcher (facts)
  All three sign VALIDATION-{chapter}.md
        v
LEDGER updated PUBLISHED. Owner starts next chapter automatically.
```

---

## 3. Agent Registry

| Agent | Branch | Sovereign Subject |
|---|---|---|
| Antigravity (Chief) | any | Architect, integrator, final decisions |
| Implementor1 | `arena/fee670f7-mp` | POLITY end-to-end |
| Auditor1 | `arena/edcf8c4f-mp` | Polity reviewer (edits in-file, 1 round) |
| Auditor2 | `arena/861081c9-mp` | English + Economics reviewer |
| Implementor3/Auditor3 | `arena/74dbb66f-mp` | History legacy, CS, Finance |
| Researcher | `arena/457a4487-mp` | Deep research only - writes to 04-research/ |
| Kilo/Cline/iCline | `work/build-{chapter}` | Builders - locked blueprints to HTML/SVG |
| Free Claude/GPT | none | Manual research via copy-paste only |

---

## 4. The No-Stop Protocol

### Valid Tags (Use these instead of stopping)

- `[VERIFY: question]` - Researcher resolves async
- `[RESEARCH: question]` - Researcher fills in parallel
- `[ENHANCE: description]` - Revision phase
- `[ALTERNATIVE: suggestion]` - Auditor evaluates
- `[MP-GAP: description]` - Researcher fills

### FORBIDDEN Tags

`[BLOCKED]` `[TODO]` `[PENDING APPROVAL]` `[AWAITING CLARIFICATION]` `[?]`

### Blocker Ladder

```
L0 Missing fact       -> write best, tag [VERIFY], create research task, CONTINUE
L1 Ambiguous spec     -> pick most conservative, log in ASSUMPTIONS, CONTINUE
L2 Design choice      -> write 3 options in _temp/, pick one, mark provisional, CONTINUE
L3 Needs another AI   -> write task card in 03-handoffs/, switch to next atom, CONTINUE
L4 Tool/git failure   -> retry once, write unique filename, log it, CONTINUE
L5 TRUE STOP ONLY:    needs a credential, irreversible action, or spec self-contradicts
                       Even then: write BLOCKED.md with exact need, START NEXT ATOM
```

---

## 5. The 5 Skills (Kilo/Cline/iCline follow these)

### SKILL-01: source-mapper
**Input:** Subject chapter | **Output:** `00-source-vault/keymap-{chapter}.md`
Steps: Open every canonical book. List every fact for this chapter. Assign fact IDs (F-{chapter}-{n:03d}). Record book, page, exact quote or summary. Mark gaps as [RESEARCH].

### SKILL-02: blueprint-author
**Input:** Source keymap | **Output:** `01-blueprints/part-XX/ch-XX/atoms/`
Steps: Create relational hierarchy. Write 1-page blueprint per atom with: source map, fact inventory (covered IDs), narrative arc, visual decision + SVG spec, model answers (3/5/11-marker), builder assignment.

### SKILL-03: svg-architect
**Input:** SVG spec from blueprint | **Output:** SVG file + text twin
Steps: Create viewBox="0 0 1200 800". Number every element (reading order). Verb on every arrow. Date+fact badge in every box. Colour legend. 80-100 word accessible text twin. Run visual blind test: student retells topic in 60 seconds.

### SKILL-04: fact-verifier
**Input:** Production HTML | **Output:** `04-research/fact-check-{chapter}.md`
Steps: Extract every claim. Find source ID and page for each. Mark A/B/C confidence. Flag all C items as research tasks. 3-signature sign-off table: Auditor/Chief/Researcher.

### SKILL-05: research-requester
**Input:** Gap list from blueprint | **Output:** Research ticket in `03-handoffs/`
Steps: One ticket per research gap. Use mandatory task card header. Split large requests into Part 1/2/3 with explicit scope per part. Owner continues other atoms while pending.

---

## 6. Mandatory Task Card Header

Every communication from any agent to any other agent must start with this header. No header = invalid task.

```
TO: [Agent name]
FROM: [Agent name]
REPO: F:/Code by Akshat/mppsc
BRANCH: arena/fee670f7-mp
BASE COMMIT: [sha from git log]
READ FIRST: SYSTEM.md, LEDGER.json, [exact blueprint path]
WRITE ONLY: [exact file path]
DO NOT TOUCH: [exact files not to edit]
TASK: [one specific action]
INPUT: [fact IDs or file references]
OUTPUT FORMAT: [HTML fragment / SVG / research file]
CHECKS: python tools/nodash.py, [other checks]
IF STUCK: Write exact reason in task card, continue other atoms
DONE MEANS: [specific deliverable - never a review memo]
```

---

## 7. Anti-Bureaucracy Laws

1. No agent writes an audit of another agent's audit
2. No meeting files. Valid comms: Gate 1 submission, Gate 2 submission, Task Card, Research Request
3. Auditor feedback = exact fixes: "Change line X to Y because fact Z." Generic = rejected
4. One chapter: 1 source-keymap + 1 chapter blueprint + 1 validation + 1 production HTML
5. Commit after every atom: `git commit -m "01B.2 blueprint - facts F-010 to F-022"`
6. No new folder or process without a Ledger entry
7. Research is a queue, not a roadblock. Status is `PENDING-RESEARCH`, never `BLOCKED` on canonical history

---

## 8. Subject-Specific Teaching Styles

| Subject | Style | Source Authority |
|---|---|---|
| Polity | Legal swimlanes, Courtroom drama, Bookstawa-style key cards | Laxmikanth > Basu > Pandey |
| Economics | Bookstawa: Story-first then theory | Coaching Notes > NCERT > Budget |
| English | Aman Vashisht: Rule-first, contrast tables | Grammar books |
| History | Narrative timeline + scene panels | Spectrum > NCERT |
| CS | Build-along with runnable code | Standard textbooks |

---

## 9. Visual Decision Engine

| Content Type | Visual | Example |
|---|---|---|
| Laws over time | Horizontal Timeline Stepper | Charter Acts 1793-1853 |
| Landmark Judgment | 5-panel Courtroom Story | Nand Kumar, Kesavananda |
| Institution Structure | Swimlane / Layered | Centre-State, Dual Control |
| Comparison | Side-by-Side Matrix | President vs Governor |
| Process | Flow Stepper | Bill to Act, Amendment |
| Cause-Effect Chain | Cognitive Ladder | Charter 1600 to Diwani |
| Data / Economy | Map + Chart | GDP trend, Scheme coverage |

Multi-frame SVGs for animations (not GIF). Every SVG: numbered reading order, verb on arrows, date+fact in boxes, text twin, 60-second blind test.

---

## 10. Fact Confidence System

| Level | Meaning | Rule |
|---|---|---|
| A | T1+T2 confirmed with page citation | Publish freely |
| B | Single reliable source | Publish with note |
| C | Unverified / memory | NEVER publish. Becomes research task immediately. |
| T4 | AI output | NEVER a source. Never cite. |

Source priority: Govt Acts/CAD (T1) > Laxmikanth/Basu/Pandey/Austin (T2) > Coaching Notes (T3) > AI output (T4, never use)

---

## 11. Zero-Dash Rule (Absolute)

No em-dash (--) or en-dash (-) anywhere in any file. Use hyphens (-), colons (:), or bullet points.
Run `python tools/nodash.py <file>` before every commit. Failure = do not commit.

---

## 12. Canonical Sources Only

NEVER cite YouTube channels, coaching handles, or informal tutoring content. Sources allowed:
- Laxmikanth Indian Polity (7th/8th Ed)
- D.D. Basu Introduction to the Constitution
- J.N. Pandey Constitutional Law of India
- Granville Austin The Indian Constitution
- Constituent Assembly Debates (official)
- Ministry of Law and Justice - Constitution of India
- MPPSC PYQs + Ghatna Chakra (for exam patterns only)
- Spectrum Modern India (for history facts)

