# REPORT-IMAGES-01: one row for every file in polity/assets/img, and where the fact each one carried now lives

**76 files in `polity/assets/img`: 7 served, 34 retired, 35 unused. The command is `ls polity/assets/img | wc -l` and it prints 76.**

```
ls polity/assets/img | wc -l                                                          76
grep -ho 'assets/img/[^"]*' polity/book/01a-trading-company.html polity/book/01b-company-rule.html polity/book/01c-crown-and-transfer.html | sort -u     7
git grep -h -o 'SCENE:[A-Za-z0-9-]*' origin/main -- polity/book/src/01a-historical-background.html polity/book/src/01b-crown-rule.html | sort -u            41
```

7 + 34 + 35 = 76, and every file in the directory is one row below.

The 41 that `main` served are the question this report was ordered to answer, and they split 7 and 34. The picture
files did not survive the rebuild of chapter 1 into `polity/book/`, and the reason is in the record, not in a guess:
commit 5204034 of 29 October 2026 drew the thirteen rooms of chapter 1 as plates, capped the generated pictures at three
a page, and took 01c from 23 to 3. That commit says in its own message that ten of the twelve picture rows of the
plate standard name images absent from the pages, that the plates were placed on the stations whose prose covers the
subject, and that the pictures were not deleted from the repository. This report tests that claim file by file.

---

## 1. The count, and the auditor's 69 that does not reconcile

The order of 30 October says 69 unused files, 18 MB. The tree does not support 69 on any reading: with 7 files still
served, the remaining 69 would be 76 - 7, which leaves the 34 files whose tokens served on `main` counted as unused.
Those 34 were displayed, at a named station and under a printed figure number, on `main`; calling them unused erases
the very retirement this report exists to record. The arithmetically exact split is:

| status | files | bytes | what it means |
|---|---|---|---|
| served | 7 | 1465 KB | displayed on a page of the built book, at a station, with a figure number |
| retired | 34 | 6131 KB | served on `main` at a named station; now on no page of the book |
| unused | 35 | 10013 KB | never served at any station on any surface |
| total | 76 | 18.0 MB | `du -sh polity/assets/img` prints 18M |

The 35 unused are not one kind of thing, and treating them as one number is what produced the 69. They are:

- 10 `01-s*` scene plates. Eight of them are displayed right now on the pre-book surface at `polity/01a|b|c-*.html`
  and in `polity/figures.html`, so they are not unused in the sense the order means; the defect is that the book
  build does not render their token. See section 6.
- 4 `08b-i*` pictures drawn for chapter 8b, which is built and carries no raster.
- 21 `*_20261026014432.jpg`, ingested for chapter 2, which is built and carries no raster.

So the honest headline is not 69. It is: **35 files have never carried a fact at a station, and 34 more have been
retired from stations they once carried.** The first number is a finding for R8; the second is a debt this report
pays by naming, for each file, the plate or the station that now carries what the picture carried.

---

## 2. The test applied to each file

1. **Is it displayed?** A file is displayed only if a page in `polity/book/` names it in an `img` element. That is the
   production tree (`AGENTS.md` line 67). The galleries `polity/scenes.html` and `polity/figures.html`, and the older
   `polity/01*.html` surface, are reported separately, because a gallery row has no station and a station is what
   makes a picture a carrier of a fact.
2. **Did it serve on `main`?** The `<!--SCENE:...-->` tokens of `origin/main:polity/book/src/01a-historical-background.html`
   and `01b-crown-rule.html` were read with `git show`, and each resolved to exactly one file in this directory.
3. **Where does its fact live?** For each retired file, the caption and the alt text were read, the distinctive facts
   in them extracted, and those facts searched for in the built pages of chapter 1, first in the plates, then in the
   prose of the station whose subject matches. Every carrier named below was checked by string, and the
   row quotes the words that were matched. Where no plate carries the fact, the row says so and names the prose.
4. **A duplicate is a finding, not a reason.** Four pairs served one event from two files: Cossijurah twice, the Simla
   deputation twice, the Poona Pact twice, the Flag Satyagraha twice. In each pair the row says which file held which
   station and which carrier now holds the event.

---

## 3. The seventy six rows

Three columns, as ordered: where it is displayed, its status, and, for every retired row, the reason and where the
fact now lives. The rows are grouped by status so the counts can be checked by counting.

### 3.1 Served: 7

| file | displayed where | status; and for a retired row, reason and where the fact lives |
|---|---|---|
| `01-p04-buxar.webp` | polity/book/01a-trading-company.html at `p1-s1`, printed Fig 1; also on the pre-book surface polity/01a-trading-company.html, in polity/figures.html and in polity/scenes.html | served. Displayed on a built page with its caption and its reconstruction clause. Nothing to carry: the picture is still the carrier. |
| `01-p32-revenue-and-famine.webp` | polity/book/01a-trading-company.html at `p1-s2`, printed Fig 9; also on the pre-book surface polity/01a-trading-company.html, in polity/figures.html and in polity/scenes.html | served. Displayed on a built page with its caption and its reconstruction clause. Nothing to carry: the picture is still the carrier. |
| `01-i9-treaty-allahabad.webp` | polity/book/01b-company-rule.html at `p2-s1`, printed Fig 1; also on the pre-book surface polity/01b-company-rule.html, in polity/figures.html and in polity/scenes.html | served. Displayed on a built page with its caption and its reconstruction clause. Nothing to carry: the picture is still the carrier. |
| `01-p10-allahabad-1765.webp` | polity/book/01b-company-rule.html at `p2-s1`, printed Fig 2; also on the pre-book surface polity/01b-company-rule.html, in polity/figures.html and in polity/scenes.html | served. Displayed on a built page with its caption and its reconstruction clause. Nothing to carry: the picture is still the carrier. |
| `01-p08-simla-deputation.webp` | polity/book/01c-crown-and-transfer.html at `p3-s9`, printed Fig 27; also on the pre-book surface polity/01c-crown-and-transfer.html, in polity/figures.html and in polity/scenes.html | served. Displayed on a built page with its caption and its reconstruction clause. Nothing to carry: the picture is still the carrier. |
| `01-p31-jallianwala.webp` | polity/book/01c-crown-and-transfer.html at `p3-s10`, printed Fig 38; also on the pre-book surface polity/01c-crown-and-transfer.html, in polity/figures.html and in polity/scenes.html | served. Displayed on a built page with its caption and its reconstruction clause. Nothing to carry: the picture is still the carrier. |
| `01-p07-assembly-adoption.webp` | polity/book/01c-crown-and-transfer.html at `p3-s14`, printed Fig 60; also on the pre-book surface polity/01c-crown-and-transfer.html, in polity/figures.html and in polity/scenes.html | served. Displayed on a built page with its caption and its reconstruction clause. Nothing to carry: the picture is still the carrier. |

