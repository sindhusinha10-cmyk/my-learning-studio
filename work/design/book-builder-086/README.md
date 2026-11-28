# Workshop 086: one consistent source-to-reader example

## What this replaces

Earlier workshops mixed a history fixture with a separate Claude/Kimi reference. This version uses the same archived Economy lesson in every screen. It replaces that mixed-example implementation, not the Owner's saved answers. Earlier folders and answer stores remain untouched.

This is a bounded, complete archived topic example, NOT a completed Economy/MPPSC book. The workflow reconstruction is new workshop work; it is not evidence that Claude or Kimi actually performed these operations in this order.

## Inspect the running app

- **Step 1:** the entire nested empty chapter skeleton. Topic, subtopic, heading, subheading and deeper heading labels are visible together. It is reconstructed from the actual archived article and is labelled accordingly.
- **Step 2:** the same nodes contain exact selected CLA source passages, with stable block IDs, original manuscript line ranges, raw markup and hashes. The table, figures, captions and text twins are included. No historical fixture is used.
- **Step 3:** the full original Claude Economy teacher lesson. Graphics are hidden in this writing view while equivalent prose/captions remain. Original caveats/held claims remain available; this is not a new weak AI summary.
- **Blueprint:** actual alternative compositions for the same mechanism, their components, evidence bindings, equivalent text, rights and testing plans. Original versus newly authored contributions are explicitly distinguished.
- **Visual candidates:** three real rendered SVG bundles, not three descriptions pretending to be assets. Select a bundle or reject all, review it separately, and decide no raster images versus requesting meaningful sourced images.
- **Final book example & accept:** prominent at the top of navigation. Full assembled original topic, in-document TOC, selected graphics, equivalent text, full-width reading toggle and separate text/SVG/image-policy/assembled-example review controls.
- **Validation gates:** concrete operational test protocols, falsification/improvement questions and exact original Claude/Kimi phase blocks relevant to that step. Independent content results are not fabricated.

Comprehensive inputs, processing, tools, AI questions, outputs, tests and sign-off requirements follow each example. Owner questions and custom suggestions remain editable until the response lock.

## Source identity and honesty

CLA is the actual archived `architecture/rag claude for webapp.md`, lines 6396-6618 at the revision recorded in model.json. KIM is the actual archived matching Economy planning pack. The unchanged original article is also retained under the earlier 083 folder. These are draft teaching/planning documents, NOT verified textbook sources. The selected CLA article is the content corpus for this bounded workshop exercise; KIM supplies methodological context. Production Step 2 needs real selected books and independently inspected official material, not this architecture draft relabelled as a textbook.

The model extracts 41 source elements: 7 body heading records and 34 placed paragraph/table/figure records. Compound figures retain captions and their text equivalents. Line ranges and raw hashes are attached. Tests ensure no selected source content beyond title/container/whitespace is unaccounted for. That establishes mechanical accounting of the selected draft, not scholarly accuracy or whole-book coverage.

## SVG choices

A: Claude's original corridor and hand-off diagrams, unchanged.
B: original corridor plus a newly authored vertical hand-off diagram, retaining the original hand-off text twin.
C: original pair plus a newly authored reserve-location comparison inspired by Kimi's proposal. It is explicitly NOT falsely attributed as an original Kimi asset or complete balance sheet.

No raster images have been sourced/generated. Kimi explicitly records no atmosphere-image need for this topic. Owner may accept that no-image approach or request actual meaningful sourced image candidates. A request for images prevents assembled-example approval until the workflow supports/provides those artifacts. Nonexistent images cannot be accepted.

## Review semantics and persistence

Design answers, text review, SVG selection/review, image policy and assembled-example review have separate question IDs. The server validates dependencies before saving an assembled-example approval. It binds reviews to current text, selected asset and assembled-content hashes, always with `scope: WORKSHOP_EXAMPLE_ONLY` and `productionAcceptance: BLOCKED`.

Changing visual choice clears SVG and final-example approval; changed dispositions clear dependent final approval. Reload checks saved artifact bindings and marks materially changed reviews pending, retaining the old snapshot. A locked response set requires a separately authorized new decision revision if artifacts materially change. No identity-verification claim: this is a private trusted preview without authentication. Keep it private and do not enter secrets or copyrighted source dumps into comments.

Python default state is `.cache/book-builder-086/decisions.json`, with revision backups. It does not overwrite 082/083/084 answers. Download a backup: cache persistence across environments is not guaranteed. Use `BOOK_QNA_STATE` for an approved private durable location. One Python writer process only. Save drafts explicitly; all requirement/review responses must be answered before design lock. A rejection/change request may be recorded; locking does not mean every artifact was approved.

## Running

`python work/design/book-builder-086/server.py`

Binds 0.0.0.0:8088. Replace only the identified old workshop server on that port; do not launch more confusing previews. Same-origin relative API calls. No external model/image calls or external browser assets. Embedded HTML reader uses a script-disabled sandbox and contains the full article, not a snippet.

Existing Next integration at `/book-workshop` now resolves 086 assets. Deploy the 086 folder alongside the app. `BOOK_WORKSHOP_REPO_ROOT` can identify the actual repository root; `BOOK_WORKSHOP_086_STATE` specifies private durable state. Earlier state overrides are deliberately not reused. Default Next state is `.book-workshop-private/086-decisions.json`; keep it ignored and outside public assets. Chief must integrate on the actual host and run the complete app build and browser checks there. R2 has not deployed to the Owner's machine.

## Executed tests

- `python work/design/book-builder-086/test_model.py`: exact source-block accounting, all placements, table preservation, exact hashes, actual alternative SVG parsing, original prose retained in every assembled bundle, original default assembly unchanged.
- `python work/design/book-builder-086/test_server.py`: temporary-state save/reload/lock; invalid/stale/model-mismatch/cross-site writes; incomplete artifact approval rejected; requested missing images block approval; exact artifact binding; export/version history; private-path and nonexistent production-accept endpoint rejection.
- `NODE_PATH=<approved test dependencies> node work/design/book-builder-086/test_browser.cjs`: actual Chromium, temporary TEST server/state. Full hierarchy, all 34 placed blocks, full teacher iframe, three rendered bundles, actual selection/assembly, persisted reviews, reload, approval invalidation and all 18 screens checked. 390px viewport had no page-level horizontal overflow. Screenshots are optional via `BOOK_TEST_SCREENSHOTS`; they remain test scratch, not Git assets.
- Isolated strict TypeScript check of the three Next integration files passed. Compiled handler tests passed same-origin HTML rewrite, empty state, premature-approval rejection and saved sample-only review binding. This is NOT a complete Next app build/deployment test.

A browser dependency initially lacked a library path; the test uses the package's own user-space runtime libraries, no OS/admin installation. Security-disabling web-origin flags from the package defaults are filtered out. Browser tests never call external sites, invoke models, enter credentials or modify Owner answers.

Actual non-author factual review, current RBI source verification, full accessibility conformance, screen-reader/print/offline review and production acceptance remain PENDING/NOT_RUN. These tests are authored integration checks, not an independent acceptance verdict or a claim of perfection. The separate requested 5,000+ substantive-line execution architecture remains undelivered pending agreed content/design; this workshop is not a substitute for it.
