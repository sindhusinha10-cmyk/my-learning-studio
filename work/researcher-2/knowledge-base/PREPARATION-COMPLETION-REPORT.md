# Researcher 2: completed preparation and precise handoff state

## What was executed, not merely proposed

This preparation extends the four-agent commission committed at `ae2149198b95fb62150cee400b7465cc40ff8e70`. All new outputs remain in Researcher 2's owned namespace. Other agents' namespaces, canonical books, source documents and webapp files were not modified.

### Library readiness and local discovery

The earlier 237-path inventory remains the named snapshot. Its 118 resource/reference candidate paths reduce to 106 distinct candidate byte objects after preserving duplicate aliases.

The new scan processed those 106 objects:

- 99 PDFs: text extraction attempted on every accessible page, producing numeric readiness rows for 29,109 pages.
- 5 candidate objects: unsupported by this PDF-only scanner, requiring format-specific treatment.
- 2 encrypted PDFs: not bypassed, with the blocked state preserved.
- Of the scanned pages, 25,100 had text under the heuristic, 3,185 had low text and 824 were flagged for suspect encoding. These are discovery/triage categories, not OCR accuracy or readability certifications.

A local SQLite FTS5 discovery index stores page text with source IDs, paths, subject hints and PDF page numbers. It is approximately 138 MB and remains entirely in excluded `.cache/r2-knowledge/`. It has not been uploaded, committed or exposed as a browser service. Its raw candidate contents are not accepted source evidence and must not be cited without source review.

Committed scan outputs contain counts, locators and metadata, not full-book text. `prepared/PAGE-READINESS.csv` and `SOURCE-SCAN-RESULTS.jsonl` give actual per-page/per-object readiness. The raw index is rebuildable using `tools/prepare_library.py`; another session must not assume this cache exists.

### Real five-topic producer batch

`prepared/pilot-v1/` contains five source records, fifteen PARTIAL page records, fifteen selected authored evidence statements, fifteen forward mappings and fifteen claim records. This is an inspectable producer batch, not an accepted corpus or a complete extraction of those pages.

- Polity: amended Preamble wording and footnotes, PDF 32.
- History: selected Jhansi/Gwalior actor distinctions and 1858 transfer/proclamation account, PDF 206-207 and 213-214.
- Economy: inflation measurement, CPI/WPI coverage and the dated SDF discussion, PDF 181, 189 and 357.
- Geography: selected plateau/drainage relations, PDF 18 and 28-30. The Narmada passage crosses PDF 29-30; both are referenced. The rendered continuation was inspected, rather than silently dropping the next page.
- Language: ordinary active/passive structure and actor omission, PDF 25-26 and 29. Source simplifications and extraneous overlays are flagged rather than adopted as authoritative grammar.

Statements are bounded authored paraphrases, not copied source chapters. The two excluded cached mirrors have exact hashes and pinned acquisition origins in `prepared/SUPPLEMENTAL-SOURCE-ORIGINS.json`. `restore_pilot_sources.py` verifies local hashes by default and only fetches missing pinned copies with the explicit `--fetch` option. Hash verification ran successfully here; no reacquisition was needed in this pass.

The batch's source_checked labels mean producer self-check only. Independent source review, source-forward omission inspection and acceptance remain pending. All page dispositions are PARTIAL because only selected units were captured. This deliberately prevents the selected records from masquerading as exhaustive page coverage.

### Retrieval and portable context

A separate local FTS5 index over the fifteen authored evidence records supports exact/keyword lookup, a topic filter and one explicitly declared Tatya/Tantia spelling alias. It is lexical retrieval, not embeddings or general entity disambiguation.

Fifteen producer-defined probes were executed: fourteen passed, one paraphrase query missed its expected evidence. The miss is retained in `evidence/RETRIEVAL-RESULTS.json`. No semantic retrieval success is claimed. These are calibration/probe results, not an independent benchmark or an unseen learner study.

