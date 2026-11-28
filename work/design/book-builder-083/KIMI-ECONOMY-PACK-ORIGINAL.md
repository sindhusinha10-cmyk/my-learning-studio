# 3. NEXT DELIVERED  -  TOPIC 2 PACK: ECONOMY, RBI MONETARY POLICY TOOLS

Status banner: `artifact: draft pack (P0-P5 level)` · `claims: pending P1.5` · all rate values and institutional details are placeholders for verification, not asserted facts.

## 3.1 P0 Charter (draft)

```yaml
charter:
  topic_id: economy-rbi-tools
  outcome: "Given a monetary policy action, the learner traces its transmission path toward inflation and output, states at least one condition that can break the chain, and distinguishes the tools by where they sit on a bank's balance sheet"
  includes:
    - repo rate, standing deposit facility, marginal standing facility, CRR, SLR, open market operations at concept level
    - the corridor idea (floor and ceiling around the policy rate)
    - transmission mechanism with lags, stated as mechanism not guarantee
    - one worked illustrative scenario, labeled illustrative
  excludes:
    - full monetary theory (IS-LM, expectations-augmented models)
    - exchange-rate transmission channel depth
    - history of the RBI
    - fiscal-monetary interaction beyond one boundary note
  modes: [book, webapp]
  falsifiable_scope: "If a learner question cannot be answered without formal macro models, this charter is too narrow"
```

## 3.2 Context profile (cross-disciplinary scan, per the contract)

| Field | Value |
|---|---|
| Primary subject | Economy, monetary economics |
| Secondary disciplines | Banking (balance-sheet reasoning), Statistics (CPI, base year, as-of data), Polity (institutional design: Monetary Policy Committee, RBI Act framework) |
| Unit of analysis | Institution (central bank), instrument, market (bank funding), aggregate outcome (inflation) |
| Evidence types | RBI official statements and publications (primary for instrument definitions); data with as-of dates; mechanism reasoning |
| Likely misconception | See 3.3 |
| Operations | Trace (mechanism), compare (tools), compute (illustrative numbers), evaluate (when does it fail) |
| Cross-domain risk | Institutional claims (MPC composition, inflation target) are Polity-flavored and need the legal route's discipline: exact source, current status, as-of date |

## 3.3 P3 misconception hunt (draft, pending A2 confirmation)

1. **"Repo rate is the rate for government borrowing."** No: it concerns RBI lending to banks against securities. (Verify current definition wording against RBI sources.)
2. **"CRR is cash in the bank's vault."** No: it is a fraction of deposits parked with the RBI itself; vault cash does not count the way learners assume.
3. **"SLR is also kept with RBI."** No: SLR is maintained by the bank in approved liquid assets, which can earn a return. Same percentage-of-deposits shape, completely different balance-sheet location. This is the single most confusion-prone pair in the topic.
4. **"A rate cut reaches my loan EMI immediately."** Transmission has lags and leaks; external benchmark linking changed the speed but did not abolish delay. (As-of verification needed.)
5. **"Higher repo always reduces inflation."** Mechanism is not guarantee: supply-driven inflation, weak credit demand, or clogged bank balance sheets can break the chain. This is the transfer-critical misconception.
6. **"RBI decides rates alone and targets whatever it likes."** The MPC framework and the inflation target band are institutional facts with a statutory basis. (Exact composition and band: P1.5 task.)
7. **"OMO and repo are the same tool used twice."** Permanent vs temporary liquidity injection is the distinction that matters.

Claim checklist spine (P1 input): definition + balance-sheet location + return treatment for each of repo, SDF, MSF, CRR, SLR, OMO; corridor logic; MPC and target (institutional, as-of); transmission chain links; at least one official source per consequential claim, as-of dated.

## 3.4 P4 representation seeds and 3-option record (draft)

Per Part 4 section 4.5, POC-3:

- **Option A, mechanism chain (pure SVG, Q-M1):** policy action to bank funding cost to lending rates to credit and demand to inflation, lags drawn as visible delays, one "chain break" branch (ample liquidity plus weak credit demand). Recommended primary.
- **Option B, balance-sheet map (pure SVG, Q-P2):** where each tool sits on a stylized bank balance sheet; kills misconception 3 by position, not prose.
- **Option C, worked scenario stepper (pure SVG; webapp may add sliders):** illustrative numbers, clearly labeled illustrative, rates carrying as-of stamps.
- **Recorded non-use:** no generated imagery. No viewer question needs atmosphere; documented per the anti-quota rule. If A2 finds a real atmospheric question at peer review, a composite can be added, but the default is proof that we do not force images.

Falsification test: "Repo cut announced; banks do not lend. Trace what breaks." Mechanism understood means answerable; names memorized means stuck.

## 3.5 Verification register (P1.5 task list seed)

| Row | Claim | Source class | Status |
|---|---|---|---|
| rbi-vr-01 | Current repo, SDF, MSF values and corridor widths | RBI official, as-of dated | Pending; do not hardcode any number |
| rbi-vr-02 | CRR, SLR definitions, base (NDTL), return treatment | RBI official | Pending |
| rbi-vr-03 | MPC composition, inflation target band, statutory basis | RBI Act as amended / official | Pending |
| rbi-vr-04 | External benchmark lending rate linkage, current status | RBI official, as-of dated | Pending |
| rbi-vr-05 | Transmission lag estimates | Official or scholarly, locator required | Pending; render uncertainty dashed |

---

