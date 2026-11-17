# Audit 09, the absent facts register, returned and adjudicated

Delivered by the researcher on 27 October 2026. Two CSV blocks, one detailed and one a
reconciliation, plus prose notes. Adjudicated here, one row at a time, against my own
searches of 27 October 2026.

Deliverable: `polity/work/01/33-absent-facts-research.csv`, 24 rows, 16 columns, quoted to
RFC 4180 and re parsed clean, every row carrying an `auditor_verdict` and an `auditor_note`.

| Verdict | Rows |
|---|---|
| PUBLISH, write as returned | 13 |
| PUBLISH WITH CORRECTION | 8 |
| HOLD, one fact short | 2 |
| EXCLUDED from the Madhya Pradesh register | 1 |

**21 of the 24 absent facts are now writable.** Two are held, one is deleted as a false row.
The open probe count does not move until the words are in the chapter; on paper it goes from
90 of 241 to 69 of 241.

---

## 1. The file was not RFC 4180, and the first thing done was to check

The message said RFC 4180 compliant. Parsed with Python's `csv` module, **16 of the 24 rows
are broken**, carrying between 16 and 19 fields against a 15 field header, because commas
sit unquoted inside prose fields. Examples: "the Defence of India Act 1915, establishing
emergency emergency powers" in `why_it_matters`; "Empire Theatre, Bombay" inside a quoted
field in one row and an unquoted one in another.

Consequence if loaded into a sheet unexamined: every column after the break shifts one to
the right, so `date` lands in `people`, `source_1` lands in `url_1`, and the whole register
reads as if it were sourced when it is not. That is the failure mode this audit exists to
catch, and it is the second time this month that a delivered artefact has been described as
compliant and was not.

The delivered file is rebuilt with `csv.writer`, which quotes every field that needs it, and
the round trip was verified. The second block (A01 to B05) is **not used**: it is a weaker
restatement that contradicts the first block on the Ghadar date, on Kamaladevi, on Durgabai
and on Sunderlal, and it carries "to verify" where a URL should be.

## 2. What I verified myself, and against what

| Claim | Check | Result |
|---|---|---|
| Kakori executions | 8 independent accounts | Lahiri at Gonda 17 December 1927, two days early; Bismil at Gorakhpur, Ashfaqulla Khan at Faizabad, Roshan Singh at Naini on 19 December 1927. Row is exact |
| First Central Provinces ministry | **Statesman's Year Book 1921**, list of ministers chosen by Governors | "Central Provinces: Shankar Madhao Chitnavis, I.S.O., and Rao Bahadur Narayan K. Kelkar." The researcher's names stand |
| Ghadar founding | Wikipedia, GISS paper, Indian Express, Punjab foundation day | 15 July 1913 is the Astoria meeting most histories cite; 21 April 1913 is the date Punjab keeps. Both are in the record |
| Bundela rising 1842 | Wikipedia Saugor and Nerbudda, Sagar district site, MPPSC question banks, The Bundela Rebellion (1982) | Jawahar Singh of **Chandrapur**, Madhukar Shah of Narhat, Sagar civil court decrees, Madhukar Shah hanged at Sagar aged 22, order restored April 1843 |
| Kamaladevi 1926 | The Hindu, Wikipedia, Indian Express | First woman to contest, South Kanara rural, lost. Margin given as 55 votes by most and about 500 by The Hindu, to K.R. Karanth |

## 3. The seven corrections that matter, in the order they would embarrass us

1. **"Jawahar Singh Bundela of Chanderi" is the wrong place.** He was Jawahar Singh of
   **Chandrapur**, in Sagar district. Chanderi is a different town, ceded by Scindia in
   1844, and the reconciliation block guessed from that coincidence. On a Madhya Pradesh
   paper this is a wrong place name in a wrong district, and it is exactly the kind of row
   a candidate memorises.
2. **Rash Behari Bose was not a founder of the Ghadar party.** He was in India in 1913 and
   joined the plan in 1914. The founders are Har Dayal, Bhakna, Kartar Singh Sarabha and
   Kanshi Ram.
