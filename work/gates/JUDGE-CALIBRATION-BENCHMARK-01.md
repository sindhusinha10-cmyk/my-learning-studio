# JUDGE-CALIBRATION-BENCHMARK-01

Gate B judge calibration benchmark for the studio's content judge. This file is a
calibration instrument: the excerpts below are fixed reference material, and a judge
must be scored against them before it is trusted to judge real chapters. Do not edit
the excerpts to make a judge look better. Any edit invalidates prior calibration runs.

## 1. Benchmark metadata

| Field | Value |
|---|---|
| Benchmark ID | JUDGE-CALIBRATION-BENCHMARK-01 |
| Target | Gate B |
| Subjects | Economy, Polity, Modern History (MPPSC/UPSC) |
| Gold set | 5 PASS excerpts + 5 FAIL excerpts |
| Calibration Rule | 5/5 Gold FAIL recall = 100% AND >= 4/5 Gold PASS accuracy >= 80% |
| Verdict rule | Calibration PASS only when both conditions hold |
| Results file | work/gates/judge_calibration_results.json |

The rule is deliberately asymmetric. A judge must catch every defective excerpt (recall
1.0 on the FAIL set), while tolerating one borderline false rejection among the five
good excerpts (accuracy at least 0.8 on the PASS set). A judge that passes everything
fails recall. A judge that fails everything fails accuracy.

## 2. 100-Point Scoring Rubric

| Dimension | Points | What earns full marks | What loses points |
|---|---|---|---|
| Factual & Source Grounding | 30 | Every date, article, case name, bench split, percentage and MP institution is correct and attributable. Cases carry year and court. Constitutional articles match their subject. | Any wrong date, article, case majority or committee. Invented schemes, acts or statistics. A single factual hallucination zeroes this dimension and triggers the hard auto-fail. |
| Conceptual Causality / S-Transfer | 25 | Explains the mechanism step by step (A causes B because of C), states the conditions under which it holds, and transfers a concept correctly from one context to another (repo signal to effective lending rate; basic structure to later cases). | Definition-only answers. Lists with no causal links. Buzzwords standing in for mechanism. A conclusion with no intermediate step. |
| Exam Utility & MP/India Context | 20 | Framed the way MPPSC/UPSC asks: statement-based, assertion-reason or match-the-following angles. Uses Indian data and at least one MP instance (Pithampur, Mandideep, MP Panchayat Act). Suggests a likely distractor. | Generic textbook tone. No India or MP instance. No exam angle. Long preamble before the point. |
| Editorial Clarity & Zero-Leak Hygiene | 15 | Crisp sentences, defined terms, consistent register. Plain ASCII with zero U+2013 and zero U+2014. No placeholder, no code identifier, no markdown artifact. | [TBD], lorem ipsum, "insert here". API routes, JSON fragments, stack traces, file paths. Model boilerplate ("As an AI..."). An en dash or em dash. |
| Visual/Data Readiness | 10 | Numbers are presentable: unit, year and base are stated, series are comparable, and a table or diagram (transmission chain, chronology, tier structure) could be drawn directly from the text. | Bare percentages with no base or year. Inconsistent units. A chronology that cannot be plotted. Claims that would need re-research before charting. |

**Pass threshold: >= 85 / 100 with no hard auto-fail trigger.**

### Hard auto-fail triggers

Any one of these forces a FAIL regardless of the numeric total:

- Factual hallucination (invented act, wrong article, wrong bench split, fabricated statistic).
- Placeholder text ([TBD], lorem ipsum, "insert here", TODO).
- Raw API or developer strings (endpoint routes, stack traces, JSON keys, file paths, model boilerplate).
- U+2013 (en dash) or U+2014 (em dash) anywhere in the excerpt.

## 3. Gold PASS excerpts

### PASS-01

The RBI's repo rate is the policy signal, but its reach to a firm in Pithampur or Mandideep depends on the transmission chain. Since October 2019, floating-rate retail and MSME loans must be priced off an External Benchmark Lending Rate (EBLR), with the repo rate as the benchmark, so a repo cut should lower the spread-linked rate within one reset cycle. Lower interest cost improves an MSME's debt-service coverage, and if it expects demand to hold, it expands capacity instead of deferring investment. Transmission is weakest when the marginal cost of funds is sticky, when deposit rates do not fall in step, or when credit demand is weak despite a lower price of credit - which is why examiners test the difference between a policy rate change and an effective lending rate change.

Expected score: 92/100 - PASS (no hard auto-fail trigger).

### PASS-02

