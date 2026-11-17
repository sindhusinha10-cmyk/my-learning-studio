# Topic 2: Article 136 Special Leave Petitions

A bounded, source-linked knowledge pack for drafting and independent review. Delivered from actual inspected pages, not template vectors or calculated citations. It is not legal advice, an accepted current-law chapter or a completed book.

## Delivered

- Three used source objects: English Constitution reproduction, Laxmikanth and Basu.
- Fifteen authored evidence units, linked to five selected page records with printed/PDF identities. All pages remain PARTIAL_TOPIC_SELECTION.
- Actual explanatory prose, static leave-route SVG and accessible text twin.
- Eight changed-fact and eight falsification probes with answer reasoning, not fabricated learner results.
- Rebuildable local keyword search of these authored paraphrases, source/hash/link tests and a handoff manifest.
- A recorded rejection of the mislabelled Pandey input as commentary.

Read `01-evidence-register.md` then `02-fact-sheet.md`. Evidence and coverage are also machine-readable in `sources.json`, `evidence.json`, `coverage.json`. `03-visual-spec.md` accompanies `leave-route.svg`; `04-audit-probes.md` is the reviewer question pack. `05-dispatch-manifest.json` records exact state, input revision, file hashes and pending roles.

## Rebuild and use from the repository root

```sh
python work/researcher-2/knowledge-base/topics/polity-art136/use_pack.py verify
python work/researcher-2/knowledge-base/topics/polity-art136/use_pack.py build
python work/researcher-2/knowledge-base/topics/polity-art136/use_pack.py search 'Armed Forces'
python work/researcher-2/knowledge-base/topics/polity-art136/test_pack.py
```

The dedicated cache `.cache/r2-knowledge/topics/polity-art136.sqlite` contains authored paraphrases and source locators, not raw textbook pages. It is SQLite FTS5, not semantic embeddings. Rebuild requires Python with SQLite FTS5 and matching local sources, no model/API. Inspect qualifications even when a query matches. No raw source export or rights clearance is inferred.

The bare-text mirror is excluded cache. If absent, use the existing producer `tools/restore_pilot_sources.py --fetch` from the knowledge-base root's documented workflow; verify the full source hash in sources.json. The pinned mirror is not official-host authentication. No credentials or paid access are required by this pack's tools.

## Exact inspection and source caveats

Laxmikanth: the local file's PDF2 imprint says 8e/copyright 2026. PDF421-422 were text-read and visually opened. Basu: cover visibly says 20th edition, reprint 2011; PDF316-317 / printed309-310 were read visually, not accepted from absent OCR. Its adjacent old appellate-route discussion is not a current-law authority.

Constitution: PDF94 / printed63, text and visual check of clauses (1) and (2), with adjacent Article134A/137 used only for bounded contrast. This is an internally dated 1 May 2024 reproduction from a pinned third-party mirror, not a currently authenticated official-host copy.

The file named JN Pandey - constitution is rejected as Pandey commentary: PDF3 visibly identifies a Hindi Constitution dated 9 November 2015. `excluded-inputs.json` preserves its exact hash and the identity concern. No file was deleted or relabelled globally. Do not silently import it into later Pandey citations.

## Key unresolved evidence

Direct current judgments and Supreme Court Rules are needed before teaching formal leave-stage/appeal-stage consequences, refusal versus merits, merger, precedent, limitation, further remedies or procedure for particular tribunals. The schematic does not adjudicate those questions. It also does not equate a soldier's presence in a case with a body constituted under Armed Forces law, or assert that clause (2) eliminates every other possible remedy.

Whole-book completeness, rights, official-byte authentication, currentness and independent review remain open. Browser rendering and real screen-reader testing were not run. Initial producer test evidence is retained; no test pass is source/legal acceptance.

## Ready handoff, not automatic dispatch

Implementor 1: draft only supported institutional/textual distinctions. Preserve leave versus success, chapter-bounded opening and the precise institutional exclusion. Do not add detailed dismissal doctrine from memory.

Auditor 1: inspect exact source hashes/pages, the Basu scan, Laxmikanth imprint identity, primary-text provenance, qualifiers and source-forward omissions; confirm the rejected Pandey filename issue.

Auditor 2: check whether the explanation distinguishes scope, discretion and outcome; administer fresh scenarios, not just the printed answer guide.

Auditor 3: verify manifest/source/link hashes, keyword rebuild/negatives, XML and actual embedded rendering/accessibility. No broad semantic retrieval claim is made.

Chief: the pack can be read from origin/arena/0bc8aeb1-mp without merging unrelated branches. Supply authenticated current text and direct judgments if the chapter must cover the unresolved detailed doctrine. No earlier pilot return approves this new topic automatically. All role states remain pending actual exact-input returns; no dispatch is inferred.
