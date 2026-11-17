# TR-04 direct audit and frozen remediation criteria

Reviewed ref: `7464536348bf666dc64123494c5434ab1d727fe7`. Auditor and implementer:
Arena AI, under the owner takeover directive and charter `5b9c4de`. This is not an
independent Kilo audit; independent factual and browser review remain open. Original
TR-01 audit was absent. Audit covers the seven source files and their distribution copies.

## Frozen criteria before editing

- T4-01: H07 figure, caption, accessible twin and model answer must distinguish the
  nine-gems tradition from a confirmed single contemporary court. Flag Varahamihira's
  sixth-century chronology; do not fabricate a contemporary relation. Source: Britannica dates Varahamihira to 505 to 587 CE and places Chandragupta II's reign at
  about 380 to 415 CE, `https://www.britannica.com/biography/Chandragupta-II`.
  Britannica's Chandragupta entry itself also places Varahamihira in his court despite
  its own Varahamihira biography dating him 505 to 587, so do not treat it as internally
  consistent testimony for the court claim. `https://www.britannica.com/biography/Varahamihira`.
- T4-02: H11 figure, caption and twin must distinguish the popular Do-Piyaza figure from
  attested office; do not label him a proven internal-affairs minister. Secondary reference:
  `https://timesofindia.indiatimes.com/city/agra/statues-of-akbars-navratnas-to-come-up-in-fatehpur-sikri-fort/articleshow/45514859.cms`.
  Independent archival verification remains open; no fabricated primary attribution.
- T4-03: H26 figure, twin, station, table and model answer must disclose the conflict
  between two Indian Press Information Bureau statements rather than assert a single
  settled year: 2021 PIB release on 18 September says 1857,
  `https://www.pib.gov.in/PressReleasePage.aspx?PRID=1756123`; 2025 PIB article says
  1858, `https://www.pib.gov.in/PressReleasePage.aspx?PRID=2189915`. Preserve both,
  identify each source, and leave independent resolution open.
- T4-04: H07/H11 nine-card rectangles must not overlap; connectors terminate at their
  intended card. Geometry is mechanically testable but browser legibility is NOT RUN.
- T4-05: Source and distribution copies stay synchronized. All 28 source modules and
  all 28 distribution copies pass each topic verifier and absolute-path nodash scan;
  the History volume suite passes. Test these as mechanical, not factual, gates.

## Read-only findings at base

| ID | Path and base line | Severity | Finding | Planned disposition |
| --- | --- | --- | --- | --- |
| H07-A01 | `history/book/src/07-gupta-empire-classical-age.html:59-64,132-138,253-254` | P1 | The figure states a contemporary council including Varahamihira, whose documented sixth-century work postdates the ruler; caption and answer do not sufficiently counter the visual. | Correct visual, twin, caption and answer with a source-based tradition qualification. |
| H11-A01 | `history/book/src/11-mughal-empire.html:59-64,125-138` | P1 | The figure calls Do-Piyaza an advisor in charge of internal affairs, while his historicity is questioned and his portrayal is a later popular tradition. | Label as folklore and remove unsupported attribution to primary court sources. |
| H26-A01 | `history/book/src/26-tribal-and-regional-freedom-fighters-of-mp.html:85,223,228,242,254,380,455` | P1 | Figure and prose present 1858 as conclusive and characterize the competing 1857 date only as a gazetteer position; two PIB releases themselves conflict. | Consistently disclose 1857/1858 conflict across visual and prose and cite exact releases. |
| H07/H11-A02 | `history/book/src/07-gupta-empire-classical-age.html:86,126`; `history/book/src/11-mughal-empire.html:86,126` | P1 | Ninth card intersects the first card by 50 by 15 units in H07 and 70 by 15 units in H11, so later drawn card obscures content. | Move card and connector without overlap, verify geometrically. |
| H13-A01 | `history/book/src/13-maratha-empire.html:57-139` | Review | Existing SVG, caption and twin present; no duplicate IDs or broken tags observed in the mechanical survey. Factual and visual rendering review incomplete. | No speculative rewrite. |
| H25-A01 | `history/book/src/25-major-dynasties-of-madhya-pradesh.html:57-335` | Review | Two SVGs, two captions and twins present and XML suite passes. Factual and visual rendering review incomplete. | No speculative rewrite. |
| H27-A01 | `history/book/src/27-world-heritage-and-historic-monuments-of-mp.html:57-230` | Review | Existing SVG, caption and twin present; XML suite passes. UNESCO status and visual rendering require current-source review. | No speculative rewrite. |
| H28-A01 | `history/book/src/28-art-architecture-festivals-literature-mp.html:57-224` | Review | Existing SVG, caption and twin present; XML suite passes. GI, festival and visual rendering claims require source review. | No speculative rewrite. |

Baseline measurements: seven source and seven book copies are byte-identical; all seven
have valid document tails, balanced div and section counts, unique IDs and zero forbidden
literal dashes. All 28 source modules pass `history/work/tests/test_history_acceptance.py`;
source and book nodash scans each exit 0. These checks do not establish factual accuracy,
visual fit, complete syllabus coverage, or independent review.

## Source retrieval notes

The two PIB articles, both Britannica biographies and the Times of India article were
read via the web page fetcher. The St Andrews MacTutor result stated a 575 CE date in a
search excerpt, but direct page fetch failed; it is not relied on as a directly read
source. Britannica's two biographies disagree on the claimed court membership, as
noted above; chronology rather than its unqualified court assertion drives the caveat.

## Disposition and verification

H07-A01, H11-A01 and H07/H11-A02 are repaired in both source and book copies.
H26-A01 is mitigated by disclosing the source conflict, but the historical year remains
OPEN in QA-19. H13/H25/H27/H28 retain their existing authored content because the
bounded mechanical inspection found no defect to justify a speculative rewrite.

The five frozen regression tests were run before and after changes: four FAIL and one
PASS before, five PASS afterward. The 28 module volume suite, 56 individual topic gates,
and zero-dash checks on all 56 History source/book files pass. All eight SVGs in the
seven targets have matching figures, captions, twins, valid XML and resolved accessible
name IDs; all seven source/book copies are identical. Numeric rectangle tests cannot
prove font fit or page rendering. No browser or print rendering was performed. All
fact and source checks not explicitly listed above remain unverified.