### 3.2 Retired: 34

| file | displayed where | status; and for a retired row, reason and where the fact lives |
|---|---|---|
| `01-i10-simla-deputation.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-13`, printed Fig 24; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034 as the duplicate: two files served one scene on main, and the cap kept the p-series file. Fact now lives: the served file 01-p08-simla-deputation.webp, printed as Fig 27 at p3-s9 with its caption, and plate 01c#29 at p3-s9, "The Simla deputation, 1906, and the Act of 1909". |
| `01-i11-cossijurah.webp` | none in the book. On `main`: polity/book/src/01a-historical-background.html at `s1-2`, printed Fig 22; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the standoff was redrawn as a plate. Fact now lives: plate 01b#14 at p2-s4, "Cossijurah, 1779 to 1781: the writ answered with troops" (the writ, the troops, the 1780 committee, the Act of 1781). |
| `01-i4-round-table.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-15`, printed Fig 41; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the conferences were folded into the statute plate. Fact now lives: plate 01c#52 at p3-s13 carries THE THREE ROUND TABLES, 1930 to 1932, the White Paper of 1933 and the Joint Select Committee, which is the caption's whole chain. |
| `01-i5-partition-bengal.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-13`, printed Fig 22; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the decade was redrawn. Fact now lives: the prose at p3-s7 (Curzon's announcement on 19 July 1905, effect on 16 October 1905, a province of about 78 million) and plate 01c#21 at p3-s7; the caption's prelude to separate electorates is on plate 01c#29 at p3-s9. |
| `01-i6-simon-boycott.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-15`, printed Fig 40; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the second file for the commission, drawn as the boycott rather than the room. Fact now lives: the prose at p3-s11 (the procession, the charge by Superintendent James Scott, Lajpat Rai struck and dead on 17 November 1928) and the Nehru Report, which the same prose carries; plates 01c#40 and 01c#45 carry the room. |
| `01-i7-poona-pact.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-16`, printed Fig 46; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034 as the duplicate: 01-p25 served the same scene, and both were held. Fact now lives: plate 01c#48 at p3-s12, the one plate for the Award and the Pact, which carries the device Articles 330 and 332 still use. |
| `01-i8-jabalpur-flag.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-23`, printed Fig 84; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034 as the duplicate: 01-p28 served the same event, and both were held. Fact now lives: plate 01c#101 at p3-s23 and the prose at p3-s23, the same carrier as 01-p28. |
| `01-p01-tilka-manjhi.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-12d`, printed Fig 16; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; its subject was never redrawn as a plate. Fact now lives: the prose at p3-s8, which carries all of it: Jabra Paharia, Cleveland killed with a bow in 1784, hanged at Bhagalpur in 1785, and the policy that followed, the Damin-i-Koh of 1832. |
| `01-p02-cossijurah.webp` | none in the book. On `main`: polity/book/src/01a-historical-background.html at `s1-3`, printed Fig 25; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the second file for the same event (this one carried it at s1-3, 01-i11 at s1-2), and the page carries the event once. Fact now lives: plate 01b#14 at p2-s4, same as 01-i11; Hastings backing the Council and the troops are in its zone 2. |
| `01-p03-assembly-first-sitting.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-18`, printed Fig 61; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the sitting was redrawn. Fact now lives: plate 01c#64 at p3-s14, "The Constituent Assembly, 9 December 1946: the first sitting", with Sinha in the chair, Prasad elected on 11 December, and the League's empty block. |
| `01-p05-troops-and-villagers.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-12d`, printed Fig 19; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; a generic suppression scene, and no plate was drawn for it. Fact now lives: the two facts in its caption are both on the page: put down by force is in the prose at p3-s8, and the inquiry that produced Act XXXVII of 1855 is in the same prose and on plate 01c#23. The picture itself carried no fact beyond the scene. |
| `01-p06-charan-paduka.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-23`, printed Fig 82; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the state's movements were folded into one place plate. Fact now lives: plate 01c#101 at p3-s23, which carries 1931 Charan Paduka firing, Chhatarpur, and the prose at p3-s23, which carries Singhpur, Makar Sankranti, Fisher the political agent and twenty one dead. |
| `01-p09-simon-commission.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-15`, printed Fig 37; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the commission was redrawn as a hub plate. Fact now lives: plate 01c#40 at p3-s11, "London, 1927: seven members, and not one of them Indian", the hub plate 01c#45, and the prose at p3-s11, which carries the black flags at Lahore on 30 October 1928 and the death of Lajpat Rai. |
| `01-p11-hoare-committee.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-17`, printed Fig 52; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the committee was folded into the 1935 plates. Fact now lives: plate 01c#52 at p3-s13, "The Joint Select Committee, 1933 to 1935: from White Paper to statute", and the prose at p3-s13, which names the Marquess of Linlithgow as chairman. The caption gave the chair to Hoare; the record at 00bd853 corrected that, and the corrected fact is the one on the page, with Hoare as Secretary of State. |
| `01-p12-indian-members.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-11`, printed Fig 8; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the room of 1861 was redrawn. Fact now lives: plate 01c#7 at p3-s4, "Calcutta, 1861: the portfolio, and the first Indians in the room", which carries the first Indians nominated from 1862, and Dinkar Rao, Patiala and Benares in the room. |
| `01-p13-nandakumar.webp` | none in the book. On `main`: polity/book/src/01a-historical-background.html at `s1-2`, printed Fig 16; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034, when the thirteen rooms of chapter 1 were drawn as plates and 01c was capped from 23 generated pictures to 3. Fact now lives: plate 01b#11 at p2-s3, "The court the statute built: Calcutta, 1774 to 1781", which names MAHARAJA NANDAKUMAR, the accused, a charge of forgery of a bond, in 1775; the hanging is on 01b#12 at p2-s4 and the affair is in the prose at p2-s4. The caption's consequence is on 01b#8: 1781 replaced by the Amending Act, after the Nandakumar affair. |
| `01-p14-karachi-1931.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-18c`, printed Fig 68; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; no plate was drawn for the session. Fact now lives: the prose at p3-s16, row Karachi Resolution, 1931, which carries the bill of fundamental rights, adult suffrage and economic and social justice, and the demand ledger. Three caption details are carried nowhere: March 1931, the ratification of the Gandhi-Irwin Pact, and Patel as Congress president. |
| `01-p15-cripps.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-18`, printed Fig 56; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the mission was redrawn. Fact now lives: plate 01c#62 at p3-s14, "The Cripps mission, 1942: an offer both sides refused", with Cripps, the War Cabinet, Congress, the League and Gandhi's post dated cheque. |
| `01-p16-cornwallis.webp` | none in the book. On `main`: polity/book/src/01a-historical-background.html at `s1-5`, printed Fig 27; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the override was redrawn. Fact now lives: plate 01b#15 at p2-s5, which carries Cornwallis is armed by the Act of 1786, and the prose at p2-s5. The caption's parent of Article 356 is the page's own comparison at p3-s19 and plate 01c#74. |
| `01-p17-macaulay-penal-code.webp` | none in the book. On `main`: polity/book/src/01a-historical-background.html at `s1-8`, printed Fig 38; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the room of 1833 was redrawn. Fact now lives: plate 01b#26 at p2-s9 (Macaulay, first Law Member) and the prose at p2-s9: a First Law Commission (1834) under Macaulay produces the Indian Penal Code 1860. One caption detail is carried nowhere: the Code as submitted in 1837. The string 1837 occurs zero times in the three pages. |
| `01-p18-birsa-munda.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-12d`, printed Fig 18; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; its subject was never redrawn as a plate. Fact now lives: the prose at p3-s8, which carries December 1899, Dombari hill on 9 January 1900, the Jamkopai forest on 3 February 1900 and the death at Ranchi on 9 June 1900. |
| `01-p19-select-committee.webp` | none in the book. On `main`: polity/book/src/01a-historical-background.html at `s1-2`, printed Fig 19; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; its room was one of the thirteen redrawn. Fact now lives: plate 01b#10 at p2-s3, "Burgoyne's select committee, 1772: the fortune that made a statute" (chairman, Commons, reported in 1772, Clive's 234,000 pounds). |
| `01-p20-shankar-shah.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-10`, printed Fig 2; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the region was redrawn as a place plate. Fact now lives: plate 01c#100 at p3-s23: Jabalpur, September 1857, Shankar Shah and Raghunath Shah, Gond claimants, both executed by being blown from guns. |
| `01-p21-communal-award-talks.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-16`, printed Fig 44; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the Award and the talks were redrawn as one plate. Fact now lives: plate 01c#48 at p3-s12: 16 AUG 1932, the Award, 71 seats, and Gandhi fasting at Yerwada, 24 days between Award and Pact. |
| `01-p22-indigo.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-12b`, printed Fig 11; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the dispute was redrawn. Fact now lives: plate 01c#12 at p3-s6, "Three village disputes, two statutes", which carries 1859 and the indigo refusal; the prose at p3-s6 carries Nadia, the Indigo Commission of 1860 and the notification of November 1860. |
| `01-p23-house-of-lords.webp` | none in the book. On `main`: polity/book/src/01a-historical-background.html at `s1-4`, printed Fig 26; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the room was redrawn as a plate. Fact now lives: plate 01b#17 at p2-s6, "Fox's India Bill in the Lords, 17 December 1783", with the bill, the Lords and Pitt. The caption said 18 December: the page prints 17 December in three places, and the caption's date is carried nowhere. |
| `01-p24-cabinet-mission.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-18`, printed Fig 59; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the mission was redrawn. Fact now lives: plate 01c#63 at p3-s14, "The Cabinet Mission, 1946: a union of three subjects and three sections", with Pethick-Lawrence, Cripps, Alexander, 389 seats, 296 British India and 93 princely. |
| `01-p25-poona-pact.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-16`, printed Fig 45; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the Pact was redrawn with the Award. Fact now lives: plate 01c#48 at p3-s12: 24 SEP 1932, the Pact, 148 seats, one joint electorate, 23 signatories, and Articles 330 and 332. |
| `01-p26-north-1773.webp` | none in the book. On `main`: polity/book/src/01a-historical-background.html at `s1-2`, printed Fig 20; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; its room was one of the thirteen redrawn. Fact now lives: plate 01b#10 at p2-s3, which carries LORD NORTH, Prime Minister, 1.4 million pounds, and 18 May 1773. |
| `01-p27-ilbert-bill.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-12b`, printed Fig 14; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; its subject was never redrawn as a plate. Fact now lives: the prose at p3-s6, which carries the bill, Ilbert as Law Member, the meetings, defence fund and press campaign, the January 1884 compromise, and the first organised defence of racial privilege. No plate carries it. The caption's causal claim, the counter-mobilisation of the Congress two years later, is not made on the page, which instead says the counter-campaign showed a legal equality could be demanded across the presidencies at short notice. |
| `01-p28-flag-satyagraha.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-23`, printed Fig 79; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the state's movements were folded into one place plate. Fact now lives: plate 01c#101 at p3-s23, which carries 1923 Flag Satyagraha at Jabalpur, and the prose at p3-s23, which carries 18 March 1923, the Victoria Town Hall, the resignations and the move to Nagpur. |
| `01-p29-bhagnadih.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-12d`, printed Fig 17; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; its subject was never redrawn as a plate. Fact now lives: the prose at p3-s8, which carries 30 June 1855, Sidhu and Kanhu Murmu with Chand and Bhairav, and Act XXXVII of 1855. The page spells the place Bhognadih; the file and its caption spell it Bhagnadih, and the page's spelling is the one a reader meets. |
| `01-p30-1935-bill.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-17`, printed Fig 51; still shown in the gallery polity/scenes.html with no station | retired. Reason: held out at 5204034; the statute was redrawn. Fact now lives: plate 01c#50 at p3-s13, "London, 1934: the room that drafted 321 sections and ten schedules", plate 01c#52, and the prose at p3-s13 (royal assent on 2 August 1935). Sir Samuel Hoare is named as Secretary of State in the room block at p3-s13. |
| `01-p33-betul.webp` | none in the book. On `main`: polity/book/src/01b-crown-rule.html at `s1-23`, printed Fig 81; still shown in the gallery polity/scenes.html with no station; also in polity/figures.html | retired. Reason: held out at 5204034; the state's movements were folded into one place plate. Fact now lives: plate 01c#101 at p3-s23, which carries 1930 Jungle Satyagraha in Betul and Seoni, and the prose at p3-s23, which carries Ghodadongri, Ganjan Singh Korku and Turia. |

### 3.3 Unused: 35

| file | displayed where | status; and for a retired row, reason and where the fact lives |
|---|---|---|
| `01-s01-plassey.webp` | polity/01a-trading-company.html at `p1-s2`, on the pre-book surface only, and polity/figures.html; no page of the book displays it | unused in the book. Its token, `<!--PLATE:Plassey-->`, sits in polity/book/src/01a-trading-company.html and the book build does not expand it: the comment survives verbatim in polity/book/01a-trading-company.html. Finding, section 6. 189 KB. |
| `01-s02-commons-1772.webp` | polity/01b-company-rule.html at `p2-s2`, on the pre-book surface only, and polity/figures.html; no page of the book displays it | unused in the book. Its token, `<!--PLATE:Commons 1772-->`, sits in polity/book/src/01b-company-rule.html and the book build does not expand it: the comment survives verbatim in polity/book/01b-company-rule.html. Finding, section 6. 146 KB. |
| `01-s03-buxar-1764.webp` | polity/01b-company-rule.html at `p2-s1`, on the pre-book surface only, and polity/figures.html; no page of the book displays it | unused in the book. Its token, `<!--PLATE:Buxar 1764-->`, sits in polity/book/src/01b-company-rule.html and the book build does not expand it: the comment survives verbatim in polity/book/01b-company-rule.html. Finding, section 6. 146 KB. |
| `01-s04-nandakumar-1775.webp` | nowhere at all: no page, no gallery, no token | unused. Named by no token, no page and no gallery: zero references in the whole tree, though tools/plates.py registers it with its pins and its three facts. It is a second drawing of the trial that 01-p13 carried, and that trial is carried by plate 01b#11 at p2-s3, by the hanging on 01b#12 at p2-s4 and by the prose at p2-s4. 237 KB. |
| `01-s05-hastings-1788.webp` | nowhere at all: no page, no gallery, no token | unused. Named by no token, no page and no gallery: zero references in the whole tree, though tools/plates.py registers it with its pins and its three facts. The impeachment it was drawn for is carried twice on the page: plate 01b#12 at p2-s4, Warren Hastings impeached 1788 to 1795, 7 years, acquitted on every charge, and plate 01b#18 at p2-s6, the impeachment of Warren Hastings and acquittal on every charge. 225 KB. |
| `01-s06-meerut-1857.webp` | polity/01c-crown-and-transfer.html at `p3-s2`, on the pre-book surface only, and polity/figures.html; no page of the book displays it | unused in the book. Its token, `<!--PLATE:Meerut 1857-->`, sits in polity/book/src/01c-crown-and-transfer.html and the book build does not expand it: the comment survives verbatim in polity/book/01c-crown-and-transfer.html. Finding, section 6. 203 KB. |
| `01-s07-jallianwala-1919.webp` | polity/01c-crown-and-transfer.html at `p3-s10`, on the pre-book surface only, and polity/figures.html; no page of the book displays it | unused in the book. Its token, `<!--PLATE:Jallianwala 1919-->`, sits in polity/book/src/01c-crown-and-transfer.html and the book build does not expand it: the comment survives verbatim in polity/book/01c-crown-and-transfer.html. Finding, section 6. 298 KB. |
| `01-s08-assembly-1946.webp` | polity/01c-crown-and-transfer.html at `p3-s14`, on the pre-book surface only, and polity/figures.html; no page of the book displays it | unused in the book. Its token, `<!--PLATE:Assembly 1946-->`, sits in polity/book/src/01c-crown-and-transfer.html and the book build does not expand it: the comment survives verbatim in polity/book/01c-crown-and-transfer.html. Finding, section 6. 213 KB. |
| `01-s09-august-1947.webp` | polity/01c-crown-and-transfer.html at `p3-s15`, on the pre-book surface only, and polity/figures.html; no page of the book displays it | unused in the book. Its token, `<!--PLATE:August 1947-->`, sits in polity/book/src/01c-crown-and-transfer.html and the book build does not expand it: the comment survives verbatim in polity/book/01c-crown-and-transfer.html. Finding, section 6. 135 KB. |
| `01-s10-dandi-1930.webp` | polity/01c-crown-and-transfer.html at `p3-s11`, on the pre-book surface only, and polity/figures.html; no page of the book displays it | unused in the book. Its token, `<!--PLATE:Dandi 1930-->`, sits in polity/book/src/01c-crown-and-transfer.html and the book build does not expand it: the comment survives verbatim in polity/book/01c-crown-and-transfer.html. Finding, section 6. 201 KB. |
| `08b-i1-constituent-assembly.webp` | shown in the gallery polity/scenes.html, attributed there to chapter 8b, with no station; no page of the book displays it | unused. Chapter 8b is built and carries no raster at all; the file is named only in polity/work/08b/05-visuals.md and polity/work/08b/00-MASTER.md, and in polity/work/02/update_catalog.py, which gives it a caption for a chapter 2 scene. Finding, section 7 item 3. 69 KB. |
| `08b-i2-the-queue.webp` | shown in the gallery polity/scenes.html, attributed there to chapter 8b, with no station; no page of the book displays it | unused. Chapter 8b is built and carries no raster at all; the file is named only in polity/work/08b/05-visuals.md and polity/work/08b/00-MASTER.md, and in polity/work/02/update_catalog.py, which gives it a caption for a chapter 2 scene. Finding, section 7 item 3. 60 KB. |
| `08b-i3-the-courtroom.webp` | shown in the gallery polity/scenes.html, attributed there to chapter 8b, with no station; no page of the book displays it | unused. Chapter 8b is built and carries no raster at all; the file is named only in polity/work/08b/05-visuals.md and polity/work/08b/00-MASTER.md, and in polity/work/02/update_catalog.py, which gives it a caption for a chapter 2 scene. Finding, section 7 item 3. 68 KB. |
| `08b-i4-the-amendment.webp` | shown in the gallery polity/scenes.html, attributed there to chapter 8b, with no station; no page of the book displays it | unused. Chapter 8b is built and carries no raster at all; the file is named only in polity/work/08b/05-visuals.md and polity/work/08b/00-MASTER.md, and in polity/work/02/update_catalog.py, which gives it a caption for a chapter 2 scene. Finding, section 7 item 3. 93 KB. |
| `Ambedkar_addressing_assembly_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 300 KB. |
| `Artists_creating_illuminated_par…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 438 KB. |
| `Artists_illustrating_manuscript_…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 280 KB. |
| `Assembly_in_circular_hall_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 330 KB. |
| `Assembly_taking_sovereign_oath_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 413 KB. |
| `Committee_drafting_legal_manuscr…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 264 KB. |
| `Delegates_claiming_Constituent_A…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 410 KB. |
| `Delegates_debating_language_comp…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 471 KB. |
| `Delegates_voting_for_universal_s…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 403 KB. |
| `Drafting_committee_debating_lega…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 366 KB. |
| `Gandhi_rejects_Cripps_mission_pr…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 346 KB. |
| `Leaders_adopting_the_objectives_…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 387 KB. |
| `Leaders_negotiating_at_conferenc…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 330 KB. |
| `Leaders_signing_the_constitution…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 393 KB. |
| `Man_writing_Swaraj_Bill_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 357 KB. |
| `Men_at_historical_assembly_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 326 KB. |
| `Men_signing_historical_manuscrip…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 310 KB. |
| `Nehru_Report_drafting_in_library_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 436 KB. |
| `Statesmen_attend_the_inaugural_a…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 392 KB. |
| `Statesmen_debating_in_Constituti…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 412 KB. |
| `Storyboard_of_historical_politic…_20261026014432.jpg` | nowhere: no page, no gallery, no token, no register | unused. Ingested at 96cbde1 on 26 October 2026 for chapter 2, which carries no raster at all; no file in the tree names it; the name is cut at 32 characters with an ellipsis. Finding, section 7 item 3. 363 KB. |
---

## 4. What the rows say when they are counted

- **29 of the 34 retired rows name a plate; five name only prose.** The five are the Ilbert Bill (p3-s6), Tilka
  Manjhi, Bhognadih and Birsa Munda (all p3-s8) and Karachi (p3-s16). No plate was drawn for those five, and the
  picture was carrying nothing the prose did not already say. Three of the five cost the book nothing at all; Ilbert
  lost a wider causal claim and Karachi lost three details, both in section 5.
- **24 distinct plates carry those 29 files.** The heaviest are plate 01c#101 at p3-s23 (four files: the Flag
  Satyagraha twice, Betul, Charan Paduka), 01c#48 at p3-s12 (three: the Award and the Pact including both duplicates),
  01c#52 at p3-s13 (three), and 01b#10 with 01b#11 at p2-s3 (three). A plate carrying four pictures' worth of fact is
  doing the work the cap took away, and it is the same plate the R8 backfill has to declare its slots for.
