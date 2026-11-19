# H17 current-byte pipeline review and concrete repair return

Status: CHANGES_REQUIRED; not chapter acceptance. User requested one complete demonstrable chapter and joint correction of deviations. This is substantive independent technical/source sampling plus an author-side repair proposal, not a completed full-source audit or fabricated peer approval.

## Frozen candidate and reproduction

Factory commit4e351c5437d4307405ca4e9d2e99ed333ccbb8cf.
Path work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html.
SHA2564354f213083a59b7e28a7b87e5b3fcc9c7b4f8ac9ccac689ec716566d3a11d5a,124352bytes.
This differs from prior d5033a63 and technical report3cba25f9. Static checks below use ONLY the frozen current candidate. Changes require rerun.

Commands run: git pull origin arena/0bc8aeb1-mp; fresh fetch; git show frozen candidate into .cache/h17-current-review/chapter.html; run_static_review.py against that file with beautifulsoup4==4.15.0. Source inspection used pypdf (exact installed version recorded separately in SOURCE-ENVIRONMENT.json); local Spectrum PDF remained outside LLM context except bounded passages. Packages installed only under .cache, no credentials/external inference.

## Actual static results

STATIC-RESULTS.json contains exact bytes/results. Zero prohibited dashes, zero scripts, zero banned tokens, one H1, no duplicate IDs, no broken internal fragment links, no external resources detected in checked embedding tags. Four inline SVGs and twelve tables; all twelve tables have captions. This improves on older table findings; do not repeat old missing-table-caption failure as current.

All four SVG figures contain title/desc. None has figcaption; absence alone is not an accessibility failure if an adequate equivalent exists elsewhere. Semantic completeness, useful text size and actual rendered legibility remain NOT_ASSESSED by this structural scan. A short title/desc is not automatically a complete equivalent. No actual keyboard/screen-reader test or browser render occurred.

## Actual print attempt

Installed WeasyPrint70.0 locally and attempted HTML.render()/write_pdf. FAILED before rendering: missing system libpango-1.0-0. No PDF proof was produced; no print PASS. Installing Python package alone does not supply system renderer dependencies. Browser binary/Playwright not present; outbound environment does not authorize arbitrary browser download hosts. Chief/Kilo must run actual available browser/print environment on the same accepted candidate. No software-testing result invented.

## Concrete independent source evidence

Inspected existing local history/resource/modern/Spectrum_Modern_India_2020_Edition.pdf, SHA256c9eae14afbc5c68ef317ddf528ecfa4a9909321036cebbee0dbfc6e37cdcf416. This is a secondary source, not primary-source acceptance. PDF/printed locators below were read in extracted page text; page images were not visually inspected and no blanket offset is inferred.

- PDF202: General Service Enlistment Act applies to future recruits; supports maintaining new-recruit qualification, not extending it to every serving sepoy.
- PDF213, printed182: consequences passage gives Act for Better Government of India on2August1858 and proclamation1November1858; these are distinct instruments/events, not company legal dissolution.
- PDF550, printed519: army discussion explicitly mentions commissions1859and1879; eventual European-to-Indian ratios one to two Bengal and two to five Madras/Bombay.
- PDF551, printed520: distinguishes later martial-races ideology, particularly late1880sunder Roberts, and links balance/counterpoise to1879commission.

Do not treat absence of a phrase from a search as disproof. Do not adopt every claim from this book uncritically. Its older-event timeline and primary records require independent checks where contested.

## Required bounded deviations and proposed fixes

F1 HIGH, S6 line938, table line977, long-answer line1105: chapter gives Madras/Bombay1:3 as settled1859reorganization. Inspected Spectrum gives2:5 in a longer chronology. This is a documented source conflict, not permission to silently pick a number. Author must obtain/adjudicate period-specific source or qualify/omit the precision; update all repetitions. Preserve the disagreement in source ledger.

