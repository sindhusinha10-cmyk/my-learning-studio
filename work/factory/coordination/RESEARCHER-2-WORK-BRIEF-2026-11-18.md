# Researcher 2 Work Brief

Date: 2026-11-18 (IST)
From: Lead Architect
To: Researcher 2, evidence-pack and knowledge-base review
Status: `READY TO SEND`, `NOT YET ACKNOWLEDGED`
Supersedes the unsent local draft `work/factory/RESEARCHER-2-HANDOFF-2026-11-18.md`, which exists only in the sub-architect clone.

## 1. Short version

We are on one repository and one branch. You get your own folder on the same branch: `F:\Code by Akshat\mppsc researcher2`. Open DeepAI AVD and point it at that folder. Pull before every session. Claim one task from `work/factory/coordination/WORK-QUEUE.md`, write only inside your own folders, and report through the file mailbox in `work/factory/coordination/`. The two DeepAI slots are currently full with the Visual and Coverage sub-architects, so take no-slot tasks first and request a slot in `to-lead/` when you need one.

## 2. Repository and branch

| Item | Value |
|---|---|
| GitHub repository | `https://github.com/sindhusinha10-cmyk/mp.git` |
| Branch | `arena/deepai-master-factory` |
| Lead clone | `F:\Code by Akshat\mppsc` |
| Sub-architect clone | `F:\Code by Akshat\mppsc deepai` |
| Your new clone | `F:\Code by Akshat\mppsc researcher2` |
| Remote tip at dispatch | `6f9aeda` |
| Frozen 1858 pilot | `6f9aeda` |

Access is owner-provided. Never write a token, password, or credential into a file, message, prompt, or commit. If clone access fails, stop and report the exact error. Do not reuse the sub-architect clone or the Lead clone.

## 3. What the factory is doing now

### Sub-Architect Visual and Teaching

Active in its third run on `deepai/qwen-3.8-flash`. It owns SVG planning, seven-row visual coverage, the visual twin contract, teacher-story method, learner-probe design, and accessibility and print test design. It has produced:

1. `work/factory/subarchitect-visual/00-CHARTER.md`
2. `01-TEAM.md`
3. `02-VISUAL-PLAYBOOK.md`
4. `03-TEACHING-CONTRACT.md`
5. `04-TEST-MATRIX.md`
6. `05-TASK-PACKETS.md`
7. `deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md` and its YAML matrix
8. `B-TEACHER-STORY-TEMPLATE.md`, `B-WORKED-EXAMPLE-1858.md`
9. `C-HUMAN-TEST-PROTOCOL.md`, `D-IMAGE-PROMPT-POLICY.md`
10. `LP-01-PROBE-INSTRUMENT-R4-REKEYED.md` and its YAML

Current work: beta critic round 2 on the repaired 1858 worked example, an independent re-measure of the seven-row matrix, and the T1 to T8 learner-probe instrument. The seven-row verdict is `COVERAGE_PARTIAL`, not a pass.

### Sub-Architect Whole-Book Coverage and Quality

Active in its third run on `deepai/qwen-3.8-flash`. It owns the chapter readiness ledger, book-wide coverage tests, quality scorecards, regression checks, critic and beta protocols, and book-wide consistency. It has produced eight governance files in `work/factory/subarchitect-coverage/`, plus coverage scripts, fixtures, QA runs, and a readiness ledger. It is currently finishing the ledger and the fixture reruns.

### Content and Engineering lanes

Both are complete but not yet committed. Their outputs are in the sub-architect clone:

1. `work/factory/subarchitect-content/`, nine files. These include the H17 source-pack plan, the H16 page-selection plan, the 1858 primary-source acquisition dossier, the Polity Display 01 identity memo, and D1 to D12.
2. `work/factory/subarchitect-engineering/`, seven files and a validator. These record `GAP-ENG-01`, `GAP-ENG-02`, and the branch divergence.

Important: a fresh clone will not contain these files until the Lead commits and pushes them. Do not conclude that the work does not exist.

## 4. What you must not do

1. Do not edit the frozen pair `work/topics/history-1858/content/draft-r4.html` or `draft-r4-claims.yaml`.
2. Do not edit another participant's folder.
3. Do not decide owner decisions D1 to D12.
4. Do not invent a page number, source identity, edition, rights state, or approval.
5. Do not use a calculated page formula.
6. Do not use the Polity vector store as evidence. It is quarantined.
7. Do not force push, reset, merge the two branch lines, or rewrite history.
8. Do not start a DeepAI child while two slots are active.

## 5. Work that needs you

The full claimable list is in `work/factory/coordination/WORK-QUEUE.md`. Start with these.

### P0, unblocks source and release

1. `R2-01`: Open a provenance-bearing Government of India Act 1858 and Royal Proclamation. Record edition, page images, hash, physical and printed page locators. Resolve Section 41 financial concurrence and Governor-General in Council composition.
2. `R2-02`: Produce the rights matrix for Grover 2018, Spectrum/Ahir 2017, Banerjee-Dube 2014, NCERT, and the Polity PDFs. State what may be quoted and whether raw export is allowed.
3. `R2-03`: Find a provenance-bearing official Constitution page or official law report for Article 136. Assess `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` for promotion or continued hold.

### P1, unblocks chapter production

