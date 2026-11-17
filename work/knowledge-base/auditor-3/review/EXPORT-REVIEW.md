# Auditor 3 — export and portability review

**Disposition: portable metadata/locator packets are technically usable as restricted review aids; not approved as external-AI source export or rights-cleared corpus.**

## Packet inspection

Inspected `EXTERNAL-AI-CONTEXT.md` and topic manifests for polity, history, economy, geography, and language in the rebuilt `prepared/pilot-v1/`. Packets contain 15 authored paraphrases, SHA-256 source identifiers, PDF locators, qualifications and an explicit `NOT ACCEPTED`/review-pending state. Raw source passages are withheld. No vector artifacts are present (`VECTOR_NOT_BUILT`), and no external AI was invoked.

Strengths: packets distinguish producer paraphrase from source prose, expose limitations, attach stable evidence identifiers and locators, and do not silently claim complete coverage. The batch manifest hashes every listed output file and the independent rebuild audit verified those hashes. A clean rebuild regenerated five packets and the 15 selected evidence records.

Portability gaps: two sources live in excluded caches, so a recipient without the required retrieval procedure cannot fetch the original bytes from the packet itself. Their supplied pinned third-party mirror metadata and hashes identify the restored bytes, but neither official-source authenticity nor permission to redistribute the PDF follows. Three other sources are tracked local files; paths are repository-relative and not a stand-alone package. A hash provides byte identity, not readable source access, title-page authentication, an edition, currentness, or rights. Printed labels are absent for some page rows; PDF page numbers are the durable locator. Packets omit raw passages, so external recipients cannot verify paraphrase fidelity without separately obtaining and reviewing source pages. The packets are not self-contained corpus exports and should not be presented as such.

## Safe export boundary

- Current safe-for-review fields: authored paraphrase, topic/evidence ID, source hash, PDF page locator, qualification, provenance/authority caveat, and an explicit partial/review-pending label.
- Not cleared: source PDFs, raw extracted text, screenshots/page images, copyrighted or third-party excerpts, or any item without an affirmative rights decision. Existing metadata-only/`NO_RAW_TEXT_EXTERNAL_EXPORT` labels must remain in force.
- Before any external-AI use: obtain the applicable permission/rights review, authenticate source identity/edition, provide lawful source access to the reviewer if needed, independently review the exact locators, and disclose the partial selection and dated/currentness limitations. A hash match and a successful pilot rebuild do none of those things.

## Reproducibility

The Auditor 3 run rebuilds the five context packets using the pinned pilot recipe after restoring the two cache sources and installing PyMuPDF in a temporary environment. The rebuilt manifest hashes reconcile. Producer input snapshot remains immutable; rebuilt packet outputs are in the isolated run copy. No external-AI request, browser run, vectors, or full-library corpus export was performed. This review is a restriction assessment, not legal advice or a rights clearance.
