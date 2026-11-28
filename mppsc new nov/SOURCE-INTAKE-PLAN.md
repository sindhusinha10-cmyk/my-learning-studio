# First milestone: put all authorized books in the new project properly

Status: PLAN. No host-side collection has been executed by creating these documents.

## 1. Reconcile the real host

Chief identifies the actual current repository and authorized MPPSC source root from existing configuration/manifests. Prior mail names a Windows root; treat that as a clue, not verified current access. Read the existing corpus inventory and converter claims first. Confirm only genuinely missing path/permission information with the Owner, once and with a recommended resolution.

Do not scan unrelated folders, private home directories, credentials or external drives. Do not download replacement books or externally upload PDFs without authority.

## 2. Inventory before copy

For every permitted source file record a stable source ID, source-relative path, byte size, SHA-256, subject, title/edition/language evidence, readability state and expected page count. Keep unknown bibliographic fields unknown. Identify existing transcript/conversion jobs and current owner.

Distinguish books, slide decks, syllabi, question collections and other resources. The Owner's phrase all books does not authorize dropping supporting authorized resources; classify and retain them in the inventory. Do not blindly treat every PDF as a distinct book.

Exact-byte duplicates may share one canonical copy with all source aliases retained. Different editions/scans and multipart volumes remain distinct until inspected. Never silently merge books, delete duplicates or change multipart order.

The earlier 469-PDF count is a reported baseline, not a fixed required total. Recompute from the authorized inventory and explain additions/exclusions. Inventory encrypted, corrupt and unreadable files as blockers rather than omit them.

## 3. Destination layout

Use `mppsc new nov/sources/pdfs/<subject>/<source-id>/<original-basename>.pdf` on the actual host. Preserve original names inside collision-safe ID directories. Keep title/edition in the manifest rather than relying on guessed renames.

Suggested subject classes are History/Modern, History/Ancient, History/Medieval, MP-specific, Polity, Economy, Geography, Science, Environment, Language, Exam and Unclassified, adapted to the actual inventory. These are organizational labels, not a preapproved book TOC. Cross-subject applicability is metadata, not a reason to create untracked duplicate copies.

Do not follow symlinks outside authorized roots. Exclude destination/cache directories from source scanning. Validate resolved paths to prevent recursive intake and traversal.

## 4. Copy transaction

Copy, do not move originals. Check free space and permission before a batch. Use temporary destination names, verify bytes/hash and then atomically finalize where supported. Do not overwrite a different file at an existing destination.

Write progress to a resumable private ledger with per-file states: inventoried, copying, verified-copy, failed, blocked, duplicate-alias. After an interruption, reconcile existing bytes before retrying. Mark verified only after actual checksum equality.

Do not let an AI-generated filename or command invoke arbitrary shell operations. Use a reviewed bounded copy tool with explicit roots. Installation, elevation or storage expansion needs existing authorization or a single precise escalation.

## 5. Manifest fields

- source_id and source_kind.
- subject_tags and source-relative aliases.
- title, author, edition, language and evidence references or unknown.
- original_sha256, original_bytes and original PDF sheet count where readable.
- logical destination reference and verified destination SHA-256/bytes.
- copy_state, error, attempt count and resume information.
- rights/access classification and permitted use.
- transcript_ref/hash/state and page-accounting state separately.
- quality_review_ref/state and known defects.
- topic_mapping/utilization state separately.
- current task owner and existing claim references.

Do not commit private absolute paths or complete copyrighted content to a public repository. Store operational manifests privately where necessary; publish a sanitized metadata summary only after review.

## 6. Ready-for-conversion evidence

Every authorized inventory item has a disposition. All expected destination copies have verified hashes. Duplicate/edition/multipart decisions are recorded. Failed/unreadable/missing sources remain visible. Original files remain unchanged.

Report counts by source and subject, expected versus verified bytes and unresolved blockers. Link the actual ledger, not only a screenshot. A directory containing PDFs is not proof that every expected book arrived.

## 7. Transcripts are the next distinct job

Reuse the existing 081 converter after reconciling prior outputs. One complete faithful UTF-8 MD/text file per distinct book/edition, plus page/block provenance and raw backups. Verify actual Devanagari support before Hindi OCR. Keep unresolved tables, labels and scanned regions explicit.

Do not rerun prior Grover/NCERT/slide claims blindly. Inspect actual output hashes, completeness and review evidence first. Do not call sample anchor maps complete transcripts. Avoid copying any previously exposed credentials into the new project.

Full transcripts and source renders stay private. They are ignored by this folder's Git rules as defense in depth, but access control and actual host storage permissions are still required.

## 8. Owner-facing first result

The UI should eventually show Sources with actual counts and per-book state, including what has been collected, converted, quality-checked and remains blocked. Show the real collection while it progresses. No prefilled all-books-ready state.

Chief returns a concise consolidated report automatically through the configured message thread. DeepAI returns its actual collection/conversion findings in the same Owner conversation, independently attributed. Do not make the Owner relay messages between them.
