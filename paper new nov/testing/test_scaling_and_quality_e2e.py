"""End-to-end scaling, quality, and invariant unittest suite.

Runnable via:
    python3 -m unittest "paper new nov/testing/test_scaling_and_quality_e2e.py"
"""
from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import unittest


THIS_FILE = Path(__file__).resolve()
PAPER_DIR = THIS_FILE.parents[1]
RELEASE_BUNDLE_ROOT = PAPER_DIR.parent
STEP0_DIR = PAPER_DIR / "step0"
STEP4_DIR = PAPER_DIR / "step4"

if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from routers import (  # noqa: E402
    detect_duplicate_drive_filenames,
    inspect_frontend_dist_freshness,
    scaffold_subject_workspace,
    verify_geo_catalog,
)


def _load_step0_pipeline_state():
    """Load step0/pipeline_state.py by path.

    A plain ``import pipeline_state`` is not reliable in a combined pytest run:
    another test module can put its own ``pipeline_state.py`` (for example
    tools/pipeline_state.py) on sys.path first, and the cached module then wins
    over the canonical step0 one. Loading by explicit file path pins the module
    this suite is written against.
    """
    name = "step0_pipeline_state"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, STEP0_DIR / "pipeline_state.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


pipeline_state = _load_step0_pipeline_state()