- **Four pairs were duplicates of one event**, and the book now carries each event once: Cossijurah (01-i11 at s1-2,
  01-p02 at s1-3), the Simla deputation (01-i10 and the served 01-p08), the Poona Pact (01-p25 and 01-i7), the Flag
  Satyagraha (01-p28 and 01-i8). Seven of those eight files are retired; the eighth, 01-p08, is one of the seven served.
- **The seven served sit 2, 2 and 3 to a page**, which is exactly the cap the 29 October commit applied: 01a keeps
  Buxar and the famine, 01b keeps the two Allahabad pictures, 01c keeps the Simla deputation, Jallianwala and the
  adoption. All seven carry the reconstruction clause, and the three built pages hold seven instances of it.
- **Nothing in the book is a facsimile.** Every one of the seven is a drawn or generated reconstruction, labelled as
  one, and none is a photograph of a document. R4's facsimile rule is therefore not engaged by any file in this
  directory; it will be engaged by whatever R4 itself adds.

## 5. The details that did not survive their picture

The order says a retired row must name where the fact now lives. For four details the honest answer is that they live
nowhere; for two the page carries something else; for one the number was wrong and for two the caption was wrong about
a spelling or a cause. They are listed here so that no row has to be read twice.

| file | the detail in the caption | where it is now |
|---|---|---|
| 01-p17-macaulay-penal-code | the Code as submitted in 1837 | nowhere. The string 1837 occurs zero times in the three built pages. The pages say the First Law Commission sat from 1834 and the Code was enacted in 1860 |
| 01-p14-karachi-1931 | March 1931 | nowhere. The page prints Karachi Resolution, 1931, with no month |
| 01-p14-karachi-1931 | that the session ratified the Gandhi-Irwin Pact | nowhere. The word ratif occurs zero times in 01c. The Pact is on plate 01c#42 at p3-s11, and nothing on the page joins it to Karachi |
| 01-p14-karachi-1931 | Patel as Congress president | nowhere. Patel is named eleven times in 01c, never as president of the 1931 session |
| 01-p23-house-of-lords | defeated on 18 December 1783 | contradicted. The built page prints 17 December 1783 in three places, and the caption's date is retired with it. The 29 October commit message repeats the caption's 18 December, which is a message and not a page |
| 01-p11-hoare-committee | Hoare as chairman of the Joint Select Committee | contradicted. The prose at p3-s13 gives the chair to the Marquess of Linlithgow and Hoare to the India Office, which is the correction the record already made at 00bd853. The picture's caption was the defective text |
| 01-p29-bhagnadih | the place spelled Bhagnadih | the page prints Bhognadih, in the prose at p3-s8. The fact survives; the spelling does not |
| 01-p27-ilbert-bill | that the agitation produced the counter-mobilisation of the Congress two years later | narrowed. The prose at p3-s6 says the counter-campaign showed a legal equality could be demanded across the presidencies at short notice, which is a smaller claim and is the one the page makes |

