# Coordinator import provenance

**Maintainer:** DeepAI AVD Coordinator
**Purpose:** record exactly where the files in this directory and the mirrored audit came from, so nobody treats an imported file as automatically synchronized or as live proof of another session.
**Zero-Dash Status:** Certified clean by scanner (0 em-dashes, 0 en-dashes)

---

## 1. Import map

| File in this workspace | Source ref | Source commit | Method | Fidelity |
| :--- | :--- | :--- | :--- | :--- |
| `work/mailboxes/deepai-avd/coordinator/OWNER-TODO.md` | `origin/arena/0bc8aeb1-mp` | `b31483af` | `git show b31483af:<path>` | Byte identical, sha256 compared before edit |
| `work/mailboxes/deepai-avd/coordinator/COORDINATOR-STATUS.md` | `origin/arena/0bc8aeb1-mp` | `b31483af` | `git show b31483af:<path>`, then Coordinator sections appended | Original template text unchanged |
| `work/researcher-2/audits/CLAUDE-KIMI-EXECUTION-ALIGNMENT-CHECK.md` | `origin/arena/0bc8aeb1-mp` | `b31483af` | `git show b31483af:<path>` | Byte identical |

Retrieval command used, with no branch switch:

```
git fetch origin arena/0bc8aeb1-mp
git show b31483af:<path> > <local path>
```

Assigned branch of this session stayed `arena/deepai-master-factory`. No branch switch, no rebase, no checkout of the Researcher 2 branch.

---

## 2. Sync boundary

These files are imported copies. They do not update themselves. If Researcher 2 publishes a later revision of `OWNER-TODO.md` or of the alignment check on `arena/0bc8aeb1-mp`, this workspace will not see it until a later import is run and recorded here with the new commit.

The Owner requests inside `OWNER-TODO.md` are the Owner's text and are not edited by the coordinator. Coordinator responses live only in `COORDINATOR-STATUS.md`.

---

## 3. Superseded paths

| Older path created at `cead81f7` | Status |
| :--- | :--- |
| `work/mailboxes/deepai-avd-coordinator/DISPATCH.md` | Superseded by `work/mailboxes/deepai-avd/coordinator/`. Kept as a pointer so earlier mail is not lost. |
| `work/mailboxes/deepai-avd-coordinator/REPLY.md` | Superseded by `COORDINATOR-STATUS.md` for Owner items, and still used for fleet-wide relay notices. |
| `work/mailboxes/chief/DISPATCH.md` | Still the inbound channel to Chief. |
| `work/reports/COORDINATOR-ALIGNMENT-LEDGER.md` | Still the live queue and evidence trail. |