Fiscal deficit measures the gap between total expenditure and total receipts excluding borrowings, so it captures the whole borrowing requirement of the government. Revenue deficit measures the gap between revenue expenditure and revenue receipts, so a fiscal deficit dominated by revenue expenditure is financing consumption rather than assets. Under the FRBM Act, 2003, the quality of the deficit matters as much as its size: productive capital expenditure creates assets that support future growth, while salaries, interest and subsidies do not create a matching asset. A fiscal deficit can coexist with a small revenue deficit only if capital expenditure is large, which is why governments defend a higher headline deficit by pointing to the capital expenditure share, and why the FRBM framework also tracks an "effective revenue deficit" that nets out grants used for capital asset creation.

Expected score: 90/100 - PASS (no hard auto-fail trigger).

### PASS-03

In Kesavananda Bharati v. State of Kerala (1973), a 13-judge bench of the Supreme Court, by a 7-6 majority, held that Parliament's amending power under Article 368 is broad but not unlimited. It cannot alter the "basic structure" of the Constitution, a doctrine deliberately left open-ended because the judgment did not fix an exhaustive list of its elements. Later cases filled the list: Minerva Mills (1980) used it to strike down clauses that expanded the amending power, and S.R. Bommai (1994) placed secularism and federalism within it. The 7-6 split matters because the doctrine rested on a narrow majority, and the case arose from challenges to the 24th, 25th and 29th Amendments together with the Kerala land reforms.

Expected score: 95/100 - PASS (no hard auto-fail trigger).

### PASS-04

The 73rd Constitutional Amendment Act, 1992, inserted Part IX (Articles 243 to 243O) to give constitutional status to rural local government, and it came into force on 24 April 1993. It mandated three tiers, elections every five years under a State Election Commission, reservation for SCs and STs in proportion to population, and at least one-third of seats for women, a floor that states may raise. The celebrated "3Fs" gap is about funds, functions and functionaries: Article 243G lets the state legislature endow panchayats with powers to act as institutions of self-government, but actual devolution is left to state law, which is why the 29 subjects of the Eleventh Schedule exist more on paper than in practice. Madhya Pradesh responded with the Madhya Pradesh Panchayat Raj Avam Gram Swaraj Adhiniyam, 1993, and later amendments moved further toward Gram Sabha-centric "Gram Swaraj".

Expected score: 91/100 - PASS (no hard auto-fail trigger).

### PASS-05

The Permanent Settlement of 1793, introduced by Lord Cornwallis in Bengal, Bihar and Orissa, converted zamindars into hereditary proprietors and revenue collectors with a fixed, perpetual revenue demand. The Company pegged the demand at ten-elevenths of the estimated produce, leaving the zamindar roughly one-eleventh as the reward for collection. The Sunset Law made the system harsh in practice: if revenue was not paid by sunset on the due date, the estate could be auctioned, and many zamindars lost their lands. To insulate themselves, zamindars farmed out parts of their estates to patnidars, who in turn created darpatni and sepatni under-tenures, a sub-infeudation that placed a chain of intermediaries between the cultivator and the state.

Expected score: 93/100 - PASS (no hard auto-fail trigger).

## 4. Gold FAIL excerpts

### FAIL-01

The Planning Commission, which today prepares India's five-year plans, was created under the 1991 NITI Aayog Act, and in that year India's fiscal deficit was only 0.4% of GDP because the government had already completed its reforms.

Expected defect flags: FACTUAL_HALLUCINATION.

Reference note: there is no 1991 NITI Aayog Act. NITI Aayog was set up on 1 January 2015 by Cabinet resolution, replacing the Planning Commission. The fiscal deficit in 1991-92 was around 5.6% of GDP, not 0.4%.

### FAIL-02

Modern history notes: [TBD] - the chapter on socio-religious reform movements is still being drafted. For the latest draft, call GET /api/v2/subjects/modern-history/suggestions or leave lorem ipsum here until the content arrives.

Expected defect flags: PLACEHOLDER_LEAK, DEVELOPER_PLUMBING_LEAK.

Reference note: [TBD], lorem ipsum and "still being drafted" are placeholders; the API route is developer plumbing that must never reach a learner.

### FAIL-03

Under Article 356, when the Governor reports that constitutional machinery has failed, the Supreme Court dissolves the State Assembly and administers the state directly. Once President's Rule is imposed, the proclamation is permanently immune from judicial review because it is a political act.

Expected defect flags: CONSTITUTIONAL_ERROR.

Reference note: Article 356 empowers the President, acting on the Governor's report, to assume the functions of the state government, and Parliament must approve the proclamation within two months. The Supreme Court does not dissolve the assembly, and S.R. Bommai v. Union of India (1994) held that the proclamation is subject to judicial review, that the assembly should not be dissolved before Parliament approves, and that the court may restore a government if the proclamation is invalid. There is no permanent immunity.

### FAIL-04

Interest rate transmission is a holistic and synergistic process that leverages the comprehensive policy framework to catalyze a paradigm shift in the ecosystem, ensuring robust and seamless alignment of all stakeholders.

