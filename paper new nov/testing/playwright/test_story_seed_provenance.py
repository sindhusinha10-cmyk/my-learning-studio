import json
import re
from pathlib import Path

import pytest

NOV_ROOT = Path(__file__).resolve().parents[2]
REPORT_PATH = Path(__file__).resolve().parent / "story_seed_provenance_report.json"

SEARCH_ROOTS = [NOV_ROOT, NOV_ROOT / "work"]
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")


def _find_story_seed_files():
    found = []
    for root in SEARCH_ROOTS:
        if not root.is_dir():
            continue
        for p in root.rglob("*"):
            if not p.is_file():
                continue
            name = p.name.lower()
            if "story_seed" in name and name.endswith(".json"):
                found.append(p)
    return found


def _is_story_seed_v1(data):
    if not isinstance(data, dict):
        return False
    return str(data.get("schema_version", "")) == "story_seed.v1" or str(
        data.get("schema", "")
    ) == "story_seed.v1"


def test_story_seed_v1_asset_provenance():
    report = {
        "searched_roots": [str(r) for r in SEARCH_ROOTS],
        "files_found": [],
        "assets": [],
        "all_ok": True,
        "failures": [],
        "gap": None,
    }

    files = _find_story_seed_files()
    report["files_found"] = [str(p.relative_to(NOV_ROOT)) for p in files]

    if not files:
        report["gap"] = (
            "No story_seed.v1 asset files found under paper new nov/ or work/. "
            "story_seed.json is produced by step4/commercial_release.py export_story_seed() "
            "and written to work/<slug>/exports/story_seed.json; not yet generated."
        )
        REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
        pytest.skip(report["gap"])

    for p in files:
        try:
            data = json.loads(p.read_text(encoding="utf-8", errors="replace"))
        except Exception as e:
            report["all_ok"] = False
            report["failures"].append(str(p) + ": unparseable JSON: " + str(e))
            continue
        if not _is_story_seed_v1(data):
            continue
        rel = str(p.relative_to(NOV_ROOT))
        sha256 = data.get("sha256")
        license_verified = data.get("license_verified")
        sha_ok = isinstance(sha256, str) and bool(SHA256_RE.match(sha256))
        lic_ok = license_verified is True
        asset_entry = {
            "file": rel,
            "schema_version": data.get("schema_version") or data.get("schema"),
            "has_sha256": sha_ok,
            "sha256": sha256,
            "license_verified": license_verified,
            "license_verified_true": lic_ok,
            "ok": sha_ok and lic_ok,
        }
        report["assets"].append(asset_entry)
        if not sha_ok:
            report["all_ok"] = False
            report["failures"].append(rel + ": missing or invalid sha256")
        if not lic_ok:
            report["all_ok"] = False
            report["failures"].append(rel + ": license_verified is not true")

    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    assert report["all_ok"], "story_seed.v1 provenance violations: " + "; ".join(report["failures"])
