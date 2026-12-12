---
name: book-storytelling-master
description: Master skill for writing exam-prep book chapters in Book Studio. Enforces a hook/conflict spine, cause-effect S-Transfer, a human/historical turn, India plus Madhya Pradesh dual context, and a Prelims/Mains exam bridge, with every date, fact and stat tied to a Step 2 claim_id and source locator. Load when writing, rewriting or reviewing chapter prose, pilot chapters, or Step 3 book craft output.
paths:
  - "work/subjects/*/chapters/**"
  - "work/subjects/*/pilot/**"
  - "paper new nov/step3/**"
---

# Book Storytelling Master

The single skill for turning a claims ledger into chapter prose a student actually learns from.
It merges the narrative discipline of `storytelling-mastercraft`, the staged workflow of `doc-coauthoring`, and the ledger grounding of `step3-book-craft`.

## When to load

- Writing, rewriting, or reviewing any chapter, section, or pilot chapter.
- Running or auditing the Step 3 book craft stage.
- Fixing a chapter after a QA finding about facts, flow, or pedagogy.

Skip for pure visual work (use `book-visuals-and-svg-master`) or for QA scoring (use `book-qa-and-allure-master`).

## Teaching standard: Freedom in Form, Rigor in Outcomes

Form follows evidence and learner goals, chapter by chapter.
Do not impose fixed headings, exam-trap boxes, visual quotas, or sentence limits.
The five-beat spine below is the default shape, not a cage: a short factual section may use three beats, a long polity chapter may loop the S-Transfer beat many times.
What is never optional: ledger grounding, dual context, and the exam bridge.

## The narrative spine (five beats)

Every substantial section walks these beats in order. Name them in your outline before you write a word of prose.

1. **Hook / Conflict.** Open with a real tension, a question a student would actually ask, or a scene. Example: "In 1956 a single law redrew Madhya Pradesh and left a million citizens in a different state overnight. Why did Vidarbha leave?" No dictionary-style openings, no "In this chapter we will learn".
2. **Cause-Effect S-Transfer.** Move Source fact -> Concept -> Application -> Exam scenario. Each step earns the next: state the cause, show the mechanism, show the consequence. This is the transfer chain from `mppsc-upsc-pedagogy-s-transfer`, applied inside the prose, not as a bolt-on box.
3. **Human / Historical Turn.** Zoom to a person, a decision, a date, a document. History is made by actors with reasons. Name them, date them, and ground them in a claim.
4. **India + MP Dual Context.** Every national topic gets its Madhya Pradesh face: a district, an institution, a figure, a scheme, a number. Example: national federalism -> the 1956 reorganisation -> Vidarbha's transfer -> MP's current 55 districts. Keep both layers explicit and linked, never a separate "MP section" bolted at the end.
5. **Prelims / Mains Exam Bridge.** Close with what an examiner asks: one worked MCQ with elimination logic, and one Mains angle with an answer skeleton (intro, body with evidence, way forward). Mark difficulty Prelims / Mains / Advanced.

Use `references/narrative-beat-contract.md` for the full beat rubric, worked examples, and how to loop beats across long chapters.

## Claim lineage: every fact has a home

No fact from memory. Ever.

- Every date, name, number, scheme, article, amendment, or statistic must cite a Step 2 `claim_id` and a source locator (source page, quote span, or source sha256 prefix) inline or in the chapter's claim map.
- `claim_id` is stable and content-derived, not a sequential counter (see `step2-claims-evidence`).
- If a fact you want is not in the ledger, you have two legal moves: leave it out, or write a `NEEDS_CLAIM` marker and surface it to the Owner. Never invent it, never "remember" it.
- The ledger is the single source of truth. When prose and a table disagree, both are wrong until both match the ledger.
- Every CONFLICT claim in the ledger is a stop sign: quote both values, flag for Owner review, never auto-resolve.

See `references/claim-lineage-and-fact-locks.md` for the inline citation format and the chapter claim map schema.

## Fact-lock register: the swaps that must never happen

These are the classic near-miss errors that pass a skim and fail an examiner. Any chapter touching these topics is checked against the register before submit.

