# CROSS CORPUS CURRENT AFFAIRS AND STATUTORY SYNC, RETURN 01

**Role:** Cross corpus current affairs and statutory synchronizer, Implementor 1
**Branch:** `arena/fee670f7-mp`, tip `348fbbf` at the start of this pass
**Date:** 22 October 2026
**Status:** **PROPOSED.** A return to Auditor 1 and the Chief Validator. Nothing here is an acceptance, a
final certification, or a certified result. The disposition of every finding belongs to the Auditor.

---

## 0. The blocker, stated first

The mission asks for a whole book audit across Volumes 1, 2 and 4. **Volume 1 is on this branch. Volumes 2
and 4 are not.**

| Volume | Directory on this branch | Directory on `origin/main` |
|---|---|---|
| 1, Polity | `polity/book/src/`, 42 chapters | present, a different and shorter set |
| 2, History | **absent** | `history/book/src/`, 28 chapters |
| 4, Economy | **absent** | `economy/book/src/`, 38 chapters (26 canonical plus 12 legacy stubs) |

There is also **no builder for either volume on this branch**: `tools/build_book.py` is hard wired to
`polity/book` at line 34, and the history and economy builders (`tools/build_modern_history_h16.py` and the
Volume 4 pipeline in `economy/book/BOOK-BUILD-CONTRACT-01.md`) exist only on `origin/main`.

Copying the two trees here would have produced a second copy of two volumes with no build, no reader output
and no gate, which is a worse state than the one they are in. **The corrections are therefore shipped as six
apply ready patches** in `work/cross-corpus-2026/patches/`, generated against `origin/main`'s tree and each
verified to apply clean with `patch -p1 --dry-run`. The reasoning, the sources and the residual doubts are
below, so that the owning agent can apply and defend them without repeating the research.

Volume 1 was repaired in place, as recorded in section 1.

---

## 1. Volume 1, Polity: the three named items

| Item asked for | State before this pass | Verdict | Evidence in the page |
|---|---|---|---|
| Article 156 gubernatorial interregnum | repaired on 22 October 2026, two `156(1)` attributions changed to **the proviso to 156(3)** | **present, verified again today** | `14-state-executive.html`; Article 156 is decomposed into clauses (1), (2), (3) and the proviso before any table |
| 106th Amendment, Nari Shakti Vandan Adhiniyam | Articles **330A**, **332A**, **334A**, assent **28 September 2023**, commencement **16 April 2026** | **present, one gap closed today** | `13-union-legislature.html`, `15-state-legislature.html` |
| MADA mineral royalty, nine judges | ***Mineral Area Development Authority v. SAIL***, **2024 INSC 554**, **25 July 2024**, nine judges, **8:1** | **present, verified again today** | `19-centre-state-relations.html`, with the MMDR Amendment Act 2026 and section 9D |

**The gap closed today, and it is the only Volume 1 change.** The book carried the three dates and three
articles of the 106th Amendment but not the two names by which a question will actually refer to it. Chapter
13 now says that the Act **began as the Constitution (One Hundred and Twenty-eighth Amendment) Bill** and is
known by the short title **Nari Shakti Vandan Adhiniyam**. A candidate who has the articles but not the name
cannot answer the question that uses the name.

**One correction to the mission's own premise, offered as information and not as a finding.** The 106th
Amendment did **not** bring the reservation into operation on 16 April 2026. Article **334A** makes the
reservation begin with the first delimitation after the first census taken after commencement, so the
commencement notification of **16 April 2026 (S.O. 1922(E))** switched on the machinery and left the seats
unreserved. Both chapters say this, and neither may be edited to say otherwise.

---

## 2. Volume 4, Economy: what was wrong, and what the patches do

The four mission items were checked against the economy source on `origin/main`. **None of the four was
present, and two of the four had a stale figure on the page that is worse than an absence.**

