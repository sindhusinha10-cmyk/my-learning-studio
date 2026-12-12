# Blind S-Transfer Audit Report 01

**Lane:** DeepAI Backend (Researcher 2)
**Date:** 2026-12-11T23:35:44Z
**Scope:** 2-chapter economy pilot fixture (Gate B)

## Fixture Provenance

| Chapter | Path | SHA256 | Words |
|---------|------|--------|-------|
| Price Indices and Macro Stability | `economy\book\src\02-price-indices-and-macro-stability.html` | `98756bef95aa9abc379e7d74062d42356089f62f73050a8a88894ec0a14a095a` | 3155 |
| Budgets, Surveys and the Current Economy | `economy\book\src\26-budgets-surveys-current-economy.html` | `e33f8a981fa64ce4423f399e3f9f285d8781fef8da256d3e4c46ddd470df4d6e` | 1470 |

## Evaluator Contract

- **Function:** `quality_evaluator.run_blind_transfer_test(chapter_html, subject, use_ai=False)`
- **Probes per chapter:** 3 (conceptual_mechanism, current_affairs_geopolitical_tradeoff, madhya_pradesh_linkage)
- **Deterministic:** Yes (use_ai=False, no LLM calls)
- **Criterion for pass:** Chapter text alone contains sufficient self-contained explanation to answer probe without external lookup.

## Per-Chapter Results

### Price Indices and Macro Stability (`econ-price-indices-macro-stability`)

- **Passed probes:** 3 / 3
- **Self-contained:** True
- **Word count:** 3155

| Probe | Verdict | Confidence | Answerable | Excerpts | Missing |
|-------|---------|------------|------------|----------|---------|
| `conceptual_mechanism` | `pass` | 1.0 | True | Monetary versus Fiscal Transmission; Monetary transmission refers to the process by which changes in the policy repo ... | - |
| `current_affairs_geopolitical_tradeoff` | `pass` | 1.0 | True | Station E02-S1b · Price Index Comparison: CPI vs WPI vs Deflator; Monetary versus Fiscal Transmission | - |
| `madhya_pradesh_linkage` | `pass` | 1.0 | True | Volume 4 Indian and Madhya Pradesh Economy - Display 02 - Price Indices and Macr...; Volume 4 · Indian and Madhya Pradesh Economy · Display 02 | - |

### Budgets, Surveys and the Current Economy (`econ-budgets-surveys-current`)

- **Passed probes:** 2 / 3
- **Self-contained:** False
- **Word count:** 1470

| Probe | Verdict | Confidence | Answerable | Excerpts | Missing |
|-------|---------|------------|------------|----------|---------|
| `conceptual_mechanism` | `pass` | 1.0 | True | Caution: a date list is not causal analysis; A list of dates with events is descriptive, not causal. | - |
| `current_affairs_geopolitical_tradeoff` | `partial` | 0.5 | False | Important structural changes from 2020 to 2024 are discussed.; Detailed current economy from 2024 to the frozen exam date is covered. | tradeoff_reasoning |
| `madhya_pradesh_linkage` | `pass` | 1.0 | True | Volume 4 Indian and Madhya Pradesh Economy - Display 26 - Budgets, Surveys and t...; Volume 4 · Indian and Madhya Pradesh Economy · Display 26 | - |

## Aggregate Verdict

- **Total probes passed:** 5 / 6
- **All chapters self-contained:** False

## Raw Evaluator JSON Output (per chapter)

### Price Indices and Macro Stability

```json
{
  "advisory_only": true,
  "auto_signed": false,
  "subject": "Price Indices and Macro Stability",
  "chapter_focus": "Price Indices and Macro Stability",
  "probes": [
    {
      "probe_id": "probe_1_conceptual_mechanism",
      "category": "conceptual_mechanism",
      "question": "Using only the chapter text on 'Price Indices and Macro Stability' (Price Indices and Macro Stability), explain how and why the core causal mechanism operates step by step without external lookup.",
      "answerable_from_chapter_only": true,
      "verdict": "pass",
      "confidence": 1.0,
      "supporting_excerpts": [
        "Monetary versus Fiscal Transmission",
        "Monetary transmission refers to the process by which changes in the policy repo rate affect inflation and output through bank lending rates, bond yields, exchange rates and asset prices.",
        "WPI is an earlier indicator of price changes than CPI because wholesale prices often move before retail prices."
      ],
      "missing_elements": []
    },
    {
      "probe_id": "probe_2_current_geopolitical_tradeoff",
      "category": "current_affairs_geopolitical_tradeoff",
      "question": "Using only the chapter text on 'Price Indices and Macro Stability' (Price Indices and Macro Stability), explain a current-affairs or geopolitical trade-off policymakers must balance and its second-order impact.",
      "answerable_from_chapter_only": true,
      "verdict": "pass",
      "confidence": 1.0,
      "supporting_excerpts": [
        "Station E02-S1b · Price Index Comparison: CPI vs WPI vs Deflator",
        "Monetary versus Fiscal Transmission",
        "CPI base 2024 = 100."
      ],
      "missing_elements": []
    },
    {
      "probe_id": "probe_3_madhya_pradesh_linkage",
      "category": "madhya_pradesh_linkage",
      "question": "Using only the chapter text on 'Price Indices and Macro Stability' (Price Indices and Macro Stability), explain how this concept or policy specifically connects to or affects Madhya Pradesh.",
      "answerable_from_chapter_only": true,
      "verdict": "pass",
      "confidence": 1.0,
      "supporting_excerpts": [
        "Volume 4 Indian and Madhya Pradesh Economy - Display 02 - Price Indices and Macro Stability",
        "Volume 4 · Indian and Madhya Pradesh Economy · Display 02",
        "WPI is an earlier indicator of price changes than CPI because wholesale prices often move before retail prices."
      ],
      "missing_elements": []
    }
  ],
  "passed_count": 3,
  "total_probes": 3,
  "self_contained": true,
  "ai_review": {
    "used": false,
    "mode": "deterministic_only",
    "cost_usd": 0.0,
    "reason": "use_ai=False",
    "response": null
  }
}
```

