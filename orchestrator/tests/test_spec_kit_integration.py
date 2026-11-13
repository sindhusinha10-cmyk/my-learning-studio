"""Smoke checks for the checked-in Spec Kit setup, without creating branches."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPECIFY = ROOT / ".specify"


class SpecKitIntegrationTests(unittest.TestCase):
    def test_installed_integrations_and_managed_files(self):
        config = json.loads((SPECIFY / "integration.json").read_text())
        self.assertEqual(set(config["installed_integrations"]), {"cline", "kilocode", "agy"})
        self.assertEqual(config["version"], "1.2.2")
        for manifest in (SPECIFY / "integrations").glob("*.manifest.json"):
            data = json.loads(manifest.read_text())
            for name, expected in data["files"].items():
                path = ROOT / name
                self.assertTrue(path.is_file(), name)
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected, name)

    def test_feature_and_plan_helpers_in_isolated_directory(self):
        with tempfile.TemporaryDirectory(prefix="spec-kit-smoke-") as tmp:
            project = Path(tmp)
            shutil.copytree(SPECIFY, project / ".specify")
            env = os.environ.copy()
            env["SPECIFY_INIT_DIR"] = str(project)
            env.pop("SPECIFY_FEATURE", None)
            env.pop("SPECIFY_FEATURE_DIRECTORY", None)
            env.pop("SPECIFY_FEATURE_NO_PERSIST", None)
            scripts = project / ".specify" / "scripts" / "bash"
            result = subprocess.run(
                ["bash", str(scripts / "create-new-feature.sh"), "--json", "--short-name", "smoke-test", "Smoke test"],
                cwd=project, env=env, check=True, capture_output=True, text=True,
            )
            output = json.loads(result.stdout)
            spec = Path(output["SPEC_FILE"])
            self.assertTrue(spec.is_file())
            self.assertTrue(spec.is_relative_to(project / "specs"))
            self.assertFalse((project / ".git").exists())
            plan_result = subprocess.run(
                ["bash", str(scripts / "setup-plan.sh"), "--json"],
                cwd=project, env=env, check=True, capture_output=True, text=True,
            )
            plan = Path(json.loads(plan_result.stdout)["IMPL_PLAN"])
            self.assertEqual(plan.parent, spec.parent)
            self.assertTrue(plan.is_file())
            tasks_result = subprocess.run(
                ["bash", str(scripts / "setup-tasks.sh"), "--json"],
                cwd=project, env=env, check=True, capture_output=True, text=True,
            )
            self.assertEqual(Path(json.loads(tasks_result.stdout)["FEATURE_DIR"]), spec.parent)
            self.assertFalse((project / ".git").exists())

    def test_constitution_and_safety(self):
        text = (SPECIFY / "memory" / "constitution.md").read_text()
        self.assertIn("current assigned branch", text)
        self.assertIn("no em-dash or en-dash", text)
        self.assertFalse((SPECIFY / "extensions.yml").exists())
        self.assertFalse((SPECIFY / "extensions" / "git").exists())
        self.assertTrue((ROOT / ".clinerules" / "studyforge.md").is_file())


if __name__ == "__main__":
    unittest.main()
