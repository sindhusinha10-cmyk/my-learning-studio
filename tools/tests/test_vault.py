import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from studio.security.vault import (
    VaultError,
    VaultLockedError,
    VaultManager,
    encrypt_bytes,
)

SECRETS = "API_KEY=sk-live-FakeTestKey00000001\nTOKEN=abc123\n# comment line\nEMPTY=\n"


def _write_env(tmp_path: pathlib.Path, name: str = "secrets.env") -> pathlib.Path:
    p = tmp_path / name
    p.write_text(SECRETS, encoding="utf-8")
    return p


def _encrypt_file(plain_path: pathlib.Path, enc_path: pathlib.Path, password: str) -> None:
    blob = encrypt_bytes(plain_path.read_bytes(), password)
    enc_path.write_bytes(blob)


class VaultTests(unittest.TestCase):
    def test_encrypt_decrypt_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            plain = _write_env(tmp_path, "secrets.env")
            enc = tmp_path / "secrets.env.enc"
            _encrypt_file(plain, enc, "pass-one")

            mgr = VaultManager(enc)
            count = mgr.unlock("pass-one")
            self.assertEqual(count, 3)
            self.assertTrue(mgr.unlocked)
            self.assertEqual(mgr.get("API_KEY"), "sk-live-FakeTestKey00000001")
            self.assertEqual(mgr.get("TOKEN"), "abc123")
            self.assertEqual(mgr.get("EMPTY"), "")

            mgr.lock()
            self.assertFalse(mgr.unlocked)

    def test_wrong_password_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            plain = _write_env(tmp_path, "secrets.env")
            enc = tmp_path / "secrets.env.enc"
            _encrypt_file(plain, enc, "password-a")

            mgr = VaultManager(enc)
            with self.assertRaises(VaultError):
                mgr.unlock("password-b")

    def test_lock_wipes_memory(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            plain = _write_env(tmp_path, "secrets.env")
            enc = tmp_path / "secrets.env.enc"
            _encrypt_file(plain, enc, "password-c")

            mgr = VaultManager(enc)
            mgr.unlock("password-c")
            self.assertTrue(mgr.unlocked)

            mgr.lock()
            self.assertFalse(mgr.unlocked)
            with self.assertRaises(VaultLockedError):
                mgr.get("API_KEY")

    def test_masked_status_never_leaks_plaintext(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            plain = _write_env(tmp_path, "secrets.env")
            enc = tmp_path / "secrets.env.enc"
            _encrypt_file(plain, enc, "password-d")

            mgr = VaultManager(enc)
            mgr.unlock("password-d")
            status = mgr.get_masked_status()
            mgr.lock()

            self.assertTrue(status["unlocked"])
            self.assertEqual(status["key_count"], 3)
            real_values = {"sk-live-FakeTestKey00000001", "abc123", ""}
            for key, masked in status["keys"].items():
                self.assertNotIn(masked, real_values, f"plaintext leaked for {key}")
                self.assertNotEqual(masked, key.upper())
            # Long secret is masked, never fully exposed.
            self.assertNotEqual(status["keys"]["API_KEY"], "sk-live-FakeTestKey00000001")
            self.assertTrue(status["keys"]["API_KEY"].endswith("01"))
            self.assertTrue(status["keys"]["API_KEY"].startswith("sk"))

    def test_ctr_vault_blob_self_contained(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            plain = _write_env(tmp_path, "secrets.env")
            enc = tmp_path / "secrets.env.enc"
            _encrypt_file(plain, enc, "shared-password")

            mgr_a = VaultManager(enc)
            mgr_a.unlock("shared-password")
            first = mgr_a.get("API_KEY")
            mgr_a.lock()

            mgr_b = VaultManager(enc)
            mgr_b.unlock("shared-password")
            self.assertEqual(mgr_b.get("API_KEY"), first)
            mgr_b.lock()


if __name__ == "__main__":
    unittest.main()
