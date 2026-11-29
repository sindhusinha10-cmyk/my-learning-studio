"""Unit tests for the Step 0 encrypted vault with multi-slot question wrapping.

Isolated tests only. No real credentials, answers or keys are written to disk
or to Git. Uses temporary vault files under pytest's tmp_path.
"""
import hashlib
import json
import os
import unittest
from pathlib import Path

from secret_vault import (
    VaultError, MIN_PASSPHRASE, seal, unlock, status,
    _wrap_key, _unwrap_key, _derive, _canonical_questions,
    KDF, MASTER_KEY_BYTES, SLOT_SALT_BYTES,
)


def make_vault_path(tmp_path):
    return tmp_path / "secrets.enc"


class VaultMultiSlotTests(unittest.TestCase):
    """Tests for multi-slot question wrapping and unwrapping."""

    def test_wrap_unwrap_roundtrip(self):
        master_key = os.urandom(MASTER_KEY_BYTES)
        answer = "test-answer-for-slot-1"
        salt = os.urandom(SLOT_SALT_BYTES)
        wrapped = _wrap_key(master_key, answer, salt)
        unwrapped = _unwrap_key(wrapped, answer, salt)
        self.assertEqual(master_key, unwrapped)

    def test_wrong_answer_fails_closed(self):
        master_key = os.urandom(MASTER_KEY_BYTES)
        answer = "correct-answer-here"
        salt = os.urandom(SLOT_SALT_BYTES)
        wrapped = _wrap_key(master_key, answer, salt)
        with self.assertRaises(VaultError):
            _unwrap_key(wrapped, "wrong-answer", salt)

    def test_scrypt_derives_different_keys_for_different_salts(self):
        key1, _ = _derive("same-pass", b"salt-one-16byte")
        key2, _ = _derive("same-pass", b"salt-two-16byte")
        self.assertNotEqual(key1, key2)

    def test_init_seal_with_question_slots(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345"}
        questions = [
            dict(slot_id="slot1", question_id="q1",
                 prompt_label="What is the first chapter title?",
                 __answer__="Modern India"),
            dict(slot_id="slot2", question_id="q2",
                 prompt_label="Name the river in chapter 3.",
                 __answer__="Narmada"),
        ]
        result = seal(str(vault_path), passphrase, values, questions)
        self.assertTrue(result["configured"])
        self.assertEqual(result["entries"], ["OPENROUTER_API_KEY"])
        self.assertEqual(len(result["questions"]), 2)
        doc = json.loads(vault_path.read_text(encoding="utf-8"))
        for q in doc["questions"]:
            self.assertNotIn("__answer__", q)
            self.assertIn("salt", q)
            self.assertIn("wrapped", q)
            self.assertNotEqual(q["wrapped"], "")
        self.assertEqual(doc["version"], 2)

    def test_unlock_with_passphrase(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345", "GROQ_API_KEY": "gsk-test-abcde"}
        questions = [
            dict(slot_id="slot1", question_id="q1",
                 prompt_label="What is the first chapter title?",
                 __answer__="Modern India"),
        ]
        seal(str(vault_path), passphrase, values, questions)
        unlocked = unlock(str(vault_path), passphrase=passphrase)
        self.assertEqual(unlocked["OPENROUTER_API_KEY"], "sk-test-or-key-12345")
        self.assertEqual(unlocked["GROQ_API_KEY"], "gsk-test-abcde")

    def test_unlock_with_any_valid_slot(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345"}
        questions = [
            dict(slot_id="slot1", question_id="q1",
                 prompt_label="What is the first chapter title?",
                 __answer__="Modern India"),
            dict(slot_id="slot2", question_id="q2",
                 prompt_label="Name the river in chapter 3.",
                 __answer__="Narmada"),
        ]
        seal(str(vault_path), passphrase, values, questions)
        unlocked1 = unlock(str(vault_path), slot_id="slot1", answer="Modern India")
        self.assertEqual(unlocked1["OPENROUTER_API_KEY"], "sk-test-or-key-12345")
        unlocked2 = unlock(str(vault_path), slot_id="slot2", answer="Narmada")
        self.assertEqual(unlocked2["OPENROUTER_API_KEY"], "sk-test-or-key-12345")

    def test_unlock_fail_closed_on_wrong_answer(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345"}
        questions = [
            dict(slot_id="slot1", question_id="q1",
                 prompt_label="What is the first chapter title?",
                 __answer__="Modern India"),
        ]
        seal(str(vault_path), passphrase, values, questions)
        with self.assertRaises(VaultError):
            unlock(str(vault_path), slot_id="slot1", answer="Wrong Answer")

    def test_unlock_fail_closed_on_wrong_passphrase(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345"}
        seal(str(vault_path), passphrase, values)
        with self.assertRaises(VaultError):
            unlock(str(vault_path), passphrase="wrong-passphrase")

    def test_status_returns_question_metadata_only(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345"}
        questions = [
            dict(slot_id="slot1", question_id="q1",
                 prompt_label="What is the first chapter title?",
                 __answer__="Modern India"),
        ]
        seal(str(vault_path), passphrase, values, questions)
        info = status(str(vault_path))
        self.assertTrue(info["configured"])
        self.assertEqual(info["entries"], ["OPENROUTER_API_KEY"])
        self.assertEqual(len(info["questions"]), 1)
        q = info["questions"][0]
        self.assertEqual(q["slot_id"], "slot1")
        self.assertEqual(q["question_id"], "q1")
        self.assertEqual(q["prompt_label"], "What is the first chapter title?")
        self.assertNotIn("salt", q)
        self.assertNotIn("wrapped", q)
        self.assertNotIn("__answer__", q)

    def test_vault_file_has_no_plaintext_answers(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345"}
        questions = [
            dict(slot_id="slot1", question_id="q1",
                 prompt_label="What is the first chapter title?",
                 __answer__="Modern India"),
        ]
        seal(str(vault_path), passphrase, values, questions)
        raw = vault_path.read_text(encoding="utf-8")
        self.assertNotIn("Modern India", raw)
        self.assertNotIn("sk-test-or-key-12345", raw)
        self.assertNotIn("vault-passphrase-min-eight", raw)

    def test_passphrase_min_length(self):
        vault_path = make_vault_path(self.temp_dir)
        with self.assertRaises(VaultError):
            seal(str(vault_path), "short", {"OPENROUTER_API_KEY": "key"})

    def test_min_passphrase_constant(self):
        self.assertEqual(MIN_PASSPHRASE, 8)

    def test_no_questions_seal_works(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345"}
        result = seal(str(vault_path), passphrase, values)
        self.assertTrue(result["configured"])
        self.assertEqual(result["questions"], [])
        unlocked = unlock(str(vault_path), passphrase=passphrase)
        self.assertEqual(unlocked["OPENROUTER_API_KEY"], "sk-test-or-key-12345")

    def setUp(self):
        import tempfile
        self.temp_dir = Path(tempfile.mkdtemp(prefix="vault-test-"))

    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)


class VaultCanonicalTests(unittest.TestCase):
    """Tests for canonical question encoding and key derivation constants."""

    def test_canonical_questions_deterministic(self):
        qs = [dict(slot_id="b", question_id="q2", prompt_label="B?"),
              dict(slot_id="a", question_id="q1", prompt_label="A?")]
        out1 = _canonical_questions(qs)
        out2 = _canonical_questions(qs)
        self.assertEqual(out1, out2)

    def test_canonical_questions_sorted(self):
        qs = [dict(slot_id="b", question_id="q2", prompt_label="B?"),
              dict(slot_id="a", question_id="q1", prompt_label="A?")]
        out = _canonical_questions(qs)
        parsed = json.loads(out)
        self.assertEqual([p["slot_id"] for p in parsed], ["a", "b"])

    def test_kdf_constants(self):
        self.assertEqual(KDF["name"], "scrypt")
        self.assertEqual(KDF["n"], 16384)
        self.assertEqual(KDF["r"], 8)
        self.assertEqual(KDF["p"], 1)
        self.assertEqual(KDF["dklen"], 64)

    def test_master_key_bytes(self):
        self.assertEqual(MASTER_KEY_BYTES, 32)

    def test_slot_salt_bytes(self):
        self.assertEqual(SLOT_SALT_BYTES, 16)


if __name__ == "__main__":
    unittest.main(verbosity=2)
    def setUp(self):
        import tempfile
        self.temp_dir = Path(tempfile.mkdtemp(prefix="vault-test-"))

    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)


class VaultCanonicalTests(unittest.TestCase):
    """Tests for canonical question encoding and key derivation constants."""

    def test_canonical_questions_deterministic(self):
        qs = [dict(slot_id="b", question_id="q2", prompt_label="B?"),
              dict(slot_id="a", question_id="q1", prompt_label="A?")]
        out1 = _canonical_questions(qs)
        out2 = _canonical_questions(qs)
        self.assertEqual(out1, out2)

    def test_canonical_questions_sorted(self):
        qs = [dict(slot_id="b", question_id="q2", prompt_label="B?"),
              dict(slot_id="a", question_id="q1", prompt_label="A?")]
        out = _canonical_questions(qs)
        parsed = json.loads(out)
        self.assertEqual([p["slot_id"] for p in parsed], ["a", "b"])

    def test_kdf_constants(self):
        self.assertEqual(KDF["name"], "scrypt")
        self.assertEqual(KDF["n"], 16384)
        self.assertEqual(KDF["r"], 8)
        self.assertEqual(KDF["p"], 1)
        self.assertEqual(KDF["dklen"], 64)

    def test_master_key_bytes(self):
        self.assertEqual(MASTER_KEY_BYTES, 32)

    def test_slot_salt_bytes(self):
        self.assertEqual(SLOT_SALT_BYTES, 16)


if __name__ == "__main__":
    unittest.main(verbosity=2)
