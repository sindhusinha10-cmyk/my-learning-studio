# Auditor 1 Source Review R1: History 1858

Status: ACTUAL INDEPENDENT REVIEW RECORD

Review ID: `AUD1-H1858-R1`

Topic: `history-1858`

Charter: `G1-1858`

Evidence revision reviewed: `WORKING_TREE_UNCOMMITTED`

Imported pack commit: `ef0c20826039009ec496b7c8dc43320467c9b00b`

Packet file SHA-256 at review time: `640972e799b6b60d51c1f241daa572a90bbb054d73054d46e122c11f87e1be70`

Claim semantic SHA-256: `d1ef3efd8508fe10cf91ebb1b0cc46b047159da4315ad0ff971219a771b83d35`

Reviewer role: Independent Auditor 1, source and locator fidelity lane.

Reviewer model family: Qwen.

Delegated task: `node:delegated-task:command%3Amcp%3A69833ed8-8bc8-43c1-991d-9d4ab3fc4f1e%3Adelegate-task%3Adeepai-factory-pod3-topic1-audit-r1`.

Reviewer did not author this packet, edited no file, and committed nothing.

## Verdict

`HOLD_PRIMARY_SOURCE`

The packet is structurally sound. Every cited locator is real, every checked paraphrase matches the opened page, the pre-audit statuses were honest, and the zero-dash rule holds. Bounded textbook-authority authoring may proceed with every qualifier attached. Clause-level, statutory, tenure, Section 41, Proclamation-text and release work remain held until primary sources are obtained.

## Checks executed

| Check | Result | Limits |
|---|---|---|
| YAML parse for charter, packet, register, gaps | PASS | Prose README is not a schema file |
| Packet schema completeness, 18 of 18 | PASS | Required fields present |
| Source register schema, 4 of 4 | PASS | Opened-page records present |
| Gap register schema, 13 of 13 | PASS | Count metadata had minor errors |
| Claim text fidelity to imported statements | PASS | Verbatim comparison |
| Imported status preservation | PASS | Master status stayed UNVERIFIED before this review |
| SHA-256 for all four PDFs | PASS, 4 of 4 | Byte identity only |
| Physical page count for all four PDFs | PASS, 4 of 4 | pypdf 6.18.0 |
| Packet locator sets against imported JSON | PASS, 18 of 18 | Inspection methods also equal |
| Page ledger against coverage JSON | PASS, 10 of 10 | All rows remain PARTIAL_TOPIC_SELECTION |
| Physical page inside measured PDF | PASS, all locators | No calculated or transferred page |
| Printed label observed on opened page | PASS, all 10 rows | Visual for GROVER and NCERT; text layer for SPECTRUM and DUBE |
| Paraphrase and qualifier support | PASS for E01 to E14 and E16 to E18 | TEXTBOOK authority only |
| Inference firewall | PASS | E15 stays UNVERIFIED as INFERENCE |
| Primary Act and Proclamation gaps | PASS, remain open | G01, G02, G03 |
| Section 41 | HOLD | No clause text on any opened page |
| Visual row coverage | PASS as specification, still blocked | G13 remains open |
| Zero-dash scan, five files | PASS, 0 and 0 | New files require a fresh scan |

## Claim results

