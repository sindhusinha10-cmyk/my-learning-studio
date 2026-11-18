# History 1858 evidence package, Pod 1

Bounded conversion of the committed History 1858 topic pack into the master evidence schema. This is an
evidence package, not learner copy, a chapter, or an accepted publication.

## Files

- `source-register.yaml`: four registered textbook sources with path, SHA-256, edition statement, measured physical PDF page count, text-layer quality, authority, rights, and every opened page pair.
- `evidence-packet.yaml`: 18 packets, one per committed evidence unit, plus the 10 selected page rows, the conflict register, and the status mapping.
- `gaps.yaml`: 13 open or unexecuted gaps with what each blocks and what it does not block.
- `../charter.yaml`: the G1-1858 contract only, with outcomes, exclusions, visual obligations and acceptance gates.

Imported input remains at `work/researcher-2/knowledge-base/topics/history-1858/` at commit
`ef0c20826039009ec496b7c8dc43320467c9b00b`. It was read, not modified. The two architecture source files were
not modified. Nothing was committed.

## Counts and status

| Item | Value |
|---|---|
| Evidence packets | 18 |
| Selected page rows | 10 |
| Sources | 4, all TEXTBOOK authority |
| Whole-book completion | 0 |
| Exact quotations | 0 |
| Packet status | 17 SOURCE_VERIFIED at TEXTBOOK authority; H1858-E15 UNVERIFIED as INFERENCE |
| Page status | PARTIAL_TOPIC_SELECTION on all 10 rows |
| Independent reviews executed | 1, AUD1-H1858-R1, verdict HOLD_PRIMARY_SOURCE |

The imported claim status `PRODUCER_SUPPORTED_SECONDARY_PENDING_INDEPENDENT_REVIEW` is preserved verbatim in
each packet as `imported_status`. AUD1-H1858-R1 supplies the independent opened-source record and promotes
E01 to E14 and E16 to E18 to `SOURCE_VERIFIED` at TEXTBOOK authority. E15 remains `UNVERIFIED` because it is
an inference. The review verdict is `HOLD_PRIMARY_SOURCE`, so release remains blocked.

Schema notes:

- One packet is grouped per committed evidence unit. A unit with several pages keeps every locator, and each locator resolves through `source_identity_index`, so path, hash, edition, physical page and printed page travel together.
- Inference is typed and kept separate. H1858-E15 is the only `INFERENCE` packet.
- The evidence revision is the uncommitted working tree, because this step was instructed not to commit.

Only authored paraphrase and one inference are carried. No raw source text is stored or exported.

## Validation performed

- SHA-256 over local bytes with Python hashlib: 4 of 4 match the imported registry.
- Physical PDF page count with pypdf 6.18.0: GROVER 616, SPECTRUM 805, DUBE 481, NCERT 178.
- All 10 physical and printed page pairs compared with `sources.json`, `evidence.json` and `coverage.json`: 10 of 10 match, 0 mismatches.
- Printed labels additionally checked on the opened page or its text layer. GROVER 230, 233 and 234 were read visually. SPECTRUM, DUBE and NCERT labels were confirmed from the page text layer, with NCERT body text noted as corrupt.
- No page was calculated from a chapter number, a multiplier or an edition offset.

These checks prove local byte identity, page existence and label agreement with the imported JSON. They do not
prove publisher authenticity, source fidelity, rights permission or independent acceptance.

## Gaps kept visible

- H1858-G01: no official Government of India Act 1858 was found or opened. Local inventory covered filenames and the history resource register across 98 PDFs, not every page of every file.
- H1858-G02: no primary Proclamation reproduction was found or opened. The local proclamation image is an illustrative painting, not a documentary record.
- H1858-G03: Section 41 financial concurrence is not established. A general advisory description cannot settle it in either direction.
- H1858-G04: initial Council selection rests on one secondary account, and a separate page of the same textbook records appointment and tenure terms that are not reconciled. See CFR-03.
- H1858-G05: rights are unresolved for all four sources, with no raw export and no quotation quota.
- H1858-G06: edition identity and publisher authenticity are only partly established. Spectrum 2017 must not be confused with the separate 2019 or 2020 named file.
- H1858-G07, G08, G09, G10: independent source, teaching, technical and retrieval checks are `NOT RUN`.
- H1858-G11: whole-book coverage remains zero.
- H1858-G12: charter acceptance and owner release approval are absent.
- H1858-G13: the required territories and European troops rows have no committed claim, and Governor-General in Council has no committed council composition. The matrix cannot be presented as fully evidenced until this is resolved.

## Bounded reading

The package supports a secondary-source explanation of a transfer to Crown-directed government, the London
office and council, continuity in India, and reported Proclamation assurances with qualifications. It does not
support exact statutory wording, the Section 41 rule, a complete Proclamation text, Council tenure rules,
implemented rights, an 1858 imperial title, a documentary ceremony scene, or any whole-book coverage claim.

## Next action

Auditor 1 has completed the bounded review at this evidence revision. The owner must obtain a provenance-bearing
official Act and Proclamation before release. Bounded textbook-authority HTML may proceed under the review
limits, with the E15 inference firewall and the primary-source hold visible.
