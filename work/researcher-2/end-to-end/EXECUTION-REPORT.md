# Five-subject end-to-end POC: execution evidence

## Delivered result

Five implemented topic packages now exist under `topics/`. Each has resolved topic-specific diagnostic questions in `plan.md`, a teaching blueprint, substantive sourced lesson, retrieval tasks with reasoning, and a real static relationship SVG. The lessons adapt the previously authored showcase rather than claiming five new independent research investigations. Source hashes and original checked locators remain in `../evidence/SHOWCASE-CHECKS.json`. Each lesson includes the source ledger and its limitations.

| Subject | Implemented topic | Tested lesson route |
|---|---|---|
| Polity | Preamble: wording, commitment and constitutional choice | `/researcher-2/polity` |
| History | 1857 in Central India: actors, territory and aftermath | `/researcher-2/history` |
| Economy | Inflation: price level, rate and transmission | `/researcher-2/economy` |
| Geography | MP relief and drainage | `/researcher-2/geography` |
| Language | Administrative voice and meaning preservation | `/researcher-2/language` |

The diagrams differ by topic: constitutional stages and competing arguments, historical actor distinctions, conditional demand/supply transmission, relief section versus drainage relations, and grammatical role correspondence. They are not scene illustrations. Geography is explicitly schematic, not a surveyed map.

## What was actually integrated

The named `subjects/webapp-planning/RESEARCHER-2-END-TO-END-FIVE-SUBJECT-POC-PROMPT.md` was absent from every fetched published branch tip inspected in this execution. The user's direct instruction supplied the actionable requirements. `evidence/INPUT-REFS.json` records the actual ref inspection.

The current published autonomous charter assigns `webapp/**` to Kilo and `work/researcher-2/**` to Researcher 2. No canonical webapp files were overwritten or silently taken over. Instead:

1. Archived the actual shared app at full commit `5c81319f8b5c05d36b35656a113706e41740b5c4` into `.cache/r2-runtime`.
2. Installed its locked dependencies and added the authored binding in that disposable copy only.
3. Added five topic routes, an index, server-rendered static lesson content and native HTML retrieval disclosures.
4. Added a topic link to each of the five existing subject dashboards in that copy, including the `english` to `language` mapping.
5. Produced `binding/OWNER-APPLY.patch`, containing the exact tested five-file app integration. This is an unapplied owner patch, not canonical integration.

The patch adds four files and minimally changes `SubjectDetail.tsx`. `git apply --check` passed against a disposable reconstruction of the pinned original. It must be checked again against the owner's current checkout before application. No agent acknowledgment or owner application is claimed. The latest user request authorizes this bounded test execution; no downstream squad dispatch has been issued.

## Real runtime results

Evidence: `evidence/ROUTE-AND-BROWSER-RESULTS.json`, `evidence/DASHBOARD-BINDING-RESULTS.json`, `evidence/NEXT-BUILD.txt`, `typescript-check.txt` and PNG/PDF files.

- `npm ci`: completed. Runtime Next 14.2.0, React 18.3.0 and React DOM 18.3.0.
- `tsc --noEmit`: exit 0; the output file is empty because no diagnostics were emitted.
- `next build`: exit 0. Captured log has trailing whitespace/carriage-return normalization only. Both additive route types are present in the build route table.
- Index plus all five authored lesson routes: HTTP 200 in the production-build test runtime.
- Unknown authored subject: HTTP 404.
- Existing five subject dashboard routes: HTTP 200. This establishes reachability, not the accuracy of their pre-existing dashboard metrics.
- `/subject/language`: HTTP 404 in the existing application. Existing English subject is `/subject/english`; the tested dashboard link correctly reaches `/researcher-2/language`.
- Real Chromium: ten lesson/viewport combinations passed at 1280px and 375px with JavaScript disabled. Actual lesson content and SVG title were present, keyboard Enter opened the first native feedback disclosure, and no document-level horizontal overflow remained.
- With JavaScript enabled, index-to-Language navigation passed. Separately, real clicks from all five existing subject dashboards reached their authored lessons after the binding repair.
- Ten full-page screenshots were emitted. The Geography desktop visual was additionally captured and visually inspected: labels and the conceptual section were readable and did not collide.
- Language print proof: eight-page A4 PDF emitted. Its first page was visually inspected; extracted PDF text includes the feedback answer even when disclosures are initially closed. This does not certify every printed page or every subject's print rendering.
- XML parsing and artifact-presence checks passed for all five real SVGs. Zero em/en dashes passed for authored textual artifacts. These are author checks, not independent acceptance.

The preview serves a real production build with the staged binding. `next start` reports the upstream recommendation to use the standalone server for the app's `output: standalone` setting; the tested routes nevertheless responded successfully. This is a sandbox preview, not a deployment or a canonical-owner merge.

## Failures found and repaired

1. Standard Playwright browser download failed at the unavailable CDN. A Chromium binary from the allowed npm registry was used instead, with the npm package's bundled shared libraries. Browser testing then actually ran; it is not a DOM simulation.
2. Initial 375px test failed because the inherited global navbar exceeded viewport width. Scoped styling now gives that header its own horizontal scroll region on these POC pages. The page-level overflow test subsequently passed. This does not claim the older subject dashboards are fully responsive.
3. Initial dashboard-link click failed because the existing sticky header intercepted the link at the top of the fixed sidebar. The staged link was moved below that overlap. Real pointer-click retests passed for all five subjects.
4. Small-screen figures originally scaled their text too far down. A minimum figure width with local horizontal scrolling preserves label readability; prose equivalents remain available. Full accessibility audit is pending.

## Remaining gaps and questions

- The exact named directive remains unavailable at published refs. Supply its actual location if it contains additional acceptance requirements. Work continued without inventing its contents.
- Canonical binding awaits the app owner's application/review of the tested patch. No cross-owner edit was made in the working repository.
- History is a selected Central Indian case, not exhaustive coverage of all MP leaders. Its opened detailed narrative is secondary; independent primary-source corroboration remains pending.
- Constitutional and NCERT publications were accessed through identified mirrors. Official-host authentication and independent edition collation were not completed.
- Economy deliberately excludes current policy rates, an asserted current corridor floor, live CPI/WPI weights and current statutory reserve instructions. Dated textbook material cannot certify them.
- Language uses authored minimal pairs and semantic analysis, not an official correspondence circular or a claim about actual government decisions.
- The inherited dashboard's backend at port 8095 is not running in this isolated test environment. Existing stats/pipeline proxy calls fail. The new lesson pages use static repository-authored content and do not depend on that backend. HTTP 200 on a dashboard must not be reported as backend health.
- npm reported dependency vulnerabilities, including the old Next release. No dependency upgrade or production security certification was performed under another owner's lock.
- Independent source review, learner transfer testing, screen-reader testing, all-subject print inspection and a formal owner acceptance are NOT RUN/pending.

## Reproduction

Run from repository root with Python `markdown` and `playwright` available:

```text
python work/researcher-2/end-to-end/make_visuals.py
python work/researcher-2/end-to-end/build_bundle.py
```

The owner patch maps generated binding files to their actual Next app destinations. Do not apply it without webapp write authority. After binding and starting the actual app on port 3000, run `test_routes.py` with Chromium available at `/tmp/chromium`; this execution needed `LD_LIBRARY_PATH=/tmp/al2023/lib` for the npm-distributed binary. The current script expects that explicit test setup rather than silently installing tools or claiming a browser exists.

The exact delivery commit is reported in the chat after commit, so no self-referential or guessed commit hash is embedded here.
