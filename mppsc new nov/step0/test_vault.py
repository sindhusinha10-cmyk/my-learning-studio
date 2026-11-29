"""Unit tests for secret_vault.py multi-slot Q&A key wrapping."""
import base64
import hashlib
import hmac
import json
import os
import tempfile
import time
import unittest
from pathlib import Path

import secret_vault as vault


class VaultTestBase(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.vault_path = Path(self.temp.name) / "test_secrets.enc"
        self.passphrase = "correct-passphrase-123"
        self.values = {
            "OPENROUTER_API_KEY": "sk-or-test-123",
            "GROQ_API_KEY": "gsk-test-456",
            "GEMINI_API_KEY": "gemini-test-789",
        }
        # Clear rate limiter before each test
        vault.RateLimiter._failures.clear()

    def tearDown(self):
        vault.RateLimiter._failures.clear()
        self.temp.cleanup()

    def _read_vault_json(self):
        text = self.vault_path.read_text(encoding="utf-8")
        return json.loads(text)


class TestInitAndSeal(VaultTestBase):
    def test_init_creates_vault_v2(self):
        questions = [
            dict(slot_id="slot1", question_id="q1", prompt_label="Mother's maiden name", __answer__="maiden-name-123"),
            dict(slot_id="slot2", question_id="q2", prompt_label="First pet name", __answer__="fluffy-456"),
        ]
        result = vault.seal(self.vault_path, self.passphrase, self.values, questions)
        self.assertTrue(self.vault_path.exists())
        self.assertEqual(result["configured"], True)
        self.assertEqual(sorted(result["entries"]), sorted(self.values.keys()))
        self.assertEqual(len(result["questions"]), 2)

        doc = self._read_vault_json()
        self.assertEqual(doc["version"], 2)
        self.assertEqual(len(doc["questions"]), 2)
        for q in doc["questions"]:
            self.assertIn("salt", q)
            self.assertIn("wrapped", q)
            self.assertNotIn("__answer__", q)
            self.assertEqual(len(base64.b64decode(q["salt"])), 16)

    def test_init_without_questions(self):
        result = vault.seal(self.vault_path, self.passphrase, self.values, None)
        doc = self._read_vault_json()
        self.assertEqual(doc["version"], 2)
        self.assertEqual(doc["questions"], [])

    def test_init_empty_questions_list(self):
        result = vault.seal(self.vault_path, self.passphrase, self.values, [])
        doc = self._read_vault_json()
        self.assertEqual(doc["questions"], [])

    def test_init_rejects_short_passphrase(self):
        with self.assertRaises(vault.VaultError):
            vault.seal(self.vault_path, "short", self.values)

    def test_init_rejects_empty_values(self):
        with self.assertRaises(vault.VaultError):
            vault.seal(self.vault_path, self.passphrase, {})

    def test_init_rejects_invalid_slot_id(self):
        questions = [dict(slot_id="bad@id", question_id="q1", prompt_label="Label", __answer__="answer123")]
        with self.assertRaises(vault.VaultError):
            vault.seal(self.vault_path, self.passphrase, self.values, questions)

    def test_init_rejects_duplicate_slot_id(self):
        questions = [
            dict(slot_id="slot1", question_id="q1", prompt_label="Label 1", __answer__="answer123"),
            dict(slot_id="slot1", question_id="q2", prompt_label="Label 2", __answer__="answer456"),
        ]
        with self.assertRaises(vault.VaultError):
            vault.seal(self.vault_path, self.passphrase, self.values, questions)

    def test_init_rejects_short_answer(self):
        questions = [dict(slot_id="slot1", question_id="q1", prompt_label="Label", __answer__="short")]
        with self.assertRaises(vault.VaultError):
            vault.seal(self.vault_path, self.passphrase, self.values, questions)

    def test_vault_file_has_no_plaintext_answers_or_keys(self):
        questions = [
            dict(slot_id="slot1", question_id="q1", prompt_label="Mother's maiden name", __answer__="maiden-name-123"),
        ]
        vault.seal(self.vault_path, self.passphrase, self.values, questions)
        content = self.vault_path.read_text(encoding="utf-8")
        self.assertNotIn("maiden-name-123", content)
        self.assertNotIn("correct-passphrase-123", content)
        for key in self.values.values():
            self.assertNotIn(key, content)


class TestUnlockWithPassphrase(VaultTestBase):
    def setUp(self):
        super().setUp()
        questions = [
            dict(slot_id="slot1", question_id="q1", prompt_label="Mother's maiden name", __answer__="maiden-name-123"),
        ]
        vault.seal(self.vault_path, self.passphrase, self.values, questions)

    def test_unlock_with_correct_passphrase(self):
        result = vault.unlock(self.vault_path, passphrase=self.passphrase)
        self.assertEqual(result, self.values)

    def test_unlock_with_wrong_passphrase_fails_closed(self):
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, passphrase="wrong-passphrase-123")

    def test_unlock_with_empty_passphrase_fails(self):
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, passphrase="")


