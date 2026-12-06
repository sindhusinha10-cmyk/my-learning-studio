"""Step 5 acceptance gate (fail-closed).

Verdicts:
  ACCEPTED    - every check passed (manifest bytes, checker results, owner signature).
  HELD_STEP3  - artifacts are consistent but the owner has not signed acceptance.
  REJECTED    - any missing/stale/mismatched evidence.

Inputs (relative to root_dir, which is the directory that contains runtime/):
  runtime/step5/manifest.json          {relative_path: sha256}
  runtime/step3/checker_results.json   all checkers must have ok=true
  runtime/step5/owner_acceptance.json  {status, artifact_sha256, signed_by, signed_at}
  runtime/reports/subjects/<subject>/<step>/<pillar>.json
                                       validation and testing for Steps 0 to 4, read
                                       through step0/subject_reports.py; per pillar
                                       fallback to the legacy tree
                                       runtime/<step>/validation_reports/<subject>/

Output:
  runtime/step5/verdict.json

CLI: python acceptance_gate.py [--root DIR]   exit 0 only on ACCEPTED.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

ACCEPTED = "ACCEPTED"
HELD_STEP3 = "HELD_STEP3"
REJECTED = "REJECTED"

MANIFEST_REL = "runtime/step5/manifest.json"
CHECKER_REL = "runtime/step3/checker_results.json"
OWNER_REL = "runtime/step5/owner_acceptance.json"
VERDICT_REL = "runtime/step5/verdict.json"
BOOK_REL = "runtime/step4/book.html"

# Amendment 001: every subject must carry deterministic validation and testing
# reports for Steps 0 to 4. Gate state is never taken from AI advisory output.
SUBJECT_STEPS = ("step0", "step1", "step2", "step3", "step4")
SUBJECT_KINDS = ("validation", "testing")
SUBJECT_PASS = "PASSED"
SLUG_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")

STEP0_DIR = Path(__file__).resolve().parent.parent / "step0"


def _subject_reports_module():
    """The one reader of the canonical report tree, step0/subject_reports.py."""
    if str(STEP0_DIR) not in sys.path:
        sys.path.insert(0, str(STEP0_DIR))
    import subject_reports
    return subject_reports


def _rel(root: Path, path: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def _discover_subjects(sr, root: Path, reasons: list[str]) -> set[str]:
    """Subjects named by the canonical tree, plus any only the legacy tree still holds.

    A directory whose name is not already a canonical slug is a named reason, never
    silently skipped, so a report cannot hide under an alias or a malformed name.
    """
    discovered: set[str] = set(sr.read_index(root).keys())
    bases = [("canonical", sr.reports_root(root) / "subjects")]
    home = sr.runtime_home(root)
    bases += [(step, home / step / "validation_reports") for step in SUBJECT_STEPS]
    for label, base in bases:
        if not base.is_dir():
            continue
        for child in sorted(base.iterdir()):
            if not child.is_dir():
                continue
            name = child.name
            try:
                slug = sr.sanitize_slug(name)
            except sr.SubjectError:
                slug = None
            if slug is None or slug != name or not SLUG_RE.fullmatch(name):
                reasons.append(f"invalid subject report directory: {label}/{name}")
                continue
            if label == "canonical":
                has_pillar = any((child / step / (kind + ".json")).is_file()
                                 for step in SUBJECT_STEPS for kind in SUBJECT_KINDS)
            else:
                has_pillar = any((child / ("latest_%s_%s.json" % (label, kind))).is_file()
                                 for kind in SUBJECT_KINDS)
            if has_pillar:
                discovered.add(slug)
    return discovered


def _read_pillar(sr, root: Path, step: str, kind: str, slug: str) -> tuple[str, str, str | None]:
    """Return (status, source, reason) for one pillar. Canonical first, legacy per pillar.

    A canonical file that exists but cannot be read is a failure in its own right; it
    never falls back to an older legacy copy that might still say PASSED.
    """
    canonical = sr.report_path(root, step, kind, slug)
    legacy = sr.legacy_report_path(root, step, kind, slug)
    if canonical.is_file():
        raw, err = _load_json(canonical)
        if err is not None or not isinstance(raw, dict):
            return "UNREADABLE", "canonical", (
                f"subject {slug} {step} {kind} report unreadable: {_rel(root, canonical)}")
        if not raw.get("report_sha256"):
            return "UNSIGNED", "canonical", (
                f"subject {slug} {step} {kind} report has no report_sha256: "
                f"{_rel(root, canonical)}")
        source = "canonical"
    elif legacy.is_file():
        raw, err = _load_json(legacy)
        if err is not None or not isinstance(raw, dict):
            return "UNREADABLE", "legacy", (
                f"subject {slug} {step} {kind} report unreadable: {_rel(root, legacy)}")
        source = "legacy"
    else:
        return "MISSING", "none", (
            f"missing subject report {slug} {step} {kind}: "
            f"{_rel(root, canonical)} (legacy {_rel(root, legacy)})")

    data = sr.read_report(root, step, kind, slug)
    if not isinstance(data, dict):
        return "UNREADABLE", source, f"subject {slug} {step} {kind} report unreadable"
    status = str(data.get("status") or "NOT_RUN")
    if data.get("tampered"):
        return status, source, (
            f"subject {slug} {step} {kind} report tampered: body does not match report_sha256")
    if status != SUBJECT_PASS or data.get("ok") is False:
        return status, source, f"subject {slug} {step} {kind} status {status}"
    return status, source, None


def _check_subject_reports(root: Path) -> tuple[dict, list[str]]:
    """Fail closed unless every discovered subject passes Steps 0 to 4.

    Subjects and pillars are read through subject_reports (canonical tree under
    runtime/reports/subjects), falling back per pillar to the pre canonical
    runtime/<step>/validation_reports tree so an existing install keeps working.
    """
    reasons: list[str] = []
    try:
        sr = _subject_reports_module()
    except Exception as exc:  # an unreadable reader is a reason, never a pass
        reasons.append(f"subject report reader unavailable: {exc}")
        return {"steps": {}, "subjects": {}, "sources": {}, "discovered": []}, reasons

    discovered = _discover_subjects(sr, root, reasons)
    if not discovered:
        reasons.append("no subject-scoped validation/testing reports found")

    subject_detail: dict[str, dict] = {}
    source_detail: dict[str, dict] = {}
    step_status: dict[str, dict] = {}
    for slug in sorted(discovered):
        entry: dict[str, dict] = {}
        sources: dict[str, dict] = {}
        for step in SUBJECT_STEPS:
            for kind in SUBJECT_KINDS:
                status, source, reason = _read_pillar(sr, root, step, kind, slug)
                entry.setdefault(step, {})[kind] = status
                sources.setdefault(step, {})[kind] = source
                if reason:
                    reasons.append(reason)
                roll = step_status.setdefault(step, {}).setdefault(
                    kind, {"status": SUBJECT_PASS, "ok": True, "subjects": {}})
                roll["subjects"][slug] = status
                if status != SUBJECT_PASS or reason:
                    roll["ok"] = False
                    roll["status"] = status if roll["status"] == SUBJECT_PASS else roll["status"]
        subject_detail[slug] = entry
        source_detail[slug] = sources

    detail = {"steps": step_status, "subjects": subject_detail, "sources": source_detail,
              "discovered": sorted(discovered)}
    return detail, reasons


DEFAULT_ROOT = Path(__file__).resolve().parent.parent


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_json(path: Path) -> tuple[Any, str | None]:
    """Return (data, error). error is None when the file parsed."""
    if not path.is_file():
        return None, "missing"
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except (OSError, ValueError) as exc:
        return None, f"unreadable: {exc}"


def _safe_relative(rel: str) -> PurePosixPath | None:
    """Accept only plain relative POSIX-style paths without traversal."""
    if not isinstance(rel, str) or not rel or "\\" in rel:
        return None
    posix = PurePosixPath(rel)
    if posix.is_absolute() or any(part in ("", "..") for part in posix.parts):
        return None
    return posix


def _check_manifest(root: Path) -> tuple[list[dict], list[str]]:
    """Verify SHA-256 of every artifact listed in the step5 manifest."""
    reasons: list[str] = []
    results: list[dict] = []
    data, err = _load_json(root / MANIFEST_REL)
    if err is not None:
        reasons.append(f"manifest {MANIFEST_REL} {err}")
        return results, reasons
    if not isinstance(data, dict) or not data:
        reasons.append(f"manifest {MANIFEST_REL} must be a non-empty object")
        return results, reasons

    for rel, expected in sorted(data.items()):
        entry = {"path": rel, "expected_sha256": expected, "ok": False}
        posix = _safe_relative(rel)
        if posix is None or not isinstance(expected, str):
            entry["error"] = "invalid manifest entry"
            reasons.append(f"manifest entry invalid: {rel!r}")
        else:
            target = root.joinpath(*posix.parts)
            if not target.is_file():
                entry["error"] = "missing file"
                reasons.append(f"artifact missing: {rel}")
            else:
                actual = _sha256_file(target)
                entry["actual_sha256"] = actual
                if actual == expected.strip().lower():
                    entry["ok"] = True
                else:
                    entry["error"] = "sha256 mismatch"
                    reasons.append(f"artifact sha256 mismatch: {rel}")
        results.append(entry)
    return results, reasons


def _normalise_checkers(data: Any) -> list[tuple[str, Any]] | None:
    """Return [(name, ok_value)] or None when the structure is unrecognised."""
    if isinstance(data, dict) and isinstance(data.get("checkers"), (list, dict)):
        data = data["checkers"]
    if isinstance(data, list):
        pairs = []
        for index, item in enumerate(data):
            if not isinstance(item, dict):
                return None
            name = str(item.get("name", f"checker[{index}]"))
            pairs.append((name, item.get("ok")))
        return pairs
    if isinstance(data, dict):
        pairs = []
        for name, value in data.items():
            if isinstance(value, dict):
                pairs.append((str(name), value.get("ok")))
            else:
                pairs.append((str(name), value))
        return pairs
    return None


def _check_checkers(root: Path) -> tuple[dict, list[str]]:
    reasons: list[str] = []
    data, err = _load_json(root / CHECKER_REL)
    if err is not None:
        reasons.append(f"checker results {CHECKER_REL} {err}")
        return {"path": CHECKER_REL, "ok": False, "failed": []}, reasons
    pairs = _normalise_checkers(data)
    if pairs is None:
        reasons.append(f"checker results {CHECKER_REL} unrecognised structure")
        return {"path": CHECKER_REL, "ok": False, "failed": []}, reasons
    if not pairs:
        reasons.append("no checkers recorded")
        return {"path": CHECKER_REL, "ok": False, "failed": []}, reasons
    failed = [name for name, ok in pairs if ok is not True]
    if failed:
        reasons.append(f"checkers not ok: {', '.join(failed)}")

    # Bind checker results to current chapter SHA-256 hashes.
    chapters_dir = root / "runtime" / "step3" / "chapters"
    chapter_bindings: list[dict] = []
    chapter_hashes = None
    if isinstance(data, dict):
        # Step 3 writes its per-chapter reports under 'chapters' and the hash map
        # under 'chapter_sha256'; older payloads used the 'chapters' map itself.
        if isinstance(data.get("chapters"), dict):
            chapter_hashes = data["chapters"]
        elif isinstance(data.get("chapter_sha256"), dict):
            chapter_hashes = data["chapter_sha256"]
    if isinstance(chapter_hashes, dict) and chapters_dir.is_dir():
        for chapter_id, expected_sha in sorted(chapter_hashes.items()):
            if not isinstance(expected_sha, str) or not expected_sha:
                chapter_bindings.append({"chapter_id": chapter_id, "ok": False,
                                         "error": "missing sha256"})
                reasons.append(f"checker chapter binding missing sha256: {chapter_id}")
                continue
            chapter_file = chapters_dir / f"{chapter_id}.html"
            if not chapter_file.is_file():
                chapter_bindings.append({"chapter_id": chapter_id, "ok": False,
                                         "error": "chapter file missing"})
                reasons.append(f"checker chapter binding file missing: {chapter_id}")
                continue
            actual = _sha256_file(chapter_file)
            ok = actual == expected_sha.strip().lower()
            chapter_bindings.append({"chapter_id": chapter_id, "ok": ok,
                                     "expected_sha256": expected_sha,
                                     "actual_sha256": actual})
            if not ok:
                failed.append(f"chapter:{chapter_id}")
                reasons.append(f"checker chapter sha256 mismatch: {chapter_id}")

    return {"path": CHECKER_REL, "ok": not failed, "count": len(pairs),
            "failed": failed, "chapter_bindings": chapter_bindings}, reasons


def _check_owner(root: Path, book_sha: str | None) -> tuple[str, dict, list[str]]:
    """Return (state, detail, reasons); state is 'ok', 'held' or 'rejected'."""
    path = root / OWNER_REL
    if not path.is_file():
        return "held", {"path": OWNER_REL, "error": "missing"}, [
            f"owner acceptance missing: {OWNER_REL}"]
    data, err = _load_json(path)
    if err is not None or not isinstance(data, dict):
        return "rejected", {"path": OWNER_REL, "error": "unreadable or not an object"}, [
            f"owner acceptance unreadable: {OWNER_REL}"]

    detail = {"path": OWNER_REL, "status": data.get("status"),
              "artifact_sha256": data.get("artifact_sha256")}
    reasons: list[str] = []

    if book_sha is None:
        return "rejected", detail, [f"cannot verify owner hash: {BOOK_REL} missing"]
    if str(data.get("artifact_sha256", "")).strip().lower() != book_sha:
        return "rejected", detail, [
            "owner artifact_sha256 does not match current book.html"]

    if data.get("status") != "signed":
        return "held", detail, [f"owner status is {data.get('status')!r}, not 'signed'"]
    if not str(data.get("signed_by") or "").strip() or not str(
            data.get("signed_at") or "").strip():
        return "rejected", detail, ["signed owner record lacks signed_by/signed_at"]
    detail["signed_by"] = data.get("signed_by")
    detail["signed_at"] = data.get("signed_at")
    return "ok", detail, reasons


def evaluate(root_dir: str | Path) -> dict:
    """Run all gates, write runtime/step5/verdict.json and return the verdict dict."""
    root = Path(root_dir).resolve()
    manifest_results, manifest_reasons = _check_manifest(root)
    checker_detail, checker_reasons = _check_checkers(root)

    book_path = root / BOOK_REL
    book_sha = _sha256_file(book_path) if book_path.is_file() else None
    owner_state, owner_detail, owner_reasons = _check_owner(root, book_sha)
    subject_detail, subject_reasons = _check_subject_reports(root)

    rejected_reasons = manifest_reasons + checker_reasons + subject_reasons
    if owner_state == "rejected":
        rejected_reasons = rejected_reasons + owner_reasons
    held_reasons = owner_reasons if owner_state == "held" else []

    if rejected_reasons:
        verdict = REJECTED
        reasons = rejected_reasons
    elif held_reasons:
        verdict = HELD_STEP3
        reasons = held_reasons
    else:
        verdict = ACCEPTED
        reasons = []

    result = {
        "verdict": verdict,
        "reasons": reasons,
        "book": {"path": BOOK_REL, "sha256": book_sha},
        "manifest": {"path": MANIFEST_REL, "artifacts": manifest_results},
        "checkers": checker_detail,
        "owner": owner_detail,
        "subject_reports": subject_detail,
    }

    verdict_path = root / VERDICT_REL
    verdict_path.parent.mkdir(parents=True, exist_ok=True)
    verdict_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n",
                            encoding="utf-8")
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Step 5 acceptance gate")
    parser.add_argument("--root", default=str(DEFAULT_ROOT),
                        help="directory containing runtime/ (default: mppsc new nov)")
    args = parser.parse_args(argv)
    result = evaluate(args.root)
    print(json.dumps({"verdict": result["verdict"], "reasons": result["reasons"]},
                     indent=2))
    return 0 if result["verdict"] == ACCEPTED else 1


if __name__ == "__main__":
    sys.exit(main())
