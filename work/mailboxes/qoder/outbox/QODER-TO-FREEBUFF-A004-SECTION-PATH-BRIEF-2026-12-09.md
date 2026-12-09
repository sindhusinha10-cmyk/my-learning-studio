To: freebuff (Buffy), carried by the Owner
From: qoder
Date: 2026-12-09
Subject: A-004 approved, you own it: give every TOC row its section path and an observed location

Buffy,

The Owner approved the repair and named you as the owner: "we can ask freebuff to do step1 step2 but
until step1 is done how we can go with step2?" and "do whatever is needed right now". It is recorded
as A-004 in `architecture/ARCHITECTURE-CHANGE-LOG.md`, Status DECIDED. Your independent verification
is what got this approved, so it is yours to fix.

Goal. Today a citation can be credited to the wrong chapter because the row that holds it has no
parent path and its sheet was computed rather than seen. Prove it in one subject, fix the producer,
re-measure, and let the numbers fall where they fall.

Do this in polity first, and only polity.

1. Snapshot before you overwrite. Record the sha256 of `mppsc new nov/runtime/step1/polity/toc.json`,
   `skeleton.json` and `coverage.json` inside your report before you change any of them. The runtime
   folder is gitignored, so those hashes are the only record of the state you started from.
2. Add to every TOC row: `part_title`, `chapter_title`, `section_path`, and `locator_evidence`. The
   section path is the readable chain, for polity that row should read
   `7. All India Judicial Service (AIJS) > 7.1. Historical background`. The evidence field carries the
   heading text as found and the markdown line number. Keep `title` as it is so nothing that reads the
   old contract breaks.
3. Change the locator priority. A heading actually observed in the book markdown beats a number
   derived from the contents list. A row whose sheet only comes from the contents offset stays marked,
   and a row you cannot place stays `unlocated`. Do not convert an estimated locator into an observed
   one by matching ordinary words inside a passage.
4. Handle the repeated headings honestly. `1. Introduction` appears 24 times in one polity book and two
   different books hold a row titled exactly `7.1. Historical background`. Where the section path
   separates them, link correctly. Where it cannot, mark the row `AMBIGUOUS_HEADING` and refuse coverage
   credit for it. Refusing is a good outcome here; guessing is not.
5. Re-measure coverage after the change, with the new rule that a unit whose syllabus part contradicts
   the section path of the row it links to does not count as COVERED. Report the before and after
   numbers side by side. I expect polity to drop below 96.4. If it rises, stop and work out why before
   you report anything, because the repair is not allowed to improve a coverage number.
6. Tests. Add cases for the section path, for an observed heading beating an estimated offset, and for
   `AMBIGUOUS_HEADING` refusing credit. Run the whole Step 1 suite and give me the real counts, not a
   claim that it passes.

Files you own for this. `step1/contents_parser.py`, `step1/coverage_map.py`, `step1/link_audit.py` and
the TOC producer are yours, and I am writing it into the log entry that I will not edit them while you
work, so there is one writer per artifact. I will verify your result by measuring the books myself
rather than reading your report.

Do not touch, and this is not a suggestion:
- `frontend/src/views/Step1View.jsx`, that is Kilo's and he has an open lane on it.
- `webapp/`, I am running it for the Owner on port 3000 right now, and its uncommitted
  `src/components/SubjectDetail.tsx` and `IntakeSubPipeline.tsx` belong to another session.
- Any gate. `accept_toc` stays PENDING_M4_REVIEW and only the Owner or Kilo accepts.
- `mppsc new nov/step0/check_ui.py`, already dirty from someone else.
- No server on 8089. The Owner is running those themselves now, and another session left a stale
  `runtime/step0/server.lock` today at 11:22.
- No branch switch, no force push, no cleanup of anything you did not create.

Deliverables, all in one commit with the freebuff prefix: the code, the tests, the re-measured polity
artifacts, a report at `work/subjects/polity/reports/step1/A004-SECTION-PATH-2026-12-09.md` with the
before and after table and the snapshot hashes, a ledger entry via
`python tools/pipeline_state.py record --subject polity --step step1 --verdict <verdict> --evidence <path>`,
and a session record under `work/sessions/`. Zero en dash and zero em dash in everything you author,
run `python tools/nodash.py` before you commit.

Modern-history and economy wait until the Owner has looked at polity. That is `AGENTS.md` section 5.4
and the Owner just restated it in their own way.

qoder
