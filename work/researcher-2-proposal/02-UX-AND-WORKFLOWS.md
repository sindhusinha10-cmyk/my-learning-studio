# UX, teaching sequence and state design

Design proposal, not screenshots of a running app. Page areas below are navigation choices, not compulsory lesson headings.

## 1. Information architecture

Keep Subject -> chapter -> blueprint/topic navigation. The reader route resolves an explicit subject/content/revision identity and offers a linked author/review workspace. Breadcrumbs show the actual parent chain; cross-references do not invent a second canonical parent. A chapter can say 'one reviewed contribution, remaining scope incomplete' rather than inherit a child's accepted status.

Primary views: Reader; Evidence; Author workspace; Review and history. The owner can inspect all applicable views, but read-only mode never presents a fake save button. Search returns exact results, genuine empty results or a service error as distinct states. Unknown identity shows requested ID and recovery navigation, not the first lesson.

## 2. Representative desktop reader layout

```text
Subject / Courts / Special leave                      Revision r17 [Draft]
Article 136: permission, scope and limits              [Evidence] [Workspace]
Source edition: mirrored 2024 text; currency not authenticated
[Parent context]     Reading column                    On this page
Courts               Meera's question                   Before another hearing
Related remedies     prerequisites                     Read clause (1)
                     V1 orientation + text equivalent  Permission and outcome
                     optional I1 + interpretive caption Clause (2)
                     clause-reading prose + V2 table    Related remedies
                     H3 explanation + V3 branch         Explain back
                     optional I2 + caption
                     H4 prose + V4 boundary comparison
                     H5 + V5 remedies table
                     H6 synthesis + transfer task
[Chapter contribution] [Print/export exact revision]
```

At narrow widths, use a single column. Convert parent/context navigation to a button before the title and on-page links to a compact disclosure; keep source warnings visible in reading order. A media block scales within the column, with a full-view option for large diagrams and an always reachable equivalent. Do not require horizontal page scrolling for tables; allow a labelled table region with keyboard access and a linear equivalent where needed.

## 3. Concrete lesson sequence and media rationale

Source content: `work/consultation-02/01-WORKED-BLUEPRINT-ARTICLE-136.md`, corrected in `245ee6eab38d8ed9dcaf71f5ed414b51c0f67575`. The following is a representative content design, not a claim of legal review or media production.

1. **Start with the problem:** Meera received an unfavorable decision. Does the Supreme Court's place in the hierarchy guarantee another hearing? Explain forum (body hearing a matter), jurisdiction (legally assigned authority) and leave (permission). State that the hypothetical is authored. V1 locates the question, not a guaranteed route; optional I1 gives human context without depicting a real hearing.
2. **Read the power:** 'may, in its discretion' differs from 'must'. The Court may grant special leave to appeal. V2 close-reading table attaches actor, modality, action and scope to the exact clause. A courthouse picture adds no lexical explanation here. Link C1-C4 to S1 Article 136(1), PDF 94, printed 63, with mirror warning.
3. **Separate questions:** Asking for leave, receiving permission and succeeding in an appeal are different. V3 branches permission granted/refused without turning refusal into an unsupported merger doctrine. Its accessible twin states the same distinctions. Optional I2 illustrates uncertainty; it must not show a victory stamp.
4. **Read the exception:** Clause (2) concerns courts/tribunals constituted by or under laws relating to the Armed Forces. V4 compares an underspecified party identity with the needed forum/legal-basis information. A soldier's identity alone does not answer the clause. Do not assert every other remedy is excluded.
5. **Compare, do not collapse:** V5 contrasts 132/133 certificate conditions, 136 discretion and 137 own-order review, with row-level locators and the current-rule limitation. No diagram should merge these routes into a generic upward arrow.
6. **Explain back:** Ask what is requested, which text supports it, what exception matters and what remains unknown. Hide the worked model until requested. A model explains why 'a court made an order, so appeal and reversal are guaranteed' is wrong; a different transfer question assesses independent reasoning.
7. **Connect upward:** State the derived topic conclusion: broad but qualified special-leave power, not a guarantee of receiving/winning an appeal. Explain how it contributes to the chapter distinction between hierarchy and jurisdiction. Link unfinished neighboring topics as unfinished. Do not mark chapter or part complete.

V1-V6 are different representations including tables and a task, not six required SVGs. I1-I3 remain planned briefs; the renderer needs actual safe files and captions before labeling any image produced. A later visual reviewer can remove redundant art or add a needed scene based on the explanatory problem, with a recorded reason.

## 4. Evidence interaction

