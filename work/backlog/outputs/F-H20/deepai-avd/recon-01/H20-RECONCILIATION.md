# H20 Reconciliation at HEAD

Feature: F-H20. Scope: read-only reconnaissance. Author: research sub-agent (deepai-avd, F-H20 recon-01).
Repository root: `C:/Users/AkshatSinha/Documents/avd/mppsc avd`.
Branch read: `arena/deepai-master-factory`. Commit read: `d15bb4ac70d08d4acbb0b9b5bea05a3ac0e1115e`.
Every hash in this report was recomputed by me with sha256 (or by `git hash-object` where a Git blob hash is named). No hash was copied from a document.
Dirty worktree at read time, none of it an H20 path: `mppsc important/automatedeepai.txt` modified; untracked `tools/headless_automation.py`, `tools/restore_original_task.py`, `tools/send_automated_chat.py`, `work/reports/r2_request_commit_and_mail_checksum.txt`. No inventoried path below is dirty.

No em dash (U+2014) and no en dash (U+2013) appear in this report. Checker scope: this file only.

## 1. Artifact identity table

`EXISTS` means a regular file was present at HEAD. Byte size is raw file size. Line endings: CRLF means every line break is CRLF and no lone LF or lone CR exists; LF means no CR byte occurs at all. Verified by byte scan, not by inspection of a sample.

| # | Path | Exists | Bytes | sha256 (recomputed) | Line endings |
|---|---|---|---|---|---|
| 1 | history/book/src/20-gandhian-era-mass-movements.html | yes | 30638 | 9a4e0def3f265ce8da46737bf3fbfe13be63c197bf094c32c718573ce4671b22 | CRLF (336) |
| 2 | history/book/20-gandhian-era-mass-movements.html | yes | 30638 | 9a4e0def3f265ce8da46737bf3fbfe13be63c197bf094c32c718573ce4671b22 | CRLF (336) |
| 3 | work/topics/history-modern/legion/staging-h20/h20-staging.html | yes | 125556 | 7cf23dc92fd26bf48b0cc5c39623ea24d74ea1c6daa874007d9f6bd1094c5f31 | CRLF (414) |
| 4 | work/clones/deepai-clone-01/STAGING-H20-SEC1.html | yes | 15469 | 15a60282fb2f8cb3fd3279b9269623228f49c137bb9bb5e506e55212d89bf996 | LF |
| 5 | work/clones/deepai-clone-01/STAGING-H20-SEC2.html | yes | 12566 | 2da2b1792bba530712624223c58061a77cdc072456a791aa310c7910c3cb1d1c | LF |
| 6 | work/topics/history-modern/legion/staging-h20/H20-BLUEPRINT.md | yes | 76024 | d5dff365dbdb0c598f446929b55d1313d60b47e55fcb44e393475c644507f8ff | CRLF (674) |
| 7 | work/topics/history-modern/blueprints/H20-DETAILED-TEACHING-BLUEPRINT.md | yes | 38362 | 4e1aa9d4eabe11d57f72b91afdf5b5f30bd3dc439ea00749a6f2b1e2ab7a2efe | LF |
| 8 | history/speckit/SPEC-HIS-H20-gandhian-era-mass-movements.md | yes | 3898 | 8c687efada36bf7b342d79a21f30355dac0be99d867c95becd4c083882bd8f0c | CRLF (50) |
| 9 | work/backlog/outputs/US-09/chief/TEST-EVIDENCE.json | yes | 2432 | a007286edaa59b298e931c14a2034ce7e00a4082c84b6492927576bb5d649f69 | LF |
| 10 | work/backlog/outputs/US-09/deepai-avd-tech-tester/TEST-EVIDENCE.json | yes | 3895 | 17b5a91d9474966f4958278838685aec681b918e68f7eb5372a61574bbe2dc14 | CRLF (107) |
| 11 | work/backlog/outputs/US-09/deepai-avd-tech-tester/NOTES.md | yes | 2037 | b1016dbbf0353f20a89e2b70937ba0391ce9a7dd38409cefbca56531788bae39 | LF |
| 12 | work/backlog/image-pool/H20-IMG-01.json | yes | 5720 | 7a4e91d20a39a864f4b4125a81f3363c0eac89dde987cd4d7ce9059caa5dec54 | LF |
| 13 | work/backlog/image-pool/H20-IMG-02.json | yes | 6302 | d552f6db9ae2057263ef4153ccac1a35aae5ed5f04244bf0b1fb14c746a122ad | LF |
| 14 | work/backlog/image-pool/H20-IMG-03.json | yes | 7394 | 68da5b47f84b04cc9d12275aaad21c78a01deaf2e45f534935d02318cb001ea7 | LF |
| 15 | history/assets/svg/svg-h20-img-01-jhanda-satyagraha.svg | yes | 28633 | 44472321999fab49dc71b613e8f03bfeeb63edbd38d8f92f78815371b4c6b31e | LF |
| 16 | history/assets/svg/svg-h20-img-02-charan-paduka.svg | yes | 22097 | 7226fdece7f887838aedbb5095c7eec3ee73c353cc582d9cb238b314b683d8aa | CRLF (382) |
| 17 | history/assets/svg/svg-h20-img-03-jungle-satyagraha.svg | yes | 28736 | b4701a278fe2560dd0e756570d48430fc44c46d3e62dc011dfba02fd88651dc0 | LF |