| Claim | Review result | Basis |
|---|---|---|
| H1858-E01 | SOURCE_VERIFIED, TEXTBOOK | GROVER 233 / 203; SPECTRUM 229 / 200; SPECTRUM 612 / 589 |
| H1858-E02 | SOURCE_VERIFIED, TEXTBOOK | GROVER 233 / 203; SPECTRUM 229 / 200 |
| H1858-E03 | SOURCE_VERIFIED, TEXTBOOK | SPECTRUM 612 / 589; DUBE 152 / 136 |
| H1858-E04 | SOURCE_VERIFIED, TEXTBOOK | GROVER 233 / 203; SPECTRUM 612 / 589; DUBE 152 / 136 |
| H1858-E05 | SOURCE_VERIFIED, TEXTBOOK, single source | GROVER 230 / 200 |
| H1858-E06 | SOURCE_VERIFIED, TEXTBOOK | GROVER 230 / 200; SPECTRUM 592 / 569; SPECTRUM 612 / 589 |
| H1858-E07 | SOURCE_VERIFIED, TEXTBOOK | GROVER 234 / 204; DUBE 152 / 136; SPECTRUM 612 / 589 |
| H1858-E08 | SOURCE_VERIFIED, TEXTBOOK | GROVER 233 / 203; SPECTRUM 229 / 200 |
| H1858-E09 | SOURCE_VERIFIED, TEXTBOOK, single source | SPECTRUM 229 / 200 |
| H1858-E10 | SOURCE_VERIFIED, TEXTBOOK | GROVER 230 / 200; SPECTRUM 230 / 201 |
| H1858-E11 | SOURCE_VERIFIED, TEXTBOOK, single source | SPECTRUM 230 / 201 |
| H1858-E12 | SOURCE_VERIFIED, TEXTBOOK | SPECTRUM 230 / 201; GROVER 230 / 200 |
| H1858-E13 | SOURCE_VERIFIED, TEXTBOOK, single source | GROVER 230 / 200 |
| H1858-E14 | SOURCE_VERIFIED, TEXTBOOK, single source | GROVER 234 / 204 |
| H1858-E15 | UNVERIFIED | Typed INFERENCE; cannot inherit a page status |
| H1858-E16 | SOURCE_VERIFIED, TEXTBOOK | NCERT 52 / 306, visually read |
| H1858-E17 | SOURCE_VERIFIED, TEXTBOOK | NCERT 53 / 307, visually read |
| H1858-E18 | SOURCE_VERIFIED, TEXTBOOK | DUBE 152 / 136 |

`SOURCE_VERIFIED` here means the opened textbook page supports the authored paraphrase and its qualifiers. It does not verify a statutory fact, publisher authenticity, rights, or implementation.

## Findings

### CFR-03 confirmed

GROVER 230 / 200 states eight Crown nominees and seven initial Court of Directors selections, with later co-option. GROVER 233 / 203 separately describes appointment at first for life and later for periods of 10 to 15 years. The two pages do not reconcile tenure. No committed claim asserts tenure, so the conflict stays quarantined.

### Visual row observation

GROVER 234 / 204 carries an army reorganization section. SPECTRUM 230 / 201 also carries a qualitative sentence that Indian soldiers were reduced while European soldiers were increased. Neither is a committed claim. The European troops row remains unsupported and may not be drawn as verified.

### Revision binding

`ef0c2082` is not an ancestor of local HEAD `350bdf3`. The imported files were compared byte for byte with the `ef0c2082` blobs and are identical. The import is content-true but not commit-pinned on this branch.

## Minimal patches

1. Correct the gap summary counts, or supersede them after closing G07.
2. Reconcile the charter blocking-gap list with gap severities.
3. Correct the A1 current-evidence wording so G07 is not described as OPEN.
4. Add the SPECTRUM 230 / 201 observation to the European troops note.
5. Record this review and promote E01 to E14 and E16 to E18 to SOURCE_VERIFIED, TEXTBOOK.
6. Keep E15 UNVERIFIED.
7. Pin or explicitly reference the imported commit.

## Limits

- All 10 cited pages were opened.
- No uncited page or whole-book census was read.
- SPECTRUM and DUBE checks were text-layer, not rendered visual.
- The producer's SPECTRUM 230 `VISUAL` claim was corroborated by text, not re-rendered by this reviewer.
- Rights remain unresolved.
- No learner test, teaching review, technical check, print proof, or release approval exists.

## Next review

Auditor 2 must challenge the authored teaching and transfer probes after the page exists. Auditor 3 must test the built static page, accessibility, print, zero-dash, and offline behavior. Release stays blocked by G01, G02, G03, G05 and G13.
