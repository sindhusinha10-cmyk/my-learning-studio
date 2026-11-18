# S2-REPAIR-LOG-3: third repair of station S2 (Dutch and English entry), one-clause tally fix

Repair lane: H16-AU-S2-04. I report to the CTO. One clause, one file edited, one log written.
Scope check performed before starting: the CTO's stated hash and byte count both matched my own measurement, so I proceeded.

## 1. File and measurements

- File edited, and the only file edited: work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md
- sha256 BEFORE, measured by me with sha256sum: 16570a499568385a40b05316dc5d50677705aafcec39a2499a3a609403314f99
- Bytes BEFORE, measured by me with wc -c: 22561
- sha256 AFTER, measured by me with sha256sum: 54c06f444d18c418fa6e59a4287ae72726a303b08c34f00547daa844b81a5170
- Bytes AFTER, measured by me with wc -c: 22565
- Byte delta: plus 4 bytes.

These match the CTO's brief exactly on the before side.

## 2. The sentence: before and after

Before, verbatim, from the tally paragraph at manuscript line 65:

"Four of the 37 supported rows add an extra clause after the label (rows 2, 33, 41 and 42)."

After, verbatim, in place:

"Five of the 37 supported rows add an extra clause after the label (rows 2, 33, 36, 41 and 42)."

The two words changed are the count word (Four to Five, same length, so zero bytes) and the row list (insertion of "36, ", four bytes). The sentence terminator, the surrounding sentence boundary and every neighbouring character are byte-identical.

I took repair option (a) from the brief: change the count to five and add row 36 to the list. I did not take option (b), because on inspection row 36's trailing text is the same kind of qualifier as rows 33, 41 and 42: it sits after the label in comma form, and its function is to record an extra evidentiary qualifier rather than to change the row's bucket. Choosing (b) would have required me to conclude row 36 is a different kind, and I did not so conclude.

## 3. Why the count was wrong

The sentence is a mechanical tally of the Status column, and it is stale rather than invented. Before this station's previous repair, exactly four supported rows carried trailing text (rows 2, 33, 41 and 42), so "Four" was true when it was written. That same repair then added the 1698 Krishna Reddy clause to row 36's Status cell (repair log 2, item 5c-1), which made five. Nobody re-ran the qualifier sentence, because trailing clauses cannot move a row between buckets; that is exactly why the six bucket figures stayed correct while this one sentence went stale. The second independent retest caught it (H16-RV-S2-RETEST-2.md, section 3).

## 4. My own inspection of the five rows

I parsed all 47 rows out of the manuscript and printed every supported Status cell. The rows below are the only supported rows whose Status cell is longer than the bare label "Stated as supported":

| Row | Status cell as written | Form after the label |
| --- | --- | --- |
| 2 | "Stated as supported; PDF 66 carries all four powers, PDF 88 lists three of the four only (wage wars, make treaty, build forts, with no territorial power)" | semicolon, then a clause with finite verbs |
| 33 | "Stated as supported, identical text in both editions" | comma, then a qualifier |
| 36 | "Stated as supported, with the 1698 acquisition also in Krishna Reddy (PDF 1445), which names the three villages Sutanuti, Kalikata and Govindpur" | comma, then a qualifier with a relative clause |
| 41 | "Stated as supported, with the dated claim carried by more than PDF 69: PDF 88 gives the substance only and no year for either 1662 or 1668; the 1662 dowry is at PDF 69 and Udaan, and the 1668 transfer at ten pounds is at PDF 69 and Krishna Reddy" | comma, then a long qualifier |
| 42 | "Stated as supported, more than one witness: named in Udaan and also in Spectrum; the 2020 edition (PDF 72) and the Ahir edition (PDF 75) are one book twice, so they count as one witness, not as two" | comma, then a qualifier |

