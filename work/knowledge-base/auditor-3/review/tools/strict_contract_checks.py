"""Additional checks beyond Researcher 2's deliberately small starter validator."""
import hashlib
from pathlib import Path


def source_identity_errors(data):
    errors = []
    for row in data.get("sources", []):
        sid = row.get("source_id", "")
        sha = row.get("sha256", "")
        if len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
            errors.append("invalid_sha256:" + sid)
        if sid != "SRC-" + sha:
            errors.append("source_id_sha_mismatch:" + sid)
        for field in ("path", "title", "pages", "authority_status", "rights_status", "limitation"):
            if field not in row or row[field] in (None, ""):
                errors.append("source_missing_" + field + ":" + sid)
    return errors


def page_scope_errors(data):
    errors = []
    expected = {(sid, n) for sid, nums in data.get("scope", {}).items() for n in nums}
    observed = [(p.get("source_id"), p.get("pdf_page")) for p in data.get("pages", [])]
    for pos in expected - set(observed):
        errors.append(f"missing_scoped_page:{pos[0]}:{pos[1]}")
    for pos in observed:
        if pos not in expected:
            errors.append(f"page_outside_scope:{pos[0]}:{pos[1]}")
    for p in data.get("pages", []):
        expected_id = f"{p.get('source_id')}:PDF:{p.get('pdf_page')}"
        if p.get("page_id") != expected_id:
            errors.append("page_id_position_mismatch:" + str(p.get("page_id")))
    return errors


def coverage_destination_errors(data):
    evidence_ids = {x.get("evidence_id") for x in data.get("evidence", [])}
    claim_ids = {x.get("claim_id") for x in data.get("claims", [])}
    errors = []
    for row in data.get("coverage", []):
        disposition = row.get("disposition")
        destination = row.get("destination")
        if disposition == "included" and destination not in claim_ids:
            errors.append("included_destination_not_claim:" + str(row.get("evidence_id")))
        if disposition == "merged" and destination not in evidence_ids:
            errors.append("merged_destination_not_evidence:" + str(row.get("evidence_id")))
    return errors


def manifest_hash_errors(root, manifest):
    root = Path(root)
    errors = []
    listed = {x.get("path"): x.get("sha256") for x in manifest.get("files", [])}
    actual = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob("*") if p.is_file() and p.name != "BATCH-MANIFEST.json"}
    for rel, expected in listed.items():
        if rel not in actual:
            errors.append("manifest_file_missing:" + str(rel))
        elif actual[rel] != expected:
            errors.append("manifest_hash_mismatch:" + str(rel))
    for rel in set(actual) - set(listed):
        errors.append("unmanifested_file:" + rel)
    return sorted(errors)
