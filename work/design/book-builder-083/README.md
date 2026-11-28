# Workshop083: step-by-step example and Owner decisions

Status: runnable revised workshop. Not accepted architecture, real book conversion, actual AI invocation, independent source review, completed chapter or release. Requested5,000+line architecture remains undelivered pending agreed design; this workshop is not claimed to satisfy that separate request.

## Owner-requested layout

Left navigation on desktop for source preparation, Step1 skeleton, Step2 placement, Step3 arrangeddata, separate teacherwriting, blueprint, assets, implementation, release and feedback. Each has a distinct intervening validation screen. Narrow screens use horizontal scrolling navigation with explicit full step labels. Main area defaults to the actual illustrative document, followed by comprehensive inputs/actions/tools/questions/outputs/checks/ownership/resume/signoff sections. A previous-step comparison is available. Step1 displays the full miniature two-chapter hierarchy, not one empty selected-node card.

Each screen has a decision with options and a suggestions/custom-answer field. Final overall decision is in All decisions. Drafts may be partial; all21decisions are needed to lock. Lock concerns workflow DESIGN only, not source or chapter acceptance. Questions generate additional topic-specific questions; they are not an arbitrary ceiling on AI inquiry.

## Example honesty

Bengal expansion/Diwani is used as a continuous authored fixture across all steps. DA/DB/DC are fictional source labels. No passage is presented as a real book quotation; no printed-page citations/source hashes/reviewer identity/tool run are fabricated. Open research intentionally keeps acceptance blocked. Later teacher/visual/implementation screens are isolated walkthrough demonstrations, NOT claims of downstream eligible production despite that gap. Production must preserve real source provenance and close actual gates. The fixture illustrates transformations but is NOT a complete historical chapter or full production book.

The timeline is an actual local inlineSVG example asset with title/description/equivalent text; no claim of factual/source/visual/accessibility acceptance. Step3 is arranged data; teacherwriting is separate. Legacy3A/3B/4/5/6 numbering requires an agreed mapping before queue migration.

## Running the current preview

python work/design/book-builder-083/server.py

Uses0.0.0.0:8088, no external assets or model calls. Same port as previous workshop; stop only the identified old workshop process before replacing. No other app needs restarting. Relative browser API URLs, never a browser call to sandboxlocalhost.

New state: .cache/book-builder-083/decisions.json plus revision snapshots. Earlier082answers untouched. Use BOOK_QNA_STATE to override with a permitted private durable file. Download backups: workspace.cache is not guaranteed to persist across environments. Do not run multiple Pythonprocesses writing the same state. No authentication is built in: use trusted Owner preview/local access, do not publicly expose sensitive answers. Application lock is not identity verification or tamperproof certification. Cross-site browser writes and stale/locked updates rejected. No automatic unlock endpoint.

## Existing Next webapp integration

Prepared additive Next routes from38e86e61 now use revised083assetroot in webapp/src/lib/book-workshop.ts. /book-workshop and /api/book-workshop/[action] serve same-origin workshop and JSON. Assets underwork/design/book-builder-083 must be deployed with app. Set BOOK_WORKSHOP_REPO_ROOT when appcwd is not reporoot/webapp. New optional BOOK_WORKSHOP_083_STATE controls state; default .book-workshop-private/083-decisions.json. Earlier BOOK_WORKSHOP_STATE is deliberately not reused, preventing silent reinterpretation of082answers. Keep newstate private/ignored/backedup. Chief must integrate/build/test on actual existingapp host and add discoverablelink; R2checkout lacks fullfactorywebapp, so completeNextbuild/deployment is NOTverified. Do not claim the Owner'slocalhostapp is updated by this change alone. Do not bypass previewtokenrestrictions or ask Owner for tokens.

## Tests and evidence

- python work/design/book-builder-083/test_server.py: temporary-store HTTP lifecycle including incomplete/invalid/stale/locked writes, save/lock/export/version history/path rejection. Never tests against Ownerstate.
- Node syntax check of extracted inlineJS.
- Structural test:20screens,10step/validationpairs,21unique decisions, all operational fields populated.
- NODE_PATH=<approved-jsdom-install>/node_modules node work/design/book-builder-083/test_ui.cjs: DOM interaction PASS for20tabs, full skeleton text, all21decisions, per-tab suggestions retained across navigation, mocksave/lock/read-only. This is not actual browser rendering or server integration; no Ownerstate touched.
- Actual visual/browser/keyboard/screenreader/print review and non-author review: NOT_RUN unless separately reported with evidence. These are proposals for finalproductionchecks, not fakepassedchecks.

Files: index.html (self-contained view and embedded walkthrough), walkthrough.json (reviewable content source), questions.json, server.py, test_server.py, EXAMPLE.md. When updating walkthrough.json, regenerate index.html embedded walkthrough consistently; do not change locked decision meaning without an explicit newversion and reconciliation. EXAMPLE.md is a fixture reference, not canonical productioncontent.
