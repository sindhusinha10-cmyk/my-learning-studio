#!/usr/bin/env python3
"""Unit tests for the Step 0 encrypted vault with multi-slot question wrapping.

Isolated tests only. No real credentials, answers or keys are written to disk
or to Git. Uses temporary vault files under pytest's tmp_path.
"""
import json
import os
import shutil
import tempfile
from pathlib import Path
import unittest

from secret_vault import (
    KDF, MASTER_KEY_BYTES, MIN_PASSPHRASE, SLOT_SALT_BYTES,
    VaultError, _canonical_questions, _derive, _unwrap_key, _wrap_key,
    seal, status, unlock,
)


def make_vault_path(tmp_path):
    return tmp_path / "secrets.enc"


class VaultMultiSlotTests(unittest.TestCase):
    """Tests for multi-slot question wrapping and unwrapping."""

    def setUp(self):
        self.temp_dir = Path(tempfile.mkdtemp(prefix="vault-test-"))

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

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
                 __answer__="Narmada River"),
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
        self.assertEqual(unlocked, values)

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
                 __answer__="Narmada River"),
        ]
        seal(str(vault_path), passphrase, values, questions)
        # Unlock with second slot
        unlocked2 = unlock(str(vault_path), slot_id="slot2", slot_answer="Narmada River")
        self.assertEqual(unlocked2, values)

    def test_wrong_answer_fails_closed(self):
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
            unlock(str(vault_path), slot_id="slot1", slot_answer="wrong-answer-xyz")

    def test_no_questions_seal_works(self):
        vault_path = make_vault_path(self.temp_dir)
        passphrase = "vault-passphrase-min-eight"
        values = {"OPENROUTER_API_KEY": "sk-test-or-key-12345"}
        result = seal(str(vault_path), passphrase, values, questions=None)
        self.assertTrue(result["configured"])
        self.assertEqual(result["questions"], [])
        unlocked = unlock(str(vault_path), passphrase=passphrase)
        self.assertEqual(unlocked, values)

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
        self.assertNotIn("__answer__", raw)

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
        s = status(str(vault_path))
        self.assertTrue(s.get('configured') is True)
        self.assertTrue(s["configured"])
        self.assertEqual(len(s["questions"]), 1)
        self.assertEqual(s["questions"][0]["prompt_label"], "What is the first chapter title?")
        self.assertNotIn("wrapped", s["questions"][0])
        self.assertNotIn("salt", s["questions"][0])
        self.assertNotIn("__answer__", s["questions"][0])

    def test_passphrase_min_length(self):
        vault_path = make_vault_path(self.temp_dir)
        with self.assertRaises(VaultError):
            seal(str(vault_path), "short", {"OPENROUTER_API_KEY": "x"})

    def test_unlock_fail_closed_on_wrong_passphrase(self):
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
            unlock(str(vault_path), passphrase="wrong-passphrase")


class VaultCanonicalTests(unittest.TestCase):
    """Tests for canonical question encoding and key derivation constants."""

    def test_canonical_questions_deterministic(self):
        qs = [dict(slot_id="b", question_id="q2", prompt_label="B?"),
              dict(slot_id="a", question_id="q1", prompt_label="A?")]
        out1 = _canonical_questions(qs)
