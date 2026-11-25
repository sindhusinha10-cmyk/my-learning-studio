import importlib.util
import json
import pathlib
import tempfile
import unittest
from unittest.mock import MagicMock

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location(
    "supervisor_api_worker", REPO_ROOT / "tools" / "coordination" / "supervisor_api_worker.py"
)
saw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(saw)


class SupervisorApiWorkerTests(unittest.TestCase):
    def test_run_packet_writes_output_json_with_pending_acceptance(self):
        with tempfile.TemporaryDirectory() as tmp:
            mock_router = MagicMock()
            mock_router.call_role.return_value = {
                "provider": "gemini",
                "model": "gemini-2.5-flash",
                "cost_usd": 0.0,
                "content": '{"summary": "ok", "citations": ["c1"]}',
                "parsed_json": {"summary": "ok", "citations": ["c1"]},
            }
            packet = {
                "input_revision": "rev123",
                "story_sha256": "a" * 64,
                "output_directory": tmp,
                "story": {
                    "id": "US-TEST-01",
                    "title": "Test story",
                    "router_role": "research",
                    "data_class": "internal",
                    "expect_json": True,
                    "required_keys": ["summary", "citations"],
                },
            }
            res = saw.run_packet(packet, router=mock_router)
            self.assertEqual(res["provider"], "gemini")
            self.assertEqual(res["independent_acceptance"], "PENDING")
            out_file = pathlib.Path(tmp) / "output.json"
            self.assertTrue(out_file.exists())
            saved = json.loads(out_file.read_text(encoding="utf-8"))
            self.assertEqual(saved["story_id"], "US-TEST-01")


if __name__ == "__main__":
    unittest.main()
