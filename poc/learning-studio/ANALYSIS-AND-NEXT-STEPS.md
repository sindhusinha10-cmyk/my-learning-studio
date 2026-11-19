# POC analysis, design and acceptance

## Findings first

1. Context was repeatedly missing before historical grants and institutional rules. The Inquiry view now establishes prerequisites and an opening problem before the mechanism.
2. Article numbering was being treated as taxonomy. The Polity map separates functional groups, lettered provisions, nearby remedies and other court levels. Article 136 is demonstrated without pretending the entire Courts chapter is complete.
3. A title or pending footnote could make surrounding prose seem verified. Each example is visibly draft and publication-blocked; the evidence inventory states what was not opened.
4. Earlier workflows risked treating every subject as the same story. Economics uses an accounting reconciliation and English a sentence parse; history distinguishes observation, chronology and interpretation.
5. Planned images could be mistaken for generated output. Only briefs are supplied, with copy buttons, placements and success/failure reporting instructions.
6. Mechanical checks could be mistaken for full acceptance. Negative fixtures, arithmetic and DOM results have narrow scopes; independent factual/learner and browser review remain unperformed.

## Acceptance criteria and actual outcomes

| ID | Question behind the criterion | Observable criterion | Result |
|---|---|---|---|
| UX-1 | Can the reader inspect every authored stage? | Five subject selections and six artifact views render with content | PASS: 30 JSDOM view checks |
| H-1 | Can a heading be placed in context? | Each packet includes chapter, topic, leaf and heading provenance | PASS: packet and DOM checks; proposed map only |
| Q-1 | Do the questions change with the subject? | Each example has different conditional inquiry answers | Implemented; pedagogical quality needs independent review |
| E-1 | Can the demo claim academic acceptance? | Opened, pinpointed sources and independent review | BLOCKED: sources not opened; no false acceptance |
| V-1 | Does each included SVG have a usable text path? | Valid SVG XML, naming references and visible text equivalent | PASS: DOM checks; screen-reader and visual proof NOT RUN |
| M-1 | Can the user obtain image briefs? | Individual and consolidated copy controls exist | Implemented; real-browser clipboard test NOT RUN |
| N-1 | Does the accounting example reconcile? | Stage value added totals 240, turnover 500 | PASS: deterministic test |
| T-1 | Can the validator catch invalid packets? | Missing evidence, empty topic, unsupported verified flag fail | PASS: negative fixtures |
| S-1 | Is this isolated from production books? | Changes confined to POC paths; no credentials/provider calls | Checked by changed paths; no provider integration |

## Next integration design

Keep one canonical app, not one divergent app deployed per subject branch. Agents work in their own authorized branches and use their own intelligence; the app stores or displays versioned task packets rather than borrowing an Arena API key.

Next slice: validate a packet schema, attach exact book and blueprint refs, preserve independent progress states, allow review findings to reference an exact packet version, then persist through a conflict-safe server endpoint. Missing files must remain missing, not become generated canonical truth. Only after this works add real agent-event ingestion and optional authorized provider adapters.

Do not implement every possible feature in this POC. Ask the owner to select one example for academic completion and one existing-app integration target. Record exact Researcher 1 branch and full SHA before claiming its remaining questions are covered.
