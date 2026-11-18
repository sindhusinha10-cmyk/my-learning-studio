# H16-RV-S2-RETEST-2: independent second retest of the S2 repair (Dutch and English entry)

Reviewer id: H16-RV-S2-02. Independent retest reviewer, second round on station S2. I did not author the manuscript, did not perform either repair, and edited nothing. I report to the CTO.
Independence: different family from the authoring and repair lanes, the SAME family as the prior S2 reviewers (H16-AUD-S2-01, H16-RV-S2-01). This is family-level nominal independence only. Rubber-stamping risk toward my predecessors is real and was an explicit target: every count, quote and hash below is my own tool output, and I did break with the record on one point the repair, the first retest and the CTO's parse all missed (section 3, the stale qualifier count).

## 1. Method, measurements, timestamp

- Artifact: work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md
- sha256 measured by me with sha256sum: 16570a499568385a40b05316dc5d50677705aafcec39a2499a3a609403314f99
- Byte count: 22561 bytes (wc -c). Both MATCH the CTO's stated figures.
- Timestamp: run 2026-11-18T16:52Z to 17:02Z UTC, from date -u in the repo shell.
- Inputs read in full: H16-RV-S2-RETEST.md (first retest), S2-REPAIR-LOG-2.md (second repair), the manuscript.
- Tooling: my own python parser (written to the session temp dir, not the repo) for the Status column, string-replacement reversibility test, pypdf extract_text for page reads. No OCR, no network, no model calls, no git state changes, no credential files. I wrote exactly one file: this audit.
- Pages I opened myself as extracted text, for this retest: Spectrum 2020 PDF 69; Krishna Reddy PDF 1444; Krishna Reddy PDF 1445; Tamil Nadu Board Class 12 PDF 6 (whole-page scan for word presence). Everything not on this list is NOT_CHECKED by me; where an unopened page's text is quoted, I say so.

## 2. My own Status-column counts