Artifacts inventoried: 17. Missing: 0.

Related identity facts measured in the same pass:

- Rows 1 and 2 are byte identical (same size, same sha256). The published copy under `history/book/` and the `src/` copy are the same bytes at HEAD.
- Git blob for rows 1 and 2 at HEAD: `7c00135acff752126dcfbda80fb0432fbb19f116` (from `git ls-tree HEAD`; `git hash-object` on row 1 agrees).
- Git blob for row 3 at HEAD: `16c56d72be6a70e21d885ca594c703bd09243277`. The worktree file is CRLF, so its sha256 (row 3) is not the sha256 of the HEAD blob. Normalizing row 3 by replacing CRLF with LF gives 125142 bytes and sha256 `8fc8367425694319c899659a0527a3ea908181643bfc94e9dc03eb40d79dd7e9`. The 414 byte delta equals the 414 CR bytes present.

## 2. Story state table

Source: `work/coordination-v1/data/stories/<ID>.json` at HEAD. "State" is the JSON `state` field. Every story also carries a second, different state string inside its `description` field; that mismatch is recorded in section 5, conflicts C8 to C11.

| Story | Title (JSON `title`) | State (JSON) | Assignee (JSON) | Review verdict field | Handover ack | Output path the story names | Named path at HEAD |
|---|---|---|---|---|---|---|---|
| US-04 | H20 representation briefs and approved SVG implementation | PROPOSED | null | null | null | No concrete path. Description says "Existing task-owned H20 asset paths with versioned briefs and review report" (line 5) | NO CONCRETE PATH NAMED |
| US-06 | H20 evidence-grounded nested teaching repair | RESULT_SUBMITTED | deepai-legion | null | null | `work/backlog/outputs/US-06/<actual-worker>/H20-DESIGN-REPAIR.md` (line 5) | MISSING (directory `work/backlog/outputs/US-06` does not exist) |
| US-09 | H20 reproducible tests and byte-normalization diagnosis | RESULT_SUBMITTED | chief | null | null | `work/backlog/outputs/US-09/<actual-worker>/TEST-EVIDENCE.json` plus notes (line 5) | Literal template path MISSING. Two concrete instantiations EXIST: `.../chief/TEST-EVIDENCE.json`, and `.../deepai-avd-tech-tester/TEST-EVIDENCE.json` plus `.../deepai-avd-tech-tester/NOTES.md` |
| US-15 | Authoring H20 Section 2 (Non-Cooperation Movement in MP 1920-1922) | RESULT_SUBMITTED | deepai-legion | null | null | `work/clones/deepai-clone-01/STAGING-H20-SEC2.html`, named as "Workspace" (line 5). No `work/backlog/outputs/US-15/` path is named | EXISTS (12566 bytes, sha256 2da2b1792bba530712624223c58061a77cdc072456a791aa310c7910c3cb1d1c) |

Field line numbers, for audit: US-04 state line 7, assignee line 8, review line 11, handover_ack line 12. US-06 and US-09 have the same layout (title line 3, description line 5, state line 7, assignee line 8, review line 11, handover_ack line 12). US-15 differs: title line 3, description line 5, state line 6, assignee line 7, review line 10, handover_ack line 11.

Additional observed facts about the story records, recorded without resolving them:

