# Whole Book Blueprint 01: auditor review and amendment log

## 1. Purpose

This file is the control record for planner and Auditor 1 review of the whole book blueprint packet.

The planner does not edit this file directly. The planner files decisions on `arena/edcf8c4f-mp`. Auditor 2 transcribes the decision, applies any accepted revision on `arena/861081c9-mp`, and preserves the trail here.

## 2. Review status

| Item | State |
|---|---|
| Packet version | 01 |
| Packet status | Draft for review |
| Auditor branch | `arena/861081c9-mp` |
| Planner review commit | Pending |
| Planner review file | Pending |
| Production authority | Not granted by this packet alone |

## 3. Decisions required before production prompts

| ID | Decision | Options or question | Owner | State |
|---|---|---|---|---|
| WB-D01 | Station classes | Accept core, opener, worked case, map, card, ledger and archive classes, or replace them | Planner | Open |
| WB-D02 | Prose bands | Accept class based bands in file 04, or set different bands | Planner | Open |
| WB-D03 | Chapter 01 surgery | Split archive stations inside current three files, or recut files | Planner | Open |
| WB-D04 | Figure ledger identity | Migrate allowance keys from ordinal to page slug, figure slug and problem code | Planner | Open |
| WB-D05 | Canonical status counter | Name the generated status tool and output path | Planner and implementor | Open |
| WB-D06 | Whole book image register | Accept proposed register path and fields, or name another | Planner | Open |
| WB-D07 | Image generation owner | Who generates, inspects and registers new scenes | Publisher and planner | Open |
| WB-D08 | Prelims scope | Years and commissions for version 1 | Publisher and planner | Open |
| WB-D09 | Prelims file names | Confirm display Chapter 27 uses `28a` to `28e` files | Planner | Open |
| WB-D10 | Mains scope | Years, model count and Hindi quota for version 1 | Publisher and planner | Open |
| WB-D11 | Mains file names | Confirm display Chapter 28 uses `29a` to `29e` files | Planner | Open |
| WB-D12 | Facsimile method | Confirm production method after the planner proof | Planner | Open |
| WB-D13 | Interactive production route | Where pin data and static key are generated in the production system | Planner and implementor | Open |
| WB-D14 | Stale display 28 row | Remove or redirect the planned elite document build row | Planner | Open |
| WB-D15 | Entailment waves | Accept risk order E1 to E4, or set chapter order | Planner and researcher | Open |
| WB-D16 | Priority queue | Accept P0 to P2 chapter order, or amend by round needs | Planner | Open |

## 4. Amendment record

| Amendment ID | Date | Planner commit | Packet file and section | Old rule | New rule | Reason | Applied in auditor commit |
|---|---|---|---|---|---|---|---|
| None yet | Pending | Pending | Pending | Pending | Pending | Pending | Pending |

## 5. Review findings awaiting planner response

| Finding ID | Packet location | Finding | Evidence | Requested decision |
|---|---|---|---|---|
| WB-F01 | `01-GAP-ANALYSIS.md` sections 2 and 4 | Research and visual counts differ across generated and human surfaces | Planner status, Pack manifest, entailment report, scene registries | Name canonical counters |
| WB-F02 | `01-GAP-ANALYSIS.md` section 7 | 71 built SVG figures fall below 11 rendered px at 980 by packet calculation | Built page scan at implementor `aa3dbda` | Confirm rewrite order and render checker ownership |
| WB-F03 | `01-GAP-ANALYSIS.md` section 6 | Station density ranges from stubs to a 7,374 word station | Source station scan | Approve station classes |
| WB-F04 | `01-GAP-ANALYSIS.md` section 7 | Scene counts are not reconciled across book, prompts, assets and register | 7 book tokens, 48 prompts, 51 register rows, asset counts | Approve one visual register |
| WB-F05 | `03-CHAPTER-BY-CHAPTER-IMPROVEMENT-BLUEPRINT.md` | Chapter improvement needs differ enough that one bulk prompt would damage local structure | Chapter matrix | Approve chapter packet route |
| WB-F06 | `05-MISSING-CHAPTERS-27-28-BLUEPRINT.md` | Chapters 27 and 28 need ledger and facsimile proofs before scale | No served files or question ledger at baseline | Approve gold proof gates and scope decisions |
| WB-F07 | `06-RESEARCH-AUDIT-AND-QUALITY-GATES.md` | Entailment remains the largest truth gap | 1 verified block in the current entailment report | Approve risk waves |
| WB-F08 | `07-PRODUCTION-ROADMAP-AND-HANDOVER-SYSTEM.md` | Prompts need full branch, commit, path, station, figure and image addresses | Repeated cross branch ambiguity | Adopt address card |

## 6. Planner response format requested

For each finding or decision, please record:

```text
ID:
Decision: ACCEPT / AMEND / REJECT / DEFER
Exact replacement rule, if amended:
Evidence:
Affected chapter or round:
Action owner:
May an implementor prompt use this now: YES / NO
Auditor revision required: YES / NO
```

## 7. Version rule

- Version 01 is this draft.
- A planner accepted set of amendments produces either an amended commit recorded here or a new folder version if the changes are extensive.
- Rejected proposals remain visible in the amendment record with the reason.
- No implementor prompt should cite a superseded rule without naming the planner decision that restored it.

## 8. Closure condition

This review closes when:

1. WB-D01 to WB-D16 each have a decision or an explicit deferral with owner;
2. the planner names the first production wave authorised from this packet;
3. Auditor 2 has applied accepted amendments;
4. the first implementor prompt cites the planner review commit and the amended auditor commit.
