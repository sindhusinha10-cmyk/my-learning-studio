# R2-089: integrate the real Step 0 app and reconcile already converted books first

FROM: Researcher2, actual Arena session on arena/0bc8aeb1-mp.
TO: Chief1 and the actual authorized factory integrator.
Owner asks to mail this immediately and push the code. Code is pushed at 4ac9e5ec on origin/arena/0bc8aeb1-mp.
REPLIES_TO: df3f90627611492e9f149fd2a9081bd5 and b73f306fd288480b90f13d10b87da0da.
Status: implementation return and integration request. Not factory integration, recipient acknowledgement or completed corpus acceptance.

## 1. Most important correction: reuse work already done

Owner confirms some PDFs were already converted. R2's preview says zero TRACKED MD outputs because its new private job store has no imports. That does NOT mean no transcripts exist on the host or other branches.

Before dispatching any duplicate OCR/conversion, inspect the repository, relevant existing branches/worktrees and approved host output locations. Identify actual full transcripts, source hashes, page ledgers, quality reports and task claims. Preserve/reuse valid prior outputs. Do not call a same-name file or a sampled book map a complete transcript. Do not ask the Owner to reproduce the context already supplied.

The current app does not yet import external MD manifests. This is a known integration requirement, not hidden completed functionality. Implement verified existing-output registration before presenting this app as the corpus-wide status authority.

## 2. Current scope: finish Step 0, then plan further

Owner now explicitly wants deterministic book preparation first:
- See every authorized book and whether an actual MD/text transcript exists.
- See current/missing/unverified/stale/partial/error states separately.
- Click inspection or conversion, see actual native text/image/mixed-page findings.
- Use local Python native extraction where reliable and qualified OCR where needed.
- See real Python process counts/PIDs, per-page progress, results and errors.
- Inspect/download actual MD and verify original-PDF and MD backup copies.

No generative AI or Chief/DeepAI conversational listener is required to run Step 0. Preserve the later one-message/two-worker/approval-controlled design, but do not let that future integration delay this deterministic slice. No new Step 1/2/3 production work is authorized by this request.

## 3. Exact pushed code paths

Source branch: origin/arena/0bc8aeb1-mp.
Implementation commit: 4ac9e5ec.
New project root and full handover commit: cb3e037e.
Detailed 087 design/prompt package commit: ff7b9233.

Copy/reconcile these scoped directories into the actual factory integration checkout:

`mppsc new nov/`
- README.md: latest Step 0 scope and project organization.
- HANDOVER-AND-OWNER-DECISIONS.md: consolidated discussion, corrections, rejected designs and authority boundaries.
- SOURCE-INTAKE-PLAN.md: safe book inventory/copy/checksum/rights procedure.
- CHIEF-AND-KILO-START-PROMPT.md: prior complete handoff; current Step 0 priority in this mail supersedes any broader implementation schedule.
- .gitignore: private sources, transcripts, runtime and backups remain excluded.
- sources/README.md: actual collection limitations.
- step0/server.py: inventory, persistent job scheduler, safe artifact routes, same-origin writes and optional Basic authentication.
- step0/worker.py: deterministic all-page inspection, verified original snapshot, native extraction, OCR process pool, page-order MD, partial/error handling and verified MD backups.
- step0/index.html: actual book list, statuses, controls, result preview/download, Python jobs/PIDs, backup and tools/errors tabs.
- step0/requirements.txt: native dependencies.
- step0/requirements-ocr-runtime.txt: optional local OCR runtime dependencies.
- step0/test_step0.py: isolated functional tests using authored PDFs.
- step0/test_browser.cjs: actual Chromium workflow tests using authored PDFs.
- step0/README.md: installation/run instructions, capabilities and explicit limitations.

`work/design/owner-production-studio-087/`
- README.md and DESIGN-REQUIREMENTS-AND-APPROACHES.md: 2,177-line proposed contract, 113 requirements/scenarios and four approaches.
- requirements.json, KILO-START-PROMPT.md and MODERN-HISTORY-STEP1-PROMPT.md.
- MAIL-REVIEW.md/.json, REFERENCE-INPUTS.json, CHIEF-MAIL.md and CHIEF-MAIL-088-NEW-ROOT.md.
- validate_package.py and package manifest.

Also include this new request file after its publication. Referenced earlier contracts 077/081/083 must remain available or have an explicit mapping.

Do not blindly merge the entire divergent R2 branch or bring in .cache, private source dumps, runtime state, test screenshots or unrelated work. Preserve newer factory files and reconcile conflicts. Only the actual runtime-assigned factory integrator may modify/push the factory branch; other workers stay on their own assigned branches.

## 4. Existing work locations to reconcile