- US-06 has no output directory at all, so the design repair it reports as submitted is not present at the path it names.
- US-15 has no `work/backlog/outputs/US-15` directory either; the only artifact it points at is the clone SEC2 HTML file, which does exist.
- `work/backlog/outputs/US-09/` contains three files and no other worker directories (section 4).
- No story record carries a review verdict or a handover acknowledgment. All four are null in both fields, so RESULT_SUBMITTED in these records is not evidence of review.

## 3. Integrity screen

Scope: the canonical H20 HTML, the Legion staging HTML, and the two clone section files. Counts are raw character and tag counts from a byte-exact read of each file. No file was modified.

### 3.1 Dashes and non-ASCII

| File | U+2014 (em dash) | U+2013 (en dash) | Non-ASCII characters |
|---|---|---|---|
| history/book/src/20-gandhian-era-mass-movements.html | 0 | 0 | 8 |
| work/topics/history-modern/legion/staging-h20/h20-staging.html | 0 | 0 | 0 |
| work/clones/deepai-clone-01/STAGING-H20-SEC1.html | 0 | 0 | 0 |
| work/clones/deepai-clone-01/STAGING-H20-SEC2.html | 0 | 0 | 0 |

The 8 non-ASCII characters in the canonical file are all U+00B7 (middle dot), at lines 49 (two occurrences), 55, 79, 201, 228, 252 and 279. Seven sit in `station-id` or kicker separators; the pair at line 49 is in the volume kicker.

### 3.2 Tag balance

Counts are of opening tags (`<name` with a word boundary) and closing tags (`</name>`). No self-closing form of any of these five elements was found, so the counts are directly comparable.

| File | section open/close | table open/close | tbody open/close | thead open/close | div open/close | Any unbalanced count |
|---|---|---|---|---|---|---|
| history/book/src/20-gandhian-era-mass-movements.html | 7 / 7 | 0 / 0 | 0 / 0 | 0 / 0 | 26 / 26 | no |
| work/topics/history-modern/legion/staging-h20/h20-staging.html | 9 / 9 | 5 / 5 | 5 / 5 | 5 / 5 | 1 / 1 | no |
| work/clones/deepai-clone-01/STAGING-H20-SEC1.html | 1 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | no |
| work/clones/deepai-clone-01/STAGING-H20-SEC2.html | 1 / 1 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | no |

### 3.3 Banned template class strings

Counted occurrences of each string, split into "inside a class attribute" and "as a stylesheet selector". The canonical file has 4 HTML comments and the other three files have 0, so comment text cannot inflate these counts.

| File | phase-trigger | phase-mech | phase-mechanism | phase-outcome | phase-trap |
|---|---|---|---|---|---|
| canonical (row 1) | 7 total: 6 class attribute, 1 selector (line 20) | 7 total: 6 class attribute, 1 selector (line 21) | 0 | 7 total: 6 class attribute, 1 selector (line 22) | 7 total: 6 class attribute, 1 selector (line 23) |
| legion staging | 0 | 0 | 0 | 0 | 0 |
| STAGING-H20-SEC1.html | 0 | 0 | 0 | 0 | 0 |
| STAGING-H20-SEC2.html | 0 | 0 | 0 | 0 | 0 |

Canonical detail: 24 `class="phase phase-<x>"` divs, six per banned token, at lines 57, 61, 68, 72, 81, 85, 89, 93, 203, 207, 217, 221, 230, 234, 241, 245, 254, 258, 268, 272, 281, 285, 295, 299. Related but not on the banned list: `.phase-label` appears 25 times (1 selector, 24 in markup), and the literal words "Trigger", "Mechanism", "Outcome" and "Exam Trap" each appear 6 times as printed labels. Total banned-token occurrences in the canonical file: 28.

Note for the reader, stated as a fact and not as a verdict: `history/speckit/SPEC-HIS-H20-gandhian-era-mass-movements.md` line 16 states the owner correction as "no compulsory Trigger/Mechanism/Outcome/ExamTrap boxes", and `H20-BLUEPRINT.md` section 1 lists the same four boxes as REJECTED for the reader surface. The canonical file at HEAD still contains 24 such blocks. This is a rule-versus-artifact gap, not two documents disagreeing about a measured fact, so it is not counted in section 5.

## 4. Ownership evidence

Distinct actor names appearing as `assignee` across the four stories:

- `deepai-legion`: US-06, US-15.
- `chief`: US-09.
- `null` (unassigned): US-04.

Distinct actor names appearing inside story descriptions, which is a different field:

