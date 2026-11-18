# Production Queue

Status: ACTIVE, WITH A CATALOG CONFLICT RECORDED

Recorded: 2026-11-18

## Conflict to resolve before multi-book scheduling

`book/CHAPTER-INVENTORY-01.tsv` row `INV-HIS-VOL` says:

- Volume 2 History has no authorised chapter list in the fetched book branches.
- No volume book directory is present.
- Status: `PLANNED`.
- Audit: `NOT_STARTED`.
- Instruction: do not open production until current Polity and Economy queues have an audited closure path.

`history/work/HISTORY-VOLUME-ARCHITECTURE-01.md` separately defines 28 History modules in four parts.

These records conflict. The 1858 slice is owner-relayed and is already in progress under the master prompt. It does not settle the full History catalog. Do not invent an approved 28-module queue or a different count.

## Current unit

| Order | Book | Unit | Canonical topic | State |
|---|---|---|---|---|
| 1 | History | Crown Rule 1858 proving slice | `history-1858` | REVIEWED R4 COMMITTED, TEACHING AND TECHNICAL CLOSED, RELEASE HELD |

## After the 1858 slice

Follow the owner or Chief catalogue decision. The next candidates, in curriculum order, are the History modules that precede and follow 1858. Their exact identities and order must be reconciled with the approved registry before dispatch.

Do not silently treat 1858 as the first History module. It follows the earlier chronological modules.

## Other books

Polity, Economy, Geography and Language have their own POC topics in the master architecture. They remain queued behind the 1858 proving slice unless the owner changes priority.

- `polity-art136`: HOLD. The official Constitution text and an official law report or judgment are absent. The acquisition order is recorded in `work/topics/polity-art136/evidence/gaps.yaml`; every candidate claim remains `PENDING_SOURCE`. No authoring may start before the official Article 136 page is registered and reviewed.
- `economy-rbi-policy-tools`: charter only.
- `geography-malwa-bundelkhand`: charter only.
- `language-official-voice`: charter only.

## Rule

One active teaching unit at a time. Reviews for that unit may run concurrently. A blocked unit is parked with a return condition, and the next dependency-safe unit may start only after the current unit's safe work is exhausted.

## Completion states

- `DRAFT`: content exists, not reviewed.
- `SOURCE_REVIEWED`: source lane complete at a frozen revision.
- `TEACHING_REVIEWED`: independent teaching lane complete.
- `TECHNICALLY_CHECKED`: build, accessibility and print checks recorded.
- `ACCEPTED`: phase architect and Main Architect progression decisions recorded.
- `RELEASE_CANDIDATE`: matched revisions, rights and limitations recorded.
- `RELEASED`: owner authorization recorded.

Do not call a unit complete from file presence.
