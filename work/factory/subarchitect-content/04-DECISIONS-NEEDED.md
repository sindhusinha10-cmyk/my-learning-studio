# Decisions Needed

Status: `OPEN`
Owner of this file: Sub-Architect for Content and Research
Date: 2026-11-18 (IST)
Decider for every item below: Owner. None of these can be decided inside this workstream.

Each item states the decision, why it blocks, the options, the recommendation of this workstream where one is defensible, and the exact artifact that would record the decision.

## D1: Ratify or reject a History chapter list

- Decision: does an authorised History chapter list exist, and which one.
- Blocks: H16, H17, and every History packet in `03-TASK-PACKETS.md`.
- Current record: `book/CHAPTER-INVENTORY-01.tsv` row `INV-HIS-VOL` says `PLANNED` and `NOT_STARTED`, with the note that no syllabus map, chapter architecture, source shelf, or chapter draft is present.
- Competing record: `history/work/HISTORY-VOLUME-ARCHITECTURE-01.md` defines 28 modules `H01` to `H28`, with Modern India at `H16` to `H24`.
- Options:
  1. Ratify the 28 module list as authorised, with `H16` and `H17` fixed at their current numbers.
  2. Ratify a narrower Modern History list only, leaving the rest unauthorised.
  3. Reject and commission a syllabus mapped list.
- Recommendation: option 2 as an interim step, because it authorises the two topics already planned without asserting a whole volume.
- Record that would close it: an inventory row update plus a decision record naming the document that is authoritative.

## D2: Confirm the 1858 module path and number

- Decision: is the 1858 settlement module `17b`, a part of `H17`, or a separate numbered chapter.
- Blocks: whether the 1858 material and H17 are one chapter packet or two.
- Current record: the reconciled blueprint calls it `17b Crown Rule 1858` and treats it as the pilot. The legacy History surface is `history/book/src/17-great-revolt-1857.html`. Polity Display 01 also teaches 1858 in `01c-crown-and-transfer.html`.
- Options:
  1. `17b` as a distinct module after `H17`.
  2. Fold 1858 into the end of `H17`.
  3. Move 1858 wholly to Polity.
- Recommendation: option 1, because the 1858 pilot is the only artifact with review history and folding it would change the reviewed scope.
- Record: a decision record plus the inventory row.

## D3: Ratify the History and Polity boundary for the 1858 settlement

- Decision: which volume owns the 1858 institutional change.
- Blocks: duplicate teaching of one event across three surfaces, and the authoring handoff `CR-10`.
- Current record: three surfaces teach 1858: the History pilot, `polity/book/src/01c-crown-and-transfer.html`, and the Polity blueprint section `01C.1`.
- Options:
  1. History owns the event, Polity cross references it in one sentence.
  2. Polity owns it as constitutional history, History points to it.
  3. Both teach it with different learner questions.
- Recommendation: option 1, because the History pilot already carries the evidence packet.
- Record: a decision record naming the owning volume and the permitted pointer wording.

## D4: Authorise, or refuse, acquisition of the 1858 Act and Proclamation

- Decision: may a source opener pursue the routes in `07-H1858-PRIMARY-SOURCE-ACQUISITION-DOSSIER.md`.
- Blocks: `H1858-G01`, `H1858-G02`, and gate A1. Without it, the 1858 chapter cannot pass source.
- Options:
  1. Authorise one official route and one archival route to be opened and recorded.
  2. Authorise a route but keep clause level claims out of learner copy until a second confirmation.
  3. Refuse and amend the charter to exclude clause level teaching permanently.
- Recommendation: option 1, with clause level claims permitted only after the opening record exists.
- Record: a decision record plus the source register entries.

## D5: Rights for the four registered textbooks and the wider shelf

- Decision: what may be quoted, how much, and whether raw text export is permitted at all.
- Blocks: every exact quotation, and release for the 1858 pilot.
- Current record: all four registered sources are `UNRESOLVED` with imported state `UNRESOLVED_NO_RAW_EXPORT`. No permission, licence, or quotation quota exists.
- Options:
  1. A paraphrase only policy with zero exact quotation.
  2. A quotation only policy with a per source cap and attribution format.
  3. Case by case permission.
- Recommendation: option 1 for the current build, because it is the only option that needs no external party and it matches the existing review permission.
- Record: a rights decision record naming each source and its permitted use.

## D6: Canonical Polity Display 01 file family

- Decision: which files are the canonical Display 01 surfaces.
- Blocks: any Display 01 authoring, and the Polity half of the authoring handoff.
- Current record: `INV-POL-01` names `01a-trading-company.html`, `01b-company-rule.html`, and `01c-crown-and-transfer.html`. Two further surfaces exist: `01a-historical-background.html` and `01b-crown-rule.html`.
- Options:
  1. Adopt the three file family and retire the two file family.
  2. Adopt the two file family and retire the other.
  3. Adopt the three file family and merge the unique sections from the two file family first.
