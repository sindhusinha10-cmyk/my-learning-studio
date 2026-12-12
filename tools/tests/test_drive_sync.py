import io
import json
import pathlib
import tempfile
import unittest

import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools"))

import drive_sync as ds  # noqa: E402


class DriveSyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.tmp_path = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_dry_run_default(self):
        src = self.tmp_path / "work"
        src.mkdir()
        (src / "a.txt").write_text("hello", encoding="utf-8")
        out = self.tmp_path / "report.json"
        rc = ds.main(["--dir", str(src), "--out", str(out)])
        self.assertEqual(rc, 0)
        report = json.loads(out.read_text(encoding="utf-8"))
        self.assertTrue(report["dry_run"])

    def test_backup_delete_routing(self):
        src = self.tmp_path / "work"
        src.mkdir()
        (src / "foo.old").write_text("old", encoding="utf-8")
        (src / "bar.previous").write_text("previous", encoding="utf-8")
        (src / "keep.txt").write_text("keep", encoding="utf-8")
        plan = ds.build_sync_plan(src, "", "")
        by_name = {pathlib.Path(e["relative_path"]).name: e for e in plan}
        self.assertIn("foo.old", by_name)
        self.assertIn("bar.previous", by_name)
        self.assertEqual(by_name["foo.old"]["lane"], "backup_delete")
        self.assertEqual(by_name["bar.previous"]["lane"], "backup_delete")
        self.assertIn("_gemini_backup/can be delete", by_name["foo.old"]["target_folder_id"])
        self.assertIn("_gemini_backup/can be delete", by_name["bar.previous"]["target_folder_id"])

    def test_logo_readonly_section(self):
        src = self.tmp_path / "work"
        src.mkdir()
        (src / "a.txt").write_text("hello", encoding="utf-8")
        out = self.tmp_path / "report.json"
        rc = ds.main(["--logo", "--dry-run", "--dir", str(src), "--out", str(out)])
        self.assertEqual(rc, 0)
        report = json.loads(out.read_text(encoding="utf-8"))
        self.assertIn("logo", report)
        self.assertIsInstance(report["logo"], list)
        self.assertGreater(len(report["logo"]), 0)
        entry = report["logo"][0]
        self.assertTrue(entry["local_target"].startswith("frontend/public/brand/"))
        self.assertEqual(entry["status"], "pending_owner_upload")
        self.assertEqual(entry["lane"], "logo_readonly")
        self.assertEqual(entry["target_folder_id"], "DRIVE_LOGO_FOLDER_ID (read-only, pending Owner upload)")

    def test_forbidden_secrets_not_synced(self):
        src = self.tmp_path / "work"
        src.mkdir()
        (src / "secrets.env").write_text("KEY=1", encoding="utf-8")
        (src / ".env.keys").write_text("KEY=2", encoding="utf-8")
        (src / "safe.txt").write_text("safe", encoding="utf-8")
        plan = ds.build_sync_plan(src, "", "")
        names = {pathlib.Path(e["relative_path"]).name for e in plan}
        self.assertNotIn("secrets.env", names)
        self.assertNotIn(".env.keys", names)
        self.assertIn("safe.txt", names)


if __name__ == "__main__":
    unittest.main()