class TestUnlockWithSlot(VaultTestBase):
    def setUp(self):
        super().setUp()
        questions = [
            dict(slot_id="slot1", question_id="q1", prompt_label="Mother's maiden name", __answer__="maiden-name-123"),
            dict(slot_id="slot2", question_id="q2", prompt_label="First pet name", __answer__="fluffy-456"),
        ]
        vault.seal(self.vault_path, self.passphrase, self.values, questions)

    def test_unlock_with_correct_slot1_answer(self):
        result = vault.unlock(self.vault_path, slot_answer="maiden-name-123", slot_id="slot1")
        self.assertEqual(result, self.values)

    def test_unlock_with_correct_slot2_answer(self):
        result = vault.unlock(self.vault_path, slot_answer="fluffy-456", slot_id="slot2")
        self.assertEqual(result, self.values)

    def test_unlock_with_wrong_slot_answer_fails_closed(self):
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, slot_answer="wrong-answer", slot_id="slot1")

    def test_unlock_with_nonexistent_slot_fails(self):
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, slot_answer="anything", slot_id="nonexistent")

    def test_unlock_with_both_passphrase_and_slot_fails(self):
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, passphrase=self.passphrase, slot_answer="answer", slot_id="slot1")

    def test_unlock_with_neither_passphrase_nor_slot_fails(self):
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path)


class TestWrapUnwrapRoundtrip(VaultTestBase):
    def test_wrap_unwrap_master_key(self):
        master_key = os.urandom(32)
        answer = "test-answer-123"
        salt = os.urandom(16)
        wrapped = vault._wrap_key(master_key, answer, salt)
        unwrapped = vault._unwrap_key(wrapped, answer, salt)
        self.assertEqual(master_key, unwrapped)

    def test_wrap_unwrap_with_different_salts(self):
        master_key = os.urandom(32)
        answer = "test-answer-123"
        salt1 = os.urandom(16)
        salt2 = os.urandom(16)
        wrapped1 = vault._wrap_key(master_key, answer, salt1)
        wrapped2 = vault._wrap_key(master_key, answer, salt2)
        self.assertNotEqual(wrapped1, wrapped2)
        self.assertEqual(vault._unwrap_key(wrapped1, answer, salt1), master_key)
        self.assertEqual(vault._unwrap_key(wrapped2, answer, salt2), master_key)

    def test_unwrap_with_wrong_answer_fails(self):
        master_key = os.urandom(32)
        answer = "test-answer-123"
        wrong_answer = "wrong-answer-456"
        salt = os.urandom(16)
        wrapped = vault._wrap_key(master_key, answer, salt)
        with self.assertRaises(vault.VaultError):
            vault._unwrap_key(wrapped, wrong_answer, salt)

    def test_unwrap_with_wrong_salt_fails(self):
        master_key = os.urandom(32)
        answer = "test-answer-123"
        salt1 = os.urandom(16)
        salt2 = os.urandom(16)
        wrapped = vault._wrap_key(master_key, answer, salt1)
        with self.assertRaises(vault.VaultError):
            vault._unwrap_key(wrapped, answer, salt2)

    def test_wrap_rejects_oversized_key(self):
        with self.assertRaises(vault.VaultError):
            vault._wrap_key(b"x" * 33, "answer", os.urandom(16))


