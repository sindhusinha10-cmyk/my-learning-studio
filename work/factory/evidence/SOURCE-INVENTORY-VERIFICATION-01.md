# SOURCE-INVENTORY-VERIFICATION-01

Date: 2026-11-26 (IST)
Issued by: deepai-legion work subroute W2 (identity pending Chief1 confirmation)
Status: PREPARED_FOR_R1_R2_VALIDATION. Not accepted.
Target record: `work/factory/evidence/MODERN-HISTORY-SOURCE-INSPECTION-01.json`

## 1. Why this check exists

Every downstream Modern History worker relies on that JSON: it decides which books are text extractable, which need OCR and which are written off. If its labels are wrong, the schedule built on it is wrong, and a worker will be sent to extract text that is not there.

I recomputed the mechanical fields for all 25 entries and re-derived the readability label on a five-point sample for the 13 entries labelled `TEXT_EXTRACTABLE`. This report records what matched, what did not, and what remains untested.

## 2. Mechanical check: 24 of 25 entries are exact

For each entry I recomputed the file size, the SHA-256 of the whole file and the page count from `pypdf`.

- 24 entries match the record exactly on all three fields.
- 1 entry cannot be opened: `Vision_2021_Modern_History.pdf`.
- No file is missing from `history/resource/modern/`.

So the record is accurate about which bytes it is describing. The defects below are in classification, not in bookkeeping.

## 3. Defect 1: `Vision_2021_Modern_History.pdf` is encrypted, not unreadable

The record labels it `UNREADABLE_ERROR` with the message `File has not been decrypted`. That message is the clue, and the record does not follow it.

I decoded the encryption dictionary: `/Filter /Standard`, `/V 4`, `/R 4`, `/Length 128`, `/CFM /AESV2`, with a stream filter on the document. This is standard PDF AES-128 encryption with a document-open password. `PdfReader` reports `is_encrypted True`, and `decrypt("")` returns 0, so no empty password is accepted.

What this means:

- No OCR pass, no different parser and no retry will open this file. It needs the password or a fresh unencrypted copy.
- The record has no `pages` and no `samples` for this entry, so nothing about its content is known. The inventory is honest about that much.
- The label should read `ENCRYPTED_REQUIRES_PASSWORD`, because `UNREADABLE_ERROR` invites a retry that cannot succeed.

Action is an Owner or Chief decision: obtain the password, obtain a new copy, or drop the book from scope with that drop recorded.

## 4. Defect 2: `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf` is labelled text extractable and is not

The record labels it `TEXT_EXTRACTABLE`. Its own four samples are the contradiction: every one contains 73 characters, all of them the string `Join Our Telegram Channel https://t.me/UPSCMaterials For Instant Updates`.

I sampled eleven pages spread across all 616 (pages 1, 20, 60, 120, 200, 300, 400, 500, 560, 600, 616). Every one returned 74 characters, and after removing the watermark string and the URL, 19 characters remained, which is the tail `For Instant Updates`.

The text layer of this file contains the watermark and nothing else. It is not a text-extractable book. It is a scanned book with a synthetic watermark text layer laid over the images.

The `MH-01-02` boundary document had already recorded the suspicion for page index 230 but kept the JSON label. The suspicion is confirmed here across the whole book. The label should read `SCAN_OR_WATERMARK_OCR_NEEDED`.

Why it matters beyond one book: Grover is the second-largest reference in the corpus at 616 pages. Any plan that treats it as a text source will produce an empty extraction, and an empty extraction can look like a parser bug rather than a wrong label.

## 5. The other eleven text-extractable entries hold up

I sampled each at first page, one quarter, one half, three quarters and last page, and counted Latin words after removing repeated header and watermark strings.