I classified each row independently: my classifier takes the text before the first ';' OR ':' (a deliberate difference from the repair log's ';' split, to test whether row 34's colon form and row 36's new clause were being handled honestly), then maps by prefix. Raw output of my parse (code appended in section 8):

| Category (label as written in Status) | My count | My rows |
| --- | --- | --- |
| "Stated as supported" (incl. qualified) | 37 | 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 25, 26, 27, 29, 30, 31, 32, 33, 35, 36, 38, 39, 40, 41, 42, 43, 44 |
| "Source conflict" | 3 | 12, 24, 37 |
| "Partial" | 2 | 18, 34 |
| Gloss labels ("Gloss in the textbook" / "Standard usage gloss") | 2 | 28, 47 |
| "Inference" ("Inference from claims ...") | 3 | 5, 45, 46 |
| Total | 47 | contiguous 1..47, all rows 6 cells, all Status cells non-empty |
| Empty PDF-page cells | 4 | 5, 45, 46, 47 |
| Rows carrying a locator | 43 | |

Comparison with the second repair's claimed figures:

| Figure | Repair claim | My measurement | Match |
| --- | --- | --- | --- |
| Stated as supported | 37 | 37 | YES |
| Source conflict (12, 24, 37) | 3 | 3, same rows | YES |
| Partial (18, 34) | 2 | 2, same rows | YES |
| Gloss (28, 47) | 2 | 2, same rows | YES |
| Inference (5, 45, 46) | 3 | 3, same rows | YES |
| Total rows | 47 | 47 | YES |
| Empty PDF-page cells (5, 45, 46, 47) | 4 | 4, same rows | YES |
| Rows with locator | 43 | 43 | YES |
| Supported rows with an extra clause after the label | 4 (rows 2, 33, 41, 42) | 5 (rows 2, 33, 36, 41, 42) | NO |

## 3. Item 6, the tally: verdict STILL_OPEN (narrow, one stale sub-count)

The headline is now honest. Testing each of the brief's five questions against the current tally paragraph:

1. Does every number in the tally sentence match the table? NO, one does not. The paragraph states: "Four of the 37 supported rows add an extra clause after the label (rows 2, 33, 41 and 42)." Row 36's Status cell now reads "Stated as supported, with the 1698 acquisition also in Krishna Reddy (PDF 1445), which names the three villages Sutanuti, Kalikata and Govindpur" - that is an extra clause after the label, in exactly the same comma form as rows 33, 41 and 42. My parse: the supported rows carrying an extra clause are 2, 33, 36, 41, 42. Five, not four. The original defect ("40 supported", unreachable from the Status column) is fixed, but the tally paragraph still contains one count that contradicts the table two lines below it, and it contradicts the paragraph's own promise that it "cannot disagree with the table again." Cause: the repair wrote "Four" from its pre-edit state (where 4 was true; my reconstruction of the pre-repair file confirms exactly rows 2, 33, 41, 42), then the same session's edit 5c-1 added a clause to row 36 and nobody re-checked the qualifier sentence. The repair log's own note that trailing clauses "cannot move a row between buckets" is true for the six bucket figures and is exactly why its post-edit re-parse missed this.
2. Are the categories named the way the Status column names them? YES. "Stated as supported", "Source conflict", "Partial", "Gloss in the textbook" (row 28), "Standard usage gloss" (row 47), and "Inference" (rows 5, 45, 46 write "Inference from claims X and Y"; the tally's "Inference" is their first word and the paragraph states the first-label rule explicitly). No invented category names.
3. Is the bucketing choice stated explicitly? YES. "each row classed by the first label written in its Status cell" and "The PDF-page column is counted separately and is not used to sort any row into a bucket".
4. Does it say whether the two gloss rows count as supported, and is that consistent with their labels? YES. "the two gloss rows are counted together in one gloss bucket and neither is counted as supported, even though row 28 carries a PDF page and row 47 does not". That is consistent with both labels, symmetric, and fixes the exact inconsistency the first retest flagged.
5. Any other sentence in the manuscript stating a count that does not match the table? I grepped every count-shaped claim. The old strings "40 supported", "seven of which", "40 + 3 + 4" all occur 0 times. The bucket figures (37, 3, 2, 2, 3, sum 47, 4 empty, 43 with locator) all match my parse. The only remaining mismatch is the "Four of the 37" clause above.

ITEM 6 VERDICT: STILL_OPEN, in its narrowest form yet. The six-figure distribution is CLOSED (verified mine, matches the table by my own parse); the tally paragraph fails acceptance only on the stale qualifier count. One-line minimum fix: "Four of the 37 supported rows add an extra clause after the label (rows 2, 33, 41 and 42)" becomes "Five of the 37 supported rows add an extra clause after the label (rows 2, 33, 36, 41 and 42)."

## 4. Item 5, Surat 1613 and the dropped sub-clauses

### 5a. Mechanism line presents the disagreement. Verdict: CLOSED.

- I opened Spectrum 2020 PDF 69. Verbatim: "In 1612 that Captain Thomas Best defeated the Portuguese in the sea off Surat; an impressed Jahangir granted permission to the English in early 1613 to establish a factory at Surat under Thomas Aldworth." I checked programmatically: the word "farman" does not occur anywhere on PDF 69. Permission, yes; farman, no.
- I opened Krishna Reddy PDF 1444. Verbatim: "a farman was issued by Jahangir permitting the English to erect a factory at Surat (1613)". Exact substring confirmed by code.
- The manuscript's mechanism line, present verbatim with one occurrence: "The Company collected them: Surat in 1613, which Spectrum records as a permission (PDF page 69) and Krishna Reddy as a farman issued to permit a factory (PDF page 1444);" Both words, both pages, framed as what each source records. That is a disagreement, not a fact.

### 5b. "Where candidates go wrong" no longer asserts the farman as fact. Verdict: CLOSED.

- Current sentence, quoted from the file: "**1612 as the year the English got Surat, or got territory.** 1612 is a naval win off the coast, and 1613 is the grant of permission to build a factory, which Spectrum records as a permission (PDF page 69) and Krishna Reddy as a farman (PDF page 1444); the word is disputed between those two pages, so neither is asserted here as fact."
- The old assertive string "is a farman permitting a factory" occurs 0 times in the file. The word "disputed" is attributed to the two named pages; neither wording is asserted as fact. The bullet's teaching point (1612 is not the acquisition year) is preserved.
- I also checked TNB PDF 6, which uses "firman" for 1613 ("in 1613, Jahangir issued the firman permitting the East India Company to establish its first trading post at Surat"). It is a third witness the bullet does not cite; the repair recorded that abstention and its reason (a new table row would be needed). Defensible, and nothing in the bullet contradicts the page.

### 5c. The two dropped sub-clauses. Verdict: CLOSED for both.

5c-1, Krishna Reddy 1445 on the 1698 zamindari:
- I opened Krishna Reddy PDF 1445. Verbatim: "In 1690 a factory was established at Sutanuti by Job Charnock and the zamindari of the three villages of Sutanuti, Kalikata and Govindpur was acquired by the British (1698)." The log's quotation of the page matches exactly.
- Prose now reads: "In 1698 came permission to buy the zamindari of Sutanuti, Gobindapur and Kalikata for Rs 1,200 (PDF page 71); Krishna Reddy records the same acquisition of the zamindari of the three villages in 1698 (PDF page 1445)." Accurate against the page; the Rs 1,200 stays Spectrum's.
- Row 36 now carries: Source "Spectrum 2020; Krishna Reddy", PDF page "71; 1445", Status "Stated as supported, with the 1698 acquisition also in Krishna Reddy (PDF 1445), which names the three villages Sutanuti, Kalikata and Govindpur". The village naming matches the page word for word. Prose and table agree. (Note: this same edit is what broke the tally's qualifier count, section 3.)
- The untouched neighbouring sentence "Krishna Reddy alone names Aurangzeb as the issuer of the 1691 farman (PDF page 1445)" is consistent with p1445, which contains "The farman of 1691 granted by Aurangzeb" (confirmed in my extraction). One page carrying two claims is fine; neither contradicts the other.

5c-2, Tamil Nadu Board PDF 6 on the 1690 purchase:
- I opened TNB PDF 6 and scanned the WHOLE page. Verbatim: "By the year 1690, Job Charnock, the agent of the East India Company purchased three villages namely, Sutanuti, Govindpur and Kalikatta, which, in course of time, grew into the city of Calcutta."
- The word "zamindari" occurs 0 times on that page (programmatic whole-page check; "jagir" also absent). The false attribution is therefore factually gone.
- Prose now reads: "The Tamil Nadu textbook puts the purchase of the three villages, which it names Sutanuti, Govindpur and Kalikatta, in 1690, and does not use the word zamindari for it (PDF page 6); both Spectrum editions say 1698, and I follow them." The three village names match the page's spellings exactly. The old string "zamindari purchase to 1690" occurs 0 times.
- Row 37 unchanged and still honest: "Source conflict against claims 32, 33 and 36; not followed".

## 5. New-damage findings

- Reversibility test: PASSES in substance. I took the current file, replaced each of the five changed blocks (the tally paragraph tail; the 5b bullet sentence; the 5c-1 prose sentence; the 5c-2 prose sentence; row 36's cells) with the repair log's Before texts, and hashed: 1346424a260241e0bb6ef113501546ac2484d17215e3c40528299e5598514f04, 21432 bytes. Exact MATCH to the first retest's recorded hash and byte count. Caveat: the log records Before/After for four blocks but not the row 36 cell as a literal string; reversing only the four logged blocks gives c32d809c..., not the old hash. Replacing row 36 with the minimal inference (Source "Spectrum 2020", page "71", printed "40", Status the bare "Stated as supported") is what closes the gap; the exact-match result retroactively validates that inference. Verdict on the claim: confirmed, with a standing documentation nit for the repair lane (log the row 36 Before as a literal string, as the first retest already asked of log 1).
- Teaching sections, retrieval questions, "what this station deliberately does not claim" list: PROVABLY UNTOUCHED. Because the reverse reconstruction reproduces 1346424a byte for byte, every byte outside the five blocks is identical to the file the first retest verified as intact. This is now a proof, not an observation. The only intentional touch inside a teaching section is the 5b bullet, which the retest required.
- New unsupported claims, numbers or quotations: none, other than the stale "Four of the 37" count (section 3). Every new quotation that I could check against an opened page matched verbatim: KR 1445 (both the zamindari sentence and the 1691 farman mention), TNB 6 (village names, year, absence of zamindari), Spectrum 69 (permission wording, absence of farman), KR 1444 (farman sentence). No new locator appears anywhere that was not already in the table or is opened by the lanes before; the tally's row lists all match my parse except the qualifier list.
- Prose quality: still teaching. The additions are two short attributed clauses and one rewritten tally paragraph. No pile-up of hedges; the station still states firm positions (grants are not sovereignty, 1612 bought nothing, the Dutch left by bargain, "I follow them" on 1690 vs 1698). Readable.
- Regression check against items 1, 2, 3, 4, 7 closed by the first retest: the reversibility proof confines this session's changes to the five blocks, none of which touches those fixes. No regression detected.

## 6. Invariants

- U+2014 (em dash) count: 0. U+2013 (en dash) count: 0. PASS.
- Non-ASCII characters of any kind: 0. PASS. No non-ASCII introduced.
- Claim table: 47 numbered rows, contiguous 1..47, every row exactly 6 cells, every Status cell non-empty (a verdict on every row). PASS.

## 7. Overall verdict

CHANGES_STILL_REQUIRED.

Item 5 is fully closed on my own page reads (5a CLOSED, 5b CLOSED, 5c CLOSED). The tally's six-figure distribution is closed and verified by three independent parses. The single remaining defect in the manuscript is inside the tally paragraph itself: the qualifier count says four rows (2, 33, 41, 42) when the table now shows five (2, 33, 36, 41, 42), because this repair's own row 36 edit invalidated this repair's own tally sentence. Minimum fix: one clause. I expect ACCEPT_REPAIR on a third-pass check that changes nothing else; if the fixer touches anything beyond that clause and this log entry, the reversibility proof makes drift trivially detectable.

## 8. Limits

- I opened 4 pages personally (Spectrum 69, KR 1444, KR 1445, TNB 6). All other locators are NOT_CHECKED by me; their integrity rests on the first retest's reads and the original review's 43-of-43 reads, and the reversibility proof shows this session could not have damaged them.
- The row 36 Before string is my inference, not a logged fact; the exact hash match makes it the unique consistent inference, but a third party repeating this test must use it too, so the repair log should record it.
- "Extra clause" in the tally sentence has no formal definition in the manuscript; I read it as any supported Status cell with text after the label, which is how rows 2, 33, 41, 42 plainly are. Under any narrower reading (say, semicolon-only), the tally's "four" is still wrong in a different way (one row), so the sentence is defective whichever way it is read.
- Same model family as the prior S2 reviewers: independence is family-level and nominal. Mitigation: my parser differs from the log's classifier, all figures were re-derived from the file, all four pages re-opened, and I disagree with both the repair's self-assessment and the first retest's framing on one live point (the tally is not fully closed), so this is not a rubber stamp in either direction.
- Out of scope, as briefed: no syllabus-spec check, no HTML/visual check, no scholarship comparison beyond the cited pages, no verification of earlier lanes' session claims, no editing of anything.

## Appendix: the parse I ran (code)

Run from the repo root; also saved to the session temp dir, not the repo.

```
python - <<'PY'
import hashlib, re
from collections import Counter, defaultdict
p = "work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md"
raw = open(p, "rb").read()
t = raw.decode("utf-8")
print("sha256:", hashlib.sha256(raw).hexdigest(), "bytes:", len(raw))
print("emdash", t.count("\u2014"), "endash", t.count("\u2013"),
      "non-ascii", sum(1 for ch in t if ord(ch) > 127))
rows = []
for ln in t.split("\n"):
    m = re.match(r"^\|\s*(\d+)\s*\|", ln.strip())
    if m:
        rows.append((int(m.group(1)), [c.strip() for c in ln.strip().strip("|").split("|")]))
print("rows", len(rows), "contiguous", [n for n,_ in rows] == list(range(1,48)),
      "all 6 cells", all(len(c) == 6 for _,c in rows),
      "empty status", [n for n,c in rows if not c[5]])
def cat(st):                      # first label: split on ';' or ':'
    fl = re.split(r"[;:]", st, 1)[0].strip()
    for pre, name in (("Stated as supported","supported"), ("Source conflict","conflict"),
                      ("Partial","partial"), ("Gloss","gloss"),
                      ("Standard usage gloss","gloss"), ("Inference","inference")):
        if fl.startswith(pre): return name
    return "UNCATEGORIZED"
cnt = Counter(); by = defaultdict(list)
for n, c in rows:
    k = cat(c[5]); cnt[k] += 1; by[k].append(n)
for k in cnt: print(k, cnt[k], by[k])
print("sum", sum(cnt.values()))
print("empty PDF-page rows", [n for n,c in rows if c[3] == ""],
      "| with locator", sum(1 for _,c in rows if c[3] != ""))
print("supported rows with extra clause",
      [n for n,c in rows if c[5].startswith("Stated as supported") and c[5] != "Stated as supported"])
PY
```
