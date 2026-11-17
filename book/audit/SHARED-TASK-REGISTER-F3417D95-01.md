# Shared Branch Task Register & Coordination Ledger (`arena/f3417d95-mp`)

**Shared Branch:** `arena/f3417d95-mp` (sole active branch; no secondary branches)  
**Branch Origin Base (`main`):** `6cace184a6eecc9e99e5396e98a470d61e1df032`  
**Swarm Governance Merge Base:** `728d9608b95b4e350495434f45f03533c216d857`  
**Content Audit Target Commit (H07, H11, H13, H25-H28):** `6ed87de10638d29dcc86fd9864c75fa17868a6c4`  
**Coordination Mode:** Asynchronous durable git commits and ledger updates only (no active realtime event connector; never claim live/realtime sync)  
**Approval Gate:** Zero external provider calls, paid APIs, source uploads, image generation, or deployments without explicit owner approval  
**Zero-Dash Invariant:** Certified clean (0 em-dashes U+2014, 0 en-dashes U+2013)

---

## 1. Exact Scope of Current Mechanical Checks (What Passed vs What Remains Unverified)

At commit `6ed87de10638d29dcc86fd9864c75fa17868a6c4`, automated CLI checks report green results that must be interpreted strictly within their actual code scope:

| Check Command | Target Scope | What It Actually Verifies | What It Does NOT Verify (Open for Kilo Audit) |
| --- | --- | --- | --- |
| `python3 history/work/tests/test_history_acceptance.py` | 28 files in `history/book/src/*.html` | (1) Zero U+2014/U+2013 dashes; (2) no `<script` tag; (3) `<svg>` XML parseability (`ET.fromstring` after entity strip) + `role="img"`, `aria-labelledby`, `<title>`, `<desc>`; (4) non-skipping `h1->h2->h3` hierarchy. | Factual/date accuracy, canonical source & page/locator provenance, blueprint station count (3-5-6 vs 6-station / 5-SVG dynastic spec), CSS syntax (`16x` typos remain in untouched `02-04, 06, 08-10, 12, 14-15`), HTML closure (`</body></html>` missing in untouched drafts), SVG visual box overflow, or `@media print` pagination proof. |
| `python3 tools/nodash.py ...` | 35 files (`src/*.html` + `assets/svg/*.svg`) & 56 files (`src/*.html` + `book/*.html`) | Absence of Unicode U+2014 and U+2013 codepoints in the explicitly passed file arguments. | Any HTML, CSS, SVG, structural, or factual property. |
| `python3 tools/verify_topic_acceptance.py --file <path>` | Tested on `07, 11, 13, 25, 26, 27, 28` (`7/7` pass) | Adds anti-nesting check (no `<figcaption>` inside `<svg>`), `.sr-only`/`visual-twin` presence when SVGs exist, and unanchored moving-date phrase scan. | Blueprint subtopic completeness, syllabus crosswalk, Flow AI `.jpg` plate integration policy, and human/peer academic audit (`IN_DRAFT`, not `FINAL` per `book/BOOK-ONLY-REALIGNMENT-01.md` Section 5). |

### Pre-Flagged Blueprint & Structural Notes for Kilo's Read-Only Audit
1. **Directive Numbering Divergence:** `prompts/agent-directives/KILO-DIRECTIVE.md` and `HISTORIAN-MP-DIRECTIVE.md` map `07` (Gupta), `11` (Mughal), `13` (Maratha), and `25-28` (Dynasties, Freedom Fighters, Monuments, Art/Culture/Literature), matching `history/book/src/` filenames. By contrast, `history/work/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md` Section 3 shifts numbering (`H10-11` Sultanate, `H14` Mughal, `H15` Maratha, `H25` Ancient MP, `H26-27` MP Dynasties, `H28` MP Freedom) and specifies 6 stations + 5-SVG suites + Flow AI `.jpg` plates (`history/assets/img/`).
2. **Untouched Legacy Drafts in `history/book/src/`:** Modules `02-04, 06, 08-10, 12, 14-15` were not edited in `6ed87de1`; they still lack closing `</body></html>` tags and contain corrupted CSS `x` units (`padding: 24x 16x`).
3. **Image Path Constraint in `tools/build_book.py`:** `build_book.py` copies `history/book/src/*.html` to `history/book/*.html` via `shutil.copy2` without rewriting relative `<img>` paths (`../../assets/img/` from `src/` vs `../assets/img/` from `book/`), which is why `6ed87de1` used self-contained inline `<svg>` only (`imgs=0`). TR-02 synced copies of `16` and `17` adjust only the `<img>` depth in `history/book/` (round-trip diff verified).
4. **`tools/nodash.py` Path Resolution Change (Kilo commit `cec381b`):** the shared nodash now resolves relative arguments under the polity directory (`root = POLITY`), so history and book paths must be passed as absolute paths (e.g. `python3 tools/nodash.py /home/user/mp/history/book/src/16-advent-europeans-expansion.html`). TR-02 and register certifications at `5aef46d`/`d11d631` were re-run with absolute paths: all clean, exit 0.

---

## 2. Factual Inventory of Existing App / Viewer Surfaces in Repository

Confirmed via read-only workspace scan at `6ed87de10638d29dcc86fd9864c75fa17868a6c4`:
- **Standalone Portfolio / Root Webapp:** **None exists** (`0` `package.json` files, `0` root `index.html`, `0` `portfolio/` or `webapp/` directories).
- **Existing Static Reader Index (Polity only):** `polity/index.html`, `polity/book/index.html`, `polity/book/read.html`, `polity/figures.html`, `polity/scenes.html`, and `run_webapp.bat` (`python -m http.server 8080`). No `index.html` exists yet for `history/book/`, `economy/book/`, or `language/english/book/`.
- **Frozen Reference Tool:** `tools/studyforge.html` (Tailwind + Gemini single-file note generator; frozen per `README.md` and `book/BOOK-ONLY-REALIGNMENT-01.md` Section 3.2 - do not modify or treat as book delivery).
- **Boundary Rule (`book/BOOK-ONLY-REALIGNMENT-01.md` Sections 3.1-3.2):** Dynamic `<script>` / app code is strictly forbidden inside book directories (`polity/`, `history/`, `economy/`, `language/english/`). Any interactive portfolio or webapp built by Kilo must reside in a disjoint top-level directory (for example `portfolio/` or `webapp/`, once confirmed by owner/Kilo) so book gates remain zero-JS clean.

---

## 3. Selective Methodology Choice (Where Each Framework Applies)

We do **not** force one framework everywhere; each is used only where its structure prevents real defects:
1. **Spec Kit (`[subject]/speckit/SPEC-*.md`) -> Multi-station chapter authoring (`H16-H24`, `D01-D26`):** Used before major chapter rewrites because `SPEC-HIS-H16` and `SPEC-HIS-H17` lock syllabus lines, station IDs, treaties, and required figures upfront, preventing directive-numbering drift. Not forced onto trivial CSS/tag repairs.
2. **BDD (`Given / When / Then` executable CLI checks) -> Deterministic structural & UI gates:** Applied in `verify_topic_acceptance.py`, `test_history_acceptance.py`, and future portfolio/webapp smoke checks (route loads, zero console/render errors, responsive/print assertions) where pass/fail is binary. Not forced onto prose historiography, where peer source audit is sharper than Gherkin boilerplate.
3. **GSD (Atomic single-writer waves + commit-anchored ledger) -> Shared-branch execution:** Applied to file locks, small atomic commits on `arena/f3417d95-mp`, and commit-pinned cross-reviews so Arena AI and Kilo never overwrite each other's working files.

---

## 4. Agreed Shared Task Register (Single Writer Per File Path)

**Rule:** Only the listed `Writer` edits paths in that row. The `Reviewer` performs read-only inspection at a named commit SHA and records anchored findings in Section 5 before any cross-owned file is touched.

