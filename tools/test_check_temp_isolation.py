# tools/test_check_temp_isolation.py
# Unit tests for tools/check_temp_isolation.py
# Strictly adheres to Zero-Dash Invariant (0 em-dashes, 0 en-dashes).

import os
import shutil
import unittest
from check_temp_isolation import check_temp_isolation

TEST_DIR = "tools/temp/test_temp_isolation_workspace"

class TestTempIsolationChecker(unittest.TestCase):
    def setUp(self):
        if os.path.exists(TEST_DIR):
            shutil.rmtree(TEST_DIR)
        os.makedirs(TEST_DIR, exist_ok=True)

    def tearDown(self):
        if os.path.exists(TEST_DIR):
            shutil.rmtree(TEST_DIR)

    def test_01_valid_structure_passes(self):
        # Create full valid structure with temp folders
        pillars = ["00-specs", "01-blueprints", "06-production-src"]
        for p in pillars:
            os.makedirs(os.path.join(TEST_DIR, p, "temp"), exist_ok=True)
            with open(os.path.join(TEST_DIR, p, "temp", "scratch.tmp"), "w", encoding="utf-8") as f:
                f.write("temporary data")
        
        # Add clean production file
        with open(os.path.join(TEST_DIR, "06-production-src", "test.html"), "w", encoding="utf-8") as f:
            f.write("<h1>Clean Production Page</h1>")

        success, errors = check_temp_isolation(TEST_DIR)
        self.assertTrue(success, f"Expected pass, got errors: {errors}")

    def test_02_scratch_file_outside_temp_fails(self):
        os.makedirs(os.path.join(TEST_DIR, "01-blueprints", "temp"), exist_ok=True)
        # Place leak file directly in 01-blueprints
        leak_file = os.path.join(TEST_DIR, "01-blueprints", "leak.scratch")
        with open(leak_file, "w", encoding="utf-8") as f:
            f.write("leaked scratch")

        success, errors = check_temp_isolation(TEST_DIR)
        self.assertFalse(success)
        self.assertTrue(any("Scratch file leaking outside temp folder" in e for e in errors))

    def test_03_production_file_referencing_temp_fails(self):
        os.makedirs(os.path.join(TEST_DIR, "06-production-src", "temp"), exist_ok=True)
        bad_prod_file = os.path.join(TEST_DIR, "06-production-src", "chapter1.html")
        with open(bad_prod_file, "w", encoding="utf-8") as f:
            f.write('<img src="../03-visuals-pipeline/temp/draft.png">')

        success, errors = check_temp_isolation(TEST_DIR)
        self.assertFalse(success)
        self.assertTrue(any("Production file references a temp path" in e for e in errors))

    def test_04_missing_temp_folder_in_pillar_fails(self):
        # Create 00-specs without temp folder
        os.makedirs(os.path.join(TEST_DIR, "00-specs"), exist_ok=True)
        success, errors = check_temp_isolation(TEST_DIR)
        self.assertFalse(success)
        self.assertTrue(any("Missing required temp folder" in e for e in errors))

    def test_05_preserved_gitkeep_in_temp_passes(self):
        os.makedirs(os.path.join(TEST_DIR, "00-specs", "temp"), exist_ok=True)
        with open(os.path.join(TEST_DIR, "00-specs", "temp", ".gitkeep"), "w", encoding="utf-8") as f:
            f.write("# Preserved")
        
        success, errors = check_temp_isolation(TEST_DIR)
        self.assertTrue(success)

if __name__ == "__main__":
    unittest.main()

