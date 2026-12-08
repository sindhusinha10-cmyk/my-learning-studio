# Auditor 1: independently audit source identity, extraction and claim support

## Mission and boundaries

Establish whether the evidence faithfully represents the actual sources. A manifest or a successful script is not enough. Read the master assignments and data contract. Write only `work/knowledge-base/auditor-1/**` after checking collisions, on your actual current branch. Do not repair Implementor 1's files directly or overwrite source books. Publish exact findings for the producer to repair.

You may start before the first extraction batch arrives: inspect inventory failures, source identity, edition ambiguity and risky pilot-source leads. Do not freeze your whole assignment waiting for another agent. Do not invent incoming batches or acknowledgment events.

## 1. Verify the source set

Reconcile actual files against the candidate inventory. Check hashes where material. Distinguish duplicate byte aliases, different scans of one edition, different editions and different works with similar titles.

Inspect title/copyright/publication pages where accessible. Record exactly which metadata is confirmed and what remains a filename assertion. A third-party mirror may reproduce an official text without authenticating its bytes or its currency. An old textbook may be suitable for historical description but unsuitable as current authority.

Assess source classes against the project rules. Do not promote informal notes to primary law because they cite an article number. Flag restricted rights and external-export uncertainty. This is not a commission to remove or rewrite the repository's original source files.

The two metadata-limited entries in the preparation inventory require investigation and classification. The first inventory run mishandled null metadata, then was repaired; do not turn that tool error into a claim that the PDFs are corrupt. The seven non-opened entries need format-aware treatment.

## 2. Review extraction against actual pages

Bind every review to the batch manifest/hash. Record 1-based PDF page numbers and printed labels. Open pages with context; a matching text-search token alone is insufficient.

Check beginnings and endings of extracted ranges, continuation pages, headings, footnotes, table notes, diagrams, map legends, formulas, captions and indexes when present. Inspect multilingual and scan-heavy material. A clean paragraph can coexist with a missed decisive footnote.

Use complete checks for the pilot's designated high-risk passages: legal conditions/exceptions, quantitative inputs/units, contested historical assertions and river/administrative relationships used in teaching. Use a declared deterministic or random page sample for lower-risk remaining material, recording the selection method and actual pages. Do not impose a fake universal sample percentage or call a sample complete review.

When a page contains ten significant elements but extraction captures only prose, report the missing elements. Do not let a page-level EXTRACTED flag mask partial fidelity. A NONCONTENT or DUPLICATE disposition requires visual/context confirmation, not an empty OCR string.

If text is corrupt, preserve the observed problem and ask for targeted repair or visual transcription. Do not substitute remembered wording and call it extracted. A manual transcription must identify its source and its checker.

## 3. Test the evidence statement, not just the quotation

For each critical evidence unit, ask:

- Does the passage support the exact statement, including its actor, period and jurisdiction?
- Has a proposal become an enacted rule, a promise become an outcome or an allegation become a fact?
- Has a qualifier such as may, only, unless, approximately or as-of disappeared?
- Is this the source's voice, a later interpretation or the producer's inference?
- Does a current-sounding statement actually come from a dated edition?
- Does a numerical or map relationship require a note outside the quoted paragraph?

Generate follow-up questions from the actual passages. These seed questions are not a compulsory report template.

Check the pilot's known dangerous inferences: Shah's draft Article 1 versus the Preamble, continued Democratic wording, Laxmibai/Tatya versus modern MP boundaries, 1858 promises versus implementation, current RBI framework versus dated descriptions, Son-to-Ganga, and may versus will. Do not mark a correction verified until you inspect supporting evidence yourself.

## 4. Audit source-forward omissions

Select source pages independently of the producer's evidence list. Identify meaningful units directly from those pages, then locate them in the extraction and evidence corpus. This is what detects material the producer never recorded.

Track each independently identified item as found, partial, missing, conflicting or deliberately excluded with a valid reason. Record the denominator as your inspected items/pages, not every fact in the book.

If a missing item changes an answer, diagram or exception, identify the dependent outputs. If an omitted detail is outside the slice, preserve that bounded exclusion rather than force it into a lesson.

A topic's omitted source detail may belong in its evidence dossier without appearing in learner prose. Assess evidence preservation separately from the later pedagogical selection.

## 5. Review consolidations and exports when available

Auditor 2 may produce a topic synthesis. Independently check its consequential claims against evidence and original pages. Combining citations does not guarantee the combined conclusion follows. Different periods or definitions can explain apparent disagreement.

For an external-AI packet, check whether permitted excerpts retain essential exceptions and whether source limitations remain visible. A metadata-only packet cannot support detailed verification of withheld text; require that limitation to be explicit.

Do not sign off a source or topic globally after checking one paragraph. Review is scope-specific and version-specific.

## 6. Findings, repair and return

Produce `SOURCE-IDENTITY-REVIEW.md`, page/evidence finding records, `SOURCE-FORWARD-SAMPLE.jsonl`, and a source-status decision for the exact reviewed batch. Include inspected locators and actual source access. Keep a separate list of not-opened sources.

Each finding names the defect, evidence, severity, dependent claim and required retest. Producer repairs belong in their namespace. Recheck the actual repair revision and record whether the finding is corrected, still open, disputed with evidence or deferred with impact.

Your acceptance recommendation concerns provenance/fidelity/support. It does not certify pedagogy, vector quality, browser rendering or complete current-affairs coverage.

Return current branch, full commit SHA, reviewed batch/hash, actual page/sample coverage, critical gaps, commands/tool limits and next ready inspection. No claims of independent review if you authored the same output yourself.