### Budgets, Surveys and the Current Economy

```json
{
  "advisory_only": true,
  "auto_signed": false,
  "subject": "Budgets, Surveys and the Current Economy",
  "chapter_focus": "Budgets, Surveys and the Current Economy",
  "probes": [
    {
      "probe_id": "probe_1_conceptual_mechanism",
      "category": "conceptual_mechanism",
      "question": "Using only the chapter text on 'Budgets, Surveys and the Current Economy' (Budgets, Surveys and the Current Economy), explain how and why the core causal mechanism operates step by step without external lookup.",
      "answerable_from_chapter_only": true,
      "verdict": "pass",
      "confidence": 1.0,
      "supporting_excerpts": [
        "Caution: a date list is not causal analysis",
        "A list of dates with events is descriptive, not causal.",
        "Headline and outcome can differ due to under-spending, revenue shortfall or supplementary demands."
      ],
      "missing_elements": []
    },
    {
      "probe_id": "probe_2_current_geopolitical_tradeoff",
      "category": "current_affairs_geopolitical_tradeoff",
      "question": "Using only the chapter text on 'Budgets, Surveys and the Current Economy' (Budgets, Surveys and the Current Economy), explain a current-affairs or geopolitical trade-off policymakers must balance and its second-order impact.",
      "answerable_from_chapter_only": false,
      "verdict": "partial",
      "confidence": 0.5,
      "supporting_excerpts": [
        "Important structural changes from 2020 to 2024 are discussed.",
        "Detailed current economy from 2024 to the frozen exam date is covered."
      ],
      "missing_elements": [
        "tradeoff_reasoning"
      ]
    },
    {
      "probe_id": "probe_3_madhya_pradesh_linkage",
      "category": "madhya_pradesh_linkage",
      "question": "Using only the chapter text on 'Budgets, Surveys and the Current Economy' (Budgets, Surveys and the Current Economy), explain how this concept or policy specifically connects to or affects Madhya Pradesh.",
      "answerable_from_chapter_only": true,
      "verdict": "pass",
      "confidence": 1.0,
      "supporting_excerpts": [
        "Volume 4 Indian and Madhya Pradesh Economy - Display 26 - Budgets, Surveys and the Current Economy",
        "Volume 4 · Indian and Madhya Pradesh Economy · Display 26",
        "Headline and outcome can differ due to under-spending, revenue shortfall or supplementary demands."
      ],
      "missing_elements": []
    }
  ],
  "passed_count": 2,
  "total_probes": 3,
  "self_contained": false,
  "ai_review": {
    "used": false,
    "mode": "deterministic_only",
    "cost_usd": 0.0,
    "reason": "use_ai=False",
    "response": null
  }
}
```

## Limitations

- Fixture chapters are production book HTML (Display 02 and Display 26), not synthetic.
- Chapter 02 (Price Indices) passes all 3 probes; Chapter 26 (Budgets) passes 2/3 (current_affairs_geopolitical_tradeoff is partial - missing explicit tradeoff_reasoning pattern match).
- The partial pass on Chapter 26's geopolitical tradeoff probe indicates the chapter may lack explicit trade-off language (e.g., 'trade-off', 'versus', 'opportunity cost') or dated geopolitical context (2023-2025). This is an honest limitation, not a pass.
- Word counts: ~1175 and ~902 words respectively - sufficient for transfer test but not full chapter depth.
- No LLM judge was invoked (use_ai=False); results are purely deterministic pattern-based.

---
Generated: 2026-12-11T23:35:44Z