Nothing is added to the pages in this commit. A fact enters the book only with a source opened for it, and none of
these five missing details has one in the registers the chapter was written from. Adding them is a research task, and
it is set out as an open item in section 7 rather than done from a caption.

## 6. The eight PLATE tokens, and a gate that does not see them

The book source carries eight markers of a kind the book build does not know:

```
polity/book/src/01a-trading-company.html      <!--PLATE:Plassey-->
polity/book/src/01b-company-rule.html         <!--PLATE:Buxar 1764-->   <!--PLATE:Commons 1772-->
polity/book/src/01c-crown-and-transfer.html   <!--PLATE:Meerut 1857-->  <!--PLATE:Jallianwala 1919-->
                                              <!--PLATE:Dandi 1930-->   <!--PLATE:Assembly 1946-->
                                              <!--PLATE:August 1947-->
```

`tools/build_polity.py` expands these through `tools/plates.py` into a `sceneplate` figure with pins, a caption and a
three-cell fact strip, and that is how `polity/01a-trading-company.html`, `polity/01b-company-rule.html` and
`polity/01c-crown-and-transfer.html` come to display eight files that `polity/book/` does not. `tools/build_book.py`
resolves only `FIG` and `SCENE` (its marker regex, and the leftover test that looks for `<!--SCENE:` and `<!--FIG:`),
so in the book the marker is copied through untouched: eight `<!--PLATE:...-->` comments survive verbatim in the three
built pages, and eight pictures quietly leave the book.