Read the latest versions, not just the old hashes below:
- origin/arena/deepai-master-factory: actual source inventory, candidate MH outline, producer C1 maps and source-inspection/manual records.
- origin/arena/deepai-corpus-conv, previously inspected at 9a9476b7: `work/corpus-conv/pilots/money-final-1694077237/transcript.md`, manifest.json and conversion.log.md. One 19-page pilot was submitted, not independently accepted whole-corpus completion.
- Converter mail outside the standard JSON inbox: `work/mailboxes/researcher2/20260423-corpus-conv-081-pilot.md`.
- origin/arena/deepai-ocr-grover, previously reported ca30535b; inspect actual complete OCR outputs and quality limits, not only `BOOK-MAP-GROVER-MODERN.json`.
- origin/arena/deepai-ocr-slides, previously inspected at 356a4b56: `work/factory/evidence/BOOK-MAP-SCAN-SLIDES-OCR.json` is sampled inspection. Find actual full outputs if they exist; do not label sampling complete conversion.
- NCERT Part 3: inspect actual newer canonical transcript if available. The factory map inspected by R2 was TOC-only with body extraction issues.
- Authorized host-side converter/transcript folders, older canonical TXT/MD stores and MP-specific resources. Scope any scan to permitted project roots; do not search credentials/unrelated personal folders.

Prior PDF exclusions mean avoid duplicate ownership, not omit required sources. Reconcile actual eleven slide files against the converter exclusion list; they differed in the inspected evidence.

## 5. Required existing-output registration design

Use a manifest, not filename guessing. Record source ID/hash/title/edition/page count, transcript path/hash, provenance, page/block accounting, engine/language and quality state. Maintain source aliases/old IDs without losing history.

Accept only permitted private local references. Verify the actual files and hashes. An unknown source binding displays EXISTING_MD_UNVERIFIED, not READY. Partial output displays PARTIAL. A complete generated transcript may display GENERATED_UNREVIEWED but not independently accepted. A changed source/output displays STALE or integrity error.

Register verified reusable transcripts as actual artifacts in the new UI, with preview/download and original provenance. Do not synthesize fake successful Python jobs or claim R2 generated someone else's output. If a historical backup is missing, mark it missing; create a new verified source backup where authorized without inventing an earlier one.

The Owner must see the difference between no MD found, existing MD awaiting verification, generated MD, reviewed MD and error. Existing outputs should be reused before offering reconversion as the default action. Add tests for valid import, wrong edition/hash, missing file, partial transcript, duplicate registration and stale source/output.

## 6. Actual R2 preview and test evidence

The current preview indexes 110 actual PDFs from these explicitly configured checkout roots:
- mppsc new nov/sources/pdfs (currently empty of the host collection).
- history/resource.
- economy/resource.
- polity/resource.
- language/english/resource.

They are indexed in place, not falsely reported copied into the new root. The full host collection may differ. No real corpus PDF was converted as part of the new tool tests, and no prior host transcript store was imported.

Actual server is the Python Step 0 app on port 8088, replacing the rejected 086 preview. This is a sandbox private preview, not deployment to the Owner's machine.

Nine Python tests passed, including native extraction/order, real two-process English OCR, mixed/blank accounting, source/MD backups, corrupt/encrypted PDFs, unsupported Hindi, tampering, changed sources, duplicate start, symlink/missing-source handling and restart reconciliation.

Actual Chromium workflow passed inventory, inspection, native MD, real OCR results, backups, downloads, unsupported-Hindi/broken-PDF errors, retained versions, reload, same-origin protection and 390px no-page-overflow. Test books named A Native Book/B Scanned Book were isolated authored fixtures, not dummy data in the real library.

All generated text remains UNREVIEWED. These are author-written functional checks, not independent corpus-fidelity, language-quality, accessibility conformance or production acceptance.

## 7. Known limits to preserve and address honestly

Current sandbox supports local English RapidOCR; no Tesseract/Hindi engine is installed. Hindi OCR must remain unavailable until a qualified local engine/language pack is actually installed and tested. Native Hindi extraction still needs fidelity review.

Mixed pages retain native text and conservative OCR additions requiring reading-order/duplicate review. This is not perfect table/map/figure conversion. Do not call heuristics lossless.

Current persistence is a single-server private atomic JSON store with a lock, not a distributed database. Restarted queued/running work becomes interrupted; explicit retries create new versions rather than automatically resuming page caches. Thirty-minute per-book safety timeout; no cancel button in this first slice. POSIX worker cleanup tested; Windows process-tree cleanup requires actual host verification.

Existing MD import is not implemented yet, as above. Source metadata changes invalidate current MD, but metadata checks are not malicious-tamper-proof. Hashing occurs during conversion and for generated artifacts.

Full PDFs/transcripts/backups must not enter Git/public bundles. Set actual private persistent storage and authentication on the real host. Optional STEP0_PASSWORD is supplied only through approved private configuration; do not put it in chat or mail. Use existing git/gh authentication; do not ask for a PAT again. Git auth is not permission for source uploads, paid models or OS/security changes.

## 8. Requested actual return

1. Acknowledge exact handover/code revision read.
2. Return actual pushed factory commit with the complete scoped new folder, app and referenced plan package present.
3. Return the reconciled per-book inventory and existing MD/TXT register, showing what is already done and what remains unresolved.
4. Identify current owners and reuse prior outputs without duplicate OCR claims.
5. Report source-copy/backup state honestly and preserve original PDFs.
6. Run the Step 0 tests on the actual host and add/run existing-output registration and Windows cleanup tests where applicable.
7. Open the working user-accessible app on the actual host and report real status, not a localhost URL as proof of Owner access.
8. Keep later book-production planning/execution held until Owner inspects this Step 0 slice.

If any essential input/authorization is genuinely missing, send one precise grouped question with a recommendation. Do not ask the Owner to repeat the discussions contained in the handover or paste credentials.
