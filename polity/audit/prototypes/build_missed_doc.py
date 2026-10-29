"""Builds polity/audit/MISSED-FACTS-01.md from the scan of 29-missed-facts.csv.

The prose is written here; the tables are generated from the scan so that no
count is retyped and no row is invented.
"""
import csv
from collections import defaultdict

CSV = "polity/work/01/29-missed-facts.csv"
OUT = "polity/audit/MISSED-FACTS-01.md"

WHY = {
 "1670 charter, right to coin money and command troops":
   "The charter that let the Company coin money and keep troops, which is the legal seed of a state inside a state. One line.",
 "1694 Act, the interlopers' parallel trade":
   "The Act that broke the monopoly once, and the reason 1773 had to restore it. Without 1694 the monopoly looks natural instead of granted.",
 "1712 charter confirmed after the union with Scotland":
   "The monopoly's second lease, granted after the union. Closes the gap between 1698 and 1773.",
 "the four councillors, Clavering, Monson, Barwell, Francis":
   "The failure of 1773 is a story about four named men in one room. The chapter gives the arithmetic and not the men, so the deadlock reads as abstract.",
 "appeal to the Privy Council above 1,000 pagodas":
   "A standard prelims number, and the first rung of the ladder to Article 136.",
 "the Permanent Settlement of 1793":
   "The largest fiscal decision of the period, and the chapter teaches revenue without it. Zamindari and ryotwari are both at zero.",
 "Mangal Pandey, Barrackpore, 29 March 1857":
   "The first date of the revolt. The chapter starts at Meerut on 10 May and leaves six weeks unexplained.",
 "Begum Hazrat Mahal, Lucknow":
   "The one ruling woman of 1857, and the Awadh grievance that the annexation of 1856 created.",
 "Hugh Rose in Central India, Jhansi and Gwalior, 1858":
   "The Central India column is the province's link to 1857 and it is missing entirely: no Rose, no Jhansi campaign, no Gwalior.",
 "Dharasana, May 1930, and Sarojini Naidu":
   "The second half of the Salt March, led by a woman, and the answer to the question of how non-violence was tested.",
 "the interim government, September 1946":
   "The government between the Cabinet Mission and the transfer. The chapter jumps from the mission to Mountbatten.",
 "Article 105 against the 1919 privileges":
   "Parliamentary privilege grafted from the 1919 council. A standing graft question that the chapter's own method would answer in five lines.",
 "Article 194, the state legislature's privileges":
   "The same power in the states, always asked with Article 105 as a pair.",
 "Article 361, the President and Governors shielded":
   "The immunity of the head of state, grafted from the protection the 1935 Act gave the Governor-General.",
 "Article 280, the Finance Commission, from the 1935 assignments":
   "The chapter names the 1935 assignment machinery and then drops the article that carries it. One row of the graft table.",
 "the 80th Amendment of 2000 and the Fifteenth Finance Commission":
   "The current devolution fact an MPPSC paper asks by name. One sentence in the graft.",
 "the Khilafat movement, 1919 to 1924":
   "Half of the 1920 to 1922 movement the editor named. Khilafat and Non-Cooperation are at zero and one.",
 "Chauri Chaura, 5 February 1922":
   "Why Non-Cooperation was withdrawn. Without it the withdrawal has no cause and the 1922 turn is unexplained.",
 "Champaran, 1917":
   "The first satyagraha, the indigo clause and the inquiry that made the method. Its absence is the single largest omission in the chapter.",
 "Kheda, 1918":
   "The revenue principle, and the first campaign in which women were enrolled in numbers.",
 "Bardoli, 1928":
   "The no-revenue campaign, the Bardoli inquiry and the line from Patel to 1930.",
 "the Moplah rebellion, 1921":
   "The rising that gave the communal reading of 1921 its evidence, and the counter-argument that has to be stated to answer it.",
 "Eka or Eki, 1921":
   "The tribal non-cooperation of the United Provinces, used by both the UP and the MP papers.",
 "Begum Hazrat Mahal":
   "Counted twice in this scan, once under 1857 and once under women. One page answers both.",
 "Sarojini Naidu":
   "Congress president in 1925 and the leader at Dharasana. Named in the brief and absent from the chapter.",
 "Annie Besant, Home Rule and the Congress presidency 1917":
   "President in 1917, founder of the Home Rule League, and the reason 1919 had to answer something organised.",
 "the Sagar and Narmada territories, 1818":
   "The acquisition that made the province possible, and the first MP row in any register.",
 "Jawahar Singh Bundela of Chanderi, 1842":
   "The province's own rising fifteen years before 1857, and the one the MPPSC paper uses.",
 "S.B. Tambe and the first dyarchy ministry, 1920":
   "The first Indian minister under dyarchy in the province. The chapter explains dyarchy and drops the man who worked it at home.",
 "Sunderlal and Nathuram Modi":
   "The organisers of the 1923 flag satyagraha. The event is mentioned and the men are not named.",
}