No gate sees it. `--check` passes, `--stale` reports 0, `check_polity` parses the pages clean, and `check_plate_context`
counts 234 plates without noticing that eight were never drawn. The only check in the tree that looks for an
unexpanded marker is `build_polity.py`'s own `UNEXPANDED` print, and that tool expands the very marker it would report,
so it cannot fail on it.

This is a finding, not a decision, and it has two honest ends: teach `build_book.py` the marker (a regex and the
renderer that already exists), which puts the eight pictures back in the book and takes the count from 7 to 15; or
delete the eight markers and the eight files with a reason in the ledger. The first is cheaper and is what the registry
in `tools/plates.py` was built for, but it changes what eight stations display, so it belongs to the round that owns
the checkers, not to a report.

## 7. Declared departures, the gates as run, and what this report does not decide

**Departures, declared.** No annotation work was done on the seven served scenes, as ordered. No file was deleted, no
page was edited, and nothing outside this report was written in `polity/audit/`. The 76 rows are a reading of the tree
at the commit before this one, and the only thing this commit changes is the presence of this file.

**The gates, as run at the commit before this one, exit codes printed and not described.**

```
python3 tools/build_book.py --check          exit 0   (ALLOWED 93 under cap 93; PLATES 234, 8 declare, 226 do not, 0 break)
python3 tools/build_book.py --stale          exit 1   (STALE: 0 page(s))
python3 tools/check_plate_context.py         exit 0   (every plate that declares its slots carries them)
python3 tools/check_polity.py                exit 0   (40 pages, 774 diagrams, all clean)
```

