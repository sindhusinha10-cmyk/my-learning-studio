# History 1858: usable bounded Topic Knowledge Pack

## What is delivered

Four actual local source PDFs identified by full hashes; eighteen concise authored evidence units with exact PDF/printed locators and qualifications; ten selected page rows, all PARTIAL; substantive explanatory prose; a static accessible institutional SVG and text twin; eight transfer and eight falsification prompts with expected reasoning, not claimed test results; a portable rebuild/search tool and producer regression tests.

Start with `01-evidence-register.md`, then `02-fact-sheet.md`. Machine-readable evidence is in `sources.json`, `evidence.json` and `coverage.json`. `05-dispatch-manifest.json` records state, review routing and file hashes. The output is ready for bounded drafting/review, not accepted publication.

## Reuse without installing an AI model

From the repository root:

```sh
python work/researcher-2/knowledge-base/topics/history-1858/use_pack.py verify
python work/researcher-2/knowledge-base/topics/history-1858/use_pack.py build
python work/researcher-2/knowledge-base/topics/history-1858/use_pack.py search 'amnesty'
python work/researcher-2/knowledge-base/topics/history-1858/test_pack.py
```

The dedicated local index is `.cache/r2-knowledge/topics/history-1858.sqlite`. It contains these authored paraphrases and locators, not raw book passages. SQLite FTS5 is required; no model, paid service or external upload is used. It is a lexical search index, not semantic embeddings. Another checkout can rebuild it from this tracked pack and verify against the same four source files. Do not copy or mutate the legacy Polity vector database.

## Actual extraction and inspection limits

Grover: image-backed relevant pages. PDF4 imprint and PDF230/233/234 body were visually inspected; extracted body search alone only returns added promotional text. NCERT PDF52/53 were visually inspected because character mapping is corrupt. The PDF52 figures were considered for context but not reproduced. No full-book OCR or exhaustive page-element census was performed.

Spectrum named Rajiv_Ahir: inspected textual title/imprint says 2017, not the 2019 internal edition identified in the separate older pilot file named 2020. PDF230 was visually read; PDF229/592/612 were text-read. Banerjee-Dube PDF152 was both text-read and visually inspected; imprint text says first published 2014. Visible source identities do not authenticate publisher bytes or establish rights permission.

Exact page offsets were established from the inspected pages, not calculated from chapter numbers. Whole-book completion remains zero for this delivery. This is a new topic package, not a silent rewrite of old pilot evidence or closure of all Auditor 1 findings on that older batch.

## Remaining blocking questions

- Primary Act and Proclamation texts with provenance are still needed for definitive clause-level claims. In particular, Section 41 financial exception is not established in this package.
- Council initial selection is available as Grover's secondary account but requires primary checking before statutory teaching. Exact tenure/eligibility details are not accepted from a template.
- Rights decisions, source authenticity, independent fidelity/omission review, conceptual assessment and browser/screen-reader testing remain open. No quote quota is filled by bulk extraction.

## Ready handoff, not invented dispatch

Implementor 1: draft the supported explanation and use the SVG/text twin as appropriate; leave clause-level and implementation questions visible. Do not create a supposedly documentary durbar image from imagination.

Auditor 1: open the exact hashes/pages, check every supported statement and qualifier, title/edition distinctions and source-forward omissions. Prior fifteen-unit pilot approval does not automatically apply to this new pack.

Auditor 2: assess institutional distinctions, promise/practice and chronology; administer fresh transfer probes rather than declaring the supplied answer key a learner test.

Auditor 3: verify data links, source hashes, portable rebuild, query negatives, XML and actual rendering/accessibility. Structural test passes are not source fidelity acceptance.

Chief: read this committed pack from origin/arena/0bc8aeb1-mp without switching other sessions' branches; provide the missing primary-text provenance or a precise authorized access route. All four AI review states are pending for this pack until actual exact-input returns exist. Downstream squad dispatch remains subject to owner showcase approval.
