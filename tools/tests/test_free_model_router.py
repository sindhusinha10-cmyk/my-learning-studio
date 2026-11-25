import io
import json
import pathlib
import tempfile
import unittest
import urllib.error
from unittest.mock import patch

import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools"))

import free_model_router as fmr  # noqa: E402


class FakeHttpError(urllib.error.HTTPError):
    def __init__(self, code: int, body: str = "err", headers: dict | None = None):
        super().__init__("https://example.invalid", code, body, headers or {}, io.BytesIO(body.encode("utf-8")))


class FreeModelRouterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.tmp_path = pathlib.Path(self.tmp.name)
        self.env_file = self.tmp_path / ".env.keys"
        self.env_file.write_text(
            "GEMINI_API_KEY_1=AIzaFakeTestKey00000001\n"
            "NVIDIA_API_KEY=nvapi-FakeTestKey00000001\n"
            "OPENROUTER_API_KEY=sk-or-v1-FakeTestKey00000001\n"
            "KILO_TOKEN=kilo_FakeTestKey00000001\n",
            encoding="utf-8",
        )
        self.log_file = self.tmp_path / "runs.jsonl"
        self.ckpt_dir = self.tmp_path / "checkpoints"
        with patch.dict("os.environ", {"USERPROFILE": str(self.tmp_path), "HOME": str(self.tmp_path)}, clear=True):
            self.router = fmr.FreeModelRouter(
                pat_dir=self.tmp_path / "missing_pat",
                env_keys_path=self.env_file,
                log_file=self.log_file,
                checkpoint_dir=self.ckpt_dir,
                max_retries=1,
            )

    def tearDown(self):
        self.tmp.cleanup()

    def test_loads_env_keys_and_masks_secrets(self):
        self.assertEqual(len(self.router.gemini_keys), 1)
        self.assertEqual(len(self.router.nvidia_keys), 1)
        self.assertEqual(len(self.router.openrouter_keys), 1)
        self.assertEqual(len(self.router.kilo_tokens), 1)
        redacted = fmr.redact_secrets("url?key=AIzaFakeTestKey00000001 Bearer sk-or-v1-FakeTestKey00000001")
        self.assertNotIn("AIzaFake", redacted)
        self.assertNotIn("sk-or-v1-Fake", redacted)

    def test_blocks_unknown_cost_or_non_free_models(self):
        with self.assertRaises(ValueError):
            self.router.call_gemini("gemini-2.5-pro", "hi")
        with self.assertRaises(ValueError):
            self.router.call_openrouter("openai/gpt-4o", "hi")
        with self.assertRaises(ValueError):
            self.router.call_nvidia("unknown/paid-model", "hi")
        with self.assertRaises(ValueError):
            self.router.call_kilo("anthropic/claude-3.5-sonnet", "hi")

    def test_data_restriction_blocks_unpermitted_provider(self):
        with self.assertRaises(PermissionError):
            self.router.call_by_provider(
                "openrouter",
                "meta-llama/llama-3.3-70b-instruct:free",
                "restricted text",
                data_class="restricted_source",
            )

    def test_bounded_retry_on_429_then_succeeds(self):
        calls = {"n": 0}

        def fake_http(url, headers, payload=None, timeout=30):
            calls["n"] += 1
            if calls["n"] == 1:
                raise FakeHttpError(429, "rate limited", {"Retry-After": "0"})
            return {"candidates": [{"content": {"parts": [{"text": "ok"}]}}]}, {}

        with patch.object(self.router, "_http_json", side_effect=fake_http):
            res = self.router.call_gemini("gemini-2.5-flash", "ping")
            self.assertEqual(res["content"], "ok")
            self.assertEqual(res["attempts"], 2)

    def test_auth_failure_disables_route_and_fails_over(self):
        def fake_http(url, headers, payload=None, timeout=30):
            if "generativelanguage.googleapis.com" in url:
                raise FakeHttpError(401, "invalid key")
            if "openrouter.ai" in url:
                return {
                    "choices": [{"message": {"content": '{"answer": "ok", "citations": ["c1"]}'}}]
                }, {}
            raise AssertionError(f"Unexpected url: {url}")

        with patch.object(self.router, "_http_json", side_effect=fake_http):
            res = self.router.call_role(
                "research",
                "test",
                job_id="job-failover-1",
                expect_json=True,
                required_keys=["answer", "citations"],
            )
            self.assertEqual(res["provider"], "openrouter")
            self.assertIn("gemini", self.router.auth_failed_routes)
            self.assertEqual(res["parsed_json"]["citations"], ["c1"])

            # Duplicate job_id with identical parameters returns cached checkpoint without hitting HTTP
            res2 = self.router.call_role(
                "research",
                "test",
                job_id="job-failover-1",
                expect_json=True,
                required_keys=["answer", "citations"],
            )
            self.assertTrue(res2.get("deduplicated"))

    def test_structured_output_validation_rejects_missing_citations(self):
        with self.assertRaises(ValueError):
            self.router.validate_structured_output('{"answer": "ok"}', expect_json=True, required_keys=["citations"])

    def test_rejects_free_substring_inside_model_name(self):
        with self.assertRaises(ValueError):
            self.router.call_openrouter("vendor/model:free-paid-tier", "hi")
        with self.assertRaises(ValueError):
            self.router.call_kilo("vendor/model:free-paid-tier", "hi")

    def test_rejects_job_id_path_traversal(self):
        with self.assertRaises(ValueError):
            self.router.call_role("research", "hi", job_id="../escape")
        with self.assertRaises(ValueError):
            self.router.call_role("research", "hi", job_id="sub/dir")

    def test_rejects_empty_output_and_invalidates_stale_cache_on_changed_input(self):
        def fake_http(url, headers, payload=None, timeout=30):
            if "generativelanguage.googleapis.com" in url:
                return {"candidates": [{"content": {"parts": [{"text": "   "}]}}]}, {}
            if "openrouter.ai" in url:
                return {"choices": [{"message": {"content": "valid-answer"}}]}, {}
            raise AssertionError(f"Unexpected url: {url}")

        with patch.object(self.router, "_http_json", side_effect=fake_http):
            res = self.router.call_role("research", "prompt-A", job_id="job-cache-1")
            self.assertEqual(res["provider"], "openrouter")
            self.assertEqual(res["content"], "valid-answer")

            # Changed prompt must NOT return stale cached result
            res2 = self.router.call_role("research", "prompt-B", job_id="job-cache-1")
            self.assertFalse(res2.get("deduplicated", False))


if __name__ == "__main__":
    unittest.main()