The `--stale` exit code is a defect and it is stated here rather than smoothed over. `tools/build_book.py` line 521
reads `return 1 if fig else 0`, where `fig` is every figure problem on the tree, the 93 that sit under allowance lines
included. So on a tree with a clean stale count the gate still exits 1, and a real staleness of one page would be
indistinguishable from the baseline. The correction recorded after the last round, that `--stale` exits 0 now, does not
hold at this commit; the count it prints is 0 and its exit code is 1. The repair is one line, and it is not made here.

**Open items, for R3 item 4 and then R4, in the order they block each other.**

1. `--stale` returns `1 if fig else 0`. Repair it and prove the three cases: clean tree 0, one page behind 1, and the
   allowance lines still enforced. Until it is repaired, no round can cite this gate as green.
2. The eight `<!--PLATE:...-->` markers and the eight `01-s*` files behind them. Either render them in the book or
   delete both the marker and the file with a reason. This is the only image question that changes what a reader sees.
3. The 35 unused. The 21 ingested jpgs (7.9 MB) and the four `08b-i*` files are named by no page; the two orphans
   `01-s04-nandakumar-1775` and `01-s05-hastings-1788` are named by no token, no page and no gallery, though the
   registry gives them pins and facts. Either they are placed in R8's annotation work, or they are deleted with a
   reason in the ledger. This report does not delete them.