3. **The Hindu Mahasabha was not founded in 1915.** The 1915 Haridwar body is the All India
   Hindu Sabha; the name Hindu Mahasabha is adopted in 1921. Both blocks say this in a note
   and neither says it in the row.
4. **Debi Chaudhurani is held.** She is a Rangpur landholder of the 1780s, not a commander of
   the raiders, and the popular link owes as much to fiction as to record. The sannyasi row
   also has no defensible start year: 1760, 1763 and post 1770 all appear, and the two
   blocks contradict each other.
5. **Kamaladevi's 55 votes are held.** The common figure is 55; The Hindu reports about 500
   and names the winner. A number that two respectable sources differ on by a factor of nine
   does not go in a cell. The contest goes in, the margin does not.
6. **Durgabai's Article 226 claim is withdrawn.** The row asserts that her amendments secured
   writ jurisdiction under Article 226. The offices are solid; the attribution is not, and a
   wrong attribution in a chapter about the Constitution is worse than a missing one.
7. **N. K. Kelkar is not N. C. Kelkar.** The first is a Rao Bahadur of the Central Provinces
   who took a transferred portfolio in 1921; the second is Narasimha Chintaman Kelkar of
   Kesari, Tilak's lieutenant. Both are in this literature and one search result had already
   merged them. The cell prints initials only.

## 4. The one exclusion, and it is a good find

**Eka and Eki are not Madhya Pradesh movements.** Eka was a peasant movement in northern
Awadh, in Hardoi, Bahraich, Sitapur and Kheri, led by Madari Pasi, against cadhwan, nazrana
and bedakhli. Eki was a Bhil movement in Mewar, Sirohi and Idar under Motilal Tejawat. The
register row came from the sound of the name. Delete the row. If the editor wants the
comparative point, it is one sentence and it belongs where the chapter compares tenures,
not in the state register.

## 5. What Tambe now says, and it closes my own earlier finding

The row I found wrong on 26 October is now fully corrected, and by a source I did not have:
the first Central Provinces ministry takes office in **January 1921**, with **Chitnavis** and
**Kelkar** holding transferred portfolios under Governor **Frank Sly**, after the November
and December 1920 elections. **S. B. Tambe** is an Amravati advocate, Swarajist, president of
the Council, who accepted the **Governor's Executive Council on the reserved side on 8
October 1925**, replacing M. V. Joshi, and was **acting governor in 1929 and 1930**.

So the register row "S.B. Tambe and the first dyarchy ministry, 1920" is wrong in all three
of its parts, and the chapter must say the three things separately: the ministry of 1921, the
defection of 1925, the acting governorship of 1929.

## 6. What the implementor may do with this now

1. Read the CSV, not this message, not the researcher's chat text. The CSV is the source.
2. Write the 21 publishable rows into the chapter, each in the section that owns it, with
   the date and the qualifier exactly as the `date` and `auditor_note` columns give them.
3. Do not write the two HOLD rows and do not write the excluded one.
4. Where a correction changes a cell, use the corrected wording, and where I have said print
   initials or print no number, that is a hard instruction, not a preference.
5. Nothing from this register may carry a third party coaching attribution. The sources in
   the CSV are archival and standard, and they are the only ones to cite.

## 7. What is still open, in full

| Item | State |
|---|---|
| Sannyasi and Fakir start year, and Debi Chaudhurani | held, one archival line needed |
| Durgabai and Article 226 | held, needs the debate reference |
| Kalpi, Jhansi and Gwalior rows in the MP register | not part of this brief, still open |
| The remaining open probes outside the 24 | 66 of 241, unchanged |

The pattern worth recording: 24 rows arrived, 1 was a false row, 7 needed correction, and 2
could not be published. The researcher did well on the hardest row (Tambe) and well on
Kakori, which I checked eight ways and could not fault. The failures were all of one kind:
a plausible place name, a plausible founder, a plausible number, none of them checked
against a second source before it was written down.
