#!/usr/bin/env python3
"""Password-protected encrypted vault for local secrets (.env / secrets.env -> secrets.env.enc).

Blob format (self-contained, portable): salt(16) + nonce(12) + AESGCM ciphertext(includes 16-byte tag).
Key derivation: PBKDF2-HMAC-SHA256, iterations=200_000, salt=16 bytes os.urandom, dklen=32.
In-memory plaintext lives ONLY in RAM; never writes plaintext to disk.
"""
from __future__ import annotations

import hashlib
import os
import pathlib

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]

DEFAULT_ITERATIONS = 200_000
SALT_LEN = 16
NONCE_LEN = 12
KEY_LEN = 32


class VaultError(Exception):
    """Raised for vault operational failures."""


class VaultLockedError(VaultError):
    """Raised when the vault is locked and a secret is requested."""


def derive_key(password: str, salt: bytes, iterations: int = DEFAULT_ITERATIONS) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations, dklen=KEY_LEN)


def encrypt_bytes(plaintext: bytes, password: str, iterations: int = DEFAULT_ITERATIONS) -> bytes:
    salt = os.urandom(SALT_LEN)
    key = derive_key(password, salt, iterations)
    nonce = os.urandom(NONCE_LEN)
    aead = AESGCM(key)
    ciphertext = aead.encrypt(nonce, plaintext, None)
    return salt + nonce + ciphertext


def decrypt_bytes(blob: bytes, password: str, iterations: int = DEFAULT_ITERATIONS) -> bytes:
    if len(blob) < SALT_LEN + NONCE_LEN + 16:
        raise VaultError("vault blob is too short to contain salt, nonce, and tag")
    salt = blob[:SALT_LEN]
    nonce = blob[SALT_LEN:SALT_LEN + NONCE_LEN]
    ciphertext = blob[SALT_LEN + NONCE_LEN:]
    key = derive_key(password, salt, iterations)
    aead = AESGCM(key)
    try:
        return aead.decrypt(nonce, ciphertext, None)
    except InvalidTag as exc:
        raise VaultError("wrong password or corrupt vault: AESGCM authentication failed") from exc


class VaultManager:
    """In-memory vault. Decrypted keys live ONLY in RAM. Never writes plaintext to disk."""

    def __init__(self, path: pathlib.Path, iterations: int = DEFAULT_ITERATIONS):
        self.path = path
        self._store: dict[str, str] = {}
        self._unlocked = False
        self._iterations = iterations

    def unlock(self, password: str) -> int:
        """Decrypt the vault file at self.path into _store. Returns key count."""
        blob = self.path.read_bytes()
        plaintext = decrypt_bytes(blob, password, self._iterations)
        self._store = self._parse_env_text(plaintext.decode("utf-8"))
        self._unlocked = True
        return len(self._store)

    def lock(self) -> None:
        """Wipe in-memory dict."""
        self._store = {}
        self._unlocked = False

    @property
    def unlocked(self) -> bool:
        return self._unlocked

    def get(self, key: str) -> str | None:
        if not self._unlocked:
            raise VaultLockedError("vault is locked; call unlock() first")
        return self._store.get(key)

    def get_masked_status(self) -> dict:
        """Safe UI metadata: never returns plaintext values."""
        masked = {}
        for k in sorted(self._store):
            v = self._store[k]
            if len(v) <= 4:
                masked[k] = "****"
            else:
                masked[k] = v[:2] + "*" * (len(v) - 4) + v[-2:]
        return {
            "path": str(self.path),
            "unlocked": self._unlocked,
            "key_count": len(self._store),
            "keys": masked,
        }

    @staticmethod
    def _parse_env_text(text: str) -> dict[str, str]:
        out = {}
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                k, v = line.split("=", 1)
                out[k.strip()] = v.strip()
        return out