class TestRateLimiting(VaultTestBase):
    def setUp(self):
        super().setUp()
        vault.seal(self.vault_path, self.passphrase, self.values)

    def test_rate_limit_after_5_failures(self):
        for _ in range(5):
            with self.assertRaises(vault.VaultError):
                vault.unlock(self.vault_path, passphrase="wrong")
        with self.assertRaises(vault.VaultError) as cm:
            vault.unlock(self.vault_path, passphrase=self.passphrase)
        self.assertIn("Too many failed attempts", str(cm.exception))

    def test_rate_limit_resets_after_window(self):
        for _ in range(5):
            with self.assertRaises(vault.VaultError):
                vault.unlock(self.vault_path, passphrase="wrong")
        time.sleep(61)
        result = vault.unlock(self.vault_path, passphrase=self.passphrase)
        self.assertEqual(result, self.values)

    def test_rate_limit_clears_on_success(self):
        for _ in range(4):
            with self.assertRaises(vault.VaultError):
                vault.unlock(self.vault_path, passphrase="wrong")
        result = vault.unlock(self.vault_path, passphrase=self.passphrase)
        self.assertEqual(result, self.values)
        for _ in range(5):
            with self.assertRaises(vault.VaultError):
                vault.unlock(self.vault_path, passphrase="wrong")
        with self.assertRaises(vault.VaultError) as cm:
            vault.unlock(self.vault_path, passphrase=self.passphrase)
        self.assertIn("Too many failed attempts", str(cm.exception))

    def test_slot_failure_counts_toward_rate_limit(self):
        questions = [dict(slot_id="slot1", question_id="q1", prompt_label="Label", __answer__="answer123")]
        vault.seal(self.vault_path, self.passphrase, self.values, questions)
        for _ in range(5):
            with self.assertRaises(vault.VaultError):
                vault.unlock(self.vault_path, slot_answer="wrong", slot_id="slot1")
        with self.assertRaises(vault.VaultError) as cm:
            vault.unlock(self.vault_path, passphrase=self.passphrase)
        self.assertIn("Too many failed attempts", str(cm.exception))


class TestBackwardCompatibility(VaultTestBase):
    def _old_wrap_key(self, wrapping_key, data):
        """Old symmetric wrap without HMAC tag (v1 format)."""
        out = bytearray(len(data))
        counter = 0
        position = 0
        MASTER_LABEL = b"step0-vault-master-v1"
        while position < len(data):
            block = hmac.new(wrapping_key, MASTER_LABEL + counter.to_bytes(8, "big"), hashlib.sha256).digest()
            take = min(len(block), len(data) - position)
            for index in range(take):
                out[position + index] = data[position + index] ^ block[index]
            position += take
            counter += 1
        return base64.b64encode(bytes(out)).decode("ascii")

    def _create_v1_vault(self):
        master_key = os.urandom(32)
        payload = json.dumps(dict(entries=self.values, updated_at=vault._now())).encode("utf-8")
        salt = os.urandom(16)
        enc_key, mac_key = vault._derive(self.passphrase, salt)
        ciphertext = vault._xor_stream(master_key, payload)
        master_wrapped = self._old_wrap_key(enc_key, master_key)
        # v1 tag: salt + ciphertext + master_wrapped (no questions)
        tag = hmac.new(mac_key, vault.TAG_LABEL + salt + ciphertext + base64.b64decode(master_wrapped), hashlib.sha256).digest()
        document = dict(version=1, kdf=dict(vault.KDF, salt=vault._b64(salt)), master_wrapped=master_wrapped,
                        entries=sorted(self.values), cipher="hmac-sha256-ctr",
                        ciphertext=vault._b64(ciphertext), tag=vault._b64(tag), updated_at=vault._now())
        self.vault_path.write_text(json.dumps(document, indent=2), encoding="utf-8")

    def test_v1_vault_unlock_works(self):
        self._create_v1_vault()
        result = vault.unlock(self.vault_path, passphrase=self.passphrase)
        self.assertEqual(result, self.values)

    def test_v1_vault_status_works(self):
        self._create_v1_vault()
        info = vault.status(self.vault_path)
        self.assertTrue(info["configured"])
        self.assertEqual(sorted(info["entries"]), sorted(self.values.keys()))
        self.assertEqual(info["questions"], [])
        self.assertEqual(info["version"], 1)

    def test_v1_vault_rejects_slot_unlock(self):
        self._create_v1_vault()
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, slot_answer="anything", slot_id="slot1")


