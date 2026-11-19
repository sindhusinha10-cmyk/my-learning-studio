# H21 handoff manifest: Revolutionary Movements, 1897 to 1934

Prepared by the DeepAI Legion Stream B lane for the integrator. Nothing in this directory has
been written to `history/book/src/`. That write is the integrator's action, not this lane's.

## 1. What ships

| Field | Value |
|---|---|
| Staging artifact | `staging-h21/h21-staging.html` |
| Target | `history/book/src/21-revolutionary-movements.html` |
| Size | 112,978 bytes |
| sha256 | `28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49` |
| Reproduction | `python build/build_staging.py` from this directory, byte identical |
| Sections | 12 |
| Tables | 9 |
| Figures | 2 inline SVG with semantic text twins |
| Reader words | about 13,660 |

The artifact is static HTML with print rules and no JavaScript. It is complete with scripting
disabled and it carries its content to print.

## 2. Build inputs, in assembly order

1. `P0-CHARTER.md`, scope, boundary and format decisions.
2. `dossiers/E1-REVOLUTIONARY-NARRATIVE.md`, national narrative, 149 claims.
3. `dossiers/E2-MP-AND-SOURCE-CHECK.md`, Madhya Pradesh check and corpus-gap findings, 12 claims.
4. `H21-CLAIM-COVERAGE.tsv`, 161 rows, the audit target for every marker.
5. `H21-BLUEPRINT.md`, section register, lane plan, MP allow-list, visual specification.
6. `H21-BLUEPRINT-CHALLENGE-R3.md`, independent challenge, CHANGES_REQUESTED.
7. `drafts/lane-1-founding-and-bengal.md`, sections 1 to 3.
8. `drafts/lane-2-abroad-ghadar-and-law.md`, sections 4 to 6.
9. `drafts/lane-3-party-and-doctrine.md`, sections 7 to 9.
10. `drafts/lane-4-chittagong-mp-and-method.md`, sections 10 to 12.
11. `figures/figures.html`, FIG H21.1 and FIG H21.2.
12. `H21-REPAIR-LOG-R4.md`, claim-discipline repairs, 52 repaired and 4 disputed.
13. `H21-CHAPTER-REVIEW-R2.md`, independent chapter review, ACCEPT_WITH_CHANGES.
14. `H21-REPAIR-LOG-R5.md`, machinery removal and the review fixes.

`BUILD-NOTES.md` collects every claim footer, gap block and unverified lead. It is build
metadata and is not assembled into the chapter.

## 3. Section order as built

1. Three Forms in Thirty-Seven Years (H21-FORM)
2. Before the Bomb: The Doctrine Arrives, 1879 to 1905 (H21-OPEN)
3. Partition as Supply and the Secret Society as Buyer (H21-BENGAL)
4. The Organisations Abroad (H21-ABROAD)
5. Ghadar (H21-GHADAR)
6. Repression as Mechanism (H21-LAW)
7. From Deed to Party: the HRA and Kakori (H21-HRA)
8. The HSRA, Saunders and the Assembly (H21-HSRA)
9. What They Argued About (H21-IDEA)
10. Chittagong, 1930 (H21-CHITTAGONG)
11. Madhya Pradesh in this story (H21-MP)
12. Reading the Record (H21-METHOD)

Legacy anchors `h21-s1` to `h21-s6` are emitted on sections 2, 4, 7, 8, 10 and 11 so existing
cross-references from other chapters still resolve.

## 4. Test results

`tests/t_harness.py` writes `TEST-LOG.json`. Current state: T1 to T6 all PASS.

| Test | What it proves |
|---|---|
| T1 | zero em-dash and zero en-dash characters |
| T2 | completeness with scripting disabled, 12 h2 headings and a closed document |
| T3 | print rules present, page-break and viewport |
| T4 | claim coverage, 161 ledger rows and the Madhya Pradesh section |
| T5 | both SVGs carry a semantic text twin |
| T6 | sibling boundary against H20 and the forward chapters |

Claim audit: 157 markers used, 0 unknown to the ledger, recorded in `BUILD-CLAIM-AUDIT.json`.

## 5. Open gates, not settled here

These are printed in the chapter with honest hedges or moved to `BUILD-NOTES.md`. None is
claimed as resolved.

| Gate | State | What would close it |
|---|---|---|
| Birthplace locator | OPEN | a page-level Alirajpur or Jhabua district gazetteer hit. The corpus has zero hits for Bhavra, Alirajpur or Jhabua, so the birthplace prints with its basis and its gap stated. |
| Saunders firing role | OPEN | the corpus conflicts internally about who fired. The chapter discloses the conflict and prints no firer. |
| Provincial statute names | OPEN | the 1924 and 1930 Bengal instruments are described generically because the name gate has no page-level locator. |
| Khandwa and Punjab Mail case | NOT THIS CHAPTER | H26 owns it. Only a forward reference appears here. |
| Chief1 decision | NOT RUN | no Legion Chief1 session exists on this host. `CHIEF1-DECISION-PACKET.md` in the H20 lane is unanswered and no decision has been invented. |
| Kilo runtime audit | PREPARED_NOT_SENT | no Kilo consumer on this machine. No receipt has been invented. |

## 6. What the integrator must decide

1. Whether to write the artifact to `history/book/src/21-revolutionary-movements.html`, replacing
   the 28,760 byte draft that currently sits there with six h2 headings.
2. Whether the legacy anchors are enough for the cross-references other chapters already carry.
3. Whether the seven open gates above are acceptable to print with hedges, or must close first.

The lane has not overwritten the canonical chapter, has not merged a research branch, and has
not pushed to the remote.