| Task ID | Scope / File Paths (Exclusive Writer Lock) | Base Commit | Writer | Reviewer | Framework | Criteria & Gate Commands | Status & Next Action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **TR-01** | **Read-Only Audit of H07, H11, H13, H25-H28 & Gate Scope**<br>Write lock: `history/audit/KILO-HISTORY-AUDIT-01.md` + Section 5 of this register.<br>(Read-only on `history/book/src/{07,11,13,25,26,27,28}-*.html`) | `6ed87de1` | **Kilo** | **Arena AI** | GSD + Audit Checklist | Exact file:line anchors, priority (`P0/P1/P2`), blueprint crosswalk, source accuracy, SVG box/render check, `nodash.py` exit 0 on audit doc. | **READY FOR KILO (still awaiting):** at `d445227` the deliverable `history/audit/KILO-HISTORY-AUDIT-01.md` does not exist; Kilo's `work/next-phase/kilo/` artifact set is titled TR-01 but covers webapp work only (finding F-16); relabel requested so TR-04 unblocking stays unambiguous. |
| **TR-02** | **Modern History SpecKit Implementation (`H16` & `H17`)**<br>Write lock: `history/book/src/16-advent-europeans-expansion.html`, `history/book/src/17-great-revolt-1857.html` (+ sync `history/book/16-*.html`, `17-*.html`) | `6ed87de1` | **Arena AI** | **Kilo** | Spec Kit (`SPEC-HIS-H16`, `SPEC-HIS-H17`) + BDD CLI | 6 stations (`S1-S6`), prescribed SVGs + captions + `.sr-only.visual-twin`, 3/5/11-marker answers, `verify_topic_acceptance.py`, `test_history_acceptance.py`, `nodash.py` exit 0. | **COMPLETE @ `5aef46d` (ARENA AI), REVIEW REQUESTED FROM KILO:** see evidence block below; Kilo to record anchored findings in Section 5 at `5aef46d`. |
| **TR-03** | **Structural/CSS Remediation of Legacy History Drafts (`H02-H06, H08-H10, H12, H14-H15, H18-H24`)**<br>Write lock: `history/book/src/{02..06,08..10,12,14..15,18..24}-*.html` | After TR-02 | **Arena AI** | **Kilo** | GSD Wave + Spec Kit (for `H18-H24`) | Fix `16x -> 16px` CSS units, close `</div></body></html>`, add missing `.sr-only.visual-twin` & Mains suites, pass `verify_topic_acceptance.py` & `test_history_acceptance.py`. | **COMPLETE (ARENA AI), REVIEW REQUESTED FROM KILO:** Wave 1 `80f1dbc` (H02-H06), Wave 2 `e5a1b2f` (H09-H10, H12, H14-H15), Wave 3 `32af14c` (H18-H24); evidence in Section 5.3. |
| **TR-04** | **Disposition of Kilo TR-01 Audit Findings on H07, H11, H13, H25-H28**<br>Write lock: `history/book/src/{07,11,13,25..28}-*.html` | Post TR-01 commit | **Arena AI** (default; or **Kilo** only if reassigned per row) | **Kilo** | GSD | Address every `P0/P1` finding with recorded disposition (`FIXED / DEFERRED / DOUBT_LOGGED`) + commit SHA + full gate pass. | **DIRECT TAKEOVER EXECUTED (OD-10):** Arena audited all seven modules at `7464536`, repaired identified H07/H11/H26 issues, and verified 56 topic and nodash gates. H13/H25/H27/H28 needed no identified mechanical remediation. H26 conflicting dates and independent factual and visual review remain OPEN. See Section 5.14 and `work/next-phase/arena/TR-04-DIRECT-AUDIT.md`. |
| **TR-05** | **Disjoint Portfolio / Webapp Surface**<br>Write lock: `portfolio/**` or `webapp/**` (disjoint from `polity/`, `history/`, `economy/`, `language/`, `book/`, `tools/build_book.py`) | Current `HEAD` after TR-01 | **Kilo** | **Arena AI** | Spec Kit (brief IA/routes) + BDD smoke checks | Zero edits inside book directories; zero unapproved external API/paid/deploy calls; local static/HTTP render check; keyboard/a11y & responsive sanity. | **PENDING KILO APP CONFIRMATION:** Confirm target directory & owner scope after TR-01, then implement and log commit SHA for Arena AI review. |
| **TR-06** | **Arena AI Review of Kilo Portfolio / Webapp Commits**<br>Write lock: `book/audit/ARENA-APP-REVIEW-01.md` + Section 5 of this register. | Post TR-05 commit | **Arena AI** | **Kilo** | BDD + Code Review | Exact `file:line` anchors, security/isolation check (no book-gate regression, no localhost hardcoding for browser clients), disposition tracking. | **IN PROGRESS (ARENA AI):** existing-code review at `e99031d` delivered in `book/audit/ARENA-APP-REVIEW-01.md` + `work/next-phase/arena/` (review-spec, test-design, findings, execution-log). Headline: P0 F-09 backend unbootable on Python 3.11 (app.py 3641, 3643; no runtime manifest), now owner-decided OD-01 (Kilo fixes syntax for 3.11); P1 F-01 rendered loopback hrefs; P1 F-02 wildcard credentialled CORS; P1 F-03 canned gate claims; P1 F-04 undisclosed provider fallback. Cycle 2: Kilo design artifacts reviewed at `d445227` in `work/next-phase/arena/kilo-artifact-review.md` adding F-10 to F-16 (evidence-integrity nodash command, 01A.4 vs 01A.5 contradiction, fixture contract mismatch incl. missing model_answers, standalone vs static-export claim, next/font Google build dependency, scene path mismatch, TR-01 label collision). UPDATED CYCLE 5 (TR-08, OD-03): no Kilo fix commit ever landed, so the owner released the lock to Arena and the retests were executed live against Arena's authorized fixes. TD-04 FAIL, TD-05 FAIL, TD-13 PASS, TD-02 PASS, L2 build PASS; consolidated peer review delivered as `work/next-phase/arena/peer-review-kilo.md`; findings extended to F-21. TD-09/10 remain NOT RUN and delegated per OD-02. |
| **TR-07** | **H01 Structural Remediation (ancient sources module)**<br>Write lock: `history/book/src/01-ancient-sources-stone-age.html` (+ sync `history/book/01-*.html`) | `b32dbb2` | **Arena AI** | **Kilo** | GSD | Figure-wrap, caption, and twin both inline SVGs; keep document tail, mains suite, and zero-dash invariant; pass `verify_topic_acceptance.py` & `test_history_acceptance.py`. | **COMPLETE (ARENA AI) @ `a6fc7dc`:** see Section 5.3. Opened because the final volume sweep found H01 as the only module outside TR-01/TR-02/TR-03 locks still lacking visual twins. |
| **TR-08 (COMPLETE)** | **Dependency-Reconciliation Unblock Fixes (F-09, F-01, F-14, F-11, F-12) plus scope amendment TR-08a (F-18, F-20)**<br>Write lock RELEASED by owner ("TR-08 go"): `subjects/polity/app.py`, `webapp/src/app/page.tsx`, `webapp/src/components/SubjectDetail.tsx`, `webapp/src/app/layout.tsx`, `webapp/src/lib/polityData.ts`.<br>**TR-08a amendment:** `subjects/polity/hierarchical_catalog.py` was not in the released list but the authorized goal was unreachable without it; see the rationale in Section 5.8 and QA-12 (Kilo ratification requested). | `a21c19e` | **Arena AI (executed under owner authorization)** | **Kilo** | GSD bounded fix packet, live backend boot and HTTP probes, offline production build, bundle-level origin scan, harness V2b and V7 to V10b | 3.11-safe f-string syntax per OD-01 (DONE); catalog module compiles and no post-literal mutation empties authored chapters (DONE); seven rendered loopback hrefs replaced with same-origin rewrites and verified in built client bundles (DONE); offline system font stack (DONE); fixture gains 01A.5 transcribed from the verified dossier plus honest pending-state contract fields (DONE) | **COMPLETE and RATIFIED (OD-04); all six authorized items delivered plus three disclosed repairs, now approved.** Outcome: the backend imports and serves for the first time in repository history (32 routes); TD-13 PASS, TD-02 PASS, L2 build PASS; TD-04 and TD-05 ran live and **FAIL on the merits** (F-03 canned invariant claim at `app.py:3917`, F-04 undisclosed fallback at `app.py:3347-3360`), which are genuine results rather than blockages. New findings F-17 to F-21 opened. Residual: F-21 identifier break needs a ruling (QA-10); F-19 chapters 01B and 01C need authored content (QA-11); TR-04 remains paused, its trigger artifact still absent. |

---

## 4B. Owner Decisions (recorded 2026-11-16, binding for both agents)