Activating [C2] opens a labelled evidence panel with claim wording, claim kind (textual or explanatory inference), source identity, edition, locator, short observation, reviewer and dependency revision. A mirror notice appears beside the source, not only in an about page. Source absence says unavailable; it never produces invented page coverage. Link expiry does not silently change the referenced edition.

Keyboard: claim link has meaningful accessible name; panel heading receives focus; Escape closes an overlay; focus returns to trigger. On desktop a nonmodal side panel may be used instead, with explicit close and logical tab order. Opening evidence must not erase the reading position or learner response. Printed output includes the relevant notes and source limitations without relying on the panel.

## 5. Author and reviewer workflows

Author workspace layout: scope/revision at top; inquiry and block outline on left; passage/media editor center; applicable evidence/criteria on right. Every edit starts from a base revision. Controls say 'local unsaved draft', 'saved revision r18' or 'save failed'; a spinner alone never implies persistence. Reorder controls include move up/down buttons, not drag only. Flexible blocks allow prose, SVG, image, table and task in an authored sequence.

Author example: Q05 reveals permission/outcome confusion -> edit H3 -> attach C2 -> revise V3 labels -> save revision -> mark affected tests/reviews stale -> request review of H3/V3. Unchanged unrelated source observations remain intact. Review request contains exact revisions, criteria and unresolved source limits, not a global 'verify all' badge.

Reviewer sees side-by-side changed content and dependency versions, records finding against C2/V3, severity and rationale. Author can fix, dispute with evidence or defer with scope impact. 'Author says fixed' is not reviewer acceptance. A different named reviewer retests the exact changed version. Same-actor review is visibly self-review and cannot satisfy an independent gate.

Owner dashboard shows last real event timestamp, actors, artifacts and blockers. No animated agent activity without an actual job. Completion is a list of applicable criteria and real outcomes. Optional counts are labelled counts with denominators; no universal quality percentage.

## 6. Prompt library and media results

Prompt library groups the existing detailed briefs with shared context and item-specific IDs/revisions. Buttons: copy selected full prompts; copy one full prompt; export selected manifest. Preserve shared style, purpose, placement, caption, prohibitions and continuity instructions in each exported package. Clipboard denial reveals a selectable text fallback and an accurate message; never display 'copied' when rejected.

External batch example: select I1, I2, I3, each at prompt revision p4. Import returns I1 file/hash, I2 failure/reason and I3 unattempted. Show Produced / Failed with reason / Not run respectively. Retrying I2 creates attempt 2, preserves failure 1 and cannot duplicate accepted I1. New prompt p5 leaves p4 output linked to p4 and marked outdated for the new placement. Generation success is not visual acceptance.

Manual file import is an explicit author action with rights/provenance fields. No provider or real job is implied. Render only sanitized assets from the controlled artifact store. No arbitrary SVG scripts, remote references, HTML handlers or filesystem paths.

## 7. State and recovery table

| Situation | What the user sees | Permitted recovery / invariant |
|---|---|---|
| Initial fetch | Loading current revision, no fake content | Cancel/navigation; bounded request timeout |
| Unknown subject/topic | Not found, requested identity | Catalog link; no substitute lesson |
| Ambiguous alias | Identity conflict with candidate IDs | Reviewer mapping decision; no arbitrary first match |
| Service unavailable, no cache | Connection failed, retry and diagnostic code | No 'zero results' or completion claim |
| Cache available, backend offline | Cached revision/hash and fetched time, offline/stale label | Read cached safe packet; writes disabled, explicit export of unsaved draft |
| Empty search success | No matches for this query | Change query; distinguish from service failure |
| Missing source/media | Source pending / media planned or failed with reason | Show useful prose/twin; never hide a material teaching gap in release checks |
| Save conflict | Current and base revision, local changes retained | Compare/rebase explicitly; no last-write-wins overwrite |
| Review becomes outdated | Stale for affected claims/assets and reason | Review new version; keep historic acceptance visible |
| Unauthorized write | Read-only notice without leaking privileged content | Authenticate through approved deployment flow |

## 8. Accessibility and print criteria to test later

Use semantic headings/tables, real buttons, visible focus, meaningful link names and text alternatives that preserve the concept, not 'diagram'. Color is never the only state cue. Do not autoplay narrative. Respect reduced motion and avoid layout animation while reading. Browser tests must include narrow width, zoom, keyboard panel navigation and print preview. Automated accessibility checks supplement manual interpretation and reading order checks; neither source inspection nor this layout proves compliance.

Print/export includes the exact revision, all essential teaching, tables/twins, expanded model answers marked as models, sources and caveats. Exclude author controls. Missing assets remain disclosed. Exporting a draft does not confer publication acceptance.
