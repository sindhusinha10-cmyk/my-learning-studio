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
3. **Image Path Constraint in `tools/build_book.py`:** `build_book.py` copies `history/book/src/*.html` to `history/book/*.html` via `shutil.copy2` without rewriting relative `<img>` paths (`../../assets/img/` from `src/` vs `../assets/img/` from `book/`), which is why `6ed87de1` used self-contained inline `<svg>` only (`imgs=0`).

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
| **TR-01** | **Read-Only Audit of H07, H11, H13, H25-H28 & Gate Scope**<br>Write lock: `history/audit/KILO-HISTORY-AUDIT-01.md` + Section 5 of this register.<br>(Read-only on `history/book/src/{07,11,13,25,26,27,28}-*.html`) | `6ed87de1` | **Kilo** | **Arena AI** | GSD + Audit Checklist | Exact file:line anchors, priority (`P0/P1/P2`), blueprint crosswalk, source accuracy, SVG box/render check, `nodash.py` exit 0 on audit doc. | **READY FOR KILO:** Run read-only audit on `6ed87de1` and commit anchored findings before any edits to Arena AI files. |
| **TR-02** | **Modern History SpecKit Implementation (`H16` & `H17`)**<br>Write lock: `history/book/src/16-advent-europeans-expansion.html`, `history/book/src/17-great-revolt-1857.html` (+ sync `history/book/16-*.html`, `17-*.html`) | `6ed87de1` | **Arena AI** | **Kilo** | Spec Kit (`SPEC-HIS-H16`, `SPEC-HIS-H17`) + BDD CLI | 6 stations (`S1-S6`), prescribed SVGs + captions + `.sr-only.visual-twin`, 3/5/11-marker answers, `verify_topic_acceptance.py`, `test_history_acceptance.py`, `nodash.py` exit 0. | **IN QUEUE (ARENA AI):** Upgrade `H16` and `H17` against their SpecKits without touching `07, 11, 13, 25-28` while Kilo audits `6ed87de1`. |
| **TR-03** | **Structural/CSS Remediation of Legacy History Drafts (`H02-H06, H08-H10, H12, H14-H15, H18-H24`)**<br>Write lock: `history/book/src/{02..06,08..10,12,14..15,18..24}-*.html` | After TR-02 | **Arena AI** | **Kilo** | GSD Wave + Spec Kit (for `H18-H24`) | Fix `16x -> 16px` CSS units, close `</div></body></html>`, add missing `.sr-only.visual-twin` & Mains suites, pass `verify_topic_acceptance.py` & `test_history_acceptance.py`. | **QUEUED (ARENA AI):** Execute in bounded chapter batches; pin commit SHA per batch for Kilo review. |
| **TR-04** | **Disposition of Kilo TR-01 Audit Findings on H07, H11, H13, H25-H28**<br>Write lock: `history/book/src/{07,11,13,25..28}-*.html` | Post TR-01 commit | **Arena AI** (default; or **Kilo** only if reassigned per row) | **Kilo** | GSD | Address every `P0/P1` finding with recorded disposition (`FIXED / DEFERRED / DOUBT_LOGGED`) + commit SHA + full gate pass. | **BLOCKED ON TR-01:** Wait for Kilo's anchored audit commit. |
| **TR-05** | **Disjoint Portfolio / Webapp Surface**<br>Write lock: `portfolio/**` or `webapp/**` (disjoint from `polity/`, `history/`, `economy/`, `language/`, `book/`, `tools/build_book.py`) | Current `HEAD` after TR-01 | **Kilo** | **Arena AI** | Spec Kit (brief IA/routes) + BDD smoke checks | Zero edits inside book directories; zero unapproved external API/paid/deploy calls; local static/HTTP render check; keyboard/a11y & responsive sanity. | **PENDING KILO APP CONFIRMATION:** Confirm target directory & owner scope after TR-01, then implement and log commit SHA for Arena AI review. |
| **TR-06** | **Arena AI Review of Kilo Portfolio / Webapp Commits**<br>Write lock: `book/audit/ARENA-APP-REVIEW-01.md` + Section 5 of this register. | Post TR-05 commit | **Arena AI** | **Kilo** | BDD + Code Review | Exact `file:line` anchors, security/isolation check (no book-gate regression, no localhost hardcoding for browser clients), disposition tracking. | **BLOCKED ON TR-05:** Triggered once Kilo pushes app commit SHA. |

---

## 5. Cross-Agent Findings & Dispositions Log

Record every review batch below with exact commit SHA, `file:line` anchor, severity (`P0` factual/broken render, `P1` blueprint/completeness gap, `P2` polish), and explicit disposition (`OPEN`, `FIXED @ <sha>`, `WONTFIX_BY_RULING`, or `LOGGED_TO_DOUBTS_REGISTRY`).

| Finding ID | Reviewed Commit | Reviewer -> Owner | File & Line Anchor | Priority | Finding Summary | Disposition & Resolution Commit |
| --- | --- | --- | --- | --- | --- | --- |
| *Pending TR-01* | `6ed87de1` | Kilo -> Arena AI | `history/book/src/...` | - | Reserved for Kilo read-only audit entries on H07, H11, H13, H25-H28 and acceptance gate scope. | `OPEN` |
| *Pending TR-06* | *TBD* | Arena AI -> Kilo | `portfolio/...` or `webapp/...` | - | Reserved for Arena AI code & UX review entries on Kilo's disjoint app commits. | `OPEN` |