### 2.1 Ladli Behna, `22-mp-welfare-dbt-schemes.html`

**What the page said.** A monthly transfer of **₹1,250** to women **aged 23 to 60**, identification through
**SECC 2011**, transfer through **PFMS**, about **1.3 crore** women, roughly **₹18,000 crore** a year, and a
claimed **multiplier of 1.8 to 2.2** on rural retail consumption.

**What is wrong with it, item by item.**

1. **₹1,250 is stale.** The scheme opened at **₹1,000**, with the **first instalment in June 2023**. It was
   raised to **₹1,250**, and the state has paid **₹1,500** a month since late 2025. A woman who also draws a
   social security pension receives **₹900**.
2. **23 to 60 is wrong at the bottom.** The condition is **21** completed years and **under 60** on
   **1 January** of the year of application.
3. **SECC 2011 is the wrong register.** The identification is by the state's **Samagra ID**, which is why the
   scheme is a state database operation and not a census operation.
4. **PFMS is the wrong pipe.** PFMS is the Union's payment system; this is a state transfer to a linked
   account on a single monthly date.
5. **The multiplier figure cannot be opened.** No source for **1.8 to 2.2** was found, and the standing rule
   is that a number whose source cannot be opened is removed rather than repeated. It is removed.
6. **The eligibility is understated.** Besides the income tax condition and the five acre ceiling, the
   household must be under **₹2.5 lakh** a year and must have no regular government employee, no elected
   representative and no four wheeler, and the woman must be married, widowed, divorced or abandoned, so an
   **unmarried** woman is outside the scheme. That last condition is the one most likely to be asked.

**What the patch adds, with dates.** The **41st** instalment of **14 October 2026**; about **₹52,304 crore**
transferred in all by the **33rd** instalment of **14 February 2026**; and an allocation of
**₹23,882.81 crore** for **2026-27**. It also states the exclusion error properly, and states the fiscal
point that the scheme is state funded and state administered, outside the centrally sponsored route, so it
sits in the state's own deficit.

### 2.2 Bhavantar Bhugtan, `19-mp-mandi-bhavantar-scheme.html`

**What the page said.** Launched **September 2017**, "replacing physical MSP procurement for wheat and
pulses", covering "wheat and pulses (tur, moil, urad)", in over 250 mandis. It also carried the typo
**"moil"** for **moong**.

**What is wrong.** The scheme never replaced procurement; it paid the **gap** where procurement did not
reach. It began with **eight crops**, among them **soybean**, **groundnut** and **pigeon pea (tur)**, and it
was **discontinued**. Wheat is not the crop to lead with.

**What the patch adds, which is the whole point of a 2026 update.** The **second rollout** for **kharif 2025
soybean**: registration from **3 October 2025**; about **9.36 lakh** farmers enrolled; a sale window of
**24 October 2025 to 15 January 2026**; a model rate of **₹4,036 a quintal** against an MSP of **₹5,328**,
so a deficiency of about **₹1,300 a quintal**; **₹233 crore to 1.33 lakh farmers** on **13 November 2025** at
Dewas; **₹810 crore to 3.77 lakh farmers** on **28 December 2025** at Jaora; and, by **31 December 2025**,
about **16 lakh tonnes** procured and about **₹1,294 crore** disbursed. It also records the machinery change
that a 2026 answer should carry: a **Digital Crop Survey** from **kharif 2024**, geofenced crop and acreage,
**AgriStack** with a **Farmer ID** and **Crop ID**, a **daily** model rate, and the condition that only sales
through an **APMC mandi**, about **300** of them, qualify.

### 2.3 Sixteenth Finance Commission, `06-deficits-debt-fiscal-federalism.html`

**What the page said.** Article 280, Article 281, "devolution criteria, grants and fiscal federalism". It
named no Commission, no date and no number. **The Sixteenth Commission is the live case and the page had none
of it.**

**The dated record the patch adds.**

