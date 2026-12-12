import json
import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools"))

import preflight_check as pf  # noqa: E402


def _write(name: str, content: str, tmp: pathlib.Path) -> pathlib.Path:
    path = tmp / name
    path.write_text(content, encoding="utf-8")
    return path


def _small_png(path: pathlib.Path, width: int, height: int) -> None:
    signature = b"\x89PNG\r\n\x1a\n"
    ihdr = b"IHDR" + width.to_bytes(4, "big") + height.to_bytes(4, "big") + bytes([8, 2, 0, 0, 0])
    import zlib
    chunk = ihdr
    length = (13).to_bytes(4, "big")
    crc = zlib.crc32(chunk).to_bytes(4, "big")
    path.write_bytes(signature + length + chunk + crc)


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.tmp_path = pathlib.Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_svg_below_12px_caught(self):
        svg = self.tmp_path / "page.svg"
        svg.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg">'
            '<text font-size="10">small text</text>'
            '<text font-size="12">ok text</text>'
            '<text style="font-size: 9pt">boundary text</text>'
            '<text style="font-size: 11px">also small</text>'
            "</svg>",
            encoding="utf-8",
        )
        checked, failed = pf.check_svg_text_12px(svg)
        self.assertEqual(checked, 1)
        sizes = {entry["font_size"] for entry in failed}
        self.assertIn(10, sizes)
        self.assertIn(11, sizes)
        self.assertNotIn(12, sizes)
        self.assertEqual(12, pf._clean_number(9 * 96.0 / 72.0))

    def test_zero_dash_caught(self):
        bad = _write("bad.md", "Hello\u2014world\nclean line\n", self.tmp_path)
        good = _write("good.md", "Hello-world\nall clean\n", self.tmp_path)
        bad_fail = pf.check_zero_dash(bad.read_text(encoding="utf-8"), bad)
        good_fail = pf.check_zero_dash(good.read_text(encoding="utf-8"), good)
        self.assertEqual(len(bad_fail), 1)
        self.assertEqual(bad_fail[0]["line"], 1)
        self.assertEqual(good_fail, [])

    def test_story_seed_v1_validation(self):
        missing = _write("missing.json", json.dumps({
            "schema_version": "story_seed.v1",
            "read_only": False,
            "license_verified": True,
        }), self.tmp_path)
        bad_hash = _write("bad_hash.json", json.dumps({
            "schema_version": "story_seed.v1",
            "read_only": True,
            "asset_hash": "not-a-hash",
            "license_verified": True,
        }), self.tmp_path)
        good = _write("good.json", json.dumps({
            "schema_version": "story_seed.v1",
            "read_only": True,
            "sha256": "a" * 64,
            "license_verified": True,
        }), self.tmp_path)
        not_seed = _write("other.json", json.dumps({"schema_version": "other"}), self.tmp_path)

        self.assertTrue(pf.check_story_seed_v1(missing))
        self.assertTrue(pf.check_story_seed_v1(bad_hash))
        self.assertEqual(pf.check_story_seed_v1(good), [])
        self.assertEqual(pf.check_story_seed_v1(not_seed), [])
        self.assertIn("read_only", pf.check_story_seed_v1(missing)[0]["reason"])
        self.assertIn("hash", pf.check_story_seed_v1(bad_hash)[0]["reason"].lower())

    def test_raster_baseline_flag(self):
        small = _small_png(self.tmp_path / "small.png", 100, 100)
        _small_png(self.tmp_path / "large.png", 400, 400)
        svg = self.tmp_path / "page.svg"
        svg.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg">'
            '<image href="small.png" width="100" height="100"/>'
            '<image href="large.png" width="400" height="400"/>'
            '<image href="missing.png"/>'
            '</svg>',
            encoding="utf-8",
        )
        checked, warned = pf.check_raster_300dpi(svg)
        self.assertEqual(checked, 1)
        self.assertEqual(len(warned), 1)
        self.assertEqual(warned[0]["image"], "small.png")
        self.assertEqual(warned[0]["width"], 100)
        self.assertEqual(warned[0]["height"], 100)


if __name__ == "__main__":
    unittest.main()
