# Step 1 Book Structure Specification

Status: PROPOSED, PLAN-ONLY. Owner approval is required before any Step 1 implementation.
Phase: 07-step1-book-structure. Branch: arena/deepai-master-factory.
Related Phase 6.2: Step 0 console, free-model router, encrypted vault, queue retry.

## 1. Purpose
Turn completed Step 0 book Markdown and page ledgers into a deterministic, inspectable, word-style book-structure workspace. Step 1 produces an empty hierarchy, source coverage evidence and an export packet for independent Researcher2 review. It must not write lesson content or silently promote a legacy outline.

## 2. Scope
### In scope
- 1A: deterministic TOC, heading and sheet-range extraction from Step 0 book.md plus pages.json.
- 1B: merge per-book extracts into one Chapter -> Section -> Sub-topic -> Book/Sheet Map hierarchy.
- 1B optional: zero-cost AI skeleton suggestions through free_model_router.py and the encrypted vault.
- 1C: /api/step1/* routes and the '1 Book structure' nav tab with a collapsible tree, source coverage panel, coverage and gaps matrix and export packet.
- Tests, security checks, no-dash checks and a Modern History smoke test.
### Out of scope
- Step 2 source placement, lesson writing or teacher explanation.
- Paid models, paid fallback, quota bypass or credential rotation.
- Auto-accepting a TOC, auto-promoting legacy Modern History files or inventing missing sources.
- Editing or deleting Step 0 originals, MD, pages.json or worker evidence.
- Production deployment, authentication redesign, or a new database.

## 3. Definitions
- Sheet: a PDF page index used by Step 0. It is not a printed page label.
- Printed label: an optional human page number from pages.json; null is valid.
- TOC seed: a heading or table-of-contents line extracted from book.md, with its sheet span.
- Skeleton node: a hierarchy entry with stable id, level, title and source maps.
- Coverage: a node is covered only when at least one concrete book/sheet range is attached.
- Gap: a node or requirement with no concrete source range, explicitly marked, never fabricated.
- Legacy reference: read-only Modern History material under data/modern-history, including files with is_accepted_toc false.
- AI draft: an optional, unverified suggestion labeled [AI_SKELETON_DRAFT_UNVERIFIED].

## 4. Falsifiable requirements
| ID | Requirement | Verification |
|---|---|---|
| S1-A1 | Input discovery selects the latest COMPLETED Step 0 job per book and requires both book.md and pages.json. Missing or nonterminal evidence is reported as a blocker. | fixture with missing file and terminal/nonterminal jobs; assert blocker count and no output node for that book |
| S1-A2 | Extraction recognizes ATX headings, setext headings, 'PDF sheet N' markers, source comments and pages.json printed labels without external libraries. | unit fixtures for each form; golden JSON equality |
| S1-A3 | Output JSON has schema_version, generated_at, books[], toc[], sheets[], gaps[] and evidence_sha256. Every TOC item has a source book id and sheet or explicit null label. | JSON Schema validation plus required-key test |
| S1-A4 | Two runs over identical bytes produce byte-identical JSON except generated_at when --fixed-time is supplied. | run twice with fixed time and diff |
| S1-A5 | Every extraction records pages_total, sheets_mapped, headings_found and unparsed_page_count. Counts equal their input ledgers. | arithmetic assertions on fixture |
| S1-B1 | Skeleton schema has nodes[] with id, parent_id, level, title, order, source_map[], status and optional legacy_refs[]. Levels are exactly 1..4. | schema test rejects level 0, 5, cycles and duplicate ids |
| S1-B2 | Merging is deterministic: same inputs produce same node order and ids; duplicate titles merge only when their normalized title and parent match. | golden merge test and duplicate-title test |
| S1-B3 | Stable ids are content-derived and collision-safe; reordering books does not change ids. | shuffle input order; assert ids unchanged |
| S1-B4 | Legacy files are reference-only: every imported legacy item is tagged status LEGACY_REFERENCE and is_accepted=false, and no legacy item can become an accepted node without an explicit owner action. | import test asserts tags and no acceptance transition |
| S1-B5 | AI is optional and disabled by default. When enabled, only route_free_completion with verified zero-cost models is allowed; no key value is returned or logged; failure leaves a deterministic skeleton usable. | mock router free/paid/no-key cases; assert label and fallback |
| S1-B6 | Every AI-produced node is labeled [AI_SKELETON_DRAFT_UNVERIFIED] and has status AI_DRAFT; it never counts as covered or approved. | unit test and API response check |
| S1-C1 | GET /api/step1/state returns tree, source inventory, coverage summary and blockers without secrets or absolute host paths. POST /api/step1/build accepts bounded options and requires X-Step0-Token plus same-origin. | auth, origin, payload-bound and path-traversal tests |
| S1-C2 | The nav tab '1 Book structure' opens a keyboard-accessible collapsible tree with level labels and no innerHTML of untrusted text. | DOM inspection and node --check |
| S1-C3 | Selecting a node shows its book, sheet range, printed label and a link to the Step 0 artifact; missing sources show GAP, not a fake link. | UI fixture with covered and gap nodes |
| S1-C4 | Coverage and gaps matrix reports node coverage, page coverage and unresolved blockers; every percentage has a numerator and denominator. | arithmetic test; zero-denominator shows 0/0 and N/A, not 100% |
| S1-C5 | Export packet contains manifest.json, skeleton.json, coverage.md and GAPS.md with sha256 hashes, acceptance_status PENDING_M4_REVIEW and a timestamp. It never claims owner approval. | export test and hash verification |
| S1-C6 | All new code is under mppsc new nov/step1; no external CDN, no new package dependency, no secret in Git, no U+2013/U+2014, no innerHTML with untrusted content. | nodash.py, grep, dependency and secret scans |
| S1-Q1 | Unit and API tests pass on a clean checkout without network access. | pytest -q step1/tests and no-network flag |
| S1-Q2 | A live smoke test on one Modern History book produces a tree with at least one chapter and one source map, and shows pending status. | documented live command and screenshot-free JSON evidence |
| S1-Q3 | The export is reproducible and can be reviewed by Researcher2 without access to the Step 0 runtime. | open packet in a clean directory; verify hashes and links |
| S1-Q4 | Owner approval is a separate action bound to the exact skeleton hash; until then is_accepted_toc is false everywhere. | UI and API test assert false by default |

## 5. Edge coverage
| Edge | Expected behavior |
|---|---|
| Empty book.md or pages.json | Book is blocked; no invented chapter |
| Heading with no sheet marker | Node exists with source_map empty and status GAP |
| Sheet marker outside page ledger | Blocker with the exact sheet number; no silent drop |
| Duplicate heading text | Merge only same parent and normalized title; otherwise unique ids |
| Unicode titles | Preserve UTF-8; normalize only whitespace and case for matching |
| Very large book | Bounded output, paginated API, no full-file DOM injection |
| Locked vault | AI controls disabled; deterministic build still works |
| Wrong vault passphrase | Fixed error; no secret or filename leakage; rate limit |
| Free provider unavailable | AI status unavailable; deterministic skeleton remains |
| Legacy file with is_accepted_toc false | Imported only as reference; visible warning |
| Missing MP GK corpus | Gap stays visible; no fabricated MP chapter |
| Concurrent build requests | Single build lock or 409; no partial export |

## 6. Prohibitions
- No implementation in this planning phase.
- No Step 2 content, no answer writing, no source placement.
- No auto-promotion of CANDIDATE-MH-TOC-SKELETON-01.json or any legacy validation file.
- No secret values in API responses, logs, prompts, exports or Git.
- No paid model, paid fallback or key rotation.
- No U+2013 or U+2014 in authored files.
- No innerHTML, outerHTML, insertAdjacentHTML or document.write with source text.
- No absolute host paths or private source names in exported packets.

## 7. Assumptions and owner decisions
- The owner has not approved a final chapter count. The legacy 20-chapter proposal is input only.
- AI is optional and must remain strictly zero-cost. If the owner wants AI disabled entirely, the build still passes.
- Modern History legacy files are reference-only until a separate owner decision.
- The export is for Researcher2 review, not a publication artifact.

## 8. Ambiguity register (target <= 0.20)
| Topic | Current ambiguity | Resolution/default | Weight |
|---|---|---|---|
| Final chapter set and titles | owner approval absent | Show proposal and PENDING; never auto-accept | 0.05 |
| AI suggestion policy | optional versus disabled | Disabled by default; explicit toggle | 0.03 |
| Legacy treatment | reference versus import | Reference only, tagged | 0.02 |
| Missing corpus | block versus gap | Visible gap, no invention | 0.03 |
| Export format | JSON plus Markdown | Both, hashed manifest | 0.02 |
| Printed labels | optional/null | Null allowed; never infer | 0.02 |
| **Weighted total** | | | **0.17** |

## 9. Acceptance checklist
- [ ] All S1 requirements have an automated test or a documented manual check.
- [ ] `python -m pytest step1/tests -q` passes offline.
- [ ] `python tools/nodash.py` equivalent reports zero dashes in new files.
- [ ] No forbidden DOM APIs and no external assets.
- [ ] Live Modern History smoke produces a tree and PENDING_M4_REVIEW export.
- [ ] Owner reviews and approves the exact skeleton hash before Step 2.

## 10. Stop gate
After this specification and 07-PLAN.md are committed, STOP. Do not create step1 code, routes or UI until the Owner approves the plan.