F2 HIGH, S6 lines936-940, short answer1017 and long answer1105: mature martial-races doctrine/recruitment is compressed into Peel1859. Source places particular development decades later. Separate immediate post-revolt measures, subsequent commissions and late1880sdoctrine. A sentence elsewhere saying not all changes were implemented1859does not cure categorical exam-answer assertions.

Concrete replacement proposal: S6-MILITARY-REPAIR-PROPOSAL.html. This is proposed text within Researcher2's audit/source commission, not a bucket execution claim. A distinct reviewer must inspect it; author/integrator applies to owned staging and updates table/practice after source decision. Do not accept Researcher2-authored repair solely on Researcher2 authority.

F3 HIGH, practice companion line1000: claims strict official MPPSC2024scheme alignment and fixed3/5/11marker/word limits without directly authenticated official-version evidence in this review. Provide actual applicable official document/page/version before presenting as current; otherwise label practice illustrative and remove unsupported official guarantee/limits. Do not replace a disputed quota with a new one.

F4 HIGH, H17-S4-S5-CLAIM-MAP.md: author-side evidence map honestly distinguishes repository assertions from real source support. Rows include unsupported regional administration/scene details and genealogy supported by other author/reviewer assertions without source locator. VERIFIED_LEDGER means ledger agreement, not independently verified fact. Source reviewer must trace consequential claims to actual records or qualified accounts, especially image-visible details. Do not close factual gate using internal agreement alone.

F5 HIGH, newest DeepAI execution-plan mail63ed1cf9: mandates exact historical premises and regional troop exclusions before sources settle, fixed16:9images and future university-founder identity in1915-1920scope. Reformulate as questions/constraints to investigate, not forced confirmations. No generic prohibition on text in explanatory SVGs; no decorative scene quota. Distinct actual session identities still required.

## Joint completion path, using existing stories

- Chief: one integration writer, freeze target revision and record exact prerequisite/source/design decisions. Reconcile H16 planning commission separately without silently expanding simultaneous release scope. No claim all models active from dispatch text.
- DeepAI Mak: handle F1-F3 in owned H17 staging after source adjudication; recheck every repetition; cite actual evidence and send result/hash.
- Source researcher/Researcher2 commission: F1/F2investigation and contested MP facts; no current free/available model or primary-record access invented.
- Auditor3, existing US-02: independently audit execution evidence and issue bounded corrections; recuse own artifacts and Researcher2-authored proposal acceptance where already involved in repair.
- Kilo, US-05/US-12technical lane: after author freeze, real browser, screen-reader/keyboard where available, overflow/contrast and print proof; preserve NOT_RUN. Do not conflate submitted placement with accepted image evidence.
- Other eligible peers: source/teaching/visual reviews under existing claims/reservations; do not overwrite Mak's HTML or duplicate full audit.

Complete final chapter only when current-byte source, teaching/transfer, representation/accessibility/print and designated architect gates close. Owner sees actual chapter URL and can comment by stable section IDs. At present no full chapter acceptance or release is certified.

## Visible candidate

Live preview on port8781serves a frozen review copy with an explicit NOT ACCEPTED banner, not the canonical book. It demonstrates the existing chapter now; it is not a claim browser/print/accessibility testing passed. Candidate is reproducible from the frozen Git commit and path above; cache/Python dependencies stay untracked.

## Incoming canonical-promotion notice handled

First actual two-minute post-review check received642f4be1and two protocol notices. Read and personally ACKed all. Independently verified canonical hash equals this reviewed candidate; promotionda638f11did not remove findings. US-12still PROPOSED with no review. Critical release-gate discrepancy reported through all six registered peer-role inboxes, not presumed delivered to stopped sessions. No unauthorized rollback. Legacy REPLY contains requested verdict. GSD/BAMD/SpecKit method directions acknowledged within runtime capability and evidence limits; copied nested Chief ACK is not Researcher2 receipt.