- US-04 description names "Kilo" as current owner while `assignee` is null (section 5, conflict C12).
- US-15 description repeats "Assignee: deepai-legion", consistent with its JSON field.
- US-06 and US-09 descriptions name no owner.

Distinct actor names appearing inside the US-09 evidence files, again a different field from `assignee`:

- `chief`, as `"executor"` in `work/backlog/outputs/US-09/chief/TEST-EVIDENCE.json` line 4.
- `deepai-avd-tech-tester`, as `"worker"` in `work/backlog/outputs/US-09/deepai-avd-tech-tester/TEST-EVIDENCE.json` line 4 and as "Worker:" in `NOTES.md` line 3.

Every file under `work/backlog/outputs/US-09/`:

| Path | Bytes | sha256 |
|---|---|---|
| work/backlog/outputs/US-09/chief/TEST-EVIDENCE.json | 2432 | a007286edaa59b298e931c14a2034ce7e00a4082c84b6492927576bb5d649f69 |
| work/backlog/outputs/US-09/deepai-avd-tech-tester/NOTES.md | 2037 | b1016dbbf0353f20a89e2b70937ba0391ce9a7dd38409cefbca56531788bae39 |
| work/backlog/outputs/US-09/deepai-avd-tech-tester/TEST-EVIDENCE.json | 3895 | 17b5a91d9474966f4958278838685aec681b918e68f7eb5372a61574bbe2dc14 |

Every file under `work/backlog/outputs/US-15/`: none. The directory does not exist at HEAD, so the list is empty rather than unavailable to the scan.

Also present and named by none of the four stories, listed because they are the only review artifacts that reference the H20 image briefs: `work/kilo/validation/svg-h20-img-01-jhanda-satyagraha-VALIDATION.md`, `work/kilo/validation/svg-h20-img-02-charan-paduka-VALIDATION.md`, `work/kilo/validation/svg-h20-img-03-jungle-satyagraha-VALIDATION.md`. This report does not judge who should own F-H20 or whether those files satisfy US-04.

## 5. Conflicts

Twelve conflicts. For each, both values and both sources are given with file and line. "Read first" records which value I saw before measuring the other, so a reader can see the direction of my own exposure.

C1. Canonical H20 byte size.
- Value A: 30,302 bytes. Source: `work/topics/history-modern/legion/staging-h20/S4-CHAPTER-AUDIT.md` line 44 (`| File size | 30,302 bytes |`).
- Value B: 30,638 bytes. Source: my recomputation on `history/book/src/20-gandhian-era-mass-movements.html` at HEAD. Supporting: the same audit file at line 281 prints sha256 `9a4e0def...671b22` for that file, which is the sha256 of the 30,638 byte file, so S4 lines 44 and 281 disagree with each other.
- Read first: value A, then measured B.

C2. Chapter period in the title of the governing design documents.
- Value A: 1907-1942. Source: `work/topics/history-modern/legion/staging-h20/H20-BLUEPRINT.md` line 1, title "The Gandhian Era and Mass Movements (1907-1942)".
- Value B: 1915-1942. Sources: `history/speckit/SPEC-HIS-H20-gandhian-era-mass-movements.md` lines 1 and 15; `work/topics/history-modern/blueprints/H20-DETAILED-TEACHING-BLUEPRINT.md` lines 1 and 16; `work/coordination-v1/data/stories/US-06.json` line 5 ("preserve1915-1942 approved chapter boundary"). SPEC line 15 does include a 1907-15 bridge inside the chapter, so the disagreement is at title level, not about whether the bridge exists.
- Read first: value B (SPEC), then A (H20-BLUEPRINT).

C3. Which section is "Section 2".
- Value A: Section 2 is Non-Cooperation 1920-1922. Sources: `work/coordination-v1/data/stories/US-15.json` lines 3 and 5; `work/clones/deepai-clone-01/STAGING-H20-SEC2.html` line 6 (`<title>H20 Section 2: Non-Cooperation Movement in Central Provinces and Berar (1920 to February 1922)</title>`) and line 10.
- Value B: Section 2 is the 1919 repression block, and Non-Cooperation is section 3. Source: `history/speckit/SPEC-HIS-H20-gandhian-era-mass-movements.md` line 22 (`H20-S2: 1919 Repression and Response: Rowlatt Act, Jallianwala Bagh, Hunter Committee`) and line 23 (`H20-S3: Khilafat and Non-Cooperation (1920-22)`). A third value exists: `H20-BLUEPRINT.md` section 3.1 register places non-cooperation at number 4 (H20-KHILAFAT) and puts 1917-1918 at number 2 (H20-LAB), so neither document agrees with the clone numbering.
- Read first: value B (SPEC), then A (story and clone file).