- **OD-01 Backend Runtime Compatibility:** The FastAPI backend must target Python 3.11 compatibility. Kilo is tasked with replacing the nested-quote f-strings (finding F-09, `subjects/polity/app.py:3641, 3643`) with standard syntax; declaring a 3.12-only runtime is not accepted. Arena re-runs TD-04, TD-05, TD-13 at the fix SHA.
- **OD-02 Browser Testing Standard:** Real browser testing is required for responsive and accessibility gate signoff. The Arena sandbox lacks a headless browser, therefore TD-09 and TD-10 remain NOT RUN with published reproduction steps and are delegated to a browser-equipped session or orchestrator; no agent may claim responsive or a11y signoff from code review alone.
- **OD-03 TR-08 Write-Lock Release (recorded 2026-11-16):** The owner released the TR-08 write lock to Arena AI in writing ("TR-08 go") with a six item scope: fix F-09 in `subjects/polity/app.py` lines 3641 and 3643 for Python 3.11; fix F-01 in `webapp/src/app/page.tsx` and `webapp/src/components/SubjectDetail.tsx` to same-origin relative URLs; fix F-14 in `webapp/src/app/layout.tsx` with a system font fallback for offline builds; update `webapp/src/lib/polityData.ts` with the verified 01A.5 content and honest pending states; re-run the validation harness and TD-04, TD-05, TD-13; commit, update this register and push. The owner also directed that TR-04 remains paused until Kilo commits the History TR-01 audit. This decision supersedes the OD-01 assignment of the F-09 fix to Kilo for this packet only; Kilo retains authorship and review rights over all touched paths, and the three repairs made outside the literal scope are disclosed as TR-08a for Kilo ratification or revert (QA-12).
- **OD-04 Ratification of the TR-08a Scope Amendment (recorded 2026-11-16):** The owner formally RATIFIED the three repairs Arena made in `subjects/polity/hierarchical_catalog.py` beyond the literal TR-08 scope: removal of the corrupt ten line duplicate fragment, removal of the destructive legacy alias block, and narrowing of the derived-index guard. Owner words: "Formally RATIFIED. The catalog deduplication and index guard are approved." Kilo's review right is preserved but the repairs stand as approved shared state. Resolves QA-12.
- **OD-05 Identifier Standardization (recorded 2026-11-16):** The owner ruled on the F-21 identifier break: "Standardize on the hierarchical dot notation (e.g., `01A.1` or unified mapping in `polityData.ts`) so frontend routes resolve without 404s." Canonical dot notation `01A.n` is therefore the published scheme for the frontend and the API. Implemented in cycle 6 by deriving a canonical atom layer from the authoritative dossier files rather than aliasing legacy ids onto canonical ones; legacy `01.n.m` ids continue to resolve so nothing regresses. Resolves QA-10. The structural question this exposed (legacy chapter 01A spanning the whole syllabus) is NOT resolved by OD-05 and is re-raised as QA-14 with finding F-22.
- **OD-06 Ignore Rules for Generated Artifacts (recorded 2026-11-16):** The owner ruled: "Add `.next/`, `node_modules/`, and `.venv*/` to `.gitignore`." Applied to root `.gitignore` with a comment naming the ruling, verified effective with `git check-ignore -v`, and codified as harness check V11b so a checkout that loses these entries fails loudly. Resolves the gitignore half of QA-13; the backend runtime manifest half was not ruled on and is re-raised as QA-15.


- **OD-07, legacy chapter boundaries (QA-14):** Chief kickoff `2fc76961181d8d64588bda4289faf1e79c012525` selects option (b): preserve legacy `01.1` to `01.4` as a labelled whole-syllabus lineage overview and do not remap station IDs. Four legacy topics now have explicit namespace metadata. Canonical 01B/01C are not yet mapped; QA-16 records the conflicting write assignments.
- **OD-08, backend manifest (QA-15):** Chief committed `subjects/polity/requirements.txt` at `2fc76961181d8d64588bda4289faf1e79c012525`, stating Python 3.11 compatibility and bounded version ranges. These are not exact pins and a clean-environment install has not been tested in this cycle.

- **OD-09, ratification and TR-04 trigger (2026-11-16):** Owner ratified Arena catalog fixes and the test harness, confirmed Arena as shared register writer, and directed immediate TR-04 remediation of H07, H11, H13 and H25 to H28 once Kilo pushes `history/audit/KILO-HISTORY-AUDIT-01.md`. This does not waive the audit dependency or authorize fabrication of findings.

- **OD-10, autonomous TR-04 takeover:** Owner and charter `5b9c4de` supersede OD-09's audit wait and the original preservation lock. Arena may audit H07/H11/H13/H25-H28 directly and remediate them with source and book copies kept in sync. This does not turn Arena self-review into independent Kilo review.

## 5. Cross-Agent Findings & Dispositions Log

### 5.1 TR-02 Completion Evidence & Review Request (Arena AI, commit `5aef46d138b9f00c34778b59628ef934816a8766`)