class TestSystemHealthHelpers(unittest.TestCase):
    """Unit and temp-directory integration tests for routers/system_health.py."""

    def test_inspect_frontend_dist_freshness_fresh_and_stale(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            frontend = Path(tmp) / "frontend"
            src_file = frontend / "src" / "App.jsx"
            dist_file = frontend / "dist" / "assets" / "index.js"
            src_file.parent.mkdir(parents=True, exist_ok=True)
            dist_file.parent.mkdir(parents=True, exist_ok=True)

            src_file.write_text("export default function App() { return null; }\n", encoding="utf-8")
            dist_file.write_text("console.log('built');\n", encoding="utf-8")

            # Fresh state: dist newer than src
            os.utime(src_file, (1_700_000_000, 1_700_000_000))
            os.utime(dist_file, (1_700_000_500, 1_700_000_500))
            fresh_res = inspect_frontend_dist_freshness(frontend)
            self.assertTrue(fresh_res["fresh"])
            self.assertEqual(fresh_res["stale_files"], [])
            self.assertGreaterEqual(
                fresh_res["dist_newest_mtime"],
                fresh_res["src_newest_mtime"],
            )
            self.assertIsInstance(fresh_res["recommendation"], str)
            self.assertTrue(len(fresh_res["recommendation"]) > 0)

            # Stale state: src newer than dist
            os.utime(src_file, (1_700_001_000, 1_700_001_000))
            stale_res = inspect_frontend_dist_freshness(frontend)
            self.assertFalse(stale_res["fresh"])
            self.assertIn("src/App.jsx", stale_res["stale_files"])
            self.assertGreater(
                stale_res["src_newest_mtime"],
                stale_res["dist_newest_mtime"],
            )
            self.assertIn("build", stale_res["recommendation"].lower())

    def test_inspect_frontend_dist_freshness_missing_dist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            frontend = Path(tmp) / "frontend"
            src_file = frontend / "src" / "main.jsx"
            src_file.parent.mkdir(parents=True, exist_ok=True)
            src_file.write_text("console.log('src');\n", encoding="utf-8")

            res = inspect_frontend_dist_freshness(frontend)
            self.assertFalse(res["fresh"])
            self.assertEqual(res["dist_newest_mtime"], 0.0)
            self.assertIn("src/main.jsx", res["stale_files"])

    def test_detect_duplicate_drive_filenames_catches_conflicts_and_passes_clean(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "step0").mkdir(parents=True)
            (root / "docs").mkdir(parents=True)
            (root / "node_modules" / "pkg").mkdir(parents=True)
            (root / "runtime" / "reports").mkdir(parents=True)
            (root / "dist").mkdir(parents=True)

            # Clean authored files + excluded conflict-named files
            (root / "step0" / "server.py").write_text("# ok\n", encoding="utf-8")
            (root / "docs" / "README.md").write_text("# ok\n", encoding="utf-8")
            (root / "node_modules" / "pkg" / "index (1).js").write_text("// ignored\n", encoding="utf-8")
            (root / "runtime" / "reports" / "run (1).json").write_text("{}\n", encoding="utf-8")
            (root / "dist" / "bundle (1).js").write_text("// ignored\n", encoding="utf-8")

            clean_res = detect_duplicate_drive_filenames(root)
            self.assertTrue(clean_res["clean"])
            self.assertEqual(clean_res["duplicates"], [])

            # Introduce authored Drive duplicate conflict files
            (root / "step0" / "server (1).py").write_text("# dup\n", encoding="utf-8")
            (root / "docs" / "NOTES (2).md").write_text("# dup\n", encoding="utf-8")
            (root / "docs" / "catalog (1).json").write_text("{}\n", encoding="utf-8")

            dirty_res = detect_duplicate_drive_filenames(root)
            self.assertFalse(dirty_res["clean"])
            self.assertEqual(
                dirty_res["duplicates"],
                [
                    "docs/NOTES (2).md",
                    "docs/catalog (1).json",
                    "step0/server (1).py",
                ],
            )

    def test_scaffold_subject_workspace_idempotent_and_dry_run(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subjects_root = Path(tmp) / "work" / "subjects"

            # Dry run should not create files on disk
            dry_res = scaffold_subject_workspace(
                subjects_root,
                subject_id="polity_mains",
                display_name="Indian Polity",
                dry_run=True,
            )
            self.assertTrue(dry_res["ok"])
            self.assertTrue(dry_res["dry_run"])
            self.assertFalse((subjects_root / "polity_mains").exists())
            self.assertIn("polity_mains/current_index.json", dry_res["created_files"])

            # Real scaffold creates directories and seed files
            res1 = scaffold_subject_workspace(
                subjects_root,
                subject_id="polity_mains",
                display_name="Indian Polity",
                dry_run=False,
            )
            self.assertTrue(res1["ok"])
            subject_dir = subjects_root / "polity_mains"
            self.assertTrue((subject_dir / "current").is_dir())
            self.assertTrue((subject_dir / "books").is_dir())
            index_path = subject_dir / "current_index.json"
            brief_path = subject_dir / "SUBJECT-BRIEF.md"
            self.assertTrue(index_path.is_file())
            self.assertTrue(brief_path.is_file())

            index_data = json.loads(index_path.read_text(encoding="utf-8"))
            self.assertEqual(index_data["subject"], "polity_mains")
            self.assertEqual(index_data["count"], 0)

            # Mutate seed file and re-run to verify idempotency (never overwrites)
            custom_brief = "# Custom Indian Polity Notes\nKeep me intact.\n"
            brief_path.write_text(custom_brief, encoding="utf-8")

            res2 = scaffold_subject_workspace(
                subjects_root,
                subject_id="polity_mains",
                display_name="Indian Polity",
                dry_run=False,
            )
            self.assertTrue(res2["ok"])
            self.assertEqual(res2["created_dirs"], [])
            self.assertEqual(res2["created_files"], [])
            self.assertIn("polity_mains/SUBJECT-BRIEF.md", res2["skipped_existing"])
            self.assertEqual(brief_path.read_text(encoding="utf-8"), custom_brief)

    def test_scaffold_subject_workspace_rejects_invalid_ids(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subjects_root = Path(tmp) / "work" / "subjects"
            invalid_ids = [
                "",
                "../escape",
                "..\\escape",
                "Polity",
                "indian polity",
                "geo/india",
                "economy-2026",
                "_leading_underscore",
            ]
            for bad_id in invalid_ids:
                with self.subTest(subject_id=bad_id):
                    with self.assertRaises(ValueError):
                        scaffold_subject_workspace(subjects_root, bad_id, "Bad Subject")

    def test_verify_geo_catalog_valid_and_missing_keys(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            valid_path = Path(tmp) / "catalog_valid.json"
            valid_payload = {
                "schema_version": "1.0.0",
                "entries": [
                    {
                        "id": "mp_55_districts",
                        "path": "mp_55_districts.topojson",
                        "format": "topojson",
                        "scope": "Madhya Pradesh",
                        "license": "ODbL-1.0",
                    },
                    {
                        "id": "india_river_basins",
                        "path": "india_river_basins.geojson",
                        "format": "geojson",
                        "scope": "India",
                        "source": "Survey of India / India-WRIS",
                    },
                ],
            }
            valid_path.write_text(json.dumps(valid_payload, indent=2), encoding="utf-8")

            ok_res = verify_geo_catalog(valid_path)
            self.assertTrue(ok_res["valid"])
            self.assertEqual(ok_res["entry_count"], 2)
            self.assertEqual(ok_res["errors"], [])

            invalid_path = Path(tmp) / "catalog_invalid.json"
            invalid_payload = {
                "entries": [
                    {
                        "id": "incomplete_map",
                        "path": "incomplete.topojson",
                        "scope": "India",
                    }
                ]
            }
            invalid_path.write_text(json.dumps(invalid_payload, indent=2), encoding="utf-8")

            bad_res = verify_geo_catalog(invalid_path)
            self.assertFalse(bad_res["valid"])
            self.assertEqual(bad_res["entry_count"], 1)
            self.assertIn("incomplete_map", bad_res["missing_fields"])
            self.assertIn("format", bad_res["missing_fields"]["incomplete_map"])
            self.assertIn("license|source", bad_res["missing_fields"]["incomplete_map"])

            missing_res = verify_geo_catalog(Path(tmp) / "does_not_exist.json")
            self.assertFalse(missing_res["valid"])
            self.assertTrue(len(missing_res["errors"]) > 0)


class TestPipelineAndCodebaseInvariants(unittest.TestCase):
    """Repository-wide invariants for release_bundle, server.py, pipeline_state, and step4."""

    def test_zero_en_and_em_dashes_across_release_bundle(self) -> None:
        # The authored release bundle is the Step 0-5 code and its tests under
        # paper new nov/. Archive, research, planning, book and data folders of
        # the repository are not part of it (they are checked by their own
        # suites), and a run over the whole repository reports hundreds of
        # hits from those imported sources instead of the code under test.
        checked_exts = {".py", ".md", ".json", ".jsx"}
        excluded_dirs = {"node_modules", ".git", "__pycache__", "dist", ".venv"}
        checked_roots = [PAPER_DIR / name for name in
                         ("step0", "step1", "step2", "step3", "step4", "step5", "testing")]
        offenders = []

        for root in checked_roots:
            if not root.is_dir():
                continue
            for path in sorted(root.rglob("*")):
                if not path.is_file() or path.is_symlink():
                    continue
                if any(part in excluded_dirs for part in path.parts):
                    continue
                if path.suffix.lower() not in checked_exts:
                    continue
                text = path.read_text(encoding="utf-8", errors="replace")
                en_count = text.count("\u2013")
                em_count = text.count("\u2014")
                if en_count or em_count:
                    rel = path.relative_to(RELEASE_BUNDLE_ROOT).as_posix()
                    offenders.append(f"{rel} (en={en_count}, em={em_count})")

        self.assertEqual(
            offenders,
            [],
            f"Found forbidden U+2013/U+2014 characters in: {', '.join(offenders)}",
        )

    def test_server_py_preserves_port_routes_and_manual_owner_gates(self) -> None:
        server_path = STEP0_DIR / "server.py"
        self.assertTrue(server_path.is_file(), f"Missing {server_path}")
        source = server_path.read_text(encoding="utf-8")

        self.assertIn("8089", source, "Port 8089 must be preserved in step0/server.py")
        self.assertIn(
            "/api/step1/independent-research",
            source,
            "/api/step1/independent-research route must be preserved",
        )
        self.assertIn(
            "reideate_prompt",
            source,
            "reideate_prompt parameter must be preserved in step0/server.py",
        )
        self.assertIn(
            "PENDING",
            source,
            "Owner gates must remain PENDING in step0/server.py",
        )
        self.assertIn(
            "'auto_signed': False",
            source,
            "Step 5 sign-off manifest must explicitly keep auto_signed: False",
        )
        self.assertIsNone(
            re.search(r"""['"]auto_signed['"]\s*:\s*True\b""", source),
            "step0/server.py must never auto-sign Owner gates (auto_signed: True found)",
        )

    def test_pipeline_state_enforces_monotonic_forward_only_transitions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            subject_dir = Path(tmp) / "economy"
            subject_dir.mkdir(parents=True)

            initial = pipeline_state.read_pipeline_state(subject_dir)
            self.assertEqual(initial["stage"], "STEP0_INDEXED")
            self.assertEqual(initial["owner_gates"]["step1_accept_toc"], "PENDING")
            self.assertEqual(initial["owner_gates"]["step5_signoff"], "PENDING")

            s1 = pipeline_state.update_pipeline_state(
                subject_dir,
                {"stage": "STEP1_MATCHED"},
            )
            self.assertEqual(s1["stage"], "STEP1_MATCHED")

            s2 = pipeline_state.update_pipeline_state(
                subject_dir,
                {"stage": "STEP1_TOC_FROZEN", "toc_frozen": True},
            )
            self.assertEqual(s2["stage"], "STEP1_TOC_FROZEN")
            self.assertTrue(s2["toc_frozen"])

            # Backward transition must be rejected without allow_rollback=True
            with self.assertRaises(ValueError):
                pipeline_state.update_pipeline_state(
                    subject_dir,
                    {"stage": "STEP0_INDEXED"},
                )

            # Unfreezing TOC must be rejected without allow_rollback=True
            with self.assertRaises(ValueError):
                pipeline_state.update_pipeline_state(
                    subject_dir,
                    {"stage": "STEP1_TOC_FROZEN", "toc_frozen": False},
                )

    def test_step4_quality_evaluator_api_if_present(self) -> None:
        evaluator_path = STEP4_DIR / "quality_evaluator.py"
        if not evaluator_path.is_file():
            self.skipTest("step4/quality_evaluator.py not present in release_bundle yet")

        spec = importlib.util.spec_from_file_location("step4_quality_evaluator", evaluator_path)
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        sample_chapter = (
            "# Chapter 1: National Income Accounting\n\n"
            "## Core Concepts\n"
            "Gross Domestic Product (GDP) measures the monetary value of final goods "
            "and services produced within domestic territory in FY 2024-25.\n\n"
            "## Key Data Table\n"
            "| Indicator | Value |\n"
            "| --- | --- |\n"
            "| Real GDP Growth | 6.5% |\n"
        )

        if hasattr(module, "evaluate_chapter_quality"):
            fn = getattr(module, "evaluate_chapter_quality")
            try:
                result = fn(sample_chapter)
            except TypeError:
                with tempfile.TemporaryDirectory() as tmp:
                    chap_file = Path(tmp) / "ch01.md"
                    chap_file.write_text(sample_chapter, encoding="utf-8")
                    result = fn(chap_file)
            self.assertIsInstance(result, dict)
            self.assertTrue(len(result) > 0)
        else:
            public_callables = [
                name
                for name in dir(module)
                if not name.startswith("_") and callable(getattr(module, name))
            ]
            self.assertTrue(
                len(public_callables) > 0,
                "step4/quality_evaluator.py must expose at least one public evaluator function",
            )


if __name__ == "__main__":
    unittest.main()