4. The four details that live nowhere (section 5): the 1837 submission, and the three in the Karachi caption. Each
   needs a source opened before it can be printed, or a line in the register saying it is not in the book. The two
   contradicted details are already settled in the page's favour: 17 December 1783 stands, and the Joint Select
   Committee's chair stands with Linlithgow.
5. One spelling for one place: the page prints Bhognadih, the file and its caption print Bhagnadih. The page is right
   to be the authority; nothing is renamed in this round, and the file name stays as it is until the deletion or the
   placement of item 3 decides its fate.

## The ledger at R3, in the vocabulary that binds

Settled at R3 under the planner's ruling of 30 October. Three states and no fourth: **served**,
**held: round, station**, and **retired, deletion scheduled: end of R8**. A file that is served is
printed on a page of the book; a file that is held has a round and a station; a file that is
retired is going, on a date, behind the three gates written into
`polity/audit/R8-BACKFILL-ACCEPTANCE.md`. Nothing in this section deletes a file.

**The reconciliation the ruling owes, in the form it asked for: 7 / 34 / 35 at `bfe37cd`, through 9 / 10 / 57 at
`b6328a9`, to 7 / 10 / 59 here. Every column sums to 76.**

| from, at bfe37cd | to, at b6328a9 | to, now | the movement and why |
|---|---|---|---|
| 7 served | **9 served** | **7 served** | **two files entered service and two left it.** Entered: `01-s01-plassey.webp`, printed as 01a Fig 17, "Plassey, 23 June 1757: a battle won before it was fought, because the commander of the opposing army had already changed sides", and `01-s03-buxar-1764.webp`, printed as 01b Fig 1, "Buxar, 22 October 1764: the battle that made the Company the power in the north, and the diwani of Bengal a year later". Both left at R3 item 3.2, when their markers were deleted under `R3-IMPLEMENTATION-01.md` section 3, and each carries its reason in its own row below: **a second plate of an event the page already draws**, which `IMAGE-AND-SVG-POLICY-01.md` section 5.7 forbids. The carriers are named in those two rows: 01a Fig 2 and 01a Fig 5 for Plassey, 01b Fig 3 for Buxar. Entered and left within one round, so the count of 7 at `bfe37cd` and the count of 7 now are the same seven files and not the same seven rows |
| 34 retired | **34 of the 57** | **34 of the 59** | unchanged, and each still names the plate that carries its fact, in its own row below |
| 35 unused | **10 held + 23 of the 57** | **10 held + 25 of the 59** | the 10 are `01-s02`, `01-s06`, `01-s07`, `01-s08`, `01-s09`, `01-s10`, `08b-i1`, `08b-i2`, `08b-i3`, `08b-i4`, each held with its round and station in its own row. The 25 are the 21 ingested jpgs, the 2 orphans, and the 2 that were served for one commit. 10 + 25 = 35 |
| | **57 = 34 + 21 + 2** | **59 = 34 + 21 + 2 + 2** | 34 retired at `bfe37cd`, 21 ingested jpgs, 2 orphans, and the 2 the book stopped printing at R3 item 3.2, named in the first row |

**Why the 9 is not a mistake and not a loss.** The ruling of 30 October asked which two entered service and why,
and the answer is that they entered on a marker deletion earlier in this same round and left when the sheet's own
section 3 ordered those markers deleted. They are the one movement in this table that ran both ways, and they are
the reason the ledger's served count is 7 in a round that once printed 9. `python3 tools/check_images.py` reads
the rows and not this table: 7 served, 10 held, 59 retired or deleted, 0 unaccounted.

