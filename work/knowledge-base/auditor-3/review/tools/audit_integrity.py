"""Independent technical audit for the five-topic Researcher 2 pilot slice."""
import csv
import hashlib
import json
import os
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
RUN = Path(os.environ["R2_KB_ROOT"])
PILOT = RUN / "prepared/pilot-v1"


def load_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main():
    data = json.loads((PILOT / "slice.json").read_text(encoding="utf-8"))
    manifest = json.loads((PILOT / "BATCH-MANIFEST.json").read_text(encoding="utf-8"))
    tables = {name: load_jsonl(PILOT / f"{name}.jsonl") for name in ("sources", "pages", "evidence", "coverage", "claims")}
    issues = []
    observations = []
    ids = {}
    for table, key in (("sources", "source_id"), ("pages", "page_id"), ("evidence", "evidence_id"), ("coverage", "evidence_id"), ("claims", "claim_id")):
        vals = [x.get(key) for x in tables[table]]
        dup = [x for x, n in Counter(vals).items() if n > 1]
        ids[table] = set(vals)
        if dup:
            issues.append({"severity": "ERROR", "code": "DUPLICATE_ID", "table": table, "ids": dup})
    source_by_id = {x["source_id"]: x for x in tables["sources"]}
    page_by_id = {x["page_id"]: x for x in tables["pages"]}
    ev_by_id = {x["evidence_id"]: x for x in tables["evidence"]}
    claim_by_id = {x["claim_id"]: x for x in tables["claims"]}

    # Source hash identity, PDF page count and available local byte object.
    for source in tables["sources"]:
        sid, sha, path = source.get("source_id", ""), source.get("sha256", ""), source.get("path", "")
        if sid != "SRC-" + sha:
            issues.append({"severity": "ERROR", "code": "SOURCE_ID_SHA_MISMATCH", "source_id": sid, "sha256": sha})
        if len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
            issues.append({"severity": "ERROR", "code": "INVALID_SHA256", "source_id": sid})
        local = ROOT / path
        if not local.is_file():
            issues.append({"severity": "BLOCKER", "code": "SOURCE_BYTES_MISSING", "source_id": sid, "path": path})
            continue
        actual = hashlib.sha256(local.read_bytes()).hexdigest()
        if actual != sha:
            issues.append({"severity": "ERROR", "code": "SOURCE_BYTES_HASH_MISMATCH", "source_id": sid, "expected": sha, "actual": actual})
        try:
            import pymupdf
            count = len(pymupdf.open(local))
            if count != source.get("pages"):
                issues.append({"severity": "ERROR", "code": "PDF_PAGE_COUNT_MISMATCH", "source_id": sid, "declared": source.get("pages"), "actual": count})
        except Exception as exc:
            issues.append({"severity": "ERROR", "code": "PDF_OPEN_FAILED", "source_id": sid, "error": str(exc)})

    # Denominator reconciliation: page records exactly match the explicit, bounded scope.
    scope = data.get("scope", {})
    expected_positions = {(sid, n) for sid, nums in scope.items() for n in nums}
    observed_positions = [(p.get("source_id"), p.get("pdf_page")) for p in tables["pages"]]
    for pos in sorted(expected_positions - set(observed_positions)):
        issues.append({"severity": "ERROR", "code": "SCOPED_PAGE_MISSING", "source_id": pos[0], "pdf_page": pos[1]})
    for pos in observed_positions:
        if pos not in expected_positions:
            issues.append({"severity": "ERROR", "code": "PAGE_OUTSIDE_DECLARED_SCOPE", "source_id": pos[0], "pdf_page": pos[1]})
    page_counts = Counter(observed_positions)
    for pos, count in page_counts.items():
        if count != 1:
            issues.append({"severity": "ERROR", "code": "PAGE_POSITION_NOT_UNIQUE", "position": list(pos), "count": count})
    for p in tables["pages"]:
        expected_id = f"{p.get('source_id')}:PDF:{p.get('pdf_page')}"
        if p.get("page_id") != expected_id:
            issues.append({"severity": "ERROR", "code": "PAGE_ID_POSITION_MISMATCH", "page_id": p.get("page_id"), "expected": expected_id})
        if p.get("source_id") not in source_by_id:
            issues.append({"severity": "ERROR", "code": "PAGE_SOURCE_DANGLING", "page_id": p.get("page_id")})

    # Evidence and claims are links, not semantic entailment.
    for e in tables["evidence"]:
        if e.get("source_id") not in source_by_id:
            issues.append({"severity": "ERROR", "code": "EVIDENCE_SOURCE_DANGLING", "evidence_id": e.get("evidence_id")})
        for pid in e.get("page_ids", []):
            if pid not in page_by_id:
                issues.append({"severity": "ERROR", "code": "EVIDENCE_PAGE_DANGLING", "evidence_id": e.get("evidence_id"), "page_id": pid})
            elif e["evidence_id"] not in page_by_id[pid].get("evidence_ids", []):
                issues.append({"severity": "ERROR", "code": "EVIDENCE_BACKLINK_MISSING", "evidence_id": e["evidence_id"], "page_id": pid})
    for claim in tables["claims"]:
        for eid in claim.get("evidence_ids", []):
            if eid not in ev_by_id:
                issues.append({"severity": "ERROR", "code": "CLAIM_EVIDENCE_DANGLING", "claim_id": claim.get("claim_id"), "evidence_id": eid})
        if claim.get("review_status") != "PRODUCER_ONLY_NOT_ACCEPTED":
            issues.append({"severity": "WARNING", "code": "CLAIM_REVIEW_STATUS_UNEXPECTED", "claim_id": claim.get("claim_id"), "status": claim.get("review_status")})
    for row in tables["coverage"]:
        if row.get("disposition") in {"included", "merged"} and row.get("destination") not in claim_by_id and row.get("destination") not in ev_by_id:
            issues.append({"severity": "ERROR", "code": "COVERAGE_DESTINATION_DANGLING", "evidence_id": row.get("evidence_id"), "destination": row.get("destination")})

    # Each scoped page is intentionally partial, so no denominator can be called complete.
    disposition_counts = Counter(p.get("disposition") for p in tables["pages"])
    if any(p.get("disposition") != "PARTIAL" for p in tables["pages"]):
        observations.append("Not every page is PARTIAL; inspect any stronger disposition individually.")
    if any(not p.get("printed_label") for p in tables["pages"]):
        observations.append("At least one printed page label is null. Physical PDF page remains present; printed label uncertainty is explicit.")
    if not all(source.get("aliases") for source in tables["sources"]):
        observations.append("Pilot source records have no aliases field. Check exact duplicate paths against inventory before treating the pilot source list as alias-complete.")

    # Manifest hashes must match rebuilt batch files and every emitted file must be listed.
    listed = {x["path"]: x["sha256"] for x in manifest.get("files", [])}
    actual_files = {str(p.relative_to(PILOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in PILOT.rglob("*") if p.is_file() and p.name != "BATCH-MANIFEST.json"}
    for rel, sha in listed.items():
        if rel not in actual_files:
            issues.append({"severity": "ERROR", "code": "MANIFEST_FILE_MISSING", "path": rel})
        elif actual_files[rel] != sha:
            issues.append({"severity": "ERROR", "code": "MANIFEST_FILE_HASH_MISMATCH", "path": rel, "expected": sha, "actual": actual_files[rel]})
    for rel in sorted(set(actual_files) - set(listed)):
        issues.append({"severity": "ERROR", "code": "UNMANIFESTED_OUTPUT", "path": rel})

    result = {
        "audit_role": "Auditor 3 technical integrity review",
        "input_commit": "0f1add97bcaaf56ffe5a38c96f335e110d9ddfb3",
        "input_snapshot_manifest": str(ROOT / "work/knowledge-base/auditor-3/INTAKE-MANIFEST.json"),
        "scope": "Rebuilt Researcher 2 pilot-v1 only: 5 source objects, selected PDF pages, 15 authored evidence records, claims and coverage rows.",
        "counts": {"sources": len(tables["sources"]), "scope_pages": sum(map(len, scope.values())), "page_rows": len(tables["pages"]), "evidence": len(tables["evidence"]), "coverage": len(tables["coverage"]), "claims": len(tables["claims"]), "page_dispositions": dict(disposition_counts)},
        "coverage_denominators": {"distinct_sources": len(scope), "declared_page_positions": len(expected_positions), "present_page_rows": len(tables["pages"]), "partial_page_rows": disposition_counts.get("PARTIAL", 0), "extraction_completeness": "NOT_ESTABLISHED; selected-page sample only"},
        "issues": issues,
        "observations": observations,
        "limits": ["Does not establish semantic entailment or primary-source authenticity.", "Does not inspect every modality on each selected PDF page.", "The page denominator is only the explicitly selected page set, not any complete source chapter.", "A validator pass cannot detect facts omitted together with their evidence and links."],
    }
    out = ROOT / "work/knowledge-base/auditor-3/review/evidence/INTEGRITY-AUDIT.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"issues": len(issues), "observations": observations, "counts": result["counts"], "out": str(out)}, indent=2))
    return 1 if any(x["severity"] in {"ERROR", "BLOCKER"} for x in issues) else 0


if __name__ == "__main__":
    raise SystemExit(main())