| Fact | Value |
|---|---|
| Constituted | **31 December 2023**, order **S.O. 5533(E)**, with the terms of reference |
| Original deadline | **31 October 2025** |
| Extension | **S.O. 4640(E)** of **10 October 2025**, to **30 November 2025** |
| Report to the President | **17 November 2025** |
| Laid before Parliament | **1 February 2026**, under Article 281, with the Union Budget |
| Award period | **1 April 2026 to 31 March 2031** |
| Vertical devolution | **41 per cent**, retained from the Fifteenth Commission |
| Horizontal criteria | income distance, population, demographic performance, area, forest, and **the State's contribution to GDP** |
| Transparency condition | the Union to publish net proceeds **as certified by the Comptroller and Auditor General under Article 279** |

The last row is the teaching point and the patch says so: a devolution share is a promise about a pool the
Union itself defines, cesses and surcharges sit outside the pool, and the Commission's own request for
certified net proceeds is an admission that the base has to be disclosed before the share can be checked.

**One conflict in the sources, recorded and not resolved.** One news report of 5 February 2026 says the
Sixteenth Commission was constituted without terms of reference and with a three point task. The
Commission's own report, as reproduced in the Finance Ministry's explanatory memorandum laid with the Budget,
states that it was constituted "along with the Terms of Reference". **The patch follows the Government's own
document**, and the conflict is recorded here so that the Auditor can rule on it rather than discover it.

### 2.4 RBI gold repatriation, `16-external-sector-bop-forex.html`

**What the page said.** Forex reserves are foreign currency assets, gold, SDRs and the reserve tranche
position. Nothing on the 2024 movement, and no number.

**The dated record the patch adds.**

| Date | Holding | Where it was |
|---|---|---|
| 31 March 2023 | 794.63 tonnes | comparison year |
| **31 March 2024** | **822.10 tonnes** | **408.31** domestic, **387.26** with the Bank of England and the BIS, **26.53** on deposit |
| During 2023-24 | about **100 tonnes** moved from the United Kingdom to India | first transfer of that size since the **1991** pledge |
| **30 September 2024** | **854.73 tonnes** | **510.46** domestic, about **60 per cent**, **324.01** abroad, **20.26** on deposit |

Gold moved from **8.15 per cent** of reserves at end March 2024 to about **9.32 per cent** at end September
2024. The patch gives the three reasons in order, **cost**, **risk** and **accounting**, and gives the counter
argument as well, that gold abroad can be sold in a foreign market without export formalities.

---

## 3. Volume 2, History: three names, three dates, and one reference that can be named

### 3.1 Shankar Shah and Raghunath Shah

**What the pages said.** Chapter 17: "both were tied to mouths of British cannons and blown apart on 18
September 1857 **by Deputy Commissioner Clarke**". Chapter 26: "the **70 year old** Gond king", "poems in
**Bundeli and Gondi**", and "**Deputy Commissioner E. Clarke** arrested father and son on 14 September 1857".

**What holds.** The date is right. **18 September 1857** at Jabalpur is confirmed by the Madhya Pradesh
commemoration itself, which observes the day, and by the scholarly literature.

**What does not hold, and is removed or neutralised.**

1. **"Deputy Commissioner Clarke" and "Deputy Commissioner E. Clarke".** The accounts give the officer as
   **Clarke**, and one gives him as **Lieutenant General Clarke**, not as the Deputy Commissioner, and no
   initial is confirmed. The patch drops the rank and the initial and keeps the act.
2. **"70 year old".** No source states his age. It is removed.
3. **"Bundeli and Gondi".** The verses are recorded, and one invoking the goddess **Chandika** against the
   British survives in his hand; the language of composition is not settled in the sources that could be
   opened. The patch says "the local vernacular".

### 3.2 The gazetteer reference

The district gazetteer record exists and can be named. The passage is:

