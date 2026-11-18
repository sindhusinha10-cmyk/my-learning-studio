# Deliverable C: Release Gate Checklist Template (one page, unapplied)

Task: `factory-subarch-coverage-20261118-d1`. Status: `TEMPLATE_ONLY`.
Not applied to r4. Do not apply until D1, D2, D5, D6, D7 and D12 are decided.
Release authority is the owner. This checklist never approves.

## Target lock (fill before anything else)

| Field | Value |
|---|---|
| Subject and chapter | |
| Frozen file paths | |
| Byte sizes and SHA-256 (both artifact and claims file) | |
| Reviewed revision does any review name these bytes? | |
| Auditor / runner names, and their independence from the author | |

## Gate rows (verdict vocabulary: `MET`, `PARTIAL`, `BLOCKED`, `NOT_RUN`, `HOLD`)

| Gate | Evidence required | Blocking owner decision | Record that closes it | Verdict |
|---|---|---|---|---|
| A1 source | Every claim bound to an opened page with physical and printed page pair, extraction method, authority tier; stale-revision dispositions recorded | D5 rights and quotation | Re-issued source review at current bytes | |
| A2 teaching | Probe key inside the page and evidence boundary; instrument frozen; administered by a named non-author runner to at least 3 learners | D1, D2 History catalog scope | Beta records plus probe sheet under `qa-runs/BETA-*` | |
| A3 visual | Visual duty met exactly as chartered (no silent row redefinition); twin under the adjacency contract; greyscale and marker rules; unsupported rows visibly unsupported | D6 Display 01 family where subject is Polity 01 | Visual coverage audit at current bytes | |
| A4 technical | Dash scan, no-JS completeness, print CSS, link resolution in the serving layer, landmarks, screen reader and keyboard run by a named human | D12 r4 line for provenance form | AT transcript plus feature run log | |
| A5 release | Rights resolved for every learner-visible quotation; canonical line named; freeze register updated; owner approval recorded | D5, D12, and D7 where the count is cited | Owner decision record | |

## Mandatory critical-failure sweep (any hit forces `HOLD`)

K1 unsupported claim. K2 invented page. K3 fabricated artifact. K4
stale-hash review. K5 duplicate canonical conflict. K6 missing authorised
chapter. K7 visual without twin. K8 rights breach. K9 coaching handle.
K10 dash breach. K11 JS carrying content. K12 generated imagery as
evidence. K13 unrun test called pass. See `04-QUALITY-SCORECARD.md`.

## Verdict line

`HOLD` / `REVISE` / `EVIDENCED_PARTIAL` only. Never `APPROVED`, never
`RELEASED`. Highest honest state for the current pilot remains
`TEACHING_AND_TECHNICAL_CLOSED`.

## Preconditions before first application

1. D1 and D2 (History catalog), D5 (rights), D6 (Display 01 family), D7
   (Polity count), D12 (canonical r4 line) decided.
2. Named human runner exists for A2 and A4. Until then both stay `NOT_RUN`
   regardless of model assistance.
3. Proposed defect rows merged or rejected by the lead, so the sweep reads
   assigned IDs rather than proposals.