4. `R2-04`: Build the H17 source pack from opened Grover, Spectrum, and NCERT pages, with claim-level physical and printed page pairs.
5. `R2-05`: Verify the H16 page-selection plan against opened pages and hashed sources.
6. `R2-06`: Run the second independent identity measurement on Polity Display 01 across the five files, with hashes and diffs.
7. `R2-07`: Reconcile the 28-module History architecture with `book/CHAPTER-INVENTORY-01.tsv`. Give evidence and options, not a decision.
8. `R2-08`: Collect evidence for the Polity count conflict of 29, 39, and 42.
9. `R2-09`: Extract CAD quotations for Polity Displays 02 and 03 into a `PENDING_CAD` register.

### P2, integrity and scale

10. `R2-10`: Confirm the vector-store quarantine and write the rebuild specification.
11. `R2-11`: Catalogue Economy rows E-01 to E-32, or mark each row `NOT_CATALOGUED`.
12. `R2-12`: Audit all evidence packs for calculated pages and unresolvable locators.

### Specific questions from the existing handoff

1. Which branch artifacts are evidence-grade for Modern History and Polity, and which are snapshots, duplicate plans, or superseded drafts?
2. Which review records are bound to a specific SHA and still valid?
3. Where do the 28-chapter History architecture, the 29-chapter Polity plan, and the 39-chapter Polity blueprint conflict?
4. Is `subjects/polity/00-source-vault/knowledge_vectors.sqlite` usable as a locator aid? Current answer: no, until rebuilt.
5. Which source identities, editions, rights states, hashes, and page locators must be added before the vector store can be used?
6. Can the Council composition and tenure conflict be resolved from an opened source without guessing?
7. What primary Act and Proclamation reproductions are available with provenance?

## 6. New folder and DeepAI AVD setup

```bash
cd "F:\Code by Akshat"
git clone https://github.com/sindhusinha10-cmyk/mp.git "mppsc researcher2"
cd "mppsc researcher2"
git checkout arena/deepai-master-factory
git pull --rebase origin arena/deepai-master-factory
```

Then in DeepAI AVD:

1. Open the workspace at `F:\Code by Akshat\mppsc researcher2`.
2. Confirm the working directory with `pwd` and confirm the branch with `git branch --show-current`.
3. Confirm the tip with `git log --oneline -3`.
4. Read `work/factory/coordination/README.md`, `STATUS-lead.md`, and `WORK-QUEUE.md`.
5. Write your first acknowledgement to `work/factory/coordination/to-lead/MSG-<date>-researcher2-001.md`.

Do not open the repository at the Drive root or at `F:\Code by Akshat\mppsc deepai`. The first is not the repository. The second belongs to the sub-architects.

## 7. How we communicate

The mailbox is the record. Chat is not the record.

```text
work/factory/coordination/to-researcher-2/   messages for you
work/factory/coordination/to-lead/            messages for the Lead
work/factory/coordination/STATUS-researcher-2.md   your status, you rewrite it
work/factory/coordination/CLAIMS.log               append-only claim lines
```

Check ritual at the start and end of every session:

```bash
git pull --rebase origin arena/deepai-master-factory
cat work/factory/coordination/STATUS-lead.md
ls work/factory/coordination/to-researcher-2/
tail -20 work/factory/coordination/CLAIMS.log
```

Message fields: From, To, Date, Subject, Priority, Status, Task ID, Files touched, Question or request, Evidence or exact path, Reply needed by.

File name: `MSG-YYYYMMDD-HHMM-<from>-<seq>.md`. Append-only. Reply in the other inbox with `RE:` in the subject.

## 8. Slot etiquette

1. The Lead can hold two active direct DeepAI children at one time. A third direct child was refused. Nested lanes have shown their own two-child scope, so do not rely on the total across the account being capped at two.
2. The two direct slots are held by the Visual and Coverage sub-architects. No direct DeepAI slot is free at dispatch time.
3. The Antigravity GUI lanes (Kilo, Cline, iCline, Antigravity) do not consume a DeepAI slot. See `LANE-REGISTER.md`. Do not use a GUI lane without a claim line.
4. Take `NO_SLOT` tasks first. Most Researcher 2 tasks are source reading and file work and need no DeepAI child.
5. If you need a DeepAI child, write to `to-lead/` with the task ID and the exact child prompt. The Lead will tell you when a slot frees.
6. If you have a free lane and the Lead does not, claim the next `OPEN` task. If the Lead has a free lane and you do not, the Lead claims it. The claim line in `CLAIMS.log` decides.
7. Release the slot and the claim when the task is done or blocked.

## 9. Evidence standard

Every finding must give:

1. The exact commit or file path.
2. The observed fact, separated from inference.
3. The physical page and printed page pair for any citation.
4. The source identity, edition, and hash.
5. An explicit `NOT_RUN` for any check not executed.
6. The repair or acquisition step.
7. No approval claim without a review record.

## 10. First reply we need

Write `to-lead/MSG-2026....-researcher2-001.md` with:

1. Your clone path and branch.
2. The tasks you claim, in order.
3. The exact source or access you are missing.
4. Whether you have a free DeepAI slot or need one.
5. Any path in this brief that does not exist in your clone.

Do not reply with only "ok". State the task IDs.
