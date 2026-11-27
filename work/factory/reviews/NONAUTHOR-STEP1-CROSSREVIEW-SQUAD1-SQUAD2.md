# Non-author Step 1 cross-review: Squad 1 (MH-01..04) and Squad 2 (MH-05..08)

Status: NONAUTHOR_REVIEW_PARTIAL. Not an acceptance. Step 2 and Step 3 are NOT marked held in the reviewed files (see Finding F1), so downstream promotion cannot be assumed blocked.

## Inputs
- Base: detached worktree at origin/arena/deepai-master-factory = adee48aa (brief expected e2e0efda).
- Reviewed read-only via git show: origin/arena/deepai-squad1-mh01-04-v2 @ 2d260ddc (mh-01..04); origin/arena/deepai-squad2-mh05-08 @ 43445d82 (mh-05..08).

## Concrete counts (verified by this lane with git show and JSON parsing)

| Chapter | Branch | c1-source-map OCR_PENDING | step1 OCR_PENDING | step2 file | step3 file | step2/step3 status |
|---|---|---|---|---|---|---|
| mh-01 | 2d260ddc | 4 | 3 | present | present | RESULT_READY, independent_acceptance PENDING |
| mh-02 | 2d260ddc | 3 | 2 | present | present | RESULT_READY, PENDING |
| mh-03 | 2d260ddc | 3 | 0 | present | present | RESULT_READY, PENDING |
| mh-04 | 2d260ddc | 3 | 0 | present | present | RESULT_READY, PENDING |
| mh-05 | 43445d82 | 2 | 1 | present | absent | RESULT_READY, PENDING |
| mh-06 | 43445d82 | 4 | 3 | present | absent | RESULT_READY, PENDING |
| mh-07 | 43445d82 | 0 | 1 | present | absent | RESULT_READY, PENDING |
| mh-08 | 43445d82 | 0 | 1 | present | absent | RESULT_READY, PENDING |

- BLOCKED_ENCRYPTED: 0 occurrences in any c1-source-map.json or step1-validation.json on either branch.
- BLOCKED_MISSING_CORPUS: 0 occurrences in any file on either branch.
- Dash check (U+2013 and U+2014) over c1, step, and our-data files on both branches: 0 occurrences.
- JSON parse: all reviewed files parse (subagent report; not re-run per file by this lane).
- our-data.json: present on 2d260ddc for mh-01..04 and on 43445d82 for mh-05..08 (no status check made on these files).

## Findings
- F1 (defect, not a hold): Step 2 files on both branches and Step 3 files on 2d260ddc have status RESULT_READY. They contain no held, NO_DOWNSTREAM_PROMOTION, step2_started or step3_started marker. The claim that they remain held under R2-069 is NOT supported by the files. Chief must either add the hold marker or confirm a gate elsewhere.
- F2 (defect): the Vision_2021 encrypted-source block and the mp_gk missing-corpus block are not recorded in any reviewed file. Either the sources were not assessed in these chapters or the flags were omitted. Needs an owner decision.
- F3 (defect, scope): mh-07 and mh-08 c1-source-map.json carry zero OCR_PENDING flags, though their step1 files carry one each. Those flags do not match.
- F4 (partial verification): subagent locator spot checks reported several PDF matches on chapter headings only. Locator correctness beyond samples is UNVERIFIED. This lane has not run an independent pypdf check on the full locator set.
- F5 (scope): mh-03 and mh-04 step1 files carry zero OCR_PENDING flags. Confirm whether these chapters have any zero-text or scanned sources.

## Remaining OCR and missing-data gaps
- Grover, A New Look at Modern Indian History (616 pages): OCR needed; coverage for these chapters is OPEN.
- NCERT Class 12 Part 3: OCR_PENDING in mh-01, mh-02 and mh-06 flags; page list not compiled here.
- Scanned slides with zero text: OCR_PENDING; page list not compiled here.
- Vision_2021_Modern_History.pdf: encrypted; not flagged (see F2).
- mp_gk/: missing corpus; not flagged (see F2).

## Not checked
- Full locator set; factual accuracy; source rights; OCR quality; teaching quality.
- Chief's Step 2/3 held status (F1) is not confirmed.

## Overlap note
A peer message reported a Lane 3 agent may also cross-review Squad 2 (mh-05..08). This review is independent of it.
