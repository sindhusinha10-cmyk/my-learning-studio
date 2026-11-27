# SQUAD 1 HANDOFF: MH-01 to MH-04, Steps 1 to 3

Status: RESULT_READY. Independent acceptance is PENDING for every chapter. No file here is accepted, canonical or published.
Author: Squad 1 producer session (deepseek-v4.1-flash) with four delegated chapter workers and one delegated critic.
Date: 2026-11-27. Revision 2, after the critic pass.

## What exists

All under `data/modern-history/v2/`:

| Chapter | Claims | Two-source | Disputes kept | Visual slots | Current affairs | Gaps resolved | Gaps left | Books mapped |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MH-01 | 30 | 20 | 12 | 5 | 3 | 6 | 8 | 8 |
| MH-02 | 32 | 13 | 5 | 6 | 2 | 5 | 7 | 10 |
| MH-03 | 30 | 16 | 5 | 5 | 1 | 8 | 6 | 9 |
| MH-04 | 30 | 6 | 5 | 5 | 1 | 7 | 8 | 10 |
| Total | 122 | 55 | 27 | 21 | 7 | 26 | 29 | |

MH-04 additionally holds one current-affairs candidate explicitly marked NOT FOR TEACHING, and a `statutory_succession` block with graded read statuses.

Each chapter directory holds `c1-source-map.json`, `step1-validation.json`, `our-data.json`, `step2-validation.json`, `complete-data.json` and `step3-validation.json`. Backups are byte-identical copies at `data/modern-history/v2/backup/{our-data,complete-data}/mh-0X.json`.

Squad-level records:
- `data/modern-history/v2/backup/SQUAD-01-BACKUP-MANIFEST.json`: 8 entries, binary SHA-256 per file.
- `data/modern-history/v2/backup/SQUAD-01-RESTORE-VERIFICATION.json`: overall PASS on 8 of 8 files, by copying each backup to a scratch directory, recomputing the hash, reparsing the JSON and comparing claim counts with the live file.
- `work/factory/squad-1/CRITIC-REPORT.md`: independent critic findings, GLM 5.3 Flash. Advisory only, not an acceptance.
- `work/factory/squad-1/BRIEF.md`: the page-truth and schema brief given to every worker.
- `work/factory/squad-1/tools/`: `gate_squad1.py` (schema, dash, phase-term, backup, restore and omission gate), `verify_chapter.py` (re-reads every verbatim quote against the indexed page), plus small inspection scripts.

## Verification actually performed by the lead session

1. Quote placement: every claim with a verbatim quote was re-checked against the indexed page text of the cited book, on the cited physical sheets plus or minus one. MH-01 21 of 21, MH-02 32 of 32, MH-03 30 of 30, MH-04 30 of 30.
2. Structure: every chapter has all six files, all required claim fields, physical and printed pages recorded separately, status RESULT_READY with independent_acceptance PENDING, and zero em or en dashes.
3. Backup integrity: byte-identical, and restored in a scratch directory rather than trusted.
4. Omission check: no Step 2 claim id is missing from `complete-data.json` in any chapter.
5. Banned pattern scan: zero `phase-*` modules in all 24 chapter files. One ordinary prose mention of an evidence trap survives in MH-01's exam companion; the critic judged it prose, not a box, and the lead agrees.
6. Independent confirmations: the MH-01 MP archive anchor was re-read directly on Spectrum sheet 35. The MP manuscript-digitisation current-affairs entry was corroborated by an external Hindustan Times report and a Lok Sabha question dated 03.08.2026.

## Critic pass and what it changed

The GLM 5.3 Flash critic read all 24 files. Its one SEVERE finding was real: MH-04 carried a `statutory_succession_verified: true` flag over a block whose gazette text was admittedly never read, while the same validation file said the commencement date was deliberately not stated. That is exactly the manual-success-label pattern the rules prohibit. Repairs:

1. The boolean was removed and replaced by per-item graded statuses (`OFFICIAL_LISTING_TEXT_NOT_READ` for the 2023 Acts, `UNREAD_STANDARD_HISTORY` for the 1862 and 1872 dates and the Macaulay and Stephen attributions), plus a rule that none of it may be taught as read from a primary text.
2. The two contradicting gap lines were merged into one explicit partial-resolution line.
3. The critic's MAJOR finding on unverified BNS content was fixed by moving that item out of `current_affairs` into `current_affairs_candidates` with status `CANDIDATE_NOT_FOR_TEACHING`, since it came from an undated secondary coaching compilation.
4. The `What survived 1947` topic now points at the statutory block through a `statutory_anchor` field.
5. A real locator drift was fixed: MH01-C017 cited sheets 61-65 but the 1961 Goa sentence sits on sheet 60 (printed 29).
6. MH02-C032's quote was a mid-word fragment from the revision notes; it now carries the exact sentence from revnotes page 2.
7. The causal-spine claim array key, which differed between chapters, was normalised to `claims` so a one-key cross-check actually tests every chapter.

The critic's remaining minor notes are accepted and left as they are: MH04-C012's quote is thin relative to its fact (the underlying text is verbatim on sheet 533, so nothing is invented), and two duplicate claim references exist in MH-03's spine.

## Open items the next reviewer must not skip

1. Twenty-nine gaps remain recorded inside the chapter validation files. The heaviest are: Dost Mohammad Khan of Bhopal is absent from the whole indexed corpus (MH-02); no corpus source gives any 1770 Bengal famine mortality figure (MH-03); the Patna and Cossijurah case narratives have zero hits across all twelve indexed books (MH-04); the Zamindari, Ryotwari and Mahalwari incidence percentages and the home-charges amounts are also unsupported (MH-04).
2. The statutory block is labelled, not verified. If a reviewer opens the gazette, the statuses should be upgraded in place.
3. OCR debt is unchanged and honest: Grover is watermark-only text, NCERT Part III is a broken CFF font, the slide decks are image-only, Vision 2021 is encrypted. No chapter claims to have read them.
4. Only 7 dated current-affairs items exist across four chapters, one of them headline-level and one now demoted to a candidate. Denser dated coverage is fresh research, not a rewrite.
5. No git operation was performed. The checkout is inside another session's rebase and nothing here is committed.

## Permissions and scope of this handoff

- The producer may not and does not accept its own output. Chief, Researcher 1 or Researcher 2 must review, and Researcher 2 holds the final forensic audit if the owner so designates.
- Anyone editing these files must preserve the claim ids, keep page truth as read rather than computed, rerun `gate_squad1.py` and `verify_chapter.py`, and regenerate the manifest and restore record afterwards.
- Nothing in `data/` may be promoted to canonical or publication status on the strength of this handoff.

## Tooling note

The first MH-01 worker was dispatched to a Cline route and failed at once with `Insufficient balance. Your Cline Credits balance is $0.00`. All four producers and the critic therefore ran on the free DeepAI route with `deepai/qwen-3.8-flash` and `deepai/glm-5.3-flash`. No paid route was used or attempted.