C4. Region named for that same section.
- Value A: "in MP". Source: `work/coordination-v1/data/stories/US-15.json` line 3, title "Non-Cooperation Movement in MP 1920-1922".
- Value B: "in Central Provinces and Berar". Sources: `work/coordination-v1/data/stories/US-15.json` line 5 (scope text says "Central Provinces" throughout); `work/clones/deepai-clone-01/STAGING-H20-SEC2.html` lines 6 and 10.
- Read first: value A, then B.

C5. Section IDs used by the H20 image briefs.
- Value A: briefs place images at "Section S3 (Flag Satyagraha and Civil Disobedience)", "Section S4 (Civil Disobedience and Repression)", "Section S5 (Tribal and Forest Movements)". Sources: `work/backlog/image-pool/H20-IMG-01.json` line 3, `H20-IMG-02.json` line 3, `H20-IMG-03.json` line 3.
- Value B: S3 is Khilafat and Non-Cooperation, S4 is Swarajists, S5 is the constitutional turning, S6 is Civil Disobedience. Source: `history/speckit/SPEC-HIS-H20-gandhian-era-mass-movements.md` lines 23, 24, 25 and 26. The canonical file's own station ids disagree with both: `h20-s3` is Non-Cooperation, `h20-s4` is Chauri Chaura, `h20-s5` is Civil Disobedience (headings at lines 201, 228 and 252 of `history/book/src/20-gandhian-era-mass-movements.html`).
- Read first: value A (briefs), then B (SPEC).

C6. Chapter end year used by the image briefs.
- Value A: 1915-1947. Source: all three briefs, `work/backlog/image-pool/H20-IMG-01.json` line 3, `H20-IMG-02.json` line 3, `H20-IMG-03.json` line 3, each beginning "Chapter H20 (Freedom Movement in MP 1915-1947)".
- Value B: 1915-1942 with the Quit India aftermath to 1944. Sources: `history/speckit/SPEC-HIS-H20-gandhian-era-mass-movements.md` lines 1 and 15; `H20-BLUEPRINT.md` line 1 (1907-1942); `work/topics/history-modern/legion/staging-h20/h20-staging.html` h2 heading 9, "Do or Die: Quit India and Its Aftermath, 1942-1944".
- Read first: value A, then B.

C7. Byte size recorded for the first H20 SVG.
- Value A: 28,813 bytes. Source: `work/kilo/validation/svg-h20-img-01-jhanda-satyagraha-VALIDATION.md` line 62.
- Value B: 28,633 bytes. Source: my recomputation on `history/assets/svg/svg-h20-img-01-jhanda-satyagraha.svg` at HEAD. The same validation files for the other two images agree exactly with HEAD (line 61 gives 22,097 and line 60 gives 28,736, matching rows 16 and 17 of section 1), so this is an outlier for image 01 only. The file is LF with 527 line breaks, so a CRLF conversion would produce 29,160 bytes, not 28,813; the difference is not a line-ending artifact.
- Read first: value A, then measured B.

C8. US-04 state: two different values in the same file.
- Value A: `PROPOSED`. Source: `work/coordination-v1/data/stories/US-04.json` line 7.
- Value B: `ASSIGNED_TO_KILO_REPORTED_ACK_OF_CURRENT_STORY_NOT_VERIFIED`. Source: same file, line 5, `description` text.
- Read first: value A (I parsed the JSON fields first), then B.

C9. US-06 state: two different values in the same file.
- Value A: `RESULT_SUBMITTED`. Source: `work/coordination-v1/data/stories/US-06.json` line 7.
- Value B: `READY_FOR_BOUNDED_DESIGN_PROPOSAL_NOT_FULL_DRAFTING`. Source: same file, line 5.
- Read first: A, then B.

C10. US-09 state: two different values in the same file.
- Value A: `RESULT_SUBMITTED`. Source: `work/coordination-v1/data/stories/US-09.json` line 7.
- Value B: `READY_FOR_ISOLATED_TECHNICAL_CHECK`. Source: same file, line 5.
- Read first: A, then B.