- Recommendation: option 3, marked `PROPOSED`, in `06-POLITY-DISPLAY-01-IDENTITY-MEMO.md`. Neither family is a strict superset of the other, so option 1 alone would lose material.
- Record: a decision record, then an inventory row update.

## D7: Authorised Polity chapter count

- Decision: is the Polity volume 29, 39, or 42 chapters.
- Blocks: Display numbering and the inventory rows after Display 03.
- Current record: the three numbers appear in different records. The inventory lists 28 displays plus an appendix.
- Options: pick one and update every record, or defer and authorise only Displays 01 to 03.
- Recommendation: defer, and authorise only the first three Displays, since those are the only rows in draft.
- Record: an inventory correction plus a decision record.

## D8: Correction of the contaminated `INV-POL` audit text

- Decision: who may rewrite the `INV-POL-01` to `INV-POL-03` blocking text.
- Blocks: honest status reporting on Polity Displays 01 to 03.
- Current record: the inventory says a volume representation audit exits 1, a board reports 829 open and 31 licence blocked stories, Attestation 53 and 54, and a planner commit. The reconciled blueprint states that no artifact matching this text was found in the tree and that it must be treated as contaminated.
- Options:
  1. Order a verified rewrite with evidence for each number.
  2. Replace the text with `UNVERIFIED_INHERITED_TEXT` and stop reporting the numbers.
- Recommendation: option 2 until someone produces the artifact.
- Record: a correction record naming what was removed and why.

## D9: The seven row 1858 visual contract

- Decision: comply, or amend `G1-1858` to a smaller matrix with an explicit unsupported section.
- Blocks: gate A3 and release.
- Current state: the charter requires seven twin rows. Three of the seven are not claim backed: territories, European troops, and Governor-General in Council composition. `H1858-G13` records this.
- Options:
  1. Add committed claims at a new evidence revision and keep seven rows.
  2. Amend the charter to five verified rows plus a boundary block, recorded as a deviation.
  3. Amend to seven rows where unsupported rows are visually marked unsupported.
- Recommendation: option 1 if a source opening is authorised, otherwise option 3, because option 3 keeps the seven row shape honest.
- Record: a charter amendment or new claims plus a decision record.

## D10: Whether to authorise a 1858 r5 revision

- Decision: does the pilot get a new revision, or stay frozen at r4.
- Blocks: `CR-10` and any further work on the pilot page.
- Current state: r4 is frozen with matching hashes and is `TEACHING_AND_TECHNICAL_CLOSED`. A visual planner produced an r5 proposal. No r5 artifact exists.
- Options: authorise r5 for the visual contract only, authorise r5 for visual plus probe re keying, or hold r4 and record the deviation.
- Recommendation: authorise r5 only after D9 is decided, so one revision carries one change.
- Record: a decision record naming the r5 scope and the frozen target.

## D11: Registration of `14.TheRevoltof1857.pdf`

- Decision: register, quarantine, or discard the unregistered 1857 file.
- Blocks: any use of it in H17. It is currently excluded from every pack in this directory.
- Observed facts: 240,947 bytes, SHA-256 `45200dfb63cd55d9...`, 7 pages, readable text layer, no source register entry, no edition statement recorded.
- Options:
  1. Register it as a summary with an explicit authority tier below textbook.
  2. Keep it `NOT_REGISTERED` and rely on the four textbooks.
- Recommendation: option 2. A seven page summary with no edition evidence adds no claim strength.
- Record: a source register entry or a decision record naming it as excluded.

## D12: The r4 canonical line

- Decision: local `305fb84` and `0ffc7bf3`, or arena `6f9aeda`.
- Blocks: any commit level provenance for the frozen pair, and release.
- Current state: the bytes are identical across the three commits that carry them. No review names `6f9aeda`. The local line and the arena line are disjoint after `6e1e8977`.
- Options: declare one line canonical, or declare the hash pair canonical and the commit incidental.
- Recommendation: this workstream takes no position. It is a git and release matter outside this charter, recorded here only because the answer blocks the 1858 source lane.
- Record: an owner decision record, then the release register.

## Decision dependency order

1. D1 gates H16 and H17.
2. D2 and D3 gate the 1858 boundary and the handoff.
3. D4 gates the 1858 source lane.
4. D5 gates quotation everywhere.
5. D6, D7, and D8 gate Polity.
6. D9 and D10 gate the pilot page.
7. D11 gates the H17 shelf.
8. D12 gates commit level provenance.

Nothing in this directory may proceed past a gate whose decision is open. The packets that are already drafted stay drafted.