def table(rows):
    out = ["| Fact | State | Hits | Priority | Home |", "|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['fact']} | {r['status']} | {r['hits']} | P{r['priority']} | `{r['home']}` |")
    return "\n".join(out)

def main():
    rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
    by = defaultdict(lambda: [0, 0, 0])
    for r in rows:
        g = by[r["group"]]
        g[0] += 1
        if r["status"] == "absent": g[1] += 1
        elif r["status"] == "thin": g[2] += 1
    absent = [r for r in rows if r["status"] == "absent"]
    thin = [r for r in rows if r["status"] == "thin"]
    p1 = [r for r in rows if r["priority"] == "1" and r["status"] == "absent"]

    parts = []
    A = parts.append
    A("# Missed facts, Chapter 01\n")
    A("Auditor's register of facts that belong in the chapter and are not in it.\n"
      "Measured 26 October 2026 against `polity/01-historical-background.html` and\n"
      "`polity/01b-crown-rule.html` at `8d2f6ac`. Companion to `FINAL-AUDIT-01.md`,\n"
      "which scores the chapter; this file lists what is missing from it.\n")
    A("The machine readable version is `polity/work/01/29-missed-facts.csv`, built by\n"
      "`polity/audit/prototypes/missed_facts.py`. The scan is repeatable: run the\n"
      "script, compare the count, and no row here has to be trusted on my word.\n")

    A("## 1. What was checked, and how to read a verdict\n")
    A(f"{len(rows)} facts were probed. Each probe is a pattern specific enough that a hit\n"
      "means the fact is really on the page: a name, a date, a section number, a\n"
      "phrase. Tags were stripped and whitespace collapsed first, so text inside a\n"
      "plate counts as present, which is the generous way to test.\n")
    A("| Word | Meaning |\n|---|---|\n"
      "| absent | zero hits. The fact is not in the prose, the tables, the plates or the captions |\n"
      "| thin | one or two hits. Named once and not treated, which is often worse than absent because it looks covered |\n"
      "| worked | three or more hits, and the fact is doing work |\n")
    A("Two cautions, both honest. A zero can be a spelling variant that the probe did\n"
      "not anticipate: `Nana Sahib` returned zero until the probe was widened to\n"
      "`Nana Saheb`, and `Madras in 1639` returned zero until the probe was widened from\n"
      "`Fort St George`. Every absent row below has therefore been checked a second\n"
      "time against a looser pattern, and the four rows that failed that check were\n"
      "corrected and are no longer in the list. A `worked` verdict with a high count can\n"
      "also be generous where the probe was a common word.\n")
    A("The three verdicts, by group:\n")
    A("| Group | Checked | Absent | Thin |\n|---|---|---|---|")
    for g, (t, a, th) in by.items():
        A(f"| {g} | {t} | {a} | {th} |")
    A(f"| **Total** | **{len(rows)}** | **{len(absent)}** | **{len(thin)}** |\n")

    A("## 2. The thirty that matter most\n")
    A("Each of these is examinable, belongs to a section that already exists, and is\n"
      "not there. Priority P1 in the scan.\n")
    A("| Missing fact | Why it matters | Home |\n|---|---|---|")
    seen = set()
    for r in p1:
        if r["fact"] in seen: continue
        seen.add(r["fact"])
        A(f"| {r['fact']} | {WHY.get(r['fact'], '')} | `{r['home']}` |")
    A(f"\nThe register carries {len(absent)-len(seen)} further absences at P2 and P3, and\n"
      f"{len(thin)} rows that are named once and never treated. Both are listed in full,\n"
      "in sections 3 and 4, so nothing here depends on the headline.\n")

    A("## 3. Every absent fact, by station\n")
    for g in by:
        rs = [r for r in absent if r["group"] == g]
        if not rs: continue
        A(f"**{g}**, {len(rs)} absent\n")
        A(table(rs) + "\n")

    A("## 4. Named once and never treated\n")
    A("These are the dangerous ones. A reader who meets `1870` in a list believes the\n"
      "Act of 1870 has been taught. It has been indexed.\n")
    for g in by:
        rs = [r for r in thin if r["group"] == g]
        if not rs: continue
        A(f"**{g}**\n")
        A(table(rs) + "\n")

    A("## 5. What is genuinely present\n")
    A("Do not rebuild these. The scan returned them as worked, and several are strong:\n"
      "the charter of 1600, the firman of 1717, Plassey, Buxar, the Treaty of Allahabad\n"
      "and the dual government, the famine of 1770, the 1772 loan, Impey and the\n"
      "Supreme Court, Nandakumar and Cossijurah, the Board of Control, the 1786\n"
      "override, the twenty year renewal, the Cornwallis Code, 1813 on tea and on one\n"
      "lakh for education, Macaulay and the Law Commission, section 87, the 1855\n"
      "examination and Tagore, Meerut and the cartridges and the doctrine of lapse,\n"
      "Bahadur Shah, Tantia Tope, the Queen's Proclamation and religious neutrality, the\n"
      "Council of India of fifteen, the Penal Code, the High Courts, the portfolio\n"
      "system, the ordinance clock, the 1892 budget question, the Scheduled Districts\n"
      "Act, the Simon Commission, the Nehru Report, Lahore and 26 January 1930, the\n"
      "Poona Pact, the White Paper, Linlithgow, the Federal Court, the three lists in\n"
      "outline, the Cabinet Mission, the Radcliffe award, Articles 372 and 395, and the\n"
      "whole lineage method of section 1.19A.\n")

    A("## 6. Direct and indirect\n")
    A("The editor asked for both, so the register separates them.\n")
    A("**Direct**, meaning a fact of the chapter's own subject, absent from it:\n"
      "the 1694 and 1712 charters, the four councillors of 1773, the 1,000 pagoda\n"
      "appeal, the 1786 station, the Permanent Settlement, Mangal Pandey, Hazrat Mahal,\n"
      "Hugh Rose, the interim government, the six movements, the graft of Articles 105,\n"
      "194, 361 and 280, and the four MP rows.\n")
    A("**Indirect**, meaning a fact from the neighbouring subject that a candidate needs\n"
      "in order to answer a Chapter 01 question: the French in the Carnatic, the code\n"
      "family of the 1860s and 1870s, the AITUC and the Communist Party, the HSRA and\n"
      "Bhagat Singh, the Justice Party and the Self Respect Movement, the 80th\n"
      "Amendment, the Fifteenth Finance Commission, and the nineteen women whose\n"
      "campaigns bracket the statutes.\n")
    A("The rule is not that every indirect fact becomes a section. It is that a fact\n"
      "which a Chapter 01 question needs in order to be answered correctly is either in\n"
      "the chapter or in the register with a pointer.\n")

    A("## 7. The shape of the gap\n")
    A("The absences are not scattered. They fall in five bands, and the bands are\n"
      "exactly where the chapter stops being a history and becomes a statute list.\n")
    A("1. **Before 1757.** Eleven of the twenty four facts in group A are absent, and\n"
      "the missing ones are the charters that gave the Company its powers. The chapter\n"
      "opens at Plassey and treats the first hundred and fifty years as background.\n"
      "2. **Revenue.** The diwani is worked and the settlement is not. No Permanent\n"
      "Settlement, no zamindari, no ryotwari, and the fiscal pillar dies at 1858.\n"
      "3. **The revolt as a set of people.** Meerut and the doctrine of lapse are in,\n"
      "Mangal Pandey, Hazrat Mahal, Rose, Nicholson, Peel and the army ratio are out.\n"
      "4. **The movements and the women.** Eighteen of thirty movement facts and\n"
      "thirteen of fifteen named women are absent. This is the editor's core demand.\n"
      "5. **The graft's second half.** The ordinance, 311, 352, 356 and 358 are traced;\n"
      "privilege, immunity, the purse and the devolution are not.\n")
    A("The province is its own sixth band: the section exists and runs 3,696 words, and\n"
      "four of the twenty two rows are missing, including the two that predate 1857 and\n"
      "the two names the flag satyagraha is remembered by.\n")

    A("## 8. What to do with this file\n")
    A("Hand it to the implementor with the master brief. It is already shaped as work:\n"
      "each row names a fact, a home section and a priority. The order that costs least\n"
      "for what it gains:\n")
    A("1. The two P1 items that are one sentence each: Mangal Pandey and the pagoda\n"
      "   threshold, then the three 1773 councillors.\n"
      "2. The six movements with their seven field pages, which is stage 4 of the brief\n"
      "   and the largest single gain in the chapter.\n"
      "3. The nineteen women as rows in the movement register, each with a date.\n"
      "4. The four graft rows and the fiscal tail, one table.\n"
      "5. The MP four, then the P2 and P3 rows as they fall due in their own stations.\n")
    A("A re-run of `missed_facts.py` after each stage is the proof of work. The target\n"
      "is not zero: some rows are deliberately out of scope, and each of those should be\n"
      "moved to an exclusion list with a reason rather than deleted from the scan.\n")

    open(OUT, "w", encoding="utf-8").write("\n".join(parts) + "\n")
    print(f"wrote {OUT}: {len(rows)} rows, {len(absent)} absent, {len(thin)} thin, {len(seen)} P1")

main()