C11. US-15 state: two different values in the same file.
- Value A: `RESULT_SUBMITTED`. Source: `work/coordination-v1/data/stories/US-15.json` line 6.
- Value B: `READY`. Source: same file, line 5 (`- State: READY`).
- Read first: A, then B.

C12. US-04 owner.
- Value A: no owner. Source: `work/coordination-v1/data/stories/US-04.json` line 8, `"assignee": null`.
- Value B: Kilo is current owner. Source: same file, line 5 (`- Eligibility/ownership: Kilo current owner`).
- Read first: A, then B.

Checked and found consistent, so not listed as conflicts:
- The six harness verdicts (T1, T2, T3 PASS, T4 FAIL, T5 PASS but vacuous, T6 PASS) agree across three independent records: `work/topics/history-modern/legion/staging-h20/TEST-LOG.json`, `work/backlog/outputs/US-09/chief/TEST-EVIDENCE.json` and `work/backlog/outputs/US-09/deepai-avd-tech-tester/TEST-EVIDENCE.json`.
- The staging byte size 125556 and sha256 `7cf23dc9...` agree across both US-09 evidence files, TEST-LOG.json and my recomputation.
- T4's supporting numbers also hold: the staging HTML has no MP section (`H20-MP` and `h20-mp` both absent) and `H20-CLAIM-COVERAGE.tsv` has 191 lines, that is 190 data rows plus one header.
- T2's `h2_count` of 9 equals the 9 h2 elements actually present in the staging HTML.
- The claim that the worktree equals the HEAD blob apart from line endings holds: `git hash-object` on the CRLF worktree file returns `16c56d72...`, the HEAD tree blob for that path.
- `US-06.json` line 5 refers to "26776310 design" and "4f2cf0ed findings" as abbreviated hashes. I could not locate a document that states the full values, so these are UNVERIFIED, not conflicts.

## 6. Method and limits

What this is: read-only reconnaissance at one commit on one branch, performed by a research sub-agent. One file was created, this report. No existing file was modified, renamed, staged or committed. The only writes were the creation of this report's own output directory and this report.

Commands used, all read-only: `git rev-parse`, `git status --porcelain`, `git ls-tree`, `git hash-object`, `stat`, `sha256sum`, `find`, `ls`, Python byte scans for dash, non-ASCII, tag and class-string counts, and Python CR/LF counting. Full sha256 values, byte sizes and line-ending classifications come from those reads.

I did not run any tests. `work/topics/history-modern/legion/staging-h20/tests/t_harness.py` exists and was not executed by me. The T1-T6 verdicts quoted above are the verdicts recorded by other actors, reproduced here as recorded facts about documents, not as verification of the artifact. Browser rendering, assistive-technology behaviour, monochrome print proofing and physical print output were not run by me and I make no claim about them.

A hash match proves identity of bytes and nothing else. Two files having the same sha256 means those bytes are the same; it says nothing about whether the content is correct, teachable, sourced, complete, reviewed or acceptable. A tag balance count of open equals close means the counts match; it does not prove valid nesting, schema validity, correct rendering or accessibility. A zero em dash and zero en dash count covers only those two code points in the files named; it is not a typographic or editorial acceptance. A non-ASCII count is a character count, not a legibility finding. The banned-string counts are string matches, not a judgment about pedagogy.

Recheck at the end of the pass: all 17 inventoried artifacts still had the byte sizes and sha256 values in section 1, so none of them changed during this investigation. Untracked files that appeared in the worktree after my first read (for example `test_kilo_*.bat` and `work/reports/test_headless_prompt.md`) were created by other actors, not by me.

Limits of coverage: I inventoried only the 17 paths named in the brief. Other H20 artifacts exist in the same directories (for example `H20-BLUEPRINT-R2.md`, `H20-BLUEPRINT-CHALLENGE-R1.md`, `H20-REPAIR-LOG-R2.md` and `s1-gandhi-foundation.html` under the staging folder); I did not inventory or hash them. I did not verify the historical claims, dates, names or source locators in any H20 document, and I did not check the SVG drawings for geographical, chronological or factual correctness. I did not inspect the image briefs' prompt text for compliance, only the fields needed for identity and the conflicts above. Section 5 line numbers refer to the files as they stood at the commit named at the top of this report; an edit to any of those files will move them. I did not check other branches or other clones' checkouts, so I cannot say whether a different branch holds different values. Where a document was internally inconsistent, I reported both values rather than choosing one.