class TestStatus(VaultTestBase):
    def test_status_shows_entries_and_questions(self):
        questions = [
            dict(slot_id="slot1", question_id="q1", prompt_label="Mother's maiden name", __answer__="maiden-name-123"),
        ]
        vault.seal(self.vault_path, self.passphrase, self.values, questions)
        info = vault.status(self.vault_path)
        self.assertTrue(info["configured"])
        self.assertEqual(sorted(info["entries"]), sorted(self.values.keys()))
        self.assertEqual(len(info["questions"]), 1)
        self.assertEqual(info["questions"][0]["prompt_label"], "Mother's maiden name")
        self.assertEqual(info["questions"][0]["slot_id"], "slot1")
        self.assertEqual(info["questions"][0]["question_id"], "q1")
        self.assertNotIn("__answer__", str(info))

    def test_status_nonexistent_vault(self):
        info = vault.status(Path(self.temp.name) / "nonexistent.enc")
        self.assertFalse(info["configured"])


class TestTamperDetection(VaultTestBase):
    def test_modified_ciphertext_fails(self):
        vault.seal(self.vault_path, self.passphrase, self.values)
        doc = self._read_vault_json()
        ct = base64.b64decode(doc["ciphertext"])
        ct = bytearray(ct)
        ct[0] ^= 0xFF
        doc["ciphertext"] = base64.b64encode(ct).decode("ascii")
        self.vault_path.write_text(json.dumps(doc), encoding="utf-8")
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, passphrase=self.passphrase)

    def test_modified_tag_fails(self):
        vault.seal(self.vault_path, self.passphrase, self.values)
        doc = self._read_vault_json()
        doc["tag"] = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA="
        self.vault_path.write_text(json.dumps(doc), encoding="utf-8")
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, passphrase=self.passphrase)

    def test_modified_question_slot_fails(self):
        questions = [dict(slot_id="slot1", question_id="q1", prompt_label="Label", __answer__="answer123")]
        vault.seal(self.vault_path, self.passphrase, self.values, questions)
        doc = self._read_vault_json()
        doc["questions"][0]["wrapped"] = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA="
        self.vault_path.write_text(json.dumps(doc), encoding="utf-8")
        # Unlocking with the slot answer should fail due to wrapped key's internal HMAC tag
        with self.assertRaises(vault.VaultError):
            vault.unlock(self.vault_path, slot_answer="answer123", slot_id="slot1")


class TestNoEmDashesInCode(unittest.TestCase):
    def test_no_em_dash_or_en_dash_in_source(self):
        source = Path(__file__).parent / "secret_vault.py"
        content = source.read_text(encoding="utf-8")
        self.assertNotIn("\u2014", content, "U+2014 em dash found in source")
        self.assertNotIn("\u2013", content, "U+2013 en dash found in source")

    def test_no_em_dash_or_en_dash_in_tests(self):
        source = Path(__file__)
        content = source.read_text(encoding="utf-8")
        self.assertNotIn("\u2014", content, "U+2014 em dash found in tests")
        self.assertNotIn("\u2013", content, "U+2013 en dash found in tests")


if __name__ == "__main__":
    unittest.main(verbosity=2)