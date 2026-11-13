# Polity Blueprint Coverage Execution and Evidence Contract

**Specification:** [POLITY-BLUEPRINT-COVERAGE-SPEC-01.md](POLITY-BLUEPRINT-COVERAGE-SPEC-01.md).
**Acceptance criteria:** [POLITY-BLUEPRINT-COVERAGE-AC-01.md](POLITY-BLUEPRINT-COVERAGE-AC-01.md).

This is an execution contract for future work, not a report of completed coverage or an implemented validator. Keep source research and review artifacts in the appropriate existing subject pillars. Do not treat scratch in `temp/` as durable evidence.

## 1. Work sequence

1. **Freeze and assign:** Record the current branch, commit, inventory hash and candidate output paths. Enumerate all IDs and owners. Work on the current session branch only and do not overwrite another agent's files. The baseline observed for this request is 10 parts, 34 chapters and 64 subtopics, subject to reconciliation. Part 1 starts with 01A, 01B and 01C; Part 2 includes 02, 03A, 03B, 03C and 05. Priority is not permission to omit the remaining chapters.
2. **Identify and register sources:** List available canonical books and editions, previous book and source files, and official primary sources. Confirm which uploaded book or books are required for the full comparison. Until clarified, mark the overall source-selection dependency blocked while continuing independently verifiable work. Inspect relevant source ranges and retain source pins, not bulk copyrighted extractions.

   Initial path reconciliation found that inventory chapter 28 names `28-prelims-lab.html` and chapter 29 names `29-mains-lab.html`, neither of which exists in `polity/book/`. Related `28a` through `28e` and `29a` through `29e` book and source files exist. These are leads, not a completed one-to-one mapping. Reconcile their contents and preserve the existing restriction on the withheld key in `28d-prelims-mocks.html`.
3. **Reconcile scope:** Map old book sections and relevant reference ranges into discrete coverage units. Record discovered or missing content, redirects, conflicts, unreadable pages and proposed additions. Do not silently assume the 64 subtopics cover all relevant source content. Each gap needs an owner, destination or proposed destination and a reviewed disposition.
4. **Author:** Create one chapter blueprint and one atomic blueprint per inventory subtopic, covering the six stations and linked evidence. Include discovered additions under their tracked destination. Work on other unblocked units while dependencies remain blocked.
5. **Self-check and review:** Run available checks and compare the manifest and source matrices to the actual files. Send a copy-ready handoff to independent reviewers through the existing communication mechanism. Prepared packets do not count as sent, and a request does not count as a review. Ask Auditor 1 to dispose new content findings. Do not modify auditor-owned files.
6. **Repair and recheck:** Record each finding, owner, action, affected revision and evidence; repair, rerun relevant checks and request independent reinspection. Repeat until criteria pass or an external blocker remains. No user approval pause is required for routine progress.
7. **Reconcile and report:** Freeze a candidate revision, recheck changed inputs, compile per-chapter and collection results, and report complete work separately from blocked or unreviewed work. Commit only intended paths on the current branch; do not rebase or force-push.

## 2. Durable evidence records

The following are required data contracts, not existing files or a claim that automation is available. Store stable records under appropriate existing `polity-New/` working areas. Link them from each chapter master blueprint and from a collection report. Choose JSON, TSV or Markdown tables consistently and make IDs unique and machine-readable.

### A. Inventory and output manifest

One collection header records inventory path, inventory SHA-256, source selection version, authoring revision and snapshot date. Each chapter record includes `chapter_id`, `part_id`, `chapter_file`, old book path, corresponding source path or explicit absence, output master path, owner and status. Each subtopic record includes `sub_id`, parent chapter ID, expected atomic path, owner and status. Enforce unique IDs and output paths and exact comparison to the frozen inventory. Discovered additions have separate stable gap IDs and are not disguised as inventory entries.

### B. Source register and examined ranges

Each source record includes `source_id`, title, author or institution, edition and publication year when known, local path or URL, permitted source category, access status, scope and selection rationale. For each chapter source range record chapter ID, printed and PDF page ranges or official document locator, examination method, extraction quality and checked date. An unavailable or unspecified required source has a blocker entry, never a fabricated page or a successful empty extraction.

### C. Coverage matrix