The same file records three actual discovery-index queries with source/page locators only. Similarity/ranking is never labelled factual confidence. The script emits bounded errors for a missing index or invalid FTS query; it does not fabricate hits.

Each topic has `EXTERNAL-AI-CONTEXT.md`: source identity, authored statements, locators, qualifications and review limits without requiring GitHub access. Raw source passages are withheld; the packet clearly says its recipient cannot independently verify the withheld support. No external AI was called, and no rights clearance is implied by packet generation.

### Four ready-to-use handoffs

`prepared/handoffs/` contains:

- Implementor 1: 106 deterministic source work packets preserving aliases, inclusive page scopes and flagged-page lists.
- Auditor 1: boundary/flagged-page inspection targets with explicit selection limits, not a representative sample or completed audit.
- Auditor 2: actual pilot evidence/claims to consolidate and source-forward gaps to investigate.
- Auditor 3: actual code, fixtures, index rebuild path, retrieval results and the documented paraphrase failure to test independently.

The agents must extend these in their own namespaces and identify reused producer work, not overwrite this snapshot or relabel its checks as their own independent review. All tasks remain PREPARED/ISSUED, with no acknowledgment or agent execution observed.

## Tests and the limit deliberately demonstrated

- Twelve original synthetic structural tests passed after the preparation changes.
- The real fifteen-unit pilot passed the starter structural validator.
- Hash checks passed for both cached pilot mirror inputs.
- The scan's page counts, source/object counts and index row counts were reconciled by the preparation checks.
- Author punctuation/whitespace and packet file/hash checks are recorded separately.

`OMISSION-BLINDSPOT-DEMONSTRATION.json` proves why structural validation is not enough: deleting a forward mapping fails, but removing a fact and all its links leaves a structurally consistent dataset. The demonstration uses deep copies; the real batch was unchanged. Independent source-forward page inspection is still necessary to discover such a missing fact.

No browser test was needed or claimed for this corpus-only preparation. No vector model was downloaded or evaluated. Building embeddings over unaccepted candidate text would not repair source fidelity or the demonstrated omission blind spot.

## Rebuild and start commands

Use an authorized Python environment with the recorded pymupdf distribution; the code otherwise uses standard-library modules including SQLite FTS5. Environment versions are recorded in `evidence/PREPARATION-CHECKS.json`.

From repository root:

```text
python work/researcher-2/knowledge-base/tools/restore_pilot_sources.py
python work/researcher-2/knowledge-base/tools/prepare_library.py
python work/researcher-2/knowledge-base/tools/build_pilot.py
python work/researcher-2/knowledge-base/tools/prepare_handoffs.py
python work/researcher-2/knowledge-base/tools/test_validate_slice.py
python work/researcher-2/knowledge-base/tools/validate_slice.py work/researcher-2/knowledge-base/prepared/pilot-v1/slice.json
python work/researcher-2/knowledge-base/tools/test_retrieval.py
python work/researcher-2/knowledge-base/tools/search_local.py 'Son AND Ganga' --topic geography
```

The full scan can be skipped when only the small pilot is needed. Pilot rebuilding needs the five exact source files; the cached mirror verification script identifies missing ones honestly. The full discovery index and pilot index are separate and cannot silently replace each other.

## What is now outside this producer's completion claim

The four agents have concrete inputs and can start without waiting for another planning document. Their independent checks, full source/page evidence extraction, unsupported-format handling, permitted OCR repair, wider source-forward coverage, new authoritative/current research and acceptance are still real work, not already completed events.

In particular: no complete CAD evidence batch, exhaustive MP-leader account, certified current RBI framework, official-host source authentication or complete English grammar authority has been produced by this small pilot. No whole book, entire internet or current-affairs universe is certified complete.

The remaining work should proceed through the assigned independent roles. Taking their reviews over and signing them myself would remove the separation this commission was designed to create.