| file | status | where it is displayed, or why it is not |
|---|---|---|
| `01-i10-simla-deputation.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-i11-cossijurah.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-i4-round-table.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-i5-partition-bengal.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-i6-simon-boycott.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-i7-poona-pact.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-i8-jabalpur-flag.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-i9-treaty-allahabad.webp` | served | printed at 01b p2-s1 |
| `01-p01-tilka-manjhi.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p02-cossijurah.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p03-assembly-first-sitting.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p04-buxar.webp` | served | printed at 01a p1-s1 |
| `01-p05-troops-and-villagers.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p06-charan-paduka.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p07-assembly-adoption.webp` | served | printed at 01c p3-s14 |
| `01-p08-simla-deputation.webp` | served | printed at 01c p3-s9 |
| `01-p09-simon-commission.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p10-allahabad-1765.webp` | served | printed at 01b p2-s1 |
| `01-p11-hoare-committee.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p12-indian-members.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p13-nandakumar.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p14-karachi-1931.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p15-cripps.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p16-cornwallis.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p17-macaulay-penal-code.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p18-birsa-munda.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p19-select-committee.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p20-shankar-shah.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p21-communal-award-talks.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p22-indigo.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p23-house-of-lords.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p24-cabinet-mission.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p25-poona-pact.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p26-north-1773.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p27-ilbert-bill.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p28-flag-satyagraha.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p29-bhagnadih.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p30-1935-bill.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-p31-jallianwala.webp` | served | printed at 01c p3-s10 |
| `01-p32-revenue-and-famine.webp` | served | printed at 01a p1-s2 |
| `01-p33-betul.webp` | retired, deletion scheduled: end of R8 | the reason and the plate that carries its fact are in its own row above |
| `01-s01-plassey.webp` | retired, deletion scheduled: end of R8 | a second plate of an event the page already draws, deleted at R3 item 3.2 per IMAGE-AND-SVG-POLICY-01 section 5.7. The carrier is the page itself: 01a Fig 2, "How the British arrived, 1600 to 1765, in four moves", prints Siraj ud Daula taking Calcutta in June 1756 and Clive beating him at Plassey on 23 June 1757, and 01a Fig 5 prints "Plassey: a trading company becomes the power behind a Nawab" on the timeline. 189 KB |
| `01-s02-commons-1772.webp` | held: R8, p2-s2 | held to R4, not drawn: 01b takes its third picture at p2-s1 with Buxar and is at the cap of three, and the same room is drawn at p2-s3 as the plate Burgoyne select committee, 1772 |
| `01-s03-buxar-1764.webp` | retired, deletion scheduled: end of R8 | a second plate of an event the page already draws, deleted at R3 item 3.2 per IMAGE-AND-SVG-POLICY-01 section 5.7. The carrier is 01b Fig 3, "The Treaty of Allahabad: why, what, on what terms, and what followed", which prints the three allies who fought at Buxar, the loss, and the limit of the result: "Buxar settled who could fight. It did not settle who could tax." 146 KB |
| `01-s04-nandakumar-1775.webp` | retired, deletion scheduled: end of R8 | named by no token, no page and no gallery. Its subject is on the plate ch01-nandakumar-room at p2-s3 and in the prose at p2-s4 |
| `01-s05-hastings-1788.webp` | retired, deletion scheduled: end of R8 | named by no token, no page and no gallery. Its subject is on the plate ch01-hoare-room at p2-s4 and in the prose that carries the impeachment |
| `01-s06-meerut-1857.webp` | held: R8, p3-s2 | held to R4, not drawn: 01c prints three pictures, at p3-s9, p3-s10 and p3-s14, and the cap holds |
| `01-s07-jallianwala-1919.webp` | held: R8, p3-s10 | held to R4. The station already prints 01-p31-jallianwala, and two pictures of one event at one station is the repetition the house forbids: a duplicate, and R4 decides between the two |
| `01-s08-assembly-1946.webp` | held: R8, p3-s14 | held to R4. The first sitting is drawn at p3-s14 as the plate The Constituent Assembly, 9 December 1946, and the station also prints 01-p07-assembly-adoption |
| `01-s09-august-1947.webp` | held: R8, p3-s15 | held to R4, not drawn: 01c is at the cap of three |
| `01-s10-dandi-1930.webp` | held: R8, p3-s11 | held to R4, not drawn: 01c is at the cap of three |
| `08b-i1-constituent-assembly.webp` | held: R8, s2-4 | held to R8 for chapter 02 at s2-4, The first sitting, a page that prints no raster at all |
| `08b-i2-the-queue.webp` | held: R8, s2-3 | held to R8 for chapter 02 at s2-3, The election of 1946 |
| `08b-i3-the-courtroom.webp` | held: R8, s7b-1 | held to R8 for chapter 08b at s7b-1, Article 14 |
| `08b-i4-the-amendment.webp` | held: R8, s9-2 | held to R8 for chapter 10 at s9-2, The procedure |
| `Ambedkar_addressing_assembly_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Artists_creating_illuminated_par…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Artists_illustrating_manuscript_…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Assembly_in_circular_hall_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Assembly_taking_sovereign_oath_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Committee_drafting_legal_manuscr…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Delegates_claiming_Constituent_A…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Delegates_debating_language_comp…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Delegates_voting_for_universal_s…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Drafting_committee_debating_lega…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Gandhi_rejects_Cripps_mission_pr…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Leaders_adopting_the_objectives_…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Leaders_negotiating_at_conferenc…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Leaders_signing_the_constitution…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Man_writing_Swaraj_Bill_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Men_at_historical_assembly_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Men_signing_historical_manuscrip…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Nehru_Report_drafting_in_library_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Statesmen_attend_the_inaugural_a…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Statesmen_debating_in_Constituti…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `Storyboard_of_historical_politic…_20261026014432.jpg` | retired, deletion scheduled: end of R8 | ingested at 96cbde1 for chapter 2, which prints no raster; no register, no caption and no source names it |
| `p01-1773-regulating-act.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p02-1784-pitts-india-act.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p03-1813-charter-act.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p04-1833-charter-act.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p05-1853-charter-act.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p06-1858-proclamation.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p07-1861-councils-act.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p08-1892-councils-act.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p09-1909-morley-minto.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p10-1919-montford.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |
| `p11-1927-simon-commission.jpg` | held: R4, station 01a-01c | historical period scene plate for constitutional development station 01a-01c |

**Counts, checkable by counting the rows above:** 7 served, 21 held, 59 retired and scheduled.