Each row includes `coverage_id`, source ID, precise section or page locator, a short original description of the distinct coverage unit, chapter or topic group, mapped subtopic IDs and blueprint file and section, disposition, reason and supporting evidence. The disposition is one of `mapped`, `correction proposed`, `consolidation proposed`, `move proposed`, `exclusion proposed`, `blocked` or `reviewed disposition`. Proposed changes need an independent disposition; an empty destination is valid only as a blocked or proposed item and cannot pass. Record each old book and selected reference unit, including tables, visuals and assessments when relevant.

### D. Claim, link and visual evidence

Each material claim has `claim_id`, text or concise description, blueprint location, evidence ID and exact pin, source type, checked date, verification status and conflict or finding IDs. Each cross-topic relationship identifies source and target IDs, relationship type, explanation and factual evidence. Each visual record identifies concept, chosen format, rationale, planned blueprint location, source pins, textual equivalent and accessibility and print considerations. Scene records additionally include period evidence, prompt and four observation points where applicable.

### E. Findings and review ledger

Each issue has a stable ID, affected chapter or subtopic, criterion ID, exact file and location, severity, evidence, owner, state, fix revision and independent disposition reference. Each review has reviewer identity, scope, input revision, date, criteria checked, result and response path. Use `not started`, `in progress`, `blocked`, `ready for review` and `passed` as operational states; `passed` requires the independent review evidence specified by BP-12. Changed input or files invalidate affected prior results until rechecked.

## 3. Optional blueprint file outline

Chapter master sections: identity and revision; scope and thesis; objectives and prerequisite map; topic and subtopic map; previous-book and reference coverage; source synthesis and differences; teaching sequence; cross-topic relationships; visual map; gaps and review links.

Atomic sections: identity and scope; evidence and coverage references; Station 1 through Station 6; verified claims and citations; applicable exceptions and not-applicable rationale; issues and review links. Include the actual three answer models in Station 6.

Do not populate an outline with placeholder content and report it as passing. A topic grouping may be mapped in the chapter master without inventing an intermediate inventory ID; a separate topic blueprint may be created where needed, but it never replaces required atomic subtopic files.

## 4. Check instructions and limits

Run `python3 tools/nodash.py` for its configured served surfaces. For newly authored docs also run `python3 tools/nodash.py` with their absolute paths, because relative arguments resolve beneath `polity/`. Inspect the tool exit code and missing-file output. Run `python3 tools/check_temp_isolation.py polity-New` and `PYTHONPATH=tools python3 -m unittest discover -s tools -p 'test_check_temp_isolation.py' -v`. This temp checker verifies pillar-level folders and known scratch patterns, not every direct subfolder or every possible leak. Add an explicit recursive inspection and production-reference review before claiming full temp compliance. Run `git diff --check` and verify local documentation links.

A future inventory and evidence validator must compare IDs and output paths to the frozen JSON, reject missing files, duplicate IDs, empty reports and required fields, and nonzero-exit on open blockers, unreviewed dispositions or stale evidence. Implement and test it before relying on it. It cannot establish whether paraphrases, causal links, omissions, visual choices or claims are correct; those require source inspection and independent review.

## 5. Handoff prompt

```text
IMPLEMENTOR 1: POLITY BLUEPRINT COVERAGE
Read:
polity-New/00-specs/POLITY-BLUEPRINT-COVERAGE-SPEC-01.md
polity-New/00-specs/POLITY-BLUEPRINT-COVERAGE-AC-01.md
polity-New/00-specs/POLITY-BLUEPRINT-COVERAGE-EXECUTION-01.md

Freeze and reconcile the current inventory. Create one chapter master and one
atomic blueprint per subtopic. Compare relevant prior book content with all
selected, accessible permitted sources and record source pins and dispositions.
Include Part 2 chapter 05, all other inventory chapters and discovered scope.
The primary uploaded book has not yet been identified: record this blocker and
continue other verifiable work. Do not infer unavailable facts from file names.
Apply six stations, original teaching explanations, accessible static visual
plans, relevant cross-topic links and complete exam models. Work on the current
branch; do not alter auditor-owned or read-only files. Send content findings to
Auditor 1 for disposition and request independent review. Fix and recheck until
all criteria pass, or clearly report the exact outstanding external blockers.
Do not claim completion based only on file counts or a prepared review packet.
```

The handoff block is prepared only. Its presence does not mean it has been sent or independently reviewed.