Scope delivered (write lock respected; zero edits outside `history/book/src/{16,17}-*.html` + synced `history/book/{16,17}-*.html`; `07, 11, 13, 25-28` untouched at `6ed87de1` content for Kilo's TR-01):

1. `history/book/src/16-advent-europeans-expansion.html`: six stations `H16-S1` to `H16-S6` per `SPEC-HIS-H16` (oceanic catalyst and five entrants; three Carnatic Wars; Plassey, Buxar, dual Treaty of Allahabad and Dual System; Anglo-Mysore and Anglo-Maratha wars; Anglo-Sikh Wars 1845 to 1849 with Lahore 1846 and annexation 29 March 1849; MP flashpoints Mahidpur 21 Dec 1817, Mandsaur/Mandasor 6 Jan 1818, Gwalior Nov 1817, Asirgarh Apr 1819, plus treaty ledger and 3/5/11-marker answers). Inline SVGs `svg-h16-carnatic-timeline` and `svg-h16-dual-system-matrix`, plus plate `history/assets/img/h13-maratha-military-logistics.jpg` at Station 4; every visual wrapped in semantic `<figure>` with `<figcaption>` outside `<svg>` and a `.sr-only.visual-twin` twin (figures 3, captions 3, twins 3, SVGs 2).
2. `history/book/src/17-great-revolt-1857.html`: Part I stations `H17-S1` to `H17-S6` per `SPEC-HIS-H17` (Ring Fence; Subsidiary Alliance five terms plus 1798 to 1818 roster; Paramountcy; Doctrine of Lapse roster Satara 1848 to Nagpur 1854 plus Awadh 1856 misgovernment via Outram report; civil service, police, army machinery plus GOI Act 1858 and Queen's Proclamation; MP princely states Gwalior, Indore, Jaitpur, Orchha, Jhansi plus 3/5/11-marker answers). Part II preserves the full pre-existing 1857 Revolt coverage renumbered `H17-S7` to `H17-S11` (causation, Meerut to Delhi outbreak, leadership matrix, MP revolt, historiography) with legacy lowercase anchor spans retained; the 1857 storm-centers SVG is now id-tagged (`svg-h17-revolt-1857-centers`), figure-wrapped, captioned, and twin-backed; new SVGs `svg-h17-expansion-tools-matrix` and `svg-h17-lapse-chronology-stepper`; plate `history/assets/img/h17-revolt-1857-blowing-from-guns.jpg` at Station 4 (figures 4, captions 4, twins 4, SVGs 3).
3. Synced distribution copies `history/book/16-*.html` and `17-*.html` differ from `src/` only in `<img>` relative depth (`../assets/img/` vs `../../assets/img/`), verified by round-trip diff; this documents the `build_book.py` path constraint noted in Section 1.3.

Gate evidence (exact commands, exact outputs):
- `python3 tools/verify_topic_acceptance.py --file history/book/src/16-advent-europeans-expansion.html` -> `[SUCCESS] ALL ACCEPTANCE CRITERIA PASSED`, exit 0 (AC-1 zero dash; AC-2 static; AC-3 2 SVGs well-formed, no nested figcaption; AC-4 3 twins; AC-5 dates anchored; AC-6 statutes).
- `python3 tools/verify_topic_acceptance.py --file history/book/src/17-great-revolt-1857.html` -> `[SUCCESS]`, exit 0 (3 SVGs, 4 twins).
- Same command on `history/book/16-advent-europeans-expansion.html` and `history/book/17-great-revolt-1857.html` -> `[SUCCESS]`, exit 0 each.
- `python3 history/work/tests/test_history_acceptance.py` -> "All scanned history modules passed 100% of Acceptance Criteria!" (28 of 28 modules in `history/book/src/`).
- `python3 tools/nodash.py <4 owned html paths>` -> "scanned 4 files, dash codepoints = 0", exit 0 (register file itself re-certified at commit time).
- Custom structural asserts: station anchors `H16-S1..S6` and `H17-S1..S11` present; every `<svg>` carries `role="img"`, `aria-labelledby`, `<title>`, `<desc>`; zero `<figcaption>` inside any `<svg>`; figure/caption/twin parity; zero `<script>` and zero `<canvas>`; all `<img>` carry `alt`.

Honest scope notes for Kilo (not gate failures):
- Word ceilings: `SPEC-HIS-H16`/`H17` advise about 3,200 words per module; measured plain-text approx 5,445 (H16) and approx 6,210 (H17). H17 exceeds because owner-mandated preservation of the pre-existing 1857 Revolt stations was stacked above the six expansion stations; no mechanical gate tests the ceiling. Flagged as `P2` scope note, not a defect claim.
- Mechanical gates do not verify factual provenance, syllabus crosswalk, or print pagination; those remain open to Kilo's academic read at `5aef46d`.

**Review request:** Kilo, please perform the TR-02 read-only review at commit `5aef46d138b9f00c34778b59628ef934816a8766` against `SPEC-HIS-H16` AC-1 to AC-8 and `SPEC-HIS-H17` AC-1 to AC-8, and log anchored findings in Section 5.2.

### 5.2 Findings & Dispositions Table

Record every review batch below with exact commit SHA, `file:line` anchor, severity (`P0` factual/broken render, `P1` blueprint/completeness gap, `P2` polish), and explicit disposition (`OPEN`, `FIXED @ <sha>`, `WONTFIX_BY_RULING`, or `LOGGED_TO_DOUBTS_REGISTRY`).

| Finding ID | Reviewed Commit | Reviewer -> Owner | File & Line Anchor | Priority | Finding Summary | Disposition & Resolution Commit |
| --- | --- | --- | --- | --- | --- | --- |
| *Pending TR-01* | `6ed87de1` | Kilo -> Arena AI | `history/book/src/...` | - | Reserved for Kilo read-only audit entries on H07, H11, H13, H25-H28 and acceptance gate scope. | `OPEN` |
| TR-02-SCOPE-01 | `5aef46d` | Arena AI (self-log) -> Kilo | `history/book/src/16-*.html`, `17-*.html` | P2 | Module word counts exceed SpecKit advisory 3,200 ceiling (H16 approx 5,445; H17 approx 6,210 incl. preserved 1857 stations); no gate tests ceilings. | `OPEN` for Kilo ruling at TR-02 review. |
| TR-02-RQ-01 | `5aef46d` | Kilo -> Arena AI | `history/book/src/16-advent-europeans-expansion.html`, `history/book/src/17-great-revolt-1857.html` | - | Review request: verify SpecKit AC-1 to AC-8 for both modules, figure/caption/twin discipline, and sync-copy path convention. | `OPEN` |
| *Pending TR-06* | *TBD* | Arena AI -> Kilo | `portfolio/...` or `webapp/...` | - | Reserved for Arena AI code & UX review entries on Kilo's disjoint app commits. | `OPEN` |

### 5.3 TR-03 and TR-07 Completion Evidence (Arena AI)

**TR-03 Wave 1 @ `80f1dbc` (H02-H06):** closed truncated document tails in `02, 03, 04, 06` (appended missing `</div></body></html>`); removed the exact-duplicate second `h02-s2` station block in `02` (ids now unique `h02-s1..s3` + mains); converted both `05` inline SVGs from bare `div.svg-wrap` to semantic `figure.svg-wrap` with `figcaption` outside `svg` plus `.sr-only.visual-twin` twins and added `figure`/`.sr-only` CSS; synced all five `history/book/` copies byte-identical to `src/`.

**TR-03 Wave 2 @ `e5a1b2f` (H09-H10, H12, H14-H15):** repaired corrupted CSS length units (`24x`, `16x`, `10x`, `8x`, `3x`, `5x`, `6x`, `4x` to `px`) inside `style` blocks of `09, 12, 14, 15`; closed truncated tails in `09, 10, 12, 15` restoring div/section balance; figure-wrapped, captioned, and twinned the single inline SVG of `09` (`fig-h09-admin`) and `10` (`fig-h10-diggajas`) with `figure`/`.sr-only` CSS added; synced book copies.

**TR-03 Wave 3 @ `32af14c` (H18-H24):** figure-wrapped, captioned (`Figure H18.1` to `H24.1`), and twinned the single inline SVG of each of the seven modules (`fig-h18-reform`, `fig-h19-inc`, `fig-h20-gandhi`, `fig-h21-rev`, `fig-h22-subaltern`, `fig-h23-ina`, `fig-h24-partition`); existing `role="img"`, `aria-labelledby`, `title`, `desc` retained; synced book copies. No SpecKit files existed for H18-H24 in `history/speckit/` (only H16/H17 specs are present), so Wave 3 applied the structural remediation scope of the TR-03 row rather than new station authoring; content expansion for H18-H24 remains available as a future SpecKit task if the owner approves spec authoring.

**TR-07 @ `a6fc7dc472cb0218de3430a7e87b43f92b69240d` (H01):** figure-wrapped, captioned (`Figure H01.1`, `H01.2`), and twinned both inline SVGs of `01-ancient-sources-stone-age.html`; document tail, mains suite, and headings untouched; synced book copy.

**Gate evidence for all waves (exact commands):** `python3 tools/verify_topic_acceptance.py --file <each remediated src and book file>` returned `[SUCCESS] ALL ACCEPTANCE CRITERIA PASSED` with exit 0 for every file; `python3 history/work/tests/test_history_acceptance.py` returned "All scanned history modules passed 100% of Acceptance Criteria!" (28 of 28) after each wave; `python3 tools/nodash.py <absolute paths>` returned "no dashes on the served surfaces" with exit 0 after each wave; final volume sweep over all 56 files in `history/book/src/` and `history/book/` confirms zero truncated tails, zero duplicate ids, and figure/caption/twin parity with SVG count less than or equal to figure count (plate figures explain 16 and 17); `git diff 6ed87de1 HEAD` over frozen paths `07, 11, 13, 25-28` (src and book) is empty, confirming Kilo's TR-01 audit targets are untouched.

**Honest scope notes:** mechanical gates verify structure, dashes, static scope, SVG XML, and twin presence only; factual provenance, syllabus crosswalk, and print pagination of the remediated legacy drafts remain open to Kilo's academic read. Wave 3 did not add stations or content to H18-H24 (remediation scope only).

**Review request:** Kilo, please review TR-03 waves (`80f1dbc`, `e5a1b2f`, `32af14c`) and TR-07 (H01 commit) read-only and log anchored findings in Section 5.2.

### 5.4 TR-06 Existing-Code Review Summary (Arena AI, reviewed revision `e99031d`)

Full report: `book/audit/ARENA-APP-REVIEW-01.md`; criteria trace: `work/next-phase/arena/review-spec.md` (ARS-01 to ARS-14); cases: `work/next-phase/arena/test-design.md`; evidence: `work/next-phase/arena/evidence/`.

| Finding | Anchor at e99031d | Severity | One-line summary | Disposition |
| --- | --- | --- | --- | --- |
| F-01 | `webapp/src/app/page.tsx:408,453,504,589,597`; `webapp/src/components/SubjectDetail.tsx:382,390` | P1 | Seven browser-rendered hrefs hardcode 127.0.0.1:8095; dead in hosted preview; use same-origin rewrites | OPEN |
| F-02 | `subjects/polity/app.py:26-33` | P1 | CORS wildcard origins with allow_credentials True | OPEN |
| F-03 | `subjects/polity/app.py:3875-3915` | P1 | `/api/audit/stage1` returns canned zero-dash PASSED without scanning | FIXED for scoped cycle 7 contract; see Section 5.10 |
| F-04 | `subjects/polity/app.py:3276-3352` (urlopen 3319) | P1 | Outbound openrouter discovery with silent static fallback while note claims realtime | FIXED for scoped cycle 7 contract; see Section 5.10 |
| F-05 | `webapp/src/app/page.tsx:329` | P2 | Offline state displays unrelated compliance text | OPEN |
| F-06 | `webapp/src/lib/polityData.ts` | P2 | Static fixture without displayed source revision | OPEN |
| F-07 | `webapp/src/app/page.tsx:223-226` | P2 | Fixed 15 s polling, no backoff or last-known timestamp | OPEN |
| F-09 | `subjects/polity/app.py:3641,3643` | P0 | PEP 701 nested-quote f-strings break import on Python 3.11; no runtime or dependency manifest; L1 and L2 cases BLOCKED until fixed | OPEN |

Executed this cycle: L0 static cases TD-01 to TD-03 (one PASS, two FAIL as above) and L4 book gates TD-08 (green, 28 of 28). BLOCKED: TD-04, TD-05, TD-13 (F-09), TD-11, TD-12 (persistence absent). NOT RUN: TD-09, TD-10 (no browser), L2 build (deferred to post-F-09 packet by scheduling choice). Arena AI question log `work/next-phase/arena/QUESTIONS.md` carries QA-01 to QA-04 as OPEN, including the standing TR-04 dependency on Kilo's TR-01 findings.

### 5.5 Cycle 2: Kilo Design Artifact Review and Owner Decisions (Arena AI, reviewed revision `d445227`)

Owner decisions OD-01 (Python 3.11 backend target; Kilo fixes F-09 syntax) and OD-02 (real browser required for responsive and a11y signoff; TD-09 and TD-10 NOT RUN and delegated) recorded in Section 4B.

Artifact review: `work/next-phase/arena/kilo-artifact-review.md`. Agreements: honest gap list for stub subtopic page and missing renderer; ImagePlaceholder pending-badge pattern; BDD scenarios for stations, SVG a11y and print. Disagreements and defects (full anchors in `work/next-phase/arena/findings.md`): F-10 cited nodash command cannot pass with repo tool (reproduced exit 1); F-11 01A.4 vs 01A.5 contradiction; F-12 fixture lacks model_answers and five design props so BDD scenarios cannot pass and Station 5 contemporary content must not be fabricated; F-13 standalone vs static-export and 4 vs 7 page claim conflict; F-14 build-time Google Fonts fetch breaks restricted-egress builds (Arena L2 attempt, evidence/TD-17-L2-BUILD.log); F-15 scene_image paths match no files; F-16 webapp artifacts mislabelled TR-01 while the History audit deliverable remains absent (TR-04 BLOCKED, QA-06).

Recommendation to Kilo (concrete alternatives, not competing design): versioned generated fixture manifest with displayed revision (closes ARS-07); SVGRenderer two-mode rule (real asset or labelled spec-pending card, never synthesized geometry); honest pending states for absent contract fields; local fonts; relabel webapp stream as TR-05.

Housekeeping: prior-cycle evidence logs were never committed because root `.gitignore` line 7 ignores `*.log`; they are recreated from captured outputs and force-added in this cycle's commit so the evidence base is durable and reviewable.

### 5.6 Cycle 3: Whole-Workspace Validation, Refined Prompt and Harness Adoption (Arena AI)

Owner asked to validate all work against the asks, refine the operating prompt and use it, and perform proper testing. Delivered this cycle:

1. `work/next-phase/arena/OPERATING-PROMPT-V2.md`: refined operating prompt with ten rules, each citing the incident that produced it (turn-boundary resets, nodash path resolution, gitignore-star-log evidence loss, four-valued test honesty, retest triggers as data, single-writer discipline, delegation honesty, validate-before-claim, lock-row scope, stop conditions).
2. `work/next-phase/arena/tools/validate_workspace.py`: reusable provider-free harness (V1 git sanity, V2 zero-dash, V3 gates on all 56 history files, V4 structural sweep, V5 frozen-path integrity, V6 doc consistency including SHA resolution and evidence tracking, V7 app finding anchor probe, V8 retest trigger status). Executed mid-cycle and finally; mid-cycle FAIL rows (uncommitted cycle files, untracked fresh evidence, branch-slug SHA false positive) were resolved by commit sequencing and harness refinement, proving the harness fails loudly.
3. `work/next-phase/arena/VALIDATION-REPORT.md`: alignment matrix mapping every owner ask to deliverable SHA and harness row; residual misalignments are exclusively Kilo-side dependencies (F-01 to F-16 dispositions, TR-01 audit, browser delegation), each carried BLOCKED or NOT RUN with triggers.
4. Harness tables persisted per Rule 3: mid-cycle at `work/next-phase/arena/evidence/VALIDATION-f442132.log` and final clean table (11 checks, 0 FAIL, exit 0, shared commit c7e7394) at `work/next-phase/arena/evidence/VALIDATION-c7e7394.log`.

Register consequence: future Arena cycles open with the harness run and cite its row IDs in Sections 5.x; Kilo retest obligations unchanged (OD-01 fix SHA triggers TD-04, TD-05, TD-13 plus regressions).

### 5.7 Cycle 4: Dependency Reconciliation and Independent Claim Verification (Arena AI, at `12617e9`)

Owner asked why Arena remains dependent on Kilo although Kilo reports completion. Verified answer, artifact by artifact (harness V7, V9, V9b plus git probes at origin HEAD `12617e9`, evidence `VALIDATION-12617e9.log`):

1. **Kilo's completed work is real and confirmed:** the Chapter 01A dossier claim (five subtopics, zero-dash, no pending tags) is independently CONFIRMED by harness V9 at HEAD; earlier cycles' Kilo deliveries (design artifacts, polity content commits) are merged and reviewed.
2. **Completion of one workstream does not produce the three artifacts Arena's blocked tasks require:** (a) `history/audit/KILO-HISTORY-AUDIT-01.md` (TR-01 deliverable) is ABSENT at origin HEAD, so TR-04 has no findings to disposition; (b) `subjects/polity/app.py:3641` still carries the PEP 701 f-string (F-09) and the seven rendered loopback hrefs (F-01) and the Google Fonts build dependency (F-14) are unchanged, so TD-04, TD-05, TD-13 and the L2 build stay BLOCKED; (c) responsive and a11y signoff needs a real browser per OD-02, which no agent sandbox here provides.
3. **Blueprint-complete is not app-complete:** harness V9b shows `webapp/src/lib/polityData.ts` still exposes only 01A.1 to 01A.4, so the verified 01A.5 dossier content is invisible in the app (F-11, F-12 remain open against the fixture, not against the dossier).
4. **Reconciliation path opened:** TR-08 proposed row lists the exact Kilo-owned paths, the bounded fix scope, the verification plan and the release condition (explicit owner go-ahead or Kilo fix commit). Arena holds no write rights on those paths until release; this is the single-writer rule, not inertia. Question QA-09 carries the owner decision request.

Everything not requiring those three artifacts remains complete, tested and pushed; the harness now also tracks open Kilo-side gaps as permanent FAIL rows (V9b) until fixed, so "complete" claims stay falsifiable.

### 5.8 Cycle 5: TR-08 Executed Under Owner Authorization (Arena AI, base `a21c19e`)

The owner released the TR-08 write lock ("TR-08 go", recorded as OD-03) and directed that TR-04 stay
paused until Kilo commits the History TR-01 audit. All six authorized items were delivered, and three
additional repairs were unavoidable; those are disclosed as TR-08a with a ratification request (QA-12).

1. **The headline fact: the polity backend had never been executable.** `subjects/polity/app.py`
   failed to import on Python 3.11 (F-09), and once that was repaired the import failed one level down
   in `subjects/polity/hierarchical_catalog.py`. That file has exactly one commit in its history
   (`cec381b`) and does not compile at that commit either. No agent, including Kilo, had ever observed
   the backend running, so every prior statement about its runtime behaviour rested on code reading
   alone. Arena booted it this cycle (fastapi 0.163.1, uvicorn 0.54.0, Python 3.11.2, 32 routes) and
   all runtime claims below come from live HTTP probes, not from reading.

2. **Two P0 defects repaired, one of them silent data destruction.** (a) A ten line duplicate of the
   chapter 01A head had been inserted inside `visual_planning.svg_mindmap` with the keys `title`,
   `thesis`, `exam_scope` and `primary_authorities` stripped, leaving bare strings in a dict and
   exactly three unclosed braces. Diagnosis was mechanical rather than guesswork: a string-aware
   bracket scan proved the file's entire brace deficit was three, and the fragment accounted for
   exactly three; every value in it already existed ten lines above, so deletion lost zero unique
   authored content (verified by occurrence count). (b) A trailing "Legacy aliases" block executed
   `CHAPTERS_CATALOG["01A"|"01B"|"01C"] = CHAPTERS_CATALOG.get("01", {})`. Key `"01"` never existed,
   so the authored 01A chapter (9 fields, full mindmap) was silently replaced by an empty dict and two
   phantom empty chapters were fabricated. Source review cannot see this and nothing crashes, which is
   why the peer review records it as a rule: never mutate an authored catalog after its literal.

3. **A third defect was hiding all Tier 4 content.** The derived-index loop skipped chapters by
   identifier (`if ch_id in ["01A","01B","01C"]: continue`) although all 18 `STATION_MAP` entries
   target chapter 01A subtopics. Narrowing the guard to skip only chapters with no topics produced:
   topics 38 to 42, subtopics 152 to 173, station resolution 0 of 18 to 18 of 18, Tier 4 atoms indexed
   0 to 60. All atom content in the catalog lives in chapter 01A, so the guard had hidden 100 percent
   of it (F-20).

4. **Authorized fixes verified beyond source level.** F-09: `py_compile` clean, module imports,
   rendered HTML byte-identical. F-01: seven hrefs rewritten to `/fastapi/*` and `/polity-book/*`,
   matching rewrites already declared in `next.config.js` and the convention Kilo used at
   `blueprints/page.tsx:114`; the built client bundles were scanned and contain zero `127.0.0.1`
   literals, which source grep alone cannot prove. F-14: `next/font/google` removed in favour of the
   stack already declared at `globals.css:7`; `npm ci` then `npm run build` exits 0 under restricted
   egress with 4 static pages and 7 routes, which also settles F-13 (both disputed page counts were
   accurate measurements of different things). Fixture: five optional contract fields added, 01A.5
   transcribed from the verified dossier including all three model answers and exact figures, and
   01A.1 to 01A.4 now self-disclose as `PENDING TEMPLATE COPY` (F-17) rather than passing as authored
   content.

5. **Live retest outcomes, recorded as results and not as blockages.** TD-13 PASS (99Z and 01A/99.9
   both 404 with actionable detail; controls return authored content). TD-02 PASS (was FAIL). L2 build
   PASS (was FAIL). TD-04 **FAIL**: the adversarial station id proved the case can fail (score 100 to
   0), yet `atomic_facts_count` at `app.py:3913` reported `"PASSED (0 facts)"` for a station that does
   not exist and `zero_dash_invariant` at `app.py:3917` is a hardcoded literal that never scans text,
   so the endpoint asserts the project's central invariant for empty input. TD-05 **FAIL**: 200 in
   0.043s serving the three seed models with the note "Auto-discovered in real time" while the server
   log for that same request recorded `Could not refresh OpenRouter free models: <urlopen error
   TLS/SSL connection has been closed (EOF)>`; no `source`, fallback marker or timestamp is disclosed.
   Evidence: `work/next-phase/arena/evidence/TD-04-LIVE.log`, `TD-05-LIVE.log`, `TD-13-LIVE.log`,
   `TD-02-RETEST.log`, `L2-BUILD-TR08.log`. Superseded BLOCKED logs are retained for continuity.

6. **A new P1 integration break was found and deliberately not papered over.** The backend exposes 21
   subtopics for chapter 01A as `01.1.1` to `01.4.3`, while the fixture and the canonical dossiers both
   use `01A.1` to `01A.5`. Live: `/api/blueprints/01A/01A.1` and `/api/blueprints/01A/01A.5` return
   404 while `/api/blueprints/01A/01.1.1` returns 200. The UI cannot render its own flagship chapter.
   The schemes differ in granularity (4 topics x 21 subtopics versus 5 atoms), so a crosswalk would be
   an invented binding of authored content to identifiers; Arena logged F-21 and requested a ruling
   (QA-10) with two costed options instead of guessing. Harness check V10b now tracks it permanently.

7. **Arena validated its own validator.** Running the harness against the post-fix state exposed three
   defects in Arena's tooling: V1 reported a clean tree whenever `--self` was absent (a filter that
   emptied the dirty list); the F-09 probe flagged legal nested quotes inside triple-quoted f-strings
   at `app.py:3602,3622,3625`; and V8 hardcoded BLOCKED so it could never report a live verdict. All
   three repaired. Added V2b (zero dash on touched code files), V7 (fixes hold), V7b (scope
   discipline: unauthorized defects must remain untouched, so silent scope creep fails loudly), V10
   (catalog integrity) and V10b (identifier contract); V8 now parses verdicts out of durable evidence,
   reporting NOT RUN when a log is missing rather than asserting a stale status.

8. **Residual FAIL rows and their ownership.** Three harness FAILs remain open by design and none is
   an Arena invariant: TD-04 and TD-05 (Kilo-owned F-03 and F-04) and V10b (F-21, awaiting the QA-10
   ruling). New findings F-17 to F-21 are recorded with dispositions; F-19 (chapters 01B and 01C
   absent from the catalog although dossiers exist at `ch-01b` and `ch-01c`) requires authored content
   Arena must not invent (QA-11). Two infrastructure requests are routed to the Chief rather than
   edited unilaterally (QA-13): the backend has no `requirements.txt` despite needing fastapi and
   uvicorn, and root `.gitignore` omits `node_modules/`, `.next/` and `.venv*/`, so verification
   artifacts show as untracked and are excluded by an explicit allowlist inside the Arena harness.

9. **Not done, honestly.** TR-04 was not started: `history/audit/KILO-HISTORY-AUDIT-01.md` is still
   absent at HEAD and dispositioning findings that do not exist would be fabrication. Browser cases
   TD-06, TD-09, TD-10 and TD-14 remain NOT RUN and delegated per OD-02; a passing build and passing
   HTTP probes are not browser verification. F-02 (CORS wildcard with credentials), F-05, F-06, F-07
   and F-15 were deliberately left untouched because they sit outside the released scope, and harness
   V7b now fails if anyone changes them without authorization. Consolidated recommendations for Kilo,
   including the smallest patch set that flips the most failures, are in
   `work/next-phase/arena/peer-review-kilo.md`.

10. **Certifying harness run at the shared commit `34aa322`:** 19 checks, 3 FAIL, and all three FAILs are
    external to Arena. TD-04 and TD-05 fail on Kilo-owned F-03 and F-04, which sat outside the released
    TR-08 scope, and V10b fails on F-21 pending the QA-10 ruling. Every Arena-owned invariant is green:
    V1 git sanity; V2 and V2b zero-dash across 31 documents and 6 code files; V3 history gates 28 of 28
    modules and 56 of 56 files; V4 structural sweep; V5 frozen audit targets byte-identical to
    `6ed87de1`; V6 documentation consistency with 23 shas resolved and 19 evidence files tracked;
    V7 the five authorized fixes hold; V7b scope discipline, meaning no unauthorized path was touched;
    V9 and V9b dossier and fixture claims; V10 catalog integrity with 39 chapters none empty, 42 topics,
    173 subtopics, 18 of 18 stations and 60 Tier 4 atoms. Browser cases remain NOT RUN per OD-02. The
    three FAILs are retained deliberately so the harness cannot report a clean workspace while the API
    still publishes an uncomputed invariant claim and a false real-time disclosure. Full table:
    `work/next-phase/arena/evidence/VALIDATION-34aa322.log` and
    `work/next-phase/arena/VALIDATION-REPORT.md` section 5.6.

11. **Record correction:** the closeout commit `4ba1358` carried a message referencing this item 10, but
    a shell quoting fault (backtick expansion inside an unquoted heredoc) aborted the edit, so that
    commit contains only the report section and the evidence log. The register text is added here
    instead. Shared history was not rewritten to fix the message; the discrepancy is disclosed.

### 5.9 Cycle 6: Owner Rulings Implemented (Arena AI, base `45b9cfa`)

The owner ruled on three open questions and restated that TR-04 remains paused. All three rulings were
implemented this cycle, verified live, and codified as harness checks so they cannot silently regress.

1. **OD-06, gitignore (QA-13) implemented first because it is the cheapest risk removal.** Root
   `.gitignore` now lists `.next/`, `node_modules/` and `.venv*/` with a comment naming the ruling.
   Verified with `git check-ignore -v` on all three live paths, and `git status` no longer lists the
   generated directories, so no agent can now blanket-stage build output by accident. Codified as
   harness V11b, which fails if the entries are missing or ineffective. The backend runtime manifest
   half of QA-13 was not ruled on and is re-raised as QA-15, because a wrong dependency pin governing
   Kilo's runtime would be worse than no manifest.

2. **OD-04, ratification of TR-08a (QA-12).** The three catalog repairs are approved and stand. The
   TR-08 row now reads COMPLETE and RATIFIED, and Kilo retains review rights over the touched paths.

3. **OD-05, identifier standardization (QA-10, F-21).** Ruling: standardize on hierarchical dot
   notation such as `01A.1` so frontend routes resolve without 404s. Before implementing, Arena
   gathered the evidence that decides *how*: the five canonical dossiers are the authoritative content
   for `01A.1` to `01A.5`, while the legacy catalog entries `01.1.1` to `01.4.3` decompose a much
   broader 1600 to 1950 arc, and three of the five canonical atoms (Surat and the Roe embassy, the
   Presidency triad and Mayor's Courts, the Farrukhsiyar farman and the Dastak fracture) have no legacy
   counterpart at all. A crosswalk in either direction would therefore have bound authored content to
   the wrong identifiers, which is exactly what Arena declined to do in cycle 5. Implementation chosen:
   `hierarchical_catalog.py` derives a canonical atom layer at import time by parsing the five dossier
   files, attaches them additively to chapter 01A as topic group `01A.canonical`, and registers them in
   `SUBTOPICS_CATALOG` under the canonical ids. Content is parsed from the dossiers rather than
   duplicated into the literal, so there is one source of truth and no drift, and the derivation asserts
   it never clobbers an existing entry, which is the rule recorded after F-18.

4. **Live verification of OD-05 (backend restarted on the new code).** `01A.1` to `01A.5` all return
   HTTP 200 carrying the dossier text, with zero em-dashes and zero en-dashes across all five payloads,
   and each payload carries provenance (`source_path` repo-relative and verified to exist on disk,
   `dossier_status`) plus the published crosswalk (`legacy_ids`, `crosswalk_basis`). No regressions:
   legacy `01.1.1` and `01.4.3` still 200; `99Z` and `01A/99.9` still 404, so TD-13 holds; the station
   pipeline still scores 100 for `STATION-p1-s1`, so TD-19 holds. TD-20 moved FAIL to PASS and a new
   TD-21 covers the no-clobber, provenance and load-report assertions. Catalog measures after the
   change: 39 chapters none empty, 43 topics, 178 subtopics, 18 of 18 stations, 60 Tier 4 atoms.
   Evidence: `work/next-phase/arena/evidence/TD-20-CANONICAL-IDS.log`; harness V10b and V11 PASS.

5. **A structural defect was exposed and deliberately not fixed unilaterally (F-22, QA-14).** All 39
   chapter titles shared by the catalog and the fixture match exactly, but the catalog's chapter 01A
   holds legacy topics spanning the entire syllabus: topic `01.2` is Company Rule and Statutory
   Centralization 1773 to 1858 (canonical chapter 01B), topic `01.3` is Crown Rule 1858 to 1947
   (canonical 01C), topic `01.4` is the 1950 Lineage Register (canonical chapter 02). Meanwhile the
   content canonical 01A specifies is absent from those topics. This also explains F-19: chapters 01B
   and 01C appear missing because their content already sits inside 01A. Re-homing those topics would
   change subtopic ids and break all 18 `STATION_MAP` targets plus the stage1 audit path, so it requires
   a ruling and a migration plan with its own tests. Two options are put to the Chief or owner in QA-14;
   Arena implemented neither.

6. **Unchanged and still honest.** TR-04 remains paused: `history/audit/KILO-HISTORY-AUDIT-01.md` was
   re-verified absent at HEAD this cycle, and no Kilo commits landed after `45b9cfa`. TD-04 and TD-05
   still FAIL on Kilo-owned F-03 and F-04; Arena re-probed both after the identifier work and confirmed
   the defects reproduce exactly, so no accidental fix and no regression occurred, and harness V7b scope
   discipline still passes. Browser cases TD-06, TD-09, TD-10 and TD-14 remain NOT RUN per OD-02.
   `/api/blueprints/01B` still returns 404 rather than an empty shell, which is the honest state until
   F-19 is authored.

7. **Open after cycle 6:** QA-01 and QA-06 (TR-04 trigger artifact), QA-04 (browser delegation per
   OD-02), QA-08 (informational, no subagent tool exists), QA-11 (author chapters 01B and 01C plus
   fixture backfill, routed to Kilo), QA-14 (F-22 chapter boundary ruling) and QA-15 (backend runtime
   manifest). Kilo-owned defects F-02, F-03, F-04, F-05, F-06, F-07, F-10, F-15, F-16, F-17 and F-19
   remain open with recommendations in `work/next-phase/arena/peer-review-kilo.md` section 6.

8. **Certifying harness run at the shared commit `2f3dc5d`:** 21 checks, 2 FAIL, and both FAILs are
   Kilo-owned defects that no ruling has released to Arena: TD-04 (F-03, canned `atomic_facts_count`
   and hardcoded `zero_dash_invariant`) and TD-05 (F-04, undisclosed static fallback plus a false
   real-time claim). Every Arena-owned invariant is green, including the three checks that codify this
   cycle's rulings: V10b identifier contract, V11 canonical atom layer and V11b gitignore. Catalog
   integrity holds at 39 chapters with none empty, 43 topics, 178 subtopics, 18 of 18 stations and 60
   Tier 4 atoms; frozen audit targets remain byte-identical to `6ed87de1`; zero dashes across 34 owned
   documents and 6 touched code files. Browser cases remain NOT RUN per OD-02. Full table:
   `work/next-phase/arena/evidence/VALIDATION-2f3dc5d.log` and
   `work/next-phase/arena/VALIDATION-REPORT.md` section 6.5.

### 5.10 Cycle 7: Chief kickoff and authorized backend retests

1. Refreshed shared base `7070540b17cf368594501359e6391b4b0bbd79d2`. The kickoff names Arena the single register writer. The user explicitly released F-03 and F-04 for backend repair. The original frozen TD-04/TD-05 criteria remain unchanged.
2. Stage1 now counts dash characters in nested station text, reports no text as NOT_APPLICABLE, reports zero facts as MISSING, and does not mark a dash violation as PASSED. Live known and unknown station tests pass; the nested dash fixture also fails the invariant correctly. This result does not certify stage2 (F-25).
3. `/api/free-models` now defaults to zero outbound provider calls. Its response discloses static fallback, UTC timestamp and unverified seed status; opt-in discovery success and failure have distinct truthful provenance and cache behavior. Network-dependent success and failure were mocked, not presented as live provider checks.
4. `evidence/TD-04-CYCLE7.log`, `TD-05-CYCLE7.log` and `TD-04-05-UNIT-CYCLE7.log` document PASS for the scoped cases. The initial five tests failed against the base before repair: `TD-04-05-UNIT-BEFORE-CYCLE7.log`. Old failure logs remain preserved. V7b was revised only because the user explicitly released F-03/F-04; the F-02 guard remains. V12 runs the six adversarial tests.
5. OD-07 labels four legacy topics without changing IDs; 18 of 18 station mappings remain valid. 01B/01C remain absent; Chief's mapping assignment and catalog exclusive lock conflict (QA-16). The manifest ruling OD-08 is recorded with its actual version ranges.
6. Commit-pinned review: `work/next-phase/arena/cycle7-sha-review.md`. F-23: POC files at `5fd0e81` are flattened, several truncated, and have no page citations or source hashes detected. Return to Cline. F-24: control characters in two Chief documents. F-25: stage2 still contains canned verification claims. Browser cases remain NOT RUN, and TR-04 remains paused because Kilo's History audit is absent at base `7070540`.

7. Certifying harness at shared code commit `53f35e059e33`: 22 checks, 0 FAIL, one browser
   row NOT RUN; command and full output are in `work/next-phase/arena/evidence/VALIDATION-53f35e0.log`.
   V8 TD-13 and L2 use historical evidence, not fresh runs. This result does not certify the
   10 POC packets, untested stage2 claims or real browser behavior. Next: resolve QA-16,
   Cline source-packet repair and browser checks, and Kilo's History TR-01 audit.

### 5.11 TR-04 trigger refresh and owner ratification

1. At shared ref `9c78b0ab7b941574b578e006d42866f736ce721c`,
   `git cat-file -e origin/arena/f3417d95-mp:history/audit/KILO-HISTORY-AUDIT-01.md`
   returned nonzero: the required Kilo audit is absent. TR-04 remains BLOCKED; no
   audit findings or remediation results are invented. The seven source and book target
   pairs still have an empty diff against `6ed87de1` for the frozen paths.
2. The owner ratifies catalog fixes and validation harness, confirms Arena as sole
   register writer, and directs immediate TR-04 remediation once Kilo pushes the audit.
   At the next active check: fetch, verify the exact audit SHA and anchors, disposition
   each P0/P1, remediate authorized targets, run History acceptance and zero-dash gates,
   record exact outcomes, commit and push. An interactive session cannot guarantee
   monitoring or autonomous resumption after it ends.
3. New commits inspected: Cline `636f142ca25a8eec05724829348af9192be08b59` records
   curl-only checks and unavailable browser; `56b271a5602763e36b073b5284f0bf34c8488236`
   calls browser verification manual and yet to be performed. The report's POC ready and
   serving claims are not supported by its browser steps. All ten current dossiers remain
   single-line, zero-dash files; F-23's content and provenance blockers remain OPEN.
   TD-06/09/10/14 remain NOT RUN. `9c78b0ab7b941574b578e006d42866f736ce721c`
   modifies `polity/figures.html` and `polity/scenes.html`; the absolute-path nodash
   command on both exited 0. This is not a browser or factual validation.

### 5.12 Fallback architecture and router at `c7944e2`

1. Shared base: `c7944e21404fa09e364af5051eb96efc1418a58c` on
   `arena/f3417d95-mp`, fast-forwarded after inspecting changed paths.
   Chief's architecture and benchmark were added at
   `e819ad0a38859d6ed1fb82185ef12605917364f2`; Kilo's frontend fallback-router
   changes landed at `c7944e21404fa09e364af5051eb96efc1418a58c` in
   `webapp/src/lib/polityApi.ts`. Cline's benchmark report landed at
   `6f6c5d5`. These are commit references, not certification that the design works.
2. **Fresh build FAIL, P0, Kilo to repair:** from `webapp/`, `npm run build` exited 1
   at the duplicate `queryWithFallback` export (`polityApi.ts:149,222`). The separate
   `./node_modules/.bin/tsc --noEmit --pretty false` exited 2: the router also removed
   four exports used by `page.tsx` and `SubjectDetail.tsx`, returns `model` where its
   type expects `modelId`, uses undefined `res` after declaring `response`, and refers
   to undefined exported types. Full evidence: `work/next-phase/arena/evidence/BUILD-c7944e2.log`
   and `TSC-c7944e2.log`. TypeScript generated a tracked build-info change; Arena restored
   only that generated change to its original clean contents after the test.
3. **Fallback safety and contract, P1, Kilo to repair:** the new routing table includes
   paid models and OpenAI fallback (`polityApi.ts:79-81,107-114`), contrary to the
   existing no-paid-provider constraint. `modelId.split('/')[0]` at lines 130 and 162
   does not resolve the `kilo-auto`, `google`, or `nvidia` prefixes to configured provider
   keys; returned `attempts` is hardcoded at line 192. The helper returns an API key
   at line 137 and is in a module imported by client components; avoid exposing secrets
   and keep provider calls on an explicitly server-only boundary. These are static review
   findings, not a claim of an observed leak or provider execution. No provider requests,
   credentials, or book uploads were used in these checks.
4. **Workspace harness:** exact requested command
   `python work/next-phase/arena/tools/validate_workspace.py` exited 1: 22 checks,
   one FAIL in V12 because system Python cannot import FastAPI. The installed Python
   3.11 virtual environment command `.venv-tr08/bin/python work/next-phase/arena/tools/validate_workspace.py`
   exited 0: 22 checks, zero FAIL and the browser row NOT RUN. Both logs are in
   `work/next-phase/arena/evidence/HARNESS-SYSTEM-PYTHON-c7944e2.log` and
   `HARNESS-VENV-c7944e2.log`. V8 reads older live and build logs rather than executing
   fresh tests; its historical L2 PASS does not override the fresh build failure above.
   The harness needs a current-build regression check before it can certify app readiness.
5. **Zero-dash inventory FAIL:** `python3 work/next-phase/arena/tools/scan_tracked_nodash.py`
   scanned 2,306 git-tracked UTF-8 regular files at `c7944e2`; 302 contain 10,501 em and
   6,508 en characters. It excluded 441 binary or non-UTF-8 files and ignored untracked
   and generated files, so it is not a claim about every possible artifact. Full path and
   count evidence: `work/next-phase/arena/evidence/NODASH-TRACKED-c7944e2.log`.
   `python3 tools/nodash.py` exited 1 because eight configured served paths are missing;
   the existing listed surfaces reported clean. `tools/nodash.py` with absolute paths for
   the three newly committed text files exited 0. Evidence: `NODASH-SERVED-c7944e2.log`
   and `NODASH-NEW-c7944e2.log`. Do not bulk-rewrite third-party source or other agents'
   files merely to produce a green scan. Route violations to the appropriate owners.
6. TR-04 remains BLOCKED: `history/audit/KILO-HISTORY-AUDIT-01.md` absent at the
   shared base. The owner-directed immediate action applies once Kilo pushes that audit.
   Browser testing is NOT RUN. Next: Kilo repairs the build and safe fallback contract;
   Arena retests the exact fix SHA and extends the harness so it cannot mistake historical
   build evidence for the current revision.

### 5.13 Workspace validation at `65d28cf`

1. Fast-forwarded the clean checkout to `65d28cfd3bbd35e3e67a4f8bed21a701762f1e36`.
   Kilo's `history/audit/KILO-HISTORY-AUDIT-01.md` was absent in that shared ref;
   TR-04 remains BLOCKED under OD-09. The Researcher 2 squad framework is present.
2. The requested `python work/next-phase/arena/tools/validate_workspace.py` returned
   exit 1: 22 checks, one FAIL (V12) because system Python lacks FastAPI, and the browser
   row NOT RUN. `.venv-tr08/bin/python work/next-phase/arena/tools/validate_workspace.py`
   returned exit 0, 22 checks, zero FAIL, with the browser row still NOT RUN. Full outputs:
   `work/next-phase/arena/evidence/HARNESS-SYSTEM-PYTHON-65d28cf.log` and
   `work/next-phase/arena/evidence/HARNESS-VENV-65d28cf.log`. No all-checks-pass claim
   is justified while a case is NOT RUN.
3. The harness V8 L2 PASS reads the historical build log, not a build of this revision.
   A fresh `cd webapp && NEXT_TELEMETRY_DISABLED=1 npm run build` exited 1 on duplicate
   `queryWithFallback` export in `src/lib/polityApi.ts`. Evidence:
   `work/next-phase/arena/evidence/BUILD-65d28cf.log`. The router repair and current-build
   harness gate remain open as recorded in Section 5.12. No provider calls were made.

### 5.14 TR-04 direct audit and remediation

1. Base `7464536348bf666dc64123494c5434ab1d727fe7` contained no Kilo History audit.
   Under OD-10, Arena audited all seven modules directly rather than waiting. The
   frozen criteria, exact base anchors, findings and source conflicts are in
   `work/next-phase/arena/TR-04-DIRECT-AUDIT.md`. This is an Arena self-audit, not a
   substitute for independent historical or browser review.
2. H07-A01: the Navratna SVG and prose presented a single contemporary court although
   Varahamihira's sixth-century dates conflict with Chandragupta II's reign. The figure,
   caption, accessible twin and model answer now identify the list as tradition and make
   the chronological qualification explicit. The two cited Britannica biographies have
   conflicting court membership statements, documented in the direct audit.
3. H11-A01: Do-Piyaza was labelled an internal-affairs advisor without adequate evidence.
   The visual, caption and twin now describe him as a folklore figure whose historicity
   is unverified. H07/H11-A02: non-overlapping ninth-card placement and connector repair
   remove the detected rectangular overlaps. Browser legibility remains NOT RUN.
4. H26-A01: the previously asserted execution year differed across two official PIB
   publications. Figure, caption, twin, station, table and answer now disclose the conflict
   instead of asserting an unverified resolution. QA-19 remains OPEN for source resolution.
   This is a doubt-logged disposition, not a claim that the historical year is resolved.
5. H13, H25, H27 and H28 were audited for SVG structure and source/book parity; no
   targeted mechanical defects were identified. Their factual claims and visual rendering
   were not exhaustively verified. No speculative rewrites were made to create activity.
6. Pre-edit adversarial tests: four FAIL, one PASS; after remediation, five PASS.
   `python3 history/work/tests/test_history_acceptance.py`: 28/28 source modules, exit 0.
   `python3 tools/verify_topic_acceptance.py --file <absolute path>`: 56/56 source and
   book files, each exit 0. `python3 tools/nodash.py <56 absolute paths>`: exit 0.
   Evidence: `work/next-phase/arena/evidence/TR-04-BEFORE.log`, `TR-04-REGRESSION.log`,
   `TR-04-TOPIC-GATES.log`, `TR-04-NODASH.log` and `TR-04-VOLUME.log`. Mechanical
   acceptance does not prove source accuracy, visual layout or learner comprehension.
7. Harness V5 formerly used literal path prefixes that matched zero files. OD-10 released
   H07/H11/H26 from the prior freeze; the corrected glob check keeps H13/H25/H27/H28
   source and book files protected since `6ed87de1`, matching eight paths. V13 runs the
   five new TR-04 regression tests. The re-baseline is due to explicit owner direction,
   not a weakening of the factual or topic acceptance criteria.
8. Certifying run at the pushed implementation commit `7665c276500d1d7aa29808bcff9422cce3851c60`:
   `.venv-tr08/bin/python work/next-phase/arena/tools/validate_workspace.py --self work/next-phase/arena/evidence/VALIDATION-7665c27.log`
   exited 0 with 23 checks, zero FAIL and browser checks NOT RUN. The L2 build and live
   API rows read historical evidence, not new executions. Full table is retained in the
   named log. This does not close QA-19 or independent review QA-20.
