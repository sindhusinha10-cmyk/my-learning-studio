# R2-045-HUMAN-RELEASE-PACKET

**Feature:** F-ACCESSIBLE-RELEASE. **Card:** the last child, which asks for a real human release
decision on an exact candidate.
**Status:** `PREPARED_PENDING_OWNER_DECISION`. Nothing in this packet is a release, an approval,
or an acceptance. The decision fields are empty on purpose.

---

## 1. What is being put in front of the owner

| Field | Value |
| :--- | :--- |
| Feature | F-ACCESSIBLE-RELEASE, accessible and rights-cleared release |
| Candidate under review | `work/topics/history-modern/legion/staging-h20/h20-staging.html` |
| Candidate bytes | 170,160 |
| Candidate SHA-256 | `a5845432fb7a5e088fd7bbb734527e7400141394fc6c907360d14a0fc1374de4` |
| Second surface reviewed | `work/topics/history-modern/legion/staging-h21/h21-staging.html`, 113,668 bytes, `28938bbe92dd3687f17a746f4767151278b088018ea8ea45ebb37a806d819c49` |
| Canonical chapter as it stands | `history/book/src/20-gandhian-era-mass-movements.html`, 30,638 bytes, `9a4e0def3f265ce8da46737bf3fbfe13be63c197bf094c32c718573ce4671b22` |
| Print export | `print/h20-print.pdf`, 552,870 bytes, 40 pages, `51f2c581cee6ce22e8d22b934e65399924ac1d01ae94debf9d30d33eb759b740` |
| Executing checkout | `arena/deepai-master-factory` at the commit that contains this packet |
| Reviewer | NOT RESERVED. The producer cannot review its own work. |

## 2. Evidence attached, and what each one actually is

| Evidence | Artifact | Nature |
| :--- | :--- | :--- |
| Execution record | `00-FEATURE-EXECUTION-RECORD.md` | route and scope truth |
| Accessibility scope | `a11y/A11Y-SCOPE-MATRIX.md` | planned matrix, risk based |
| Accessibility static checks | `a11y/KEYBOARD-AT-RUN.md`, `a11y/static_a11y_h20.txt`, `a11y/static_a11y_h21.txt` | byte level static scan only |
| Print inspection | `print/PRINT-PAGE-INSPECTION.md`, `print/inspection.json`, PDF | real export, real geometry |
| Rights ledger | `rights/RIGHTS-ASSET-AUDIT.md`, `rights/rights-ledger.tsv` | provenance audit, not legal advice. 50 rows: 17 declared, 33 owner decision |
| Release defects | `RELEASE-DEFECT-RETEST.md` | blocker ledger with retest conditions |

## 3. Open gates that make a release decision premature

1. `D-01` candidate and canonical bytes differ, so the released chapter is not the reviewed chapter.
2. `R2-045-ASSEMBLY-HANDOVER` has no receipt, so there is no accepted assembled book candidate.
3. No real assistive technology run and no keyboard-only human run has been executed by a human.
4. No automated accessibility audit tool verdict exists.
5. Rights: 17 referenced assets carry in-repo generation or authorship declarations, and 33 plate
   images in the `01-p01` to `01-p33` batch are NEEDS_OWNER_DECISION with blocking YES. The
   candidate under review references no external asset, so those 33 block the polity chapter pages,
   not this candidate. No legal opinion is given, and no asset is cleared.
6. `D-09` table split, `D-10` bottom margin, `D-11` side margin remain unrepaired, and `D-05` twin
   convention does not match the project invariant.
7. No independent reviewer has re-measured the repaired bytes.

## 4. Decision required from the owner

Fill exactly one row. This packet cannot fill it, and this session has no authority to fill it.

| Decision | Meaning | Owner initials | Date and time (IST) | Notes |
| :--- | :--- | :--- | :--- | :--- |
| APPROVE | release exactly the SHA-256 recorded in section 1 | | | |
| APPROVE WITH CONDITIONS | release after the listed repairs are verified | | | |
| REJECT | do not release, reasons recorded | | | |
| DEFER | keep the candidate unreleased | | | |

Conditions or reasons, if any:

```
(owner writes here)
```

## 5. What the owner is being asked to accept, in plain words

The owner is being asked to decide whether a 40 page, 10 table, 3 figure chapter about the Gandhian
era is good enough to be called released for a learner. The evidence says the content is present,
the static structure is largely clean, and the print export is real. The evidence also says the
chapter has no main landmark, four tables without a caption, one table that breaks across a page,
thin print margins, a twin convention that does not match the project invariant, and a mismatch
between the reviewed file and the canonical file. No human has used a screen reader on it. That is
the honest picture.

## 6. Explicit non-claims

- This session is not the Chief, not an integrator, and not the owner.
- No paid model was used for this feature work.
- No task was claimed from a canonical queue and no ownership was asserted over any chapter.
- No acceptance, no release, and no readiness state is claimed anywhere in this packet.
