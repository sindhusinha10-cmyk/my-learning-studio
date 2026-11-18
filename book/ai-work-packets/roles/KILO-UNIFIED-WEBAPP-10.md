# KILO 10: Unified Single Webapp (revised)

**To:** Kilo
**From:** CTO lane
**Purpose:** build the one unified app. This file is the work order.
**Supersedes:** the earlier revision of this same file
**Zero dash rule:** binding. No em dash, no en dash, in code, comments, UI copy or commit messages.

---

## 1. Mission

Replace every scattered surface in this repository with **one webapp at one URL**, which reads committed records and never states a status it cannot point to a file for.

The app is a **recorder and dispatcher**. It is not a certifier of truth, and it does not compute progress.

---

## 2. Current measured state

| Surface | State |
| --- | --- |
| `webapp/` Next 14 app, port 3000 | `webapp/node_modules` has 0 entries. Nothing is running |
| `webapp/next.config.js` | Four rewrites to `127.0.0.1:8095`. Nothing listens there |
| `python -m http.server 8080` | A temporary server started by the CTO lane, serving the repo root. Not a product |
| Scattered review pages | Earlier one off pages. Exactly the sprawl the owner rejected |

Hardcoded values that currently make the app lie:

| File | Line | Fake |
| --- | --- | --- |
| `webapp/src/app/page.tsx` | 74 | `SUBJECTS` with Polity `completedChapters: 21` of 39 |
| `webapp/src/app/page.tsx` | 145 | `PHASES_FALLBACK` |
| `webapp/src/app/page.tsx` | 167 | hardcoded `CHAPTERS` |
| `webapp/src/app/page.tsx` | 242 | `displayPhases` choosing between fake and fallback |
| `webapp/src/app/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx` | 56 to 67 | `status: 'done'`, `progress: 100`, `pages: 'Verified'` |
| `webapp/src/lib/polityData.ts` | all | `dossier_status: "PENDING TEMPLATE COPY"`, F-17 placeholders |

Verify before deleting. Line numbers drift.

---

## 3. Decision gate, before any UI work

1. In `webapp/`, run `npm install`, then `npm run dev`.
2. Check `curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:3000/`.
3. If it returns 200 within a 15 minute time box, the Next app is the product. Continue.
4. If it fails, report `BLOCKED` with the exact error.

Do **not** start another python server to work around a failed install. That is how the current mess happened.

---

## 4. Three layers, no shortcuts

### Layer 1: `tools/build_records.py`

Reads repository files, writes `webapp/src/data/records.json`. Idempotent. Contains no status string it did not derive from a file.

One record per chapter, these fields and no others:

```
chapter_id            string   roster id, e.g. H16
volume                string
part                  string
approved_title        string   from history/work/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md
built_file            string   path under history/book/src, or null
built_exists          bool     os.path.exists
words, svg_count, script_count, station_count   int, measured
generator             string   the tools/build_modern_history_hN.py that writes it, or null
spec_path             string   or null
claim_path            string   or null
audit_paths           list     reviews found in work/topics/*/audits, or empty
map_verdict           string   MATCH, MISMATCH or MISSING, computed from roster number against built file
standard_compliance   list     per TEACHING-STANDARD-02 checks, each with status and artefact path
phases                list     id, name, expected_path, status
```

**Status rule, no exceptions.** If `expected_path` exists, derive the status from its contents. If it does not exist, status is `NOT_RUN`. Never `PENDING`. Never a percentage.

### Layer 2: loader

The app reads `records.json`. It must not read `polityData.ts`, `subjectPocData.ts` or `markdownLoader.ts` for status.

### Layer 3: UI

One shell, left navigation, one URL. Seven sections:

| Section | Must show |
| --- | --- |
| Overview | Counts computed from records, and the single blocking defect stated plainly |
| 1. Chapter map | Approved roster title against built file per module, verdict MATCH, MISMATCH or MISSING |
| 2. Blueprint | Per station, the plan from the spec file, parsed not retyped |
| 3. Final result | Measured words, svg, script, station count against the spec targets |
| 4. Audits | Each review artefact per chapter, its reviewer, its date, and its verdict. Absent review renders `NOT_RUN` |
| 5. Phase results | Phase table, every row from records |
| Reader | The built chapter rendered inside the app, not a new tab |

Sections 1 to 3 each carry three controls: APPROVED, CHANGES REQUESTED, REJECTED. Persist locally. Provide a copyable record of decisions.

---

## 5. Defects the app must display honestly

**H17, H18 and H19 have no chapter.** The approved roster places colonial administrative machinery, colonial economic exploitation and early popular uprisings there. The built volume skips them and shifts revolt, reform, INC and Gandhian chapters three numbers earlier. Your map screen must show `MISSING` for those three and must not hide it behind a percentage.

**Chapters are generator output.** Nine scripts, `tools/build_modern_history_h16.py` through `h24.py`, total 234,542 bytes, write the nine modern chapter files directly. Show the generator for each chapter in the record, so nobody edits output that will be regenerated.

**Teaching compliance is governed elsewhere.** Read `work/topics/history-modern/TEACHING-STANDARD-02.md`. Do not invent your own quality score. Display whether the required artefacts exist: investigation record, goals record, blueprint, specialist challenge, phase architect recommendation, Main Architect decision, fact verification, transfer test, independent review.

**One real defect you will probably find.** `tools/teachcheck.py` is a diagnostic, not a gate. Never render its output as a pass.

---

## 6. Constraints, all binding

1. Do not edit chapter prose, blueprints, SVG assets or evidence packs. That is the CTO lane.
2. Do not renumber the 28 module roster. It is an architect ruling. If you believe it is wrong, write the objection.
3. Book Only invariant holds. `book/BOOK-ONLY-REALIGNMENT-01.md` governs the reader.
4. Zero em dashes and zero en dashes. Run the repository dash checker before reporting done.
5. No credentials in git, in commands, in logs or in commit messages.
6. No paid model routes. `tools/free_model_router.py` excludes CometAPI and requires the free allowlists.
7. Do not claim a step passed unless you ran the command and can paste its output.

---

## 7. Acceptance tests

Report each with the command and its real output.

1. `cd webapp && npm run build` exits 0.
2. One start command brings the app up and `curl` on `/` returns 200.
3. All seven sections render with no console error and no dead link.
4. `python tools/build_records.py` run twice produces byte identical output.
5. `grep -Rn "progress: 100\|'done'\|PENDING TEMPLATE COPY" webapp/src` returns nothing.
6. No rewrite target points at a closed port.
7. Dash checker reports zero violations in every file you touched.
8. The reader renders H16 inside the app.
9. The map shows H17, H18 and H19 as MISSING.
10. Every `NOT_RUN` in the app corresponds to an artefact that genuinely does not exist. Spot check three of them by path.

---

## 8. Out of scope

Chapter content, chapter quality, evidence packs, audits, the module roster, Polity and Economy volumes.

---

## 9. Report format

1. Decision gate outcome, with the curl status code you actually saw.
2. Technology chosen and why.
3. The ten acceptance results, each with command and output.
4. Your map measurement, module by module.
5. Everything you could not do, with the exact error.
6. The three decisions you need from the owner.

A truthful `BLOCKED` is worth more than a fabricated pass.
