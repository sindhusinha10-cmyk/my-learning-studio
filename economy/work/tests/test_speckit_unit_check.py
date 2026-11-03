import importlib.util
import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path


WORK_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = WORK_DIR.parents[1]
sys.path.insert(0, str(WORK_DIR))
MODULE_PATH = WORK_DIR / "speckit_unit_check.py"
SPEC = importlib.util.spec_from_file_location("speckit_unit_check", MODULE_PATH)
unit_check = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
sys.modules[SPEC.name] = unit_check
SPEC.loader.exec_module(unit_check)


def run_main(*args):
    output = io.StringIO()
    with redirect_stdout(output):
        code = unit_check.main(["--root", str(REPO_ROOT), *args])
    return code, output.getvalue()


class SpecKitUnitCheckTests(unittest.TestCase):
    def test_repo_path_normalises_windows_separators(self):
        path = unit_check.repo_path(
            REPO_ROOT, "economy/resource\\synthetic-economics.pdf"
        )
        self.assertEqual(
            path, REPO_ROOT / "economy/resource/synthetic-economics.pdf"
        )
        self.assertEqual(unit_check.EXPECTED_RESOURCE_ROWS, 18)

    def test_design_package_passes(self):
        code, output = run_main("--mode", "design")
        self.assertEqual(code, 0, output)
        self.assertIn("speckit units=44", output)
        self.assertIn("unit_stories=199", output)

    def test_control_unit_implementation_passes(self):
        code, output = run_main(
            "--unit", "SKU-CTRL-01", "--mode", "implementation"
        )
        self.assertEqual(code, 0, output)

    def test_unbuilt_chapter_unit_fails_for_the_right_reasons(self):
        code, output = run_main(
            "--unit", "SKU-CH02", "--mode", "implementation"
        )
        self.assertEqual(code, 1, output)
        self.assertIn("chapter source is absent", output)
        self.assertIn("built representations: 0 of 24", output)
        self.assertIn("US-CH02: product story is not DEV_DONE", output)

    def test_unknown_unit_is_structural_failure(self):
        code, output = run_main(
            "--unit", "SKU-UNKNOWN", "--mode", "implementation"
        )
        self.assertEqual(code, 2, output)
        self.assertIn("unknown SpecKit unit", output)


if __name__ == "__main__":
    unittest.main()