> At Jabalpur the Gond Raja family, who were the last surviving descendants of the Garha-Mandla dynasty,
> prepared to revolt against the British. Their plans were discovered and both the father, Shankar Shah,
> and his son, Raghunath Shah, were blown from guns.

It is carried in Philip McEldowney's study of the Central Provinces, which cites **Madhya Pradesh District
Gazetteers: Jabalpur (1968), pp. 84 to 89** and **Central Provinces District Gazetteers: Jubbulpore District
(1909), pp. 144 and 145**. The patch cites those pages **as quoted in that study**, and not as though the
gazetteer volumes had been read here.

**The blocker, named exactly.** The 1909 Jubbulpore volume is on the Internet Archive as
`in.ernet.dli.2015.206914`, and the 1968 Madhya Pradesh volume was not located in an openable copy. Neither
was opened for this pass, so the page numbers are attributed to the citing work and the citation says so.

### 3.3 Tantia Bhil

**What the page said.** "born c. 1842 in **Barda village, Khandwa**", captured in August 1889, tried at
Jabalpur, executed **4 December 1889**, with a correct and useful warning not to confuse him with **Tantia
Tope**, who was executed at Shivpuri in April 1859.

**What holds.** The death date, **4 December 1889**, at Jabalpur, is firm and is observed as **Balidan
Diwas**. The sentence of **19 October 1889** by the Jabalpur sessions court is also firm. The betrayal is
attributed to **Ganpat**, the husband of his formal sister, at Raksha Bandhan, which is consistent with a
capture in **August 1889**. The **Patalpani** memorial on the Khandwa line, and the state's renaming of the
station, are firm.

**What does not hold.** The birth year is given as **1840** in some accounts and **1842** in others, and the
birthplace is given variously as **Barda**, **Bardahir**, **Padlya** and **Pandhana**. The patch keeps the
year hedged as "about 1842" and moves the place to **Pandhana in East Nimar, now Khandwa district**, which is
common to the accounts, instead of naming a village that the sources dispute.

---

## 4. Invariants, as run on this branch

| Command | Result |
|---|---|
| `python3 tools/build_book.py` | book built |
| `python3 tools/nodash.py` | no dashes on the served surfaces |
| `python3 tools/verify_topic_acceptance.py --file`, 42 chapters | **42 PASS, 0 FAIL** |
| `python3 tools/check_copy.py` | 0 lines that talk about the page |
| `GATE_DATE=2026-11-12 bash tools/run_all_gates.sh --no-write` | **GREEN, twelve of twelve** |

**`python tools/build_book.py --volume all` does not exist and never has.** `build_book.py` takes neither
`--volume` nor `all`: its source root is fixed at `polity/book` in the constant at line 34, and its only
arguments are `--check` and `--stale`. The mission's invariant was run as `build_book.py` plus
`build_polity.py --check` plus `nodash.py`, which is what those three commands actually do. A volume selector
would have to be written before the command in the mission could be run as written.

---

## 5. What this return does not claim

It does not claim that Volumes 2 and 4 are synchronised, because their trees are not on this branch and the
patches have not been applied to them. It does not claim that any patch is correct beyond the sources named
in it. It does not dispose of any finding, does not touch `polity/audit/`, `polity/blueprints/` or the story
ledger, and it does not certify the volume.

It claims exactly this: the three Volume 1 items are present and were re-verified, one naming gap in the 106th
Amendment was closed in place, six patches for Volumes 2 and 4 are written, zero dash, dated, sourced, and
verified to apply clean to `origin/main`, and the twelve gates are green on `2026-11-12`.

**Open for the Chief Validator:** whether the two volumes are to be built into this branch at all, or whether
the sync lands on `origin/main` and on the `feature/history-*` branches. Until that is ruled, the patches in
`work/cross-corpus-2026/patches/` are the whole of the Volume 2 and Volume 4 deliverable.

*Submitted for Auditor 1's disposition.*