| Topic | The wrong version (trap) | The correct version |
|---|---|---|
| Vidarbha, 1956 | "Vidarbha was transferred from MP to Maharashtra in 1956." | In 1956 the States Reorganisation Act moved Vidarbha (Nagpur region) from Madhya Pradesh to **Bombay State**. Maharashtra did not exist until 1960, when Bombay was split into Maharashtra and Gujarat, so Vidarbha then fell in Maharashtra. |
| MP geography | "MP has 52 districts." | MP has **55** districts. Verify the current count against the ledger before writing any number. |
| 42nd vs 44th Amendment | Using "44th" for the Preamble words socialist, secular, integrity. | **42nd Amendment (1976)** added "socialist", "secular" and "integrity" to the Preamble. The **44th Amendment (1978)** rolled back Emergency provisions and removed the right to property as a fundamental right. |
| Emergency dates | "Emergency 1977". | National Emergency declared **25 June 1975**, proclamations revoked **1977** (21 March for the Emergency itself). |
| States count | "28 states". | **28 states and 8 union territories** - quote both, or the student marks you wrong. |

Rule: a number, year, or name that appears in prose must appear identically in any table, caption, or figure in the same chapter. One value, many places, copied from the ledger.

## Banned: robotic bullet dumps and template leaks

Reject these on sight, in any created or edited file:

- **Template tokens**: `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, `.phase-trap`, and any renamed variant (class, heading, color, hidden generator block).
- **Robotic bullet dumps**: five or more consecutive one-line fact bullets with no connective prose. If a list is the right form, introduce it, annotate it, and cap it at the parallel items it truly needs.
- **AI leaks**: "As an AI", "I hope this helps", "In conclusion, we have explored", filler transitions, symmetric triplets ("not only X but also Y and Z" on repeat), emoji bullets, bolded-first-word-of-every-bullet rhythm.
- **Hollow scaffolding**: "Introduction" / "Conclusion" headings that say nothing, sections that restate the heading.

Run the scan in `references/anti-slop-and-ai-leak-scan.md` before submit.

## Zero text-vs-table contradictions

A student who reads the paragraph and then the table must see the same facts.
Check every table, caption, figure label, and summary box against the prose.
One mismatch is a BLOCKER, not a MINOR.
The ledger is the tie-breaker, never the louder artifact.

## Co-authoring workflow (from doc-coauthoring)

Work in three stages, scaled to the task:

1. **Context gathering.** Read the accepted TOC, the claims ledger range, the subject style sheet, and any prior chapters for continuity. Ask the few questions whose answers change the draft; do not stall on basics you can read.
2. **Refinement and structure.** Outline the beats first, then draft section by section, starting with the section that has the most unknowns. After three stable iterations, ask what can be cut without losing meaning.
3. **Reader testing.** Hand the finished chapter to a fresh, context-free reader pass (a subagent with only the chapter text) and ask the questions a student would ask. Fix anything it misreads.

## Pre-submit checklist

- [ ] Outline shows the five beats (or a justified subset) before prose existed
- [ ] Every date, fact, stat has a `claim_id` and source locator
- [ ] Zero facts from memory; no unresolved `NEEDS_CLAIM` left silently
- [ ] Fact-lock register checked for every topic it covers
- [ ] India layer and MP layer both present and explicitly linked
- [ ] At least one worked MCQ with elimination logic and one Mains angle
- [ ] Zero `.phase-*` or renamed template tokens
- [ ] No robotic bullet dumps; lists introduced, annotated, capped
- [ ] Zero AI or filler leaks
- [ ] Text, tables, captions, figures agree; ledger is the tie-breaker
- [ ] Zero U+2013 and U+2014 (ASCII hyphen only)
- [ ] Reader-test passed by a fresh reader pass
- [ ] Chapter length within the contract limit; `human_locked` edits untouched

## References

- `references/narrative-beat-contract.md` - the five beats in depth, looping, worked examples.
- `references/claim-lineage-and-fact-locks.md` - inline citation format, claim map schema, fact-lock procedure.
- `references/exam-bridge-patterns.md` - MCQ with elimination logic, Mains skeletons, difficulty tagging.
- `references/anti-slop-and-ai-leak-scan.md` - grep-able patterns for template tokens, bullet dumps, AI leaks.
- `references/coauthoring-workflow.md` - the three-stage workflow adapted to Book Studio.