| Entry | Pages | Result |
|---|---|---|
| 13.reformers.pdf | 8 | Real prose on every sample. Holds. |
| 14.TheRevoltof1857.pdf | 7 | Real prose, Arti Chhawari lecture notes. Holds. |
| 2.ModernHistory-syllabus (1).pdf | 15 | Short topic lines, not prose. Correctly text extractable, but it is a syllabus, not a source. |
| 7.ModeratePhase1858-1905.pdf | 11 | Real prose. Holds. |
| Ishita_Banerjee_Dube_History_of_Modern_India.pdf | 481 | About 3,900 characters and 490 words per sample. Holds, best prose density in the corpus. |
| NCERT_Class_12_History_Part3_Modern.pdf | 178 | Mixed and already flagged. Headings read cleanly, body mostly garbled glyphs, and at least one body page returned usable prose. Keep the existing caveat, do not treat any page as safe without reading it. |
| Spectrum_Brief_History_of_Modern_India_Rajiv_Ahir.pdf | 805 | Real prose. Holds. |
| Spectrum_Modern_India_2020_Edition.pdf | 879 | Real prose. Holds. This is the file I mapped separately. |
| Spectrum_Revision_Notes_Ch1_to_Ch38.pdf | 156 | Real text with an AroraIAS header on every page. Holds. |
| Spectrum_Short_Notes.pdf | 83 | Real text with an IASABHIYAN header on every page. Holds. |
| Tamil_Nadu_Board_Class_12_History_Modern.pdf | 203 | Real prose. Holds, with the two-up layout caveat in its own book map. |
| Udaan_Modern_History_2021.pdf | 104 | Body prose reads; the cover extracts as repeated `gid`. Holds for the body. |

## 6. A property the record does not carry: where these files came from

None of the 25 entries has a rights or provenance field.

The files themselves carry the evidence, and it is not a publisher's mark:

- Grover: a Telegram channel watermark on every page.
- Tamil Nadu Board: `Download From : http://www.iasexamportal.com` on every page.
- Spectrum Revision Notes: an AroraIAS header and Telegram link on every page.
- Spectrum Short Notes: an IASABHIYAN header on every page.

These are re-uploads by coaching and aggregator channels, not publisher copies. That does not stop internal inspection, and it does not make the provenance of the file the provenance of the edition.

It does mean two things for the rebuild. A citation must name the edition and page, not the file, because the file may be a re-export with different pagination from the printed edition. And no part of this corpus can be redistributed or uploaded anywhere on the strength of possession, which the repository rules already require but which the record nowhere states.

## 7. What I did not test

- Content accuracy. Nothing here says a book's claims are true.
- OCR quality, because no OCR engine was run.
- Every page of every book. The readability re-check is a five-point sample, and a book can be clean at five points and broken between them. The Grover result is stronger than a sample because eleven evenly spaced pages plus the record's own four samples all agree.
- The 11 entries already labelled `SCAN_OR_WATERMARK_OCR_NEEDED`. I did not re-test them, so I neither confirm nor dispute those labels.

## 8. Proposed corrections (proposals, not accepted changes)

1. `Vision_2021_Modern_History.pdf`: `UNREADABLE_ERROR` to `ENCRYPTED_REQUIRES_PASSWORD`, with the encryption parameters recorded.
2. `B_L_Grover_A_New_Look_at_Modern_Indian_History.pdf`: `TEXT_EXTRACTABLE` to `SCAN_OR_WATERMARK_OCR_NEEDED`.
3. Add `rights_provenance` and `text_layer_note` fields to every entry, even when the value is `unknown` or `watermark_only`.
4. Require any future readability label to quote one sampled page as evidence, so a label cannot contradict its own samples the way the Grover entry does.

## 9. Next action

`deepai-legion` was also asked to map Spectrum and Tamil Nadu. Both maps are published: `BOOK-MAP-SPECTRUM-2020-MODERN.md` at revision 2 and `BOOK-MAP-TAMIL-NADU-CLASS12-MODERN.md` at revision 2.

The same treatment for `Ishita_Banerjee_Dube_History_of_Modern_India.pdf` is the obvious next step, because its samples show the cleanest prose in the corpus. Its C1 map already exists as `BOOK-MAP-BANERJEE-DUBE-MODERN.md` from `5f44ceff` and covers PDF pages 1 to 20 with five chapters, so the work there is an expansion and a check of that map's page ranges, not a new map.

Correction to an earlier draft of this section: it said Banerjee-Dube had no map yet. That was wrong. The file existed and I had not listed the directory before writing. The line is corrected here rather than left standing.