Result of the inspection: the supported rows carrying trailing text are exactly 2, 33, 36, 41 and 42, and no other supported row does. I agree with the retester's set. Rows 1, 3, 4, 6 to 11, 13 to 17, 19 to 23, 25 to 27, 29 to 32, 35, 38 to 40, 43 and 44 carry the bare label with nothing after it.

One honest qualification, since "extra clause" is undefined in the manuscript and the retester flagged that. I measured the set under four mechanical readings of "after the label":

- any non-empty text after the label: rows 2, 33, 36, 41, 42 (five, the reading I used and the one the sentence plainly intends)
- a comma immediately after the label: rows 33, 36, 41, 42 (four)
- a semicolon after the label: rows 2, 41, 42 (three)
- a colon after the label: rows 41, 42 (two)

So the old sentence was wrong under the broad reading and, in a different way, under the semicolon-only reading; and its old row list happened to name exactly the four comma-form rows plus row 2 while omitting row 36, so the number and the list never described the same set. The corrected sentence is internally consistent: five rows counted, five rows listed, both under the broad reading that the sentence's own wording supports. I made no other change to the sentence and added no definition of "extra clause", since adding one would have been new content outside the brief.

## 5. My Status re-parse (all other tally numbers)

Re-parsed in code: first label of each Status cell, split on the first semicolon or colon, then mapped by prefix.

| Bucket | My count | My rows |
| --- | --- | --- |
| "Stated as supported" | 37 | 1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 25, 26, 27, 29, 30, 31, 32, 33, 35, 36, 38, 39, 40, 41, 42, 43, 44 |
| "Source conflict" | 3 | 12, 24, 37 |
| "Partial" | 2 | 18, 34 |
| Gloss labels | 2 | 28, 47 |
| "Inference" | 3 | 5, 45, 46 |
| Total | 47 | contiguous 1 to 47 |

Every other claim in the tally paragraph, checked against that parse:

| Claim in the tally paragraph | Result |
| --- | --- |
| 47 rows in total | TRUE (47) |
| 37 rows labelled "Stated as supported" | TRUE (37) |
| 3 "Source conflict", rows 12, 24 and 37 | TRUE (same three rows) |
| 2 "Partial", rows 18 and 34 | TRUE (same two rows) |
| 2 gloss rows, row 28 and row 47 | TRUE (same two rows) |
| 3 "Inference", rows 5, 45 and 46 | TRUE (same three rows) |
| 37 + 3 + 2 + 2 + 3 = 47 | TRUE |
| PDF-page column empty in 4 rows, 5, 45, 46 and 47 | TRUE (same four rows) |
| 43 rows carry a locator | TRUE (43) |

I changed none of these, and I found no other false number anywhere in the tally paragraph or elsewhere in the manuscript. The category names in the tally still match the way the Status column names them, and the bucketing sentence about the two gloss rows is still consistent with both gloss labels.

## 6. Invariants after the edit

- U+2014 (em dash) count: 0. U+2013 (en dash) count: 0. ASCII hyphens only. PASS.
- Non-ASCII characters of any kind: 0. PASS.
- Table structure: 47 numbered rows, contiguous 1 to 47, every row exactly 6 cells, every Status cell non-empty. PASS.

## 7. Scope statement

This change touches one sentence. Nothing else in the manuscript changed, and the file's byte delta of plus 4 bytes equals the length of that edit exactly: "36, " is four ASCII bytes and the count word substitution is byte-neutral because "Four" and "Five" are both four characters.

I proved this rather than asserting it. I took the after file, replaced the corrected sentence with the before text, and hashed the result: 16570a499568385a40b05316dc5d50677705aafcec39a2499a3a609403314f99 at 22561 bytes, an exact match to the recorded before-state. Since that reconstruction is byte-identical to the verified previous file, no byte outside the sentence could have moved: no table row, no teaching section, no retrieval question and no sentence of the "what this station deliberately does not claim" list was touched.

I wrote exactly one additional file: this log. No network, no model calls, no credential files, no git state changes.

I have not reviewed my own work and I do not declare the station accepted. That remains for an independent retest.