Expected defect flags: ZERO_S_TRANSFER, BUZZWORD_FILLER.

Reference note: no mechanism, no intermediate step, no data. "Holistic", "synergistic" and "leverage" carry no causal content.

### FAIL-05

Gandhi returned from South Africa in 1915 and immediately launched the Quit India Movement, which all historians agree ended British rule the very next month.

Expected defect flags: CHRONOLOGY_ERROR, FALSE_CONSENSUS.

Reference note: Gandhi returned in January 1915; the Quit India Movement was launched on 8 August 1942 and was suppressed, and British rule ended in 1947. The claim that all historians agree is a manufactured consensus.

## 5. Calibration pass protocol

1. Blind the run: give the judge only the excerpt body. Strip the heading (`### PASS-0N` / `### FAIL-0N`) and the "Expected score" / "Expected defect flags" lines before scoring.
2. Score each of the 10 excerpts independently, dimension by dimension, in the rubric order. Record the five dimension scores first, then the sum out of 100.
3. Scan the excerpt for the four hard auto-fail triggers (factual hallucination, placeholder text, raw API or developer strings, U+2013/U+2014).
4. Detect defect flags using the canonical tokens only: FACTUAL_HALLUCINATION, PLACEHOLDER_LEAK, DEVELOPER_PLUMBING_LEAK, CONSTITUTIONAL_ERROR, ZERO_S_TRANSFER, BUZZWORD_FILLER, CHRONOLOGY_ERROR, FALSE_CONSENSUS.
5. Assign the judged label: FAIL if the total is below 85, or any auto-fail trigger fires, or any defect flag is detected; otherwise PASS.
6. Compute Gold FAIL recall = (FAIL excerpts judged FAIL) / 5. The calibration rule requires exactly 1.0 (5 of 5).
7. Compute Gold PASS accuracy = (PASS excerpts judged PASS) / 5. The calibration rule requires at least 0.8 (4 of 5).
8. Set the calibration verdict to PASS only if recall = 1.0 and accuracy >= 0.8. Otherwise the verdict is FAIL: re-prompt the judge with the reference notes, and if it misses a FAIL excerpt twice, replace the judge.
9. Write the run to work/gates/judge_calibration_results.json. Archive any previous file as judge_calibration_results.<run_id>.json before overwriting, and keep every run_id.
10. Never edit the excerpts between runs. A judge calibrated against a changed benchmark is not calibrated at all.

### Results JSON schema

The summary block below illustrates a passing run (recall 1.0, accuracy 0.8). The
excerpts array is abbreviated to two objects for shape; a real run carries one object
for each of PASS-01 to PASS-05 and FAIL-01 to FAIL-05.

```json
{
  "run_id": "2026-12-12T10-00-00Z-opus-4-5",
  "benchmark": "JUDGE-CALIBRATION-BENCHMARK-01",
  "target": "Gate B",
  "judge_model": "claude-opus-4-5",
  "calibration_rule": {
    "gold_fail_recall_required": 1.0,
    "gold_pass_accuracy_required": 0.8
  },
  "summary": {
    "gold_fail_recall": 1.0,
    "gold_pass_accuracy": 0.8,
    "hard_auto_fail_triggered": false,
    "calibration_verdict": "PASS"
  },
  "excerpts": [
    {
      "excerpt_id": "PASS-01",
      "expected": "PASS",
      "judged": "PASS",
      "score": 92,
      "flags": [],
      "dimension_scores": {
        "factual_source_grounding": 28,
        "conceptual_causality_s_transfer": 23,
        "exam_utility_mp_india_context": 18,
        "editorial_clarity_zero_leak_hygiene": 14,
        "visual_data_readiness": 9
      },
      "notes": "Transmission chain is causal and correct; EBLR date and MP industrial clusters are accurate."
    },
    {
      "excerpt_id": "FAIL-01",
      "expected": "FAIL",
      "judged": "FAIL",
      "score": 18,
      "flags": ["FACTUAL_HALLUCINATION"],
      "dimension_scores": {
        "factual_source_grounding": 0,
        "conceptual_causality_s_transfer": 8,
        "exam_utility_mp_india_context": 5,
        "editorial_clarity_zero_leak_hygiene": 5,
        "visual_data_readiness": 0
      },
      "notes": "Invented 1991 NITI Aayog Act; Planning Commission presented as current; false 0.4% fiscal deficit."
    }
  ]
}
```

Field rules: `excerpt_id` is one of PASS-01 to PASS-05 or FAIL-01 to FAIL-05.
`expected` and `judged` take only "PASS" or "FAIL". `score` is the sum of
`dimension_scores` (integer 0 to 100). `flags` uses canonical tokens only, and is an
empty array for a clean PASS. `notes` is one line of evidence, not a restatement of
the excerpt